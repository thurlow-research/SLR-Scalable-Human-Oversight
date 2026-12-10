#!/usr/bin/env python3
"""Record-status sweep, step 3: merge OpenAlex/Crossref/Scite/papersflow findings
into a per-item verdict JSON. Read-only; writes only under slr-tools/stage6/rss/.

Manually-curated overlays (SCITE_EXTRA, PAPERSFLOW_EXTRA, MANUAL) capture what was
found via the Scite/papersflow MCP tools and a few targeted Crossref/OpenAlex
lookups run interactively during the sweep (those tools aren't scriptable, so
their results are hand-transcribed here rather than re-derived).
"""
import json, glob, pathlib

HERE = pathlib.Path(__file__).parent
PER_ITEM = HERE / "rss" / "per_item"

# Confirmed preprint -> published transitions found via Scite/Crossref lookups
# that the automated OpenAlex/Crossref pass either already caught (present in
# per-item openalex.doi) or missed because OpenAlex hadn't indexed the record
# yet (found instead via Scite title search or a targeted Crossref query).
SCITE_CONFIRMED_DOI = {
    "A6ZE2A26": "10.1109/icsc67292.2026.00039",   # Vibe coding on trial (Ullah) -> IEEE ICSC 2026
    "E95T8E88": "10.1145/3793302.3793591",         # What to Cut? -> MSR '26 companion
    "T72TU8B5": "10.1145/3786335.3813223",         # Hedwig -> ACM (published)
}

# Targeted Crossref bibliographic-search confirmations (arXiv-only OpenAlex
# records where the published version exists under a different DOI that
# title.search didn't surface).
CROSSREF_CONFIRMED = {
    "3Z45M3V3": {"doi": "10.1145/3716848", "venue": "ACM Transactions on Software Engineering and Methodology",
                 "date": "2025-10-06", "type": "journal-article",
                 "note": "Fu et al., TOSEM 2025. Confirmed via Crossref bibliographic search + Scite (no editorial notices). Local Zotero record still carries the arXiv DOI/date(2023)/type(preprint)."},
    "Z56N5GNP": {"doi": "10.18653/v1/2024.acl-long.269", "venue": "Proceedings of ACL 2024 (Volume 1: Long Papers)",
                 "date": "2024-01-01", "type": "proceedings-article",
                 "note": "MapCoder. Confirmed via Crossref. Local record still typed preprint with arXiv DOI/date."},
}

CONFIRMED_STILL_PREPRINT = {
    "G3FF4MDW": "AgentCoder — OpenAlex shows only the arXiv preprint (no journal/conference record found).",
    "RNDPW7VA": "Bowman et al., Measuring Progress on Scalable Oversight — Anthropic research paper, no separate venue found; typical for this org's output.",
    "GGKFBJKH": "Du et al., multi-agent debate — still arXiv-only per Scite/OpenAlex, well-cited (261 citing pubs) but no journal placement found.",
    "NRVQT89E": "McAleese et al., LLM Critics Help Catch LLM Bugs — OpenAI paper, still arXiv-only per Scite. Also a Post_Accept_Closeout B7 partially-tagged item.",
    "UB2EVUFU": "TheBotCompany — still arXiv-only. Local title is a truncated form (drops the 'TheBotCompany:' lead) and local DOI field is empty though a DOI resolves cleanly (10.48550/arxiv.2603.25928).",
}

SCITE_ONLY_STILL_UNPUBLISHED = {
    "5BAZZWHG": "10.48550/arxiv.2603.14225",
    "9MV2IVNU": "10.2139/ssrn.6552159",
    "GAD5Z8PV": "10.48550/arxiv.2510.10010",
    "QI8246A3": "10.48550/arxiv.2507.15003",
    "WPWF7A32": "10.48550/arxiv.2508.16853",
}

