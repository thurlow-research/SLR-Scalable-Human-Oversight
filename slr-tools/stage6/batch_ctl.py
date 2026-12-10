#!/usr/bin/env python3
"""Stage 6 batch control: deterministic batching, validation, checkpointing.

Defensive patterns per slr-pipeline-patterns:
  - fixed batches of 10, one checkpoint key per batch
  - checkpoint written ONLY after validation passes (caller checks exit code)
  - every emitted item key validated against the input set (key hallucination
    has been a real failure mode)
  - batch globs anchored numerically: batch_[0-9][0-9][0-9].json
  - None guarded with (x or ""), never .get(k, "")

Usage:
  batch_ctl.py init
  batch_ctl.py show   <n>
  batch_ctl.py commit <n>     # exit 0 = checkpoint written
  batch_ctl.py status
"""
import glob, json, pathlib, sys

HERE = pathlib.Path(__file__).parent
WORK = HERE / "worklist.json"
BATCHES = HERE / "batches.json"
CKPT = HERE / "checkpoints"
EXTRACT = HERE / "extraction"
SIZE = 10

REQUIRED = [
    "zotero_key", "stated_problem", "stated_purpose", "key_finding",
    "extraction_basis",
]
VALID_BASIS = {"Full text", "Abstract + skim", "Abstract only"}


def rows():
    return json.loads(WORK.read_text())


def input_keys():
    return {r["key"] for r in rows()}


def batches():
    if not BATCHES.exists():
        sys.exit("run: batch_ctl.py init")
    return json.loads(BATCHES.read_text())


def cmd_init():
    keys = [r["key"] for r in rows()]          # worklist order is stable (sorted)
    out = {}
    for i in range(0, len(keys), SIZE):
        out[f"batch_{i//SIZE:03d}"] = keys[i:i + SIZE]
    BATCHES.write_text(json.dumps(out, indent=2))
    CKPT.mkdir(exist_ok=True)
    EXTRACT.mkdir(exist_ok=True)
    print(f"{len(keys)} items -> {len(out)} batches of <= {SIZE}")
    for name, ks in out.items():
        print(f"  {name}: {len(ks)}")


def cmd_show(n):
    b = batches()[f"batch_{int(n):03d}"]
    by = {r["key"]: r for r in rows()}
    for k in b:
        r = by[k]
        mark = "TXT" if r["txt"] else "NO-TXT"
        done = "DONE" if (EXTRACT / f"{k}.json").exists() else "    "
        print(f"  {done} {k}  {mark:6s} {(r['title'] or '')[:62]}")


def cmd_commit(n):
    name = f"batch_{int(n):03d}"
    keys = batches()[name]
    valid = input_keys()
    errs = []
    seen = []
    for k in keys:
        p = EXTRACT / f"{k}.json"
        if not p.exists():
            errs.append(f"{k}: missing {p.name}")
            continue
        try:
            d = json.loads(p.read_text())
        except Exception as e:
            errs.append(f"{k}: unreadable JSON ({e})")
            continue
        ek = (d.get("zotero_key") or "")
        if ek != k:
            errs.append(f"{k}: zotero_key mismatch -> {ek!r}")
        if ek not in valid:
            errs.append(f"{k}: HALLUCINATED KEY {ek!r} not in input set")
        for f in REQUIRED:
            if f not in d:
                errs.append(f"{k}: missing field {f}")
        basis = (d.get("extraction_basis") or "")
        if basis not in VALID_BASIS:
            errs.append(f"{k}: bad extraction_basis {basis!r}")
        # a Full text row must not be silently abstract-derived
        if basis == "Full text" and not (d.get("limitations_stated_by_authors") or ""):
            errs.append(f"{k}: Full text but no author limitations recorded")
        seen.append(ek)
    stray = set(seen) - valid
    if stray:
        errs.append(f"keys outside input set: {sorted(stray)}")
    if errs:
        print(f"VALIDATION FAILED for {name}:")
        for e in errs:
            print("  ! " + e)
        sys.exit(1)
    (CKPT / f"{name}.json").write_text(json.dumps(
        {"batch": name, "keys": keys, "count": len(keys), "validated": True},
        indent=2))
    print(f"{name} OK: {len(keys)} items validated, checkpoint written")


def cmd_status():
    bs = batches()
    done = {pathlib.Path(p).stem for p in
            glob.glob(str(CKPT / "batch_[0-9][0-9][0-9].json"))}
    n_ex = len(glob.glob(str(EXTRACT / "*.json")))
    for name in sorted(bs):
        have = sum(1 for k in bs[name] if (EXTRACT / f"{k}.json").exists())
        flag = "CHECKPOINTED" if name in done else ("partial" if have else "pending")
        print(f"  {name}  {have}/{len(bs[name])}  {flag}")
    print(f"\nextraction files: {n_ex}/{len(input_keys())}")
    print(f"checkpoints     : {len(done)}/{len(bs)}")
    nxt = [n for n in sorted(bs) if n not in done]
    print(f"next batch      : {nxt[0] if nxt else 'ALL COMPLETE'}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "init":
        cmd_init()
    elif cmd == "show":
        cmd_show(sys.argv[2])
    elif cmd == "commit":
        cmd_commit(sys.argv[2])
    else:
        cmd_status()
