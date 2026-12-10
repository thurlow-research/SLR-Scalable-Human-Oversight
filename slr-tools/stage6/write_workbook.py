#!/usr/bin/env python3
"""Stage 6 step 3: fill the extraction template.

Merges prepopulated fields (from prepopulate_extraction.py derivations, held in
worklist.json) with the read fields (extraction/*.json) and writes them into
Thurlow_Extraction_Template.xlsx.

Per Scott's instruction (2026-09-04): SKIP the shaded example rows 3-4 rather
than deleting them -- data starts at row 5, which is exactly where every
Coverage formula already points (Extraction!X5:X204). No formula edits needed.
Also refreshes the stale Codebook primary-theme list (15 -> 17 values).
"""
import glob, json, os, pathlib, sys
from datetime import date
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment

HERE = pathlib.Path(__file__).parent
# TECH 646 Assignment 3 folder (holds the template); set locally, not committed.
if not os.environ.get("TECH646_ASSIGN3_DIR"):
    sys.exit("set TECH646_ASSIGN3_DIR to the folder holding Thurlow_Extraction_Template.xlsx")
TEMPLATE = (pathlib.Path(os.environ["TECH646_ASSIGN3_DIR"]).expanduser()
            / "Thurlow_Extraction_Template.xlsx")
OUT = HERE / "Extraction_FullText.xlsx"
FIRST_DATA_ROW = 5          # rows 3-4 are the shaded worked examples: skipped

# extraction-json key -> template column header
READ_FIELDS = {
    "stated_problem": "Stated problem",
    "stated_purpose": "Stated purpose",
    "study_type": "Study type",
    "method": "Method",
    "population_unit": "Population / unit of analysis",
    "sample_size": "Sample size",
    "ai_tool_studied": "AI tool studied",
    "key_finding": "Key finding or central claim",
    "quantitative_anchor_verbatim": "Quantitative anchor (verbatim)",
    "anchor_location": "Anchor location (sec / p.)",
    "limitations_stated_by_authors": "Limitations stated by authors",
    "conflict_of_interest_funding": "Conflict of interest / funding",
    "extraction_basis": "Extraction basis",
}
# Scott's call 2026-09-04: leave blank, RQs are a work in progress
BLANK_BY_DESIGN = ["Limitations I assess", "Confidence", "Disconfirming?",
                   "RQ alignment", "Intended use"]

# current vocabulary (Methodology/Theme_Tagging_Calibration.md, 17 themes)
THEMES = ("ai-review, hitl-workflow, quality-debt, org-governance, "
          "oversight-explanation, ai-code-insecurity, risk-routing, "
          "regulatory-compliance, rules-based-checks, oversight-scaling-inversion, "
          "automation-bias, formal-methods, tooling-supply-chain, "
          "provenance-auditability, oversight-theater, agent-scope-drift, "
          "remediation-gating")


def main():
    rows = json.loads((HERE / "worklist.json").read_text())
    by_key = {r["key"]: r for r in rows}
    valid = set(by_key)

    extracted = {}
    for p in sorted(glob.glob(str(HERE / "extraction" / "*.json"))):
        d = json.loads(pathlib.Path(p).read_text())
        k = (d.get("zotero_key") or "")
        if k not in valid:                      # key-hallucination guard
            sys.exit(f"REFUSING TO WRITE: {p} has key {k!r} not in input set")
        extracted[k] = d

    wb = load_workbook(TEMPLATE)
    ws = wb["Extraction"]
    H = {c.value: c.column for c in ws[2] if c.value}

    today = date.today().isoformat()
    row = FIRST_DATA_ROW
    written = 0
    for key in sorted(by_key, key=lambda k: (by_key[k].get("date") or "", k)):
        r = by_key[key]
        e = extracted.get(key)
        vals = dict(r["pre"])                   # prepopulated derivations
        if e:
            for src, hdr in READ_FIELDS.items():
                v = (e.get(src) or "")
                if v:
                    vals[hdr] = v
            # extraction may carry a richer COI statement than the note flag
            coi = (e.get("conflict_of_interest_funding") or "")
            if coi:
                vals["Conflict of interest / funding"] = coi
        else:
            vals["Extraction basis"] = ""       # not yet extracted
        vals["Extraction date"] = today
        for hdr in BLANK_BY_DESIGN:
            vals.pop(hdr, None)

        for name, val in vals.items():
            if not val or name not in H:
                continue
            c = ws.cell(row=row, column=H[name], value=val)
            c.font = Font(name="Arial", size=10)
            c.alignment = Alignment(vertical="top", wrap_text=True)
        row += 1
        written += 1

    # refresh the stale Codebook theme list (D7)
    cb = wb["Codebook"]
    for rr in cb.iter_rows(min_row=2, max_row=cb.max_row):
        if (rr[0].value or "") == "Primary theme":
            cb.cell(row=rr[0].row, column=4, value=THEMES)
            break

    wb.save(OUT)
    print(f"wrote {OUT}")
    print(f"  rows written : {written} (rows {FIRST_DATA_ROW}-{row-1})")
    print(f"  extracted    : {len(extracted)}")
    print(f"  pre-only     : {written - len(extracted)}")
    print(f"  example rows 3-4 left in place per instruction; Coverage ranges "
          f"(5:204) already exclude them")


if __name__ == "__main__":
    main()