PAPERSFLOW_RESOLVED = {
    "DJMBHHZN": {"venue": "CEUR Workshop Proceedings, Vol-4050, paper 07", "is_retracted": False,
                 "note": "Found via papersflow (OpenAlex W7113516457, mirrored via White Rose Research Online). Already at its terminal open-proceedings venue -- no further 'publication' expected. Local record's CEUR-WS URL and the OpenAlex mirror's venue label differ cosmetically; not a status change."},
}

NO_EXTERNAL_RECORD = {
    "RPHK78A9": "Kim & Yegge, 'Vibe Coding' (IT Revolution trade book). No DOI; local record's stored OpenAlex id (W7114300968) now 404s (stale/merged id). Not indexed under this title in OpenAlex, Scite, or papersflow. Retraction-tracking does not apply to trade books; recommend refreshing the dead OpenAlex link but no evidence of any status change.",
    "XH58CVEM": "'How to review code written by AI' -- local record has itemType journalArticle but NO DOI, NO url, and only a bare year (2025), no publicationTitle. Not found in OpenAlex, Scite (title search), or papersflow under this title. The record itself lacks enough identifying metadata to run this check; likely mis-typed grey-lit (blog/newsletter) rather than a journal article. Recommend Scott attach a source URL before the next sweep.",
    "XJAXB98T": "'Beyond banning AI...' -- has a live arXiv URL (2603.26487, posted 2026-03-27) but is too recent to be indexed by OpenAlex, Scite, or papersflow yet. No evidence of retraction or version drift either way; recommend re-checking at the next sweep once indexing catches up.",
}

VERSION_DRIFT_FLAGGED = {
    "F2C2DWSI": "SSRN preprint, title differs from the OpenAlex-indexed version by more than case: local 'AI-Assisted Programming Decreases the Productivity of Experienced Developers by Increasing the Technical Debt and Maintenance Burden' vs indexed 'AI-assisted Programming May Decrease the Productivity of Experienced Developers by Increasing Maintenance Burden' (hedged claim, 'Technical Debt and' dropped). Crossref shows type=posted-content only (still unpublished). Could indicate an SSRN abstract-page revision softening the causal claim. Not confirmed as a distinct version (SSRN doesn't expose version numbers via Crossref/OpenAlex) -- flagged for a manual check against the current SSRN abstract page before quoting the title's claim verbatim.",
}

FREE_TEXT_DATE_ITEMS = {
    "6ZW9QNQH": "October 9, 2025",
    "PPMTM4DG": "Dec. 2024",
    "TW4I6DU6": "June 5, 2024",
    "XK3P9C96": "April 13, 2026",
}

# The 9 items caught cleanly by the automated OpenAlex+Crossref pass (title
# unchanged, itemType/date the only thing stale locally). Cross-referenced here
# by key only -- full detail already lives in the per-item JSON's `openalex`/
# `crossref` blocks.
AUTOMATED_TRANSITIONS = ["5DI9B43K", "74GE3TF7", "7V7SRG43", "I6FZ5GD2", "MFSZPSPU",
                          "REZGA5WF", "SHK6KAX6", "TJH7QFAX", "UIXCRBQX", "ZUM76CCG"]

B7_PARTIALLY_TAGGED = {"NRVQT89E", "MFSZPSPU", "A6ZE2A26", "I6FZ5GD2"}


def load_all():
    return {f.stem: json.load(open(f)) for f in sorted(PER_ITEM.glob("*.json"))}


