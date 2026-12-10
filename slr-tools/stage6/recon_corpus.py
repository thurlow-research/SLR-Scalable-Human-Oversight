#!/usr/bin/env python3
"""Recon only: enumerate the 5 extraction collections, dedupe, report TXT coverage.
Read-only. No writes to Zotero."""
import json, os, sys, time, urllib.request, collections, pathlib

LIB = "6505702"
KEY = os.environ["ZOTERO_API_KEY_RO"]
COLS = {
    "R9ZHDXMN": "Phase 6 - Kept Core",
    "WVZFNSEC": "01 - Primary",
    "BWPP3DZA": "02 - Supporting",
    "4PE2T47Q": "03 - Queue",
    "XPPEXKBN": "04 - Validation Apparatus",
}
BASE = f"https://api.zotero.org/groups/{LIB}"
_last = [0.0]

def get(path, **params):
    # throttle: <= 10 req/s
    dt = time.monotonic() - _last[0]
    if dt < 0.12:
        time.sleep(0.12 - dt)
    _last[0] = time.monotonic()
    q = "&".join(f"{k}={v}" for k, v in params.items())
    url = f"{BASE}{path}" + (f"?{q}" if q else "")
    req = urllib.request.Request(url, headers={"Zotero-API-Key": KEY})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def all_items(col):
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

items = {}
membership = collections.defaultdict(list)
for ck, cname in COLS.items():
    got = all_items(ck)
    print(f"{cname:28s} {len(got):4d} top-level items", file=sys.stderr)
    for it in got:
        k = it["key"]
        items[k] = it
        membership[k].append(cname)

print(f"\nUNIQUE ITEMS: {len(items)}", file=sys.stderr)

storage = pathlib.Path.home() / "Zotero" / "storage"
rows = []
for k, it in sorted(items.items()):
    d = it["data"]
    title = (d.get("title") or "").strip()
    itype = d.get("itemType") or ""
    kids = get(f"/items/{k}/children", format="json")
    txts = []
    for c in kids:
        cd = c["data"]
        fn = (cd.get("filename") or "")
        if cd.get("itemType") == "attachment" and fn.lower().endswith(".txt"):
            p = storage / c["key"] / fn
            txts.append({
                "attachmentKey": c["key"],
                "filename": fn,
                "path": "~/" + str(p.relative_to(pathlib.Path.home())),
                "exists": p.exists(),
                "bytes": p.stat().st_size if p.exists() else 0,
            })
    notes = [c["data"].get("note", "")[:200] for c in kids if c["data"]["itemType"] == "note"]
    rows.append({
        "key": k, "title": title, "itemType": itype,
        "date": d.get("date") or "", "collections": membership[k],
        "tags": [t["tag"] for t in d.get("tags", [])],
        "txt": txts, "n_notes": len(notes),
    })

out = pathlib.Path(__file__).parent / "recon_corpus.json"
out.write_text(json.dumps(rows, indent=2))
print(f"wrote {out}", file=sys.stderr)

# --- summary ---
no_txt   = [r for r in rows if not r["txt"]]
missing  = [r for r in rows if r["txt"] and not any(t["exists"] for t in r["txt"])]
tiny     = [r for r in rows if any(t["exists"] and t["bytes"] < 5000 for t in r["txt"])]
multi    = [r for r in rows if len(r["txt"]) > 1]
print(f"\nitems with NO txt child      : {len(no_txt)}", file=sys.stderr)
print(f"items w/ txt child, file gone: {len(missing)}", file=sys.stderr)
print(f"items w/ a txt < 5 KB        : {len(tiny)}", file=sys.stderr)
print(f"items w/ >1 txt child        : {len(multi)}", file=sys.stderr)

norm = lambda s: "".join(ch.lower() for ch in s if ch.isalnum())[:60]
dupe = collections.defaultdict(list)
for r in rows:
    if r["title"]:
        dupe[norm(r["title"])].append(r["key"])
print("\nDUPLICATE TITLES ACROSS ITEMS:", file=sys.stderr)
for t, ks in sorted(dupe.items()):
    if len(ks) > 1:
        print(f"  {ks}  {next(r['title'] for r in rows if r['key']==ks[0])[:70]}", file=sys.stderr)
