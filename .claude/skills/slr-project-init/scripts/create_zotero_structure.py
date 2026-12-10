#!/usr/bin/env python3
"""
Create the standard SLR Zotero collection tree in a group library.

Idempotent: collections that already exist (by name + parent) are skipped.

Usage:
    create_zotero_structure.py \\
        --library-id 6505702 \\
        --databases ieee,acm,scopus,wos,arxiv \\
        --other-methods coursework,practitioner-network \\
        [--api-key KEY]   # else reads from ZOTERO_API_KEY env
        [--dry-run]       # show what would be created without writing

Requires write scope on the API key. Confirm with the user before running
without --dry-run.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

API_BASE = "https://api.zotero.org"

# Standard database name → display name mapping. Extend as needed.
DB_DISPLAY = {
    "ieee":   "IEEE Xplore",
    "acm":    "ACM Digital Library",
    "scopus": "SCOPUS",
    "wos":    "Web of Science",
    "arxiv":  "arXiv",
    "ssrn":   "SSRN",
    "lisa":   "LISA",
}

OTHER_METHODS_DISPLAY = {
    "coursework":           "Coursework",
    "practitioner-network": "Practitioner Network",
}

# Standard children for any source collection (database OR other-method)
SOURCE_CHILDREN = [
    "01-Imports",
    "02-Screening",
]
SCREENING_CHILDREN = [
    "00-Queue",
    "01-Keep",
    "02-Maybe",
    "03-Discard",
]

# Top-level structure
TOP_LEVEL = [
    "Database Queries",
    "Other Methods",
    "00-Dups",
    "04-Superseded",
]


def zget(path, api_key):
    req = urllib.request.Request(f"{API_BASE}{path}")
    req.add_header("Zotero-API-Key", api_key)
    req.add_header("Zotero-API-Version", "3")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def zpost(path, api_key, body):
    req = urllib.request.Request(f"{API_BASE}{path}", method="POST")
    req.add_header("Zotero-API-Key", api_key)
    req.add_header("Zotero-API-Version", "3")
    req.add_header("Content-Type", "application/json")
    data = json.dumps(body).encode("utf-8")
    with urllib.request.urlopen(req, data=data, timeout=30) as r:
        return json.loads(r.read())


def fetch_all_collections(library_id, api_key):
    """Return list of {key, name, parentCollection}."""
    out = []
    start = 0
    while True:
        page = zget(f"/groups/{library_id}/collections?limit=100&start={start}",
                    api_key)
        if not page:
            break
        for c in page:
            out.append({
                "key":              c["key"],
                "name":             c["data"]["name"],
                "parentCollection": c["data"].get("parentCollection") or None,
            })
        if len(page) < 100:
            break
        start += 100
        time.sleep(0.2)
    return out


def find_by_name(existing, name, parent_key):
    """Find an existing collection by (name, parent). parent_key None = top-level."""
    for c in existing:
        if c["name"] == name and (c["parentCollection"] or None) == parent_key:
            return c["key"]
    return None


def create_collection(library_id, api_key, name, parent_key, dry_run):
    """Create one collection. Returns the new key, or None in dry-run."""
    body = [{"name": name}]
    if parent_key:
        body[0]["parentCollection"] = parent_key
    if dry_run:
        print(f"  [DRY-RUN] would create: {name}"
              + (f" (under {parent_key})" if parent_key else " (top-level)"))
        return None
    resp = zpost(f"/groups/{library_id}/collections", api_key, body)
    new_key = next(iter(resp["successful"].values()))["key"]
    print(f"  CREATED: {name} → {new_key}")
    time.sleep(0.3)  # rate-limit-friendly
    return new_key


def ensure_collection(library_id, api_key, name, parent_key, existing, dry_run):
    """Idempotent create. Updates `existing` list if creating."""
    key = find_by_name(existing, name, parent_key)
    if key:
        print(f"  SKIP (exists): {name} → {key}")
        return key
    new_key = create_collection(library_id, api_key, name, parent_key, dry_run)
    if new_key:
        existing.append({"key": new_key, "name": name,
                         "parentCollection": parent_key})
    return new_key


def build_tree(library_id, api_key, databases, other_methods, dry_run):
    """Create the full SLR collection tree. Returns dict of {path: key}."""
    print(f"Fetching existing collections from group {library_id}…")
    existing = fetch_all_collections(library_id, api_key)
    print(f"  {len(existing)} collections already in library")

    path_keys = {}  # "Database Queries/IEEE Xplore/01-Imports" → key

    # Top level
    for top in TOP_LEVEL:
        k = ensure_collection(library_id, api_key, top, None, existing, dry_run)
        path_keys[top] = k

    # Databases under Database Queries
    db_parent_key = path_keys["Database Queries"]
    for db in databases:
        display = DB_DISPLAY.get(db, db)
        db_key = ensure_collection(library_id, api_key, display,
                                   db_parent_key, existing, dry_run)
        path_keys[f"Database Queries/{display}"] = db_key
        for child in SOURCE_CHILDREN:
            child_key = ensure_collection(library_id, api_key, child,
                                          db_key, existing, dry_run)
            path_keys[f"Database Queries/{display}/{child}"] = child_key
            if child == "02-Screening":
                for sc in SCREENING_CHILDREN:
                    sk = ensure_collection(library_id, api_key, sc,
                                           child_key, existing, dry_run)
                    path_keys[f"Database Queries/{display}/{child}/{sc}"] = sk

    # Other Methods
    om_parent_key = path_keys["Other Methods"]
    for om in other_methods:
        display = OTHER_METHODS_DISPLAY.get(om, om.replace("-", " ").title())
        om_key = ensure_collection(library_id, api_key, display,
                                   om_parent_key, existing, dry_run)
        path_keys[f"Other Methods/{display}"] = om_key
        for child in SOURCE_CHILDREN:
            child_key = ensure_collection(library_id, api_key, child,
                                          om_key, existing, dry_run)
            path_keys[f"Other Methods/{display}/{child}"] = child_key
            if child == "02-Screening":
                for sc in SCREENING_CHILDREN:
                    sk = ensure_collection(library_id, api_key, sc,
                                           child_key, existing, dry_run)
                    path_keys[f"Other Methods/{display}/{child}/{sc}"] = sk

    return path_keys


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--library-id", required=True,
                        help="Numeric Zotero group library ID")
    parser.add_argument("--databases", default="ieee,acm,scopus,wos,arxiv",
                        help="Comma-separated DB names (default: ieee,acm,scopus,wos,arxiv)")
    parser.add_argument("--other-methods", default="coursework,practitioner-network",
                        help="Comma-separated other-method streams")
    parser.add_argument("--api-key", default=None,
                        help="Zotero API key (write scope). Else from ZOTERO_API_KEY env.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would be created without writing")
    parser.add_argument("--output-json", default=None,
                        help="Write {path: key} mapping to this JSON file")
    args = parser.parse_args()

    api_key = args.api_key or os.environ.get("ZOTERO_API_KEY")
    if not api_key:
        print("ERROR: no API key. Pass --api-key or set ZOTERO_API_KEY.",
              file=sys.stderr)
        sys.exit(1)

    databases     = [d.strip() for d in args.databases.split(",") if d.strip()]
    other_methods = [m.strip() for m in args.other_methods.split(",") if m.strip()]

    print(f"Library:       {args.library_id}")
    print(f"Databases:     {', '.join(databases)}")
    print(f"Other methods: {', '.join(other_methods)}")
    print(f"Mode:          {'DRY-RUN' if args.dry_run else 'WRITE'}")
    print()

    path_keys = build_tree(args.library_id, api_key, databases,
                           other_methods, args.dry_run)

    if args.output_json:
        with open(args.output_json, "w") as f:
            json.dump(path_keys, f, indent=2)
        print(f"\nWrote collection map → {args.output_json}")

    print(f"\nDone. {sum(1 for v in path_keys.values() if v)} collections "
          f"({'would be' if args.dry_run else 'now'}) in place.")


if __name__ == "__main__":
    main()
