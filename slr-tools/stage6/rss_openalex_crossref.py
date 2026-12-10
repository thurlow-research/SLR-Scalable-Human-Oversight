#!/usr/bin/env python3
"""Record-status sweep, step 2: OpenAlex + Crossref pass over the 106-item worklist.

Read-only. For every item in worklist.json (using the DOI already on the Zotero
record where present, else an OpenAlex title search), fetch:
  - OpenAlex: current title/type/venue/date, is_retracted, is_paratext, all
    `locations` (to catch a preprint + published pair), cited_by_count.
  - Crossref (only when a DOI is known): `relation` block (is-preprint-of,
    has-preprint, updates, is-updated-by, ...) for update/version relations.

Batches of 10, checkpointed to checkpoints/rss_batch_NNN.json, resumable.
Every emitted key is validated against the 106-key input set before a
checkpoint is written. Output: rss/per_item/<KEY>.json (merged at the end into
rss/openalex_crossref.json).
"""
import json, os, re, sys, time, glob, difflib, urllib.request, urllib.error, pathlib

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(pathlib.Path.home() / ".claude" / "skills" / "openalex" / "scripts"))
import openalex as oa  # reuse cache + rate-limit-aware _fetch

WORKLIST = HERE / "worklist.json"
ZOTERO_RAW = HERE / "rss" / "zotero_items_raw.json"
CKPT_DIR = HERE / "checkpoints"
OUT_DIR = HERE / "rss" / "per_item"
CKPT_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

SELECT = ("id,doi,ids,title,display_name,authorships,publication_year,publication_date,"
          "primary_location,locations,open_access,type,type_crossref,is_retracted,"
          "is_paratext,cited_by_count,updated_date")


def norm_title(t):
    t = (t or "").lower()
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def title_sim(a, b):
    a, b = norm_title(a), norm_title(b)
    if not a or not b:
        return 0.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def oa_by_doi(doi):
    doi = doi.strip()
    if doi.lower().startswith("10.48550/arxiv."):
        # arXiv DOI form OpenAlex indexes directly
        pass
    url = f"{oa.BASE}/works/doi:{urllib_quote(doi)}?select={SELECT}"
    return oa._fetch(url)


def urllib_quote(s):
    import urllib.parse
    return urllib.parse.quote(s, safe="")


def oa_title_search(title, limit=5):
    q = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", title.lower())).strip()
    if not q:
        return []
    url = f"{oa.BASE}/works?filter=title.search:{urllib_quote(q[:250])}&per-page={limit}&select={SELECT}"
    d = oa._fetch(url)
    return (d or {}).get("results") or []


def oa_normalize_raw(w):
    if not w:
        return None
    doi = (w.get("doi") or "").replace("https://doi.org/", "")
    src = ((w.get("primary_location") or {}).get("source") or {})
    locs = []
    for loc in (w.get("locations") or []):
        s = (loc.get("source") or {}) or {}
        locs.append({
            "source": s.get("display_name") or "",
            "type": s.get("type") or "",
            "landing_page_url": loc.get("landing_page_url") or "",
            "is_oa": loc.get("is_oa"),
            "version": loc.get("version") or "",
        })
    return {
        "openalex_id": (w.get("id") or "").replace("https://openalex.org/", ""),
        "doi": doi,
        "title": w.get("title") or w.get("display_name") or "",
        "type": w.get("type") or "",
        "type_crossref": w.get("type_crossref") or "",
        "venue": src.get("display_name") or "",
        "date": w.get("publication_date") or "",
        "year": w.get("publication_year"),
        "is_retracted": w.get("is_retracted"),
        "is_paratext": w.get("is_paratext"),
        "cited_by_count": w.get("cited_by_count", 0),
        "locations": locs,
        "ids": w.get("ids") or {},
        "updated_date": w.get("updated_date") or "",
    }


