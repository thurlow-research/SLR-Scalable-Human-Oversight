#!/usr/bin/env python3
"""Write one extraction record from stdin JSON to extraction/<key>.json.
Validates the key against the worklist input set before writing."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).parent
VALID = {r["key"] for r in json.loads((HERE / "worklist.json").read_text())}
FIELDS = ["zotero_key", "stated_problem", "stated_purpose", "study_type", "method",
          "population_unit", "sample_size", "ai_tool_studied", "key_finding",
          "quantitative_anchor_verbatim", "anchor_location",
          "limitations_stated_by_authors", "conflict_of_interest_funding",
          "extraction_basis", "discrepancies"]
BASIS = {"Full text", "Abstract + skim", "Abstract only"}

d = json.load(sys.stdin)
k = (d.get("zotero_key") or "")
if k not in VALID:
    sys.exit(f"REJECT: key {k!r} not in input set")
if (d.get("extraction_basis") or "") not in BASIS:
    sys.exit(f"REJECT: bad extraction_basis {d.get('extraction_basis')!r}")
for f in FIELDS:
    d.setdefault(f, "" if f != "discrepancies" else [])
(HERE / "extraction" / f"{k}.json").write_text(json.dumps(d, indent=2))
print(f"saved {k}  ({len(d.get('discrepancies') or [])} discrepancies)")
