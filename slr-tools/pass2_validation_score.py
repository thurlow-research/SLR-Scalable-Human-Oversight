#!/usr/bin/env python3
"""Merge and score the blinded Pass-2 methodology validation (N = 100, seed = 42).

    python3 slr-tools/pass2_validation_score.py                      # human vs Claude (Pass 2)
    python3 slr-tools/pass2_validation_score.py --rater gpt55=g.csv --rater gemini31pro=m.csv

BLINDING GUARD. The script checks that every row of validation_blind.csv has a valid human_decision
BEFORE it opens validation_key.csv. If any row is uncoded, it reports how many (and their keys only)
and exits without reading the key. There is deliberately no flag to override this.

Inputs
  --blind   slr-phase-1-2/phase2/verification/validation_blind.csv
            (item_key, ..., human_decision, human_confidence, human_rationale)
  --key     slr-phase-1-2/phase2/verification/validation_key.csv
            (item_key, decision, confidence, rationale): Claude's Pass-2 call
  --rater   NAME=PATH, repeatable: extra raters (e.g. GPT-5.5, Gemini 3.1 Pro) scored on the same
            100. CSV with item_key, decision [, confidence]. Every key must be present.

Outputs (written to --out-dir, default: next to the blind file)
  validation_merged.csv   one row per item: human + every rater, plus the `exposed` flag
  validation_report.md    every statistic below, ready to cite

Statistics, for each rater pair, on the FULL sample and the SENSITIVITY sample (EXPOSED removed):
  Po; Cohen's kappa; PABAK (k = 3: (k*Po - 1)/(k - 1)); Gwet's AC1, all with percentile-bootstrap
  95% CIs (--boot resamples, fixed --seed); Landis & Koch label for kappa; marginals; the 3x3
  confusion matrix (rows = human/first rater, cols = second rater); per-category agreement
  (specific agreement 2*n_cc/(row_c + col_c), plus each rater's conditional agreement);
  confidence-stratified agreement; the same statistics collapsed to retain (keep+maybe) vs
  discard; and the disagreement list.

Why PABAK / AC1: about 75% of the sample is one category (discard). With that much skew, kappa is
pulled down by its chance-agreement term even when raw agreement is high (the kappa paradox:
Feinstein & Cicchetti 1990; Byrt, Bishop & Carlin 1993). Gwet's AC1 (Gwet 2008) and PABAK hold up
better under skew. Report all three side by side; kappa stays the headline figure for comparison
with the literature.

Standard library only. The kappa formula is the same as slr-tools/screening_reliability.py.
"""

from __future__ import annotations

import argparse
import collections
import csv
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VDIR = os.path.join(ROOT, "slr-phase-1-2", "phase2", "verification")

CATS = ("keep", "maybe", "discard")
CONFS = ("high", "medium", "low")
TYPOS = {"dsicard": "discard", "discrad": "discard", "kep": "keep", "mabye": "maybe"}

# Items the human coder had already seen before blind coding. Source:
# Methodology/Pass2_Blinded_Validation_Status.md §4.6 (checked 2026-11-29).
EXPOSED = {
    # handled at Stage 3 / Stage 4 / re-exam, i.e. after Pass 2
    "4VM5FRXQ", "BAWCBT9R", "EVIRWHTD", "GCZQTNBD", "GMKAC37M", "VG8PSMM7",
    "6237UYZI", "8MXATG38", "G9QRERTM", "MFSG8J76", "U3IQJ4VK", "XZEHQYNZ",
    # AI Pass-2 call seen during the Trust Check
    "M9RPA7DW",
}

# Zotero merges since the sample was drawn: original sample key -> surviving record.
# validation_blind.csv was updated to the surviving key (2026-11-29). validation_key.csv (and any
# rater file) may still carry the original, so keys are translated through this map on load.
MERGED_INTO = {"Y3FIWH34": "P4P4EB2R"}  # dc:replaces on P4P4EB2R, checked 2026-11-29
MERGED_FROM = {v: k for k, v in MERGED_INTO.items()}


