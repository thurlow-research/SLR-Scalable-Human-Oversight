#!/usr/bin/env python3
"""Verify the Coverage sheet formulas still evaluate against the written data.

No spreadsheet engine is available here, so this re-implements the COUNTA /
COUNTIF semantics used on the Coverage sheet (including trailing-* wildcards)
and resolves every formula against the cells actually written, reporting the
value each formula will show when the workbook is opened.
"""
import pathlib, re, sys
from openpyxl import load_workbook
from openpyxl.utils import range_boundaries

HERE = pathlib.Path(__file__).parent
WB = HERE / "Extraction_FullText.xlsx"

RANGE = re.compile(r"Extraction!\$?([A-Z]+)\$?(\d+):\$?([A-Z]+)\$?(\d+)")
TERM = re.compile(r'(COUNTA|COUNTIF)\(Extraction!([A-Z]+\d+:[A-Z]+\d+)(?:,"([^"]*)")?\)')


def cells(ws, ref):
    mn_c, mn_r, mx_c, mx_r = range_boundaries(ref)
    out = []
    for r in range(mn_r, mx_r + 1):
        for c in range(mn_c, mx_c + 1):
            out.append(ws.cell(r, c).value)
    return out


def matches(val, crit):
    s = "" if val is None else str(val)
    if crit.endswith("*"):
        return s.lower().startswith(crit[:-1].lower())
    return s.strip().lower() == crit.strip().lower()


def evaluate(ws, formula):
    """Resolve a Coverage formula of the form <term> [+ <term> ...] [- <term>]."""
    # split on +/- that sit OUTSIDE quotes; criteria like "Design-only
    # framework" and "Peer-reviewed*" contain hyphens and must not be split
    parts, buf, in_q = [], "", False
    for ch in formula.lstrip("="):
        if ch == '"':
            in_q = not in_q
        if ch in "+-" and not in_q and buf.strip():
            parts.append(buf); buf = ch
        else:
            buf += ch
    if buf.strip():
        parts.append(buf)
    total = 0
    for part in parts:
        sign = -1 if part.strip().startswith("-") else 1
        m = TERM.search(part)
        if not m:
            return None, f"UNPARSED: {part!r}"
        fn, ref, crit = m.group(1), m.group(2), m.group(3)
        vals = cells(ws, ref)
        if fn == "COUNTA":
            n = sum(1 for v in vals if v is not None and str(v).strip() != "")
        else:
            n = sum(1 for v in vals if matches(v, crit or ""))
        total += sign * n
    return total, None


def main():
    wb = load_workbook(WB)
    ws, cov = wb["Extraction"], wb["Coverage"]
    print(f"Coverage formula evaluation against {WB.name}\n")
    bad = 0
    for row in cov.iter_rows(min_row=1, max_row=cov.max_row):
        label, cell = row[0].value, row[1] if len(row) > 1 else None
        if not cell or not isinstance(cell.value, str) or not cell.value.startswith("="):
            continue
        # every range must start at row 5 so the shaded examples are excluded
        starts = [int(m.group(2)) for m in RANGE.finditer(cell.value)]
        scope_ok = all(s == 5 for s in starts)
        val, err = evaluate(ws, cell.value)
        if err:
            bad += 1
            print(f"  !! {label}: {err}")
            continue
        flag = "" if scope_ok else "  <-- RANGE DOES NOT START AT ROW 5"
        print(f"  {str(label)[:46]:48s} = {val:>4}{flag}")
        if not scope_ok:
            bad += 1
    print()
    if bad:
        print(f"FAIL: {bad} formula(s) unparsed or mis-scoped")
        sys.exit(1)
    print("OK: every Coverage formula resolves and every range starts at row 5,")
    print("    so the shaded example rows 3-4 are excluded exactly as designed.")


if __name__ == "__main__":
    main()
