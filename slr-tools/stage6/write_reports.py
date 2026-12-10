#!/usr/bin/env python3
"""Stage 6 step 4: generate discrepancies.md and run_report.md from the
extraction JSONs. Both are regenerated from data, never hand-assembled."""
import collections, glob, json, pathlib, re, subprocess
from datetime import date

HERE = pathlib.Path(__file__).parent
ROWS = {r["key"]: r for r in json.loads((HERE / "worklist.json").read_text())}
SEV = {"high": 0, "medium": 1, "low": 2}
# some slugs were written both singular and plural; fold them so the summary
# table counts one pattern once
ALIAS = {"cited_figure_not_own_result": "cited_figures_not_own_results"}


def kind(x):
    t = x.get("type") or "unspecified"
    return ALIAS.get(t, t)
STORAGE = pathlib.Path.home() / "Zotero" / "storage"


def load():
    out = {}
    for p in sorted(glob.glob(str(HERE / "extraction" / "*.json"))):
        d = json.loads(pathlib.Path(p).read_text())
        out[d["zotero_key"]] = d
    return out


def cite(k):
    r = ROWS[k]
    return f"{r['pre']['Short cite']} — {r['title']}"


def discrepancies(ex):
    L = ["# Discrepancy report", "",
         f"Generated {date.today().isoformat()} from `extraction/*.json`. "
         "Every entry was found by reading the full text against the paper's own "
         "abstract, its body, and any existing Zotero note on the item.", ""]
    items = [(k, d) for k, d in ex.items() if d.get("discrepancies")]
    total = sum(len(d["discrepancies"]) for _, d in items)
    counts = collections.Counter(
        (x.get("severity") or "unspecified")
        for _, d in items for x in d["discrepancies"])
    types = collections.Counter(
        kind(x) for _, d in items for x in d["discrepancies"])

    L += [f"**{total} discrepancies across {len(items)} of {len(ex)} extracted items.** "
          f"High {counts.get('high',0)} · medium {counts.get('medium',0)} · "
          f"low {counts.get('low',0)}.", "",
          "## What kinds of problem turned up", "",
          "| Pattern | Count |", "|---|---|"]
    for t, n in types.most_common():
        L.append(f"| `{t}` | {n} |")
    L.append("")

    # the three categories Scott asked for, called out explicitly
    L += ["## The three categories you asked for", ""]
    buckets = {
        "Abstract disagrees with the body":
            ("abstract_vs_body", "internal_inconsistency", "arithmetic_internal",
             "arithmetic_unreconcilable", "relative_vs_absolute",
             "headline_metric_contradicts_preferred_metric", "denominator_cascade",
             "denominator_shift", "unit_inconsistency", "abstract_omits_regressions",
             "abstract_overstates_comparison", "headline_is_detector_output_not_ground_truth"),
        "Disagrees with an existing Zotero dissertation-input note":
            ("contradicts_zotero_note", "qualifies_zotero_note", "note_verified",
             "note_slightly_incomplete", "unverified_note_figure"),
        "A comparison baseline changes how the headline number reads":
            ("missing_baseline", "baseline_changes_headline", "benchmark_to_enterprise_collapse",
             "headline_confounded_with_org_change", "pooled_rate_hides_extreme_heterogeneity",
             "headline_scope_vs_evidence", "recall_reported_precision_omitted",
             "headline_auc_is_best_split", "selection_effect_in_headline_rate",
             "attribution_not_authorship", "category_rate_self_acknowledged_confound"),
    }
    for label, kinds in buckets.items():
        hits = [(k, x) for k, d in items for x in d["discrepancies"]
                if kind(x) in kinds]
        L.append(f"- **{label}** — {len(hits)} entries")
    L += ["", "Everything else is recorded below under its own heading: cited "
          "figures misattributable to the citing paper, unreported denominators, "
          "unstated limitations, and vendor or self-evaluation conflicts.", "",
          "---", ""]

    for k, d in sorted(items, key=lambda kv: (
            -sum(1 for x in kv[1]["discrepancies"] if x.get("severity") == "high"),
            kv[0])):
        L += [f"## {k} — {cite(k)}", ""]
        for x in sorted(d["discrepancies"], key=lambda y: SEV.get(y.get("severity"), 9)):
            sev = (x.get("severity") or "unspecified").upper()
            L.append(f"### [{sev}] {x.get('quantity') or x.get('type')}")
            L.append(f"*Pattern:* `{kind(x)}`  ")
            if x.get("abstract"):
                L.append(f"**Abstract/headline:** {x['abstract']}  ")
            if x.get("body"):
                L.append(f"**Body:** {x['body']}  ")
            if x.get("zotero_notes"):
                L.append(f"**Zotero note(s):** {', '.join(x['zotero_notes'])}  ")
            L.append(f"**Why it matters:** {x.get('note','')}")
            L.append("")
        L.append("---")
        L.append("")
    (HERE / "discrepancies.md").write_text("\n".join(L))
    return total, len(items)