# ----------------------------------------------------------------------------- io

def norm(v, allowed, typos=None):
    v = str(v or "").strip().lower()
    v = (typos or {}).get(v, v)
    return v if v in allowed else None


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_blind(path):
    rows = read_csv(path)
    keys = [r["item_key"].strip() for r in rows]
    dupes = [k for k, n in collections.Counter(keys).items() if n > 1]
    if dupes:
        sys.exit(f"ERROR: duplicate item_keys in blind file: {dupes}")
    bad, out = [], {}
    for r in rows:
        k = MERGED_INTO.get(r["item_key"].strip(), r["item_key"].strip())
        d = norm(r.get("human_decision"), CATS, TYPOS)
        if d is None:
            bad.append(k)
            continue
        out[k] = {"title": r.get("title", ""), "decision": d,
                  "confidence": norm(r.get("human_confidence"), CONFS),
                  "rationale": (r.get("human_rationale") or "").strip()}
    return rows, out, bad


def load_rater(path, keys, name):
    got, extra = {}, []
    for r in read_csv(path):
        k = (r.get("item_key") or "").strip()
        k = MERGED_INTO.get(k, k)
        if k not in keys:
            extra.append(k)  # not in the sample: hallucinated or stray key
            continue
        d = norm(r.get("decision"), CATS, TYPOS)
        got[k] = {"decision": d, "confidence": norm(r.get("confidence"), CONFS),
                  "rationale": (r.get("rationale") or "").strip()}
    if extra:
        print(f"WARNING: rater {name}: {len(extra)} item_keys not in the sample were ignored "
              f"(hallucinated or stray): {extra[:20]}", file=sys.stderr)
    missing = sorted(keys - got.keys())
    invalid = sorted(k for k, v in got.items() if v["decision"] is None)
    if missing or invalid:
        sys.exit(f"ERROR: rater {name} ({path}): {len(missing)} keys missing, "
                 f"{len(invalid)} with invalid decision. Missing: {missing[:20]} Invalid: {invalid[:20]}")
    return got


# ----------------------------------------------------------------------------- statistics

def po_(a, b):
    return sum(x == y for x, y in zip(a, b)) / len(a)


def kappa(a, b, cats=CATS):
    n = len(a)
    po = po_(a, b)
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[c] * cb[c] for c in cats) / n / n
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def pabak(a, b, cats=CATS):
    k = len(cats)
    return (k * po_(a, b) - 1) / (k - 1)


def ac1(a, b, cats=CATS):
    """Gwet's AC1 for two raters, nominal categories."""
    n, k = len(a), len(cats)
    po = po_(a, b)
    ca, cb = collections.Counter(a), collections.Counter(b)
    pi = {c: (ca[c] + cb[c]) / (2 * n) for c in cats}
    pe = sum(p * (1 - p) for p in pi.values()) / (k - 1)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


STATS = (("Po", lambda a, b, c: po_(a, b)), ("Cohen's κ", kappa),
         ("PABAK", pabak), ("Gwet's AC1", ac1))


def bootstrap(a, b, cats, boot, seed):
    rng = random.Random(seed)
    n = len(a)
    draws = {name: [] for name, _ in STATS}
    for _ in range(boot):
        idx = [rng.randrange(n) for _ in range(n)]
        ra, rb = [a[i] for i in idx], [b[i] for i in idx]
        for name, f in STATS:
            v = f(ra, rb, cats)
            if v == v:  # drop NaN (degenerate resample)
                draws[name].append(v)
    ci = {}
    for name, vals in draws.items():
        vals.sort()
        if len(vals) < 0.95 * boot:
            ci[name] = (float("nan"), float("nan"))
        else:
            ci[name] = (vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1])
    return ci