def classify(key, rec):
    oax = rec.get("openalex") or {}
    verdict = {
        "key": key,
        "local_title": rec.get("local_title"),
        "local_date": rec.get("local_date"),
        "local_itemType": rec.get("local_itemType"),
        "local_doi": rec.get("local_doi"),
        "retraction_checked_via": [],
        "retracted": False,
        "category": None,
        "title_changed": False,
        "evidence": [],
        "recommended_action": None,
        "notes": [],
    }

    if oax:
        verdict["retraction_checked_via"].append("openalex.is_retracted")
        if oax.get("is_retracted"):
            verdict["retracted"] = True

    if key in FREE_TEXT_DATE_ITEMS:
        verdict["notes"].append(f"KNOWN DEFECT: free-text `date` field ('{FREE_TEXT_DATE_ITEMS[key]}') breaks positional year extraction. Report only, per instructions -- do not fix in this pass.")

    if key in B7_PARTIALLY_TAGGED:
        verdict["notes"].append("Also one of the Post_Accept_Closeout §B7 'partially tagged' Accept-band papers -- when that adjudication pass reaches this paper, use the PUBLISHED text identified below, not the preprint.")

    # --- category assignment, most specific first ---
    if key == "UDVHQ5HR":
        verdict["category"] = "discrepancy_flagged_opus"
        verdict["evidence"].append("Zotero relations.dc:replaces = [HTIV4UNJ, A5WDGC7J]; A5WDGC7J is soft-deleted (data.deleted=1) but its `data.collections` list still shows WVZFNSEC/4PE2T47Q/XPPEXKBN/etc. (stale on a trashed item). UDVHQ5HR carries orig-type:preprint, orig-date:2026, orig-title:'Uncovering systematic failures...', extra: 'merged-from: A5WDGC7J (2026-08-29, preprint+journal one-record-per-study)'.")
        verdict["notes"].append("DISCREPANCY vs Post_Accept_Closeout §B12: B12 (2026-08-29) describes the consolidation as `superseded-by:A5WDGC7J` on the preprint UDVHQ5HR with the journal record living at A5WDGC7J, and calls A5WDGC7J's `04-Superseded` placement 'still open'. The LIVE library state is the mirror image and further along: UDVHQ5HR is now itself the surviving journalArticle (published DOI, orig-* lineage tags), and A5WDGC7J has been trashed with a native Zotero `dc:replaces` relation pointing to it -- not the tag-pair convention (`superseded-by:`/`supersedes:`) the project otherwise uses everywhere else (e.g. 6ZW9QNQH, ZGST9CY6). Two things need Scott's/the arbiter's call, not mine: (1) B12 should be corrected/superseded to match the live state; (2) whether the native `relations.dc:replaces` field is an accepted substitute for the tag-pair convention here, or whether `supersedes:A5WDGC7J` should also be added to UDVHQ5HR for consistency with how every other superseded record in this corpus is tracked.")
        verdict["recommended_action"] = "Flag for Opus / arbiter: reconcile §B12 with live state; decide whether to add the standard tag-pair lineage alongside the native relation."
        return verdict

    if key in CROSSREF_CONFIRMED:
        c = CROSSREF_CONFIRMED[key]
        verdict["category"] = "preprint_to_published"
        verdict["title_changed"] = False
        verdict["evidence"].append(f"Crossref: DOI {c['doi']}, {c['venue']}, {c['date']}, type={c['type']}. No editorial notices (Scite, checked by DOI).")
        verdict["notes"].append(c["note"])
        verdict["recommended_action"] = f"Metadata-only update: set DOI={c['doi']}, date={c['date']}, itemType=journalArticle/conferencePaper as appropriate; add orig-type:preprint / orig-date:{verdict['local_date']} lineage tags per convention."
        return verdict

    if key in SCITE_CONFIRMED_DOI:
        doi = SCITE_CONFIRMED_DOI[key]
        verdict["category"] = "preprint_to_published"
        verdict["title_changed"] = False
        verdict["evidence"].append(f"Scite (title search): matching record at DOI {doi}, no editorial notices. Not yet indexed in OpenAlex under this DOI at sweep time.")
        verdict["recommended_action"] = f"Metadata-only update: set DOI={doi} and itemType to the published form; add orig-type:preprint / orig-date:{verdict['local_date']} lineage tags."
        return verdict

    if key in AUTOMATED_TRANSITIONS:
        cr = rec.get("crossref") or {}
        verdict["category"] = "preprint_to_published"
        verdict["title_changed"] = False
        verdict["evidence"].append(f"OpenAlex: {oax.get('type')} at '{oax.get('venue') or cr.get('container_title')}', DOI {oax.get('doi')}, {oax.get('date')}. No editorial notices (Scite, checked by DOI). Title similarity to local record: {rec.get('title_similarity')}.")
        if key == "I6FZ5GD2":
            verdict["notes"].append("Journal (IEEE TVCG) expansion of what may originate as a shorter workshop/vis paper -- title unchanged, but journal versions of visualization papers are sometimes substantially expanded. Recommend a light content spot-check against the published PDF even though the 'title unchanged -> copy-edit only' prior applies.")
        verdict["recommended_action"] = f"Metadata-only update: DOI={oax.get('doi')}, date={oax.get('date')}, itemType -> {oax.get('type')}; add orig-type:preprint / orig-date:{verdict['local_date']} lineage tags."
        return verdict

    if key in PAPERSFLOW_RESOLVED:
        p = PAPERSFLOW_RESOLVED[key]
        verdict["category"] = "no_change"
        verdict["evidence"].append(f"papersflow: {p['venue']}, is_retracted={p['is_retracted']}.")
        verdict["notes"].append(p["note"])
        verdict["recommended_action"] = "No change."
        return verdict

    if key in VERSION_DRIFT_FLAGGED:
        verdict["category"] = "version_drift_flagged"
        verdict["notes"].append(VERSION_DRIFT_FLAGGED[key])
        verdict["recommended_action"] = "Manual check against the current SSRN abstract page before quoting the title/claim verbatim; not a confirmed change."
        return verdict

    if key in CONFIRMED_STILL_PREPRINT:
        verdict["category"] = "no_change"
        verdict["evidence"].append(f"OpenAlex/Scite: {CONFIRMED_STILL_PREPRINT[key]}")
        verdict["recommended_action"] = "No change."
        return verdict

    if key in SCITE_ONLY_STILL_UNPUBLISHED:
        doi = SCITE_ONLY_STILL_UNPUBLISHED[key]
        verdict["category"] = "no_change"
        verdict["retraction_checked_via"].append("scite.editorialNotices (title search)")
        verdict["evidence"].append(f"Not found by OpenAlex title search (not yet indexed); found via Scite title search at DOI {doi} (matches local record, no separate venue, no editorial notices). No status change.")
        verdict["recommended_action"] = f"No change. Optional: backfill local DOI field with {doi} (currently empty)."
        return verdict

    if key in NO_EXTERNAL_RECORD:
        verdict["category"] = "could_not_determine"
        verdict["notes"].append(NO_EXTERNAL_RECORD[key])
        verdict["retraction_checked_via"] = []
        verdict["recommended_action"] = "Could not determine -- see notes."
        return verdict

    # default: matched cleanly, same type/venue/date family, no signal
    if oax:
        verdict["category"] = "no_change"
        verdict["evidence"].append(f"OpenAlex match ({rec.get('match_method')}): {oax.get('type')}, {oax.get('venue')}, {oax.get('date')}, DOI {oax.get('doi')}. Title similarity {rec.get('title_similarity')}. No editorial notices found (Scite).")
        verdict["recommended_action"] = "No change."
    else:
        verdict["category"] = "could_not_determine"
        verdict["notes"].append("No OpenAlex match (title search returned nothing usable) and not specifically resolved via Scite/papersflow in this pass.")
        verdict["recommended_action"] = "Could not determine -- recommend a manual check."
    return verdict


def main():
    recs = load_all()
    out_dir = HERE / "rss" / "verdicts"
    out_dir.mkdir(exist_ok=True)
    verdicts = {}
    for key, rec in recs.items():
        v = classify(key, rec)
        verdicts[key] = v
        (out_dir / f"{key}.json").write_text(json.dumps(v, indent=2))
    json.dump(verdicts, open(HERE / "rss" / "verdicts.json", "w"), indent=2)
    from collections import Counter
    print(Counter(v["category"] for v in verdicts.values()))


if __name__ == "__main__":
    main()