def crossref_by_doi(doi):
    url = f"https://api.crossref.org/works/{urllib_quote(doi)}"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "slr-record-status-sweep" + (f" (mailto:{os.environ['CROSSREF_MAILTO']})" if os.environ.get("CROSSREF_MAILTO") else "")})
            with urllib.request.urlopen(req, timeout=20) as r:
                d = json.load(r)
            msg = d.get("message") or {}
            return {
                "type": msg.get("type"),
                "container_title": (msg.get("container-title") or [None])[0],
                "published": "-".join(str(x) for x in (msg.get("published") or {}).get("date-parts", [[None]])[0] if x),
                "relation": msg.get("relation") or {},
                "title": (msg.get("title") or [None])[0],
                "is_referenced_by_count": msg.get("is-referenced-by-count"),
                "update_to": msg.get("update-to") or [],
            }
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(1 + attempt)
        except Exception:
            time.sleep(1 + attempt)
    return None


def process_item(rec, zraw_by_key):
    key = rec["key"]
    local_title = rec.get("title") or ""
    local_date = rec.get("date") or ""
    z = zraw_by_key.get(key, {}).get("data", {})
    local_doi = (z.get("DOI") or "").strip()
    local_itemtype = z.get("itemType") or rec.get("itemType")

    out = {
        "key": key,
        "local_title": local_title,
        "local_date": local_date,
        "local_itemType": local_itemtype,
        "local_doi": local_doi,
        "match_method": None,
        "openalex": None,
        "crossref": None,
        "title_similarity": None,
        "candidates": [],
    }

    w = None
    if local_doi:
        w = oa_by_doi(local_doi)
        out["match_method"] = "doi" if w else "doi_not_found"
    if not w:
        cands = oa_title_search(local_title, limit=5)
        out["candidates"] = [oa_normalize_raw(c) for c in cands]
        if cands:
            # pick best by title similarity
            scored = sorted(cands, key=lambda c: title_sim(local_title, c.get("title") or c.get("display_name") or ""), reverse=True)
            best = scored[0]
            sim = title_sim(local_title, best.get("title") or best.get("display_name") or "")
            if sim >= 0.55:
                w = best
                out["match_method"] = out["match_method"] or "title_search"
            else:
                out["match_method"] = out["match_method"] or "title_search_low_confidence"

    if w:
        norm = oa_normalize_raw(w)
        out["openalex"] = norm
        out["title_similarity"] = round(title_sim(local_title, norm["title"]), 4)
        doi_for_crossref = norm.get("doi") or local_doi
        if doi_for_crossref:
            out["crossref"] = crossref_by_doi(doi_for_crossref)
    else:
        out["match_method"] = out["match_method"] or "no_match"

    return out


def load_checkpointed_keys():
    done = set()
    for f in sorted(glob.glob(str(CKPT_DIR / "rss_batch_[0-9][0-9][0-9].json"))):
        try:
            data = json.load(open(f))
            done.update(data.get("keys", []))
        except Exception:
            pass
    return done


def main():
    worklist = json.load(open(WORKLIST))
    valid_keys = {it["key"] for it in worklist}
    zraw = json.load(open(ZOTERO_RAW))
    zraw_by_key = {it["data"]["key"]: it for it in zraw}

    done = load_checkpointed_keys()
    todo = [it for it in worklist if it["key"] not in done]
    print(f"{len(done)} already done, {len(todo)} remaining", file=sys.stderr)

    batch_num = len(glob.glob(str(CKPT_DIR / "rss_batch_[0-9][0-9][0-9].json")))
    BATCH = 10
    for i in range(0, len(todo), BATCH):
        chunk = todo[i:i + BATCH]
        batch_keys = []
        for rec in chunk:
            key = rec["key"]
            assert key in valid_keys, f"unexpected key {key}"
            try:
                result = process_item(rec, zraw_by_key)
            except Exception as e:
                result = {"key": key, "error": str(e)}
            (OUT_DIR / f"{key}.json").write_text(json.dumps(result, indent=2))
            batch_keys.append(key)
            time.sleep(0.15)
        batch_num += 1
        ckpt_path = CKPT_DIR / f"rss_batch_{batch_num:03d}.json"
        ckpt_path.write_text(json.dumps({"batch": batch_num, "keys": batch_keys}, indent=2))
        print(f"batch {batch_num}: {len(batch_keys)} items -> {ckpt_path.name}", file=sys.stderr)

    print("done", file=sys.stderr)


if __name__ == "__main__":
    main()