def landis_koch(k):
    if k != k:
        return "n/a"
    for lo, lab in ((0.81, "almost perfect"), (0.61, "substantial"), (0.41, "moderate"),
                    (0.21, "fair"), (0.0, "slight")):
        if k >= lo:
            return lab
    return "poor"


# ----------------------------------------------------------------------------- report

def rel(p):
    p = os.path.abspath(p)
    return os.path.relpath(p, ROOT) if p.startswith(ROOT + os.sep) else p


def fmt(x, d=3):
    return "n/a" if x != x else f"{x:.{d}f}"


def section(lines, title, keys, R, ra, rb, boot, seed):
    a = [R[ra][k]["decision"] for k in keys]
    b = [R[rb][k]["decision"] for k in keys]
    n = len(keys)
    lines += [f"### {title}: {ra} vs {rb} (n = {n})", ""]

    def stat_table(x, y, cats, label):
        ci = bootstrap(x, y, cats, boot, seed)
        lines.append(f"**{label}**")
        lines.append("")
        lines.append("| Statistic | Value | 95% CI (bootstrap) |")
        lines.append("|---|---:|---|")
        for name, f in STATS:
            v = f(x, y, cats)
            extra = f" ({landis_koch(v)})" if name == "Cohen's κ" else ""
            if name == "Po":
                extra = f" ({sum(p == q for p, q in zip(x, y))}/{len(x)})"
            lo, hi = ci[name]
            lines.append(f"| {name} | {fmt(v)}{extra} | [{fmt(lo)}, {fmt(hi)}] |")
        lines.append("")

    stat_table(a, b, CATS, "Three-way (keep / maybe / discard)")
    col = lambda v: "discard" if v == "discard" else "retain"
    stat_table([col(x) for x in a], [col(x) for x in b], ("retain", "discard"),
               "Collapsed: retain (keep + maybe) vs discard")

    # marginals + confusion matrix
    ca, cb = collections.Counter(a), collections.Counter(b)
    lines += ["**Marginals**", "", f"| Category | {ra} | {rb} |", "|---|---:|---:|"]
    lines += [f"| {c} | {ca[c]} ({ca[c] / n:.0%}) | {cb[c]} ({cb[c] / n:.0%}) |" for c in CATS]
    lines += ["", f"**Confusion matrix** (rows = {ra}, columns = {rb})", "",
              "| | " + " | ".join(CATS) + " | total |", "|---|" + "---:|" * (len(CATS) + 1)]
    cm = collections.Counter(zip(a, b))
    for r in CATS:
        lines.append(f"| **{r}** | " + " | ".join(str(cm[(r, c)]) for c in CATS) + f" | {ca[r]} |")
    lines.append("| total | " + " | ".join(str(cb[c]) for c in CATS) + f" | {n} |")

    # per-category agreement
    lines += ["", "**Per-category agreement**", "",
              f"| Category | Specific agreement | Of {ra}'s calls, {rb} agreed | Of {rb}'s calls, {ra} agreed |",
              "|---|---:|---:|---:|"]
    for c in CATS:
        d = cm[(c, c)]
        spec = 2 * d / (ca[c] + cb[c]) if ca[c] + cb[c] else float("nan")
        pa = f"{d}/{ca[c]} = {d / ca[c]:.0%}" if ca[c] else "n/a"
        pb = f"{d}/{cb[c]} = {d / cb[c]:.0%}" if cb[c] else "n/a"
        lines.append(f"| {c} | {fmt(spec, 2)} | {pa} | {pb} |")

    # confidence-stratified agreement
    for who in (ra, rb):
        conf = [R[who][k].get("confidence") for k in keys]
        if not any(conf):
            continue
        lines += ["", f"**Agreement by {who} confidence**", "", "| Confidence | n | Agree | Po |", "|---|---:|---:|---:|"]
        for c in CONFS + (None,):
            idx = [i for i, v in enumerate(conf) if v == c]
            if not idx:
                continue
            ag = sum(a[i] == b[i] for i in idx)
            lines.append(f"| {c or '(blank)'} | {len(idx)} | {ag} | {ag / len(idx):.0%} |")

    # disagreements
    dis = [k for k, x, y in zip(keys, a, b) if x != y]
    lines += ["", f"**Disagreements ({len(dis)})**", "", f"| item_key | {ra} | {rb} | exposed |", "|---|---|---|---|"]
    lines += [f"| {k} | {R[ra][k]['decision']} | {R[rb][k]['decision']} | {'yes' if k in EXPOSED else ''} |" for k in dis]
    lines.append("")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--blind", default=os.path.join(VDIR, "validation_blind.csv"))
    ap.add_argument("--key", default=os.path.join(VDIR, "validation_key.csv"))
    ap.add_argument("--rater", action="append", default=[], metavar="NAME=PATH")
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--boot", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261129)
    args = ap.parse_args()
    out_dir = args.out_dir or os.path.dirname(os.path.abspath(args.blind))

    # 1. blinding guard: the human file must be complete before the key is touched
    rows, human, bad = load_blind(args.blind)
    if bad:
        print(f"BLINDING GUARD: {len(bad)} of {len(rows)} rows have no valid human_decision "
              f"(keep/maybe/discard). validation_key.csv was NOT opened.", file=sys.stderr)
        print("Uncoded/invalid item_keys: " + ", ".join(bad), file=sys.stderr)
        sys.exit(2)
    nocomf = [k for k, v in human.items() if v["confidence"] is None]
    keys = sorted(human)
    kset = set(keys)

    # 2. unseal
    R = {"human": human}
    key = load_rater(args.key, kset, "claude_pass2")
    R["claude_pass2"] = key
    for spec in args.rater:
        name, _, path = spec.partition("=")
        if not name or not path:
            sys.exit(f"ERROR: --rater expects NAME=PATH, got {spec!r}")
        R[name] = load_rater(path, kset, name)
    names = list(R)

    # 3. merged CSV
    os.makedirs(out_dir, exist_ok=True)
    mpath = os.path.join(out_dir, "validation_merged.csv")
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        hdr = ["item_key", "title", "exposed", "merged_from"]
        for nm in names:
            hdr += [f"{nm}_decision", f"{nm}_confidence", f"{nm}_rationale"]
        w.writerow(hdr)
        for k in keys:
            row = [k, human[k]["title"], int(k in EXPOSED), MERGED_FROM.get(k, "")]
            for nm in names:
                v = R[nm][k]
                row += [v["decision"], v.get("confidence") or "", v.get("rationale", "")]
            w.writerow(row)

    # 4. report
    sens = [k for k in keys if k not in EXPOSED]
    lines = ["# Pass 2 Blinded Methodology Validation: Results", "",
             f"- Sample: N = {len(keys)} (random, seed = 42, unstratified), from `{rel(args.blind)}`",
             f"- AI key: `{rel(args.key)}`" + "".join(
                 f"; extra rater `{n}`" for n in names[2:]),
             f"- Sensitivity sample: n = {len(sens)}, excluding {len(kset & EXPOSED)} pre-exposed items "
             "(Pass2_Blinded_Validation_Status.md §4.6)",
             f"- Bootstrap: {args.boot} percentile resamples, seed = {args.seed}",
             f"- Human rows with blank/invalid confidence: {len(nocomf)}", ""]
    pairs = [(names[0], n) for n in names[1:]] + [
        (names[i], names[j]) for i in range(1, len(names)) for j in range(i + 1, len(names))]
    for ra, rb in pairs:
        lines += [f"## {ra} vs {rb}", ""]
        section(lines, "Full sample", keys, R, ra, rb, args.boot, args.seed)
        section(lines, "Sensitivity (pre-exposed items removed)", sens, R, ra, rb, args.boot, args.seed)
    rpath = os.path.join(out_dir, "validation_report.md")
    with open(rpath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))
    print(f"\nWrote {mpath}\nWrote {rpath}", file=sys.stderr)


if __name__ == "__main__":
    main()
