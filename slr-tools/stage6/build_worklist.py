#!/usr/bin/env python3
"""Stage 6 step 1: build the extraction worklist.

Fetches the 5 collections, dedupes by item key, resolves each item's TXT
attachment, and applies the derivation functions from prepopulate_extraction.py
(imported, not reimplemented). Read-only against Zotero.

Outputs worklist.json.
"""
import json, os, re, sys, time, pathlib, collections, urllib.request

HERE = pathlib.Path(__file__).parent
# Folder holding prepopulate_extraction.py (TECH 646 Assignment 3); set locally, not committed.
if not os.environ.get("TECH646_ASSIGN3_DIR"):
    sys.exit("set TECH646_ASSIGN3_DIR to the folder holding prepopulate_extraction.py")
ASSIGN = pathlib.Path(os.environ["TECH646_ASSIGN3_DIR"]).expanduser()
sys.path.insert(0, str(ASSIGN))
import prepopulate_extraction as prep   # reuse Scott's derivations

LIB = "6505702"
KEY = os.environ["ZOTERO_API_KEY_RO"]
BASE = f"https://api.zotero.org/groups/{LIB}"
COLS = {
    "R9ZHDXMN": "System LIterature Review / Phase 6 - Kept Core",
    "9RN9P68N": "Dissertation Lit Review (parent level)",
    "WVZFNSEC": "Dissertation Lit Review / 01 - Primary",
    "BWPP3DZA": "Dissertation Lit Review / 02 - Supporting",
    "4PE2T47Q": "Dissertation Lit Review / 03 - Queue",
    "XPPEXKBN": "Dissertation Lit Review / 04 - Validation Apparatus",
}
# 9RN9P68N added 2026-09-04: two items sit DIRECTLY in the Dissertation Lit
# Review parent rather than in 01-04, so walking only the four named children
# missed them. 84B8YDJJ "01 - Candidates" is empty (n=0) and is not queried.
STORAGE = pathlib.Path.home() / "Zotero" / "storage"
PANEL = ["opus", "codex", "gemini"]      # calibrated primary first
_last = [0.0]


def get(path, **params):
    dt = time.monotonic() - _last[0]
    if dt < 0.12:                        # <= ~8 req/s, under the 10/s cap
        time.sleep(0.12 - dt)
    _last[0] = time.monotonic()
    q = "&".join(f"{k}={v}" for k, v in params.items())
    url = f"{BASE}{path}" + (f"?{q}" if q else "")
    req = urllib.request.Request(url, headers={"Zotero-API-Key": KEY})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def collection_items(col):
    out, start = [], 0
    while True:
        page = get(f"/collections/{col}/items/top", limit=100, start=start, format="json")
        if not page:
            break
        out += page
        if len(page) < 100:
            break
        start += 100
    return out


def tag_list(tags, prefix):
    return prep.human_tags(tags, prefix)


def panel_primary(tags):
    """Point (2): where cal:human is absent, the recommended tags live.
    Majority across the pinned panel; ties break to opus (calibrated primary)."""
    votes, by_model = collections.Counter(), {}
    for m in PANEL:
        v = tag_list(tags, f"cal:{m}:primary:theme:")
        if v:
            by_model[m] = v[0]
            votes[v[0]] += 1
    if not votes:
        return "", ""
    top = votes.most_common()
    best_n = top[0][1]
    tied = [t for t, n in top if n == best_n]
    if len(tied) == 1:
        choice = tied[0]
    else:
        choice = by_model.get("opus") if by_model.get("opus") in tied else tied[0]
    detail = ", ".join(f"{m}={by_model[m]}" for m in PANEL if m in by_model)
    return choice, f"panel-recommended ({detail}); no cal:human tag"


def panel_facets(tags):
    """Facets present for >=2 of 3 panel models, else opus's."""
    counts = collections.Counter()
    per = {}
    for m in PANEL:
        f = set(tag_list(tags, f"cal:{m}:facet:"))
        per[m] = f
        counts.update(f)
    modal = {f for f, n in counts.items() if n >= 2}
    return modal or per.get("opus", set())


ARXIV = re.compile(r"arxiv[:\s]", re.I)
YEAR = re.compile(r"(20\d\d)")


