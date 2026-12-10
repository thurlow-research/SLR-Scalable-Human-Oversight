#!/usr/bin/env python3
"""Apply the record-status sweep's confirmed preprint->published metadata
updates to the 15 items in slr-tools/stage6/rss/verdicts.json with
category == 'preprint_to_published'.

Writes ONLY the metadata fields (itemType, DOI, date, venue fields, url,
pages) via a version-locked PATCH. Does NOT touch tags (handled separately
via `zotero.py tag-add --plan`) or attachments (handled separately).

Dry-run by default; pass --commit to write.
"""
import json, os, sys, time, argparse, urllib.request, urllib.error, pathlib

HERE = pathlib.Path(__file__).parent
LIB = "6505702"
KEY_RW = os.environ["ZOTERO_API_KEY_RW"]
BASE = f"https://api.zotero.org/groups/{LIB}"

CROSSREF = json.load(open("/tmp/crossref_full.json"))

# key -> (new itemType, doi)
TARGETS = {
    "3Z45M3V3": ("journalArticle", "10.1145/3716848"),
    "5DI9B43K": ("conferencePaper", "10.1145/3819802.3820578"),
    "74GE3TF7": ("conferencePaper", "10.1145/3793302.3793609"),
    "7V7SRG43": ("conferencePaper", "10.18653/v1/2024.emnlp-main.632"),
    "A6ZE2A26": ("conferencePaper", "10.1109/icsc67292.2026.00039"),
    "E95T8E88": ("conferencePaper", "10.1145/3793302.3793591"),
    "I6FZ5GD2": ("journalArticle", "10.1109/tvcg.2026.3694444"),
    "MFSZPSPU": ("conferencePaper", "10.1145/3786175.3788348"),
    "REZGA5WF": ("conferencePaper", "10.1145/3793302.3793349"),
    "SHK6KAX6": ("conferencePaper", "10.1145/3793302.3793563"),
    "T72TU8B5": ("conferencePaper", "10.1145/3786335.3813223"),
    "TJH7QFAX": ("conferencePaper", "10.1145/3793655.3793722"),
    "UIXCRBQX": ("conferencePaper", "10.1145/3793302.3793610"),
    "Z56N5GNP": ("conferencePaper", "10.18653/v1/2024.acl-long.269"),
    "ZUM76CCG": ("conferencePaper", "10.1109/syscon66367.2026.11503606"),
}


def crossref_date(msg):
    pub = msg.get("published") or msg.get("published-print") or msg.get("published-online") or {}
    parts = (pub.get("date-parts") or [[None]])[0]
    parts = [p for p in parts if p is not None]
    return "-".join(f"{p:02d}" if i else str(p) for i, p in enumerate(parts)) if parts else ""


def get_item(key):
    req = urllib.request.Request(f"{BASE}/items/{key}", headers={"Zotero-API-Key": KEY_RW})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def patch_item(key, version, fields, commit):
    body = json.dumps(fields).encode()
    if not commit:
        print(f"  [dry-run] would PATCH {key} (version {version}): {json.dumps(fields, indent=2)}")
        return True
    req = urllib.request.Request(
        f"{BASE}/items/{key}", data=body, method="PATCH",
        headers={"Zotero-API-Key": KEY_RW, "Content-Type": "application/json",
                 "If-Unmodified-Since-Version": str(version)})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"  PATCHed {key}: HTTP {r.status}")
        return True
    except urllib.error.HTTPError as e:
        print(f"  ERROR {key}: HTTP {e.code} {e.read().decode()[:300]}")
        return False


def build_fields(key, old_data, new_type, doi):
    msg = CROSSREF[key]
    venue = (msg.get("container-title") or [""])[0]
    publisher = msg.get("publisher") or ""
    pages = msg.get("page") or ""
    volume = msg.get("volume") or ""
    issue = msg.get("issue") or ""
    date = crossref_date(msg)
    orig_date = old_data.get("date", "")
    orig_doi = old_data.get("DOI", "")

    note = (f"PUBLISHED-VERSION UPDATE 2026-09-06 (record-status sweep): was preprint, "
            f"dated {orig_date}" + (f", DOI {orig_doi}" if orig_doi else "") +
            f". Now published: {venue}, {date}, DOI {doi}.")
    old_extra = old_data.get("extra", "")
    new_extra = (old_extra + ("\n\n" if old_extra else "") + note)

    fields = {
        "itemType": new_type,
        "DOI": doi,
        "url": f"https://doi.org/{doi}",
        "date": date,
        "publisher": publisher,
        "pages": pages,
        "extra": new_extra,
        # preprint-only fields, cleared now that the type has changed
        "genre": "",
        "repository": "",
        "archiveID": "",
    }
    if new_type == "conferencePaper":
        fields["proceedingsTitle"] = venue
        fields["conferenceName"] = ""
    elif new_type == "journalArticle":
        fields["publicationTitle"] = venue
        fields["volume"] = volume
        fields["issue"] = issue
    return fields


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true")
    ap.add_argument("--only", nargs="*", help="restrict to these keys")
    a = ap.parse_args()

    keys = a.only or list(TARGETS.keys())
    for key in keys:
        new_type, doi = TARGETS[key]
        item = get_item(key)
        old_data = item["data"]
        version = item["version"]
        if old_data.get("itemType") != "preprint":
            print(f"  SKIP {key}: itemType is already '{old_data.get('itemType')}', not 'preprint' -- check manually")
            continue
        fields = build_fields(key, old_data, new_type, doi)
        print(f"{key}: {old_data.get('itemType')} -> {new_type}, DOI {old_data.get('DOI') or '(none)'} -> {doi}")
        ok = patch_item(key, version, fields, a.commit)
        if not ok:
            print(f"  ABORTING further writes after failure on {key}")
            sys.exit(1)
        time.sleep(0.3)


if __name__ == "__main__":
    main()