def dup_titles():
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())[:55]
    by = collections.defaultdict(list)
    for p in STORAGE.glob("*/*.txt"):
        by[norm(p.stem)].append(p)
    return {k: v for k, v in by.items() if len(v) > 1}


def run_report(ex, n_disc, n_items):
    rows = list(ROWS.values())
    no_txt = [r for r in rows if not r["txt"]]
    multi = [r for r in rows if r["txt_alternates"]]
    L = ["# Stage 6 run report", "",
         f"Generated {date.today().isoformat()}.", "",
         "## Corpus", "",
         f"- Collections queried: 5 (Phase 6 Kept Core, 01 Primary, 02 Supporting, "
         f"03 Queue, 04 Validation Apparatus)",
         f"- **Unique items after dedupe by item key: {len(rows)}**",
         f"- Items with a local TXT: {len(rows)-len(no_txt)}",
         f"- Items with no TXT: {len(no_txt)}",
         f"- **Extracted so far: {len(ex)} / {len(rows)}**", "",
         "## Extraction basis", ""]
    basis = collections.Counter((d.get("extraction_basis") or "") for d in ex.values())
    for b, n in basis.most_common():
        L.append(f"- {b}: {n}")
    L += ["", "## Items with no TXT (Abstract only)", "",
          "Full-text fields left blank per protocol. Stated problem / purpose / "
          "key finding filled from the Zotero abstract where one exists.", "",
          "| Key | Type | Abstract chars | Title |", "|---|---|---|---|"]
    for r in sorted(no_txt, key=lambda r: r["key"]):
        L.append(f"| {r['key']} | {r['itemType']} | {len(r['abstract'])} | "
                 f"{r['title'][:60]} |")
    L += ["", "## Items with more than one TXT (version precedence applied)", "",
          "Rule: journal > conference > preprint, latest wins.", ""]
    for r in multi:
        L += [f"**{r['key']}** — {r['title'][:70]}",
              f"- chose `{r['txt']['attachmentKey']}` — {r['txt']['filename'][:70]}",
              f"- reason: {r['txt_choice_reason']}"]
        for a in r["txt_alternates"]:
            L.append(f"- not used: `{a['attachmentKey']}` — {a['filename'][:70]} "
                     f"({a['bytes']:,} bytes)")
        L.append("")
    dups = dup_titles()
    L += ["## Duplicate TXT files in ~/Zotero/storage", "",
          f"{len(dups)} titles appear under more than one attachment key. "
          "Reported only — nothing was merged or deleted.", ""]
    for _, v in sorted(dups.items(), key=lambda kv: -len(kv[1])):
        L.append(f"- **x{len(v)}** {v[0].stem[:72]}")
        for p in sorted(v):
            L.append(f"  - `{p.parent.name}` {p.stat().st_size:,} bytes")
    L += ["", "## Per-field fill rate", "",
          "Which fields the corpus actually supports.", "",
          "| Field | Filled | of extracted | % |", "|---|---|---|---|"]
    fields = ["stated_problem", "stated_purpose", "study_type", "method",
              "population_unit", "sample_size", "ai_tool_studied", "key_finding",
              "quantitative_anchor_verbatim", "anchor_location",
              "limitations_stated_by_authors", "conflict_of_interest_funding"]
    for f in fields:
        n = sum(1 for d in ex.values() if (d.get(f) or "").strip())
        pct = 100 * n / len(ex) if ex else 0
        L.append(f"| {f} | {n} | {len(ex)} | {pct:.0f}% |")
    L += ["", "### Prepopulated fields (from prepopulate_extraction.py derivations)", "",
          "| Field | Filled | of 105 | % |", "|---|---|---|---|"]
    pre = collections.Counter()
    for r in rows:
        for k, v in r["pre"].items():
            if v:
                pre[k] += 1
    for k in rows[0]["pre"]:
        L.append(f"| {k} | {pre[k]} | {len(rows)} | {100*pre[k]/len(rows):.0f}% |")
    L += ["", "## Discrepancies", "",
          f"{n_disc} recorded across {n_items} items — see `discrepancies.md`.", "",
          "## Checkpoints", ""]
    for p in sorted(glob.glob(str(HERE / "checkpoints" / "batch_[0-9][0-9][0-9].json"))):
        c = json.loads(pathlib.Path(p).read_text())
        L.append(f"- {c['batch']}: {c['count']} items validated")
    (HERE / "run_report.md").write_text("\n".join(L))


if __name__ == "__main__":
    ex = load()
    n_disc, n_items = discrepancies(ex)
    run_report(ex, n_disc, n_items)
    print(f"wrote discrepancies.md ({n_disc} entries across {n_items} items)")
    print("wrote run_report.md")