def pick_txt(txts):
    """Version precedence: journal > conference > preprint, latest wins.
    Returns (chosen, reason, alternates)."""
    if len(txts) == 1:
        return txts[0], "single TXT attachment", []
    scored = []
    for t in txts:
        head = ""
        try:
            head = pathlib.Path(t["path"]).expanduser().read_text(errors="ignore")[:3000]
        except Exception:
            pass
        is_arxiv = bool(ARXIV.search(head))
        # Springer/Elsevier style DOI filenames signal a journal version
        journalish = bool(re.match(r"^s\d{5}-\d{3}-\d{5}", t["filename"]))
        yrs = [int(y) for y in YEAR.findall(t["filename"])]
        # a DOI-style stem encodes year in the middle group (026 -> 2026)
        if journalish:
            m = re.match(r"^s\d{5}-(\d{3})-", t["filename"])
            if m:
                yrs.append(2000 + int(m.group(1)))
        year = max(yrs) if yrs else 0
        score = (3 if journalish else 0) + (-2 if is_arxiv else 1)
        scored.append((score, year, t["bytes"], t, is_arxiv, journalish))
    scored.sort(key=lambda s: (s[0], s[1], s[2]), reverse=True)
    best = scored[0]
    why = (f"selected {best[3]['attachmentKey']} "
           f"(journal-DOI filename={best[5]}, arxiv-marker={best[4]}, year={best[1] or 'n/a'}) "
           f"over {len(scored)-1} other TXT(s) by version precedence journal>conference>preprint")
    return best[3], why, [s[3] for s in scored[1:]]


def main():
    items, membership = {}, collections.defaultdict(list)
    for ck, cname in COLS.items():
        got = collection_items(ck)
        print(f"  {cname:30s} {len(got):4d}", file=sys.stderr)
        for it in got:
            items[it["key"]] = it
            membership[it["key"]].append(cname)
    print(f"  UNIQUE: {len(items)}", file=sys.stderr)

    rows = []
    for i, (k, it) in enumerate(sorted(items.items()), 1):
        d = it["data"]
        kids = get(f"/items/{k}/children", format="json")
        notes, txts = [], []
        for c in kids:
            cd = c["data"]
            if cd["itemType"] == "note":
                txt = re.sub(r"<[^>]+>", " ", cd.get("note") or "")
                import html as _h
                notes.append(re.sub(r"\s+", " ", _h.unescape(txt)).strip())
            fn = cd.get("filename") or ""
            if cd["itemType"] == "attachment" and fn.lower().endswith(".txt"):
                p = STORAGE / c["key"] / fn
                if p.exists():
                    txts.append({"attachmentKey": c["key"], "filename": fn,
                                 "path": "~/" + str(p.relative_to(pathlib.Path.home())), "bytes": p.stat().st_size})

        chosen, why, alts = (None, "no TXT child attachment", [])
        if txts:
            chosen, why, alts = pick_txt(txts)

        tags = d.get("tags", [])
        prim = tag_list(tags, "cal:human:primary:theme:")
        facets = set(tag_list(tags, "cal:human:facet:"))
        theme_src = "cal:human (adjudicated)"
        if prim:
            theme = prim[0]
        else:
            theme, theme_src = panel_primary(tags)
        if not facets:
            facets = panel_facets(tags)
            facet_src = "panel-recommended (>=2 of 3, else opus)"
        else:
            facet_src = "cal:human"

        rows.append({
            "key": k,
            "title": (d.get("title") or "").strip(),
            "itemType": d.get("itemType") or "",
            "date": d.get("date") or "",
            "abstract": (d.get("abstractNote") or "").strip(),
            "collections": membership[k],
            "notes": notes,
            "txt": chosen,
            "txt_choice_reason": why,
            "txt_alternates": alts,
            # --- prepopulated via Scott's derivation functions ---
            "pre": {
                "Zotero key": k,
                "Short cite": prep.short_cite(d),
                "Year": (d.get("date") or "")[:4],
                "Venue": prep.venue(d),
                "Venue type": prep.venue_type(d),
                "Primary theme": theme,
                "Contribution type": prep.contribution_type(facets),
                "Evaluation basis": prep.evaluation_basis(facets),
                "Conflict of interest / funding": prep.coi_flag(notes),
            },
            "theme_source": theme_src,
            "facet_source": facet_src,
            "facets": sorted(facets),
            "note_summary": prep.note_summary(notes),
        })
        if i % 20 == 0:
            print(f"    ...{i}/{len(items)}", file=sys.stderr)

    out = HERE / "worklist.json"
    out.write_text(json.dumps(rows, indent=2))
    print(f"\nwrote {out}  ({len(rows)} items)", file=sys.stderr)
    print(f"  with TXT   : {sum(1 for r in rows if r['txt'])}", file=sys.stderr)
    print(f"  without TXT: {sum(1 for r in rows if not r['txt'])}", file=sys.stderr)
    print(f"  panel theme fallback: {sum(1 for r in rows if 'panel' in r['theme_source'])}", file=sys.stderr)
    print(f"  no theme at all     : {sum(1 for r in rows if not r['pre']['Primary theme'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
