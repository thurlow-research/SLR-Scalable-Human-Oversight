---
name: slr-pipeline-patterns
description: Defensive coding patterns for LLM-driven batch screening pipelines in systematic literature reviews. Use whenever the user is writing, modifying, or debugging a multi-step orchestration script that batches CSV input through an LLM (Claude Sonnet/Opus, GPT-4o, Gemini) for title/abstract screening, cross-model validation, or any similar pipeline that splits a corpus into N CSV batches, sends each to an LLM, parses output, and consolidates. Trigger when the user mentions pass2_orchestrate, batch screening, batch globs, checkpoint resume, _out file handling, LLM CSV output extraction, None-guards on decision fields, rate-limited batch loops, or any of the specific bug patterns documented here. Apply proactively when reviewing pipeline code — these patterns are easy to forget and the bugs they prevent crash entire screening runs after hours of LLM work.
---

# SLR Pipeline Patterns

Defensive coding patterns for the orchestration scripts that drive Scott's AI-assisted SLR screening pipelines. Every pattern here comes from a bug that crashed a real run after the LLM work was already paid for — that's the cost asymmetry that makes them worth memorizing.

## When to Use

Trigger when the user is:
- Writing a new pass orchestration script for a new SLR project
- Debugging crashes in `pass2_orchestrate.sh` or similar pipelines
- Reviewing LLM output extraction logic
- Setting up batch checkpoint logic
- Wondering why a rerun is reprocessing things it shouldn't, or skipping things it should retry
- Adding a new LLM (cross-model validation step) to the pipeline

## Core Patterns (read these every time)

### Pattern 1: None-guard before `.lower()` on LLM-returned fields

**Bug.** LLMs sometimes return rows with empty values in optional columns. Python's `csv.DictReader` represents empty cells differently depending on whether `restkey`/`restval` is set or the column was missing in that row. In some cases you get `None`, not `""`. `dict.get(key, default)` returns the default only when the key is **missing**, not when the value is **present-but-None**. So `row.get("confidence", "").lower()` crashes on `None`.

**Fix.** Always use `(x or "")` instead of `dict.get(x, "")` when the next operation is a string method:

```python
# WRONG — crashes if value is None
counts = Counter(r.get("confidence", "").lower() for r in rows)

# RIGHT — None-guard via `or`
counts = Counter((r.get("confidence") or "").lower() for r in rows)
```

Apply this everywhere a CSV field is read before being lowered, stripped, or compared. Audit the whole script with:
```bash
grep -nE "\.get\(['\"][a-z_]+['\"],\s*['\"]['\"]\)\.lower\(\)" pass2_orchestrate.sh
```

### Pattern 2: Anchor batch file globs to the zero-padding format

**Bug.** `split_batches.py` produces files named `batch_001.csv`, `batch_002.csv`, etc. (zero-padded to 3 digits via `f"batch_{i+1:03d}.csv"`). The orchestrator's pass loop produces sibling files named `batch_001_out.csv` with the LLM's response. A loose glob like `batch_*.csv` or `batch_[0-9]*.csv` matches both — fine on first run when no `_out` files exist, catastrophic on rerun.

**Fix.** Anchor the glob to exactly three digits, matching the input format:

```bash
# WRONG — picks up batch_001_out.csv on rerun
ls "${WORKDIR}/batches/sonnet"/batch_*.csv

# WRONG — same problem, `*` matches "01_out"
ls "${WORKDIR}/batches/sonnet"/batch_[0-9]*.csv

# RIGHT — exactly three digits, no suffix matched
ls "${WORKDIR}/batches/sonnet"/batch_[0-9][0-9][0-9].csv
```

This applies to all `ls`, `find`, and `glob.glob` calls. Audit:
```bash
grep -nE 'batch_(\*|\[0-9\]\*)\.csv' pass2_orchestrate.sh
```

### Pattern 3: Checkpoint key per batch, not per phase

**Bug.** A single checkpoint key per phase (e.g., `sonnet_done: true`) means a partial crash leaves you choosing between "re-run everything" or "manually fix the checkpoint." Neither is acceptable when each batch took minutes of LLM time.

**Fix.** Use one checkpoint key per batch:

```bash
# In each batch loop iteration:
ck_key="sonnet_done_${batch_name}"  # batch_name = "batch_001"
done=$(checkpoint_get "${ck_key}" "false")
if [ "${done}" = "true" ]; then
    log "  Sonnet ${batch_name}: already done — skipping"
    continue
fi
# ... do the work ...
checkpoint_set "${ck_key}" "true"
```

Then add a single consolidate-done flag at the end of the phase (e.g., `sonnet_consolidate_done: true`). On rerun, only failed batches re-execute, and the consolidate step re-runs if its flag is missing.

### Pattern 4: Header-anchored LLM output extraction

**Bug.** LLMs append preamble ("Here's the CSV you asked for:"), wrap in markdown code fences, or trail with explanations. Naïve CSV parsing on the raw output mangles or silently drops rows.

**Fix.** Find the header line, take from there, stop at the first blank line after data. The reusable script is `scripts/extract_csv_block.py`. Pattern:

```python
def extract_csv_block(raw_text: str, header_prefix: str = "item_key,") -> list[str]:
    lines = raw_text.strip().split("\n")
    # Find the header row
    start = None
    for i, line in enumerate(lines):
        # Strip leading whitespace AND any markdown fence remnant
        stripped = line.lstrip().lstrip("`").lstrip()
        if stripped.startswith(header_prefix):
            start = i
            break
    if start is None:
        raise ValueError(f"no CSV header starting with {header_prefix!r}")
    # Take from header to first blank line after data
    result = []
    for line in lines[start:]:
        if result and not line.strip():
            break
        if line.strip():
            result.append(line)
    return result
```

Always log the extracted row count so the consolidation step can detect undersized batches (input=20, output=17 means the LLM dropped 3 rows).

### Pattern 5: Row-count validation per batch

**Bug.** LLMs silently drop rows. If you don't catch it per-batch, you discover it at consolidation when the totals don't reconcile, and you don't know which rows are missing without re-running.

**Fix.** Read the input row count and the extracted output row count for every batch. If they don't match, log a `WARNING` (don't fail — the partial output may still be usable), and write the discrepancy to `failed_batches.csv` so you have a single sorted list of batches to re-run:

```bash
input_rows=$(($(wc -l < "${batch_file}") - 1))    # minus header
output_rows=$(($(wc -l < "${out_file}") - 1))
if [ "${input_rows}" -ne "${output_rows}" ]; then
    log "  WARNING ${batch_name}: input=${input_rows} output=${output_rows}"
    echo "${batch_file},${LLM},row_mismatch,${input_rows},${output_rows},$(date -u)" \
        >> "${FAILED_CSV}"
fi
```

### Pattern 6: Rate-limit-friendly batch loop

**Bug.** Most LLM APIs (and CLIs that wrap them) rate-limit aggressively. A tight loop will hit the limit, the CLI will return an error, and your batch fails — but the checkpoint will mark it complete if you don't check the exit code.

**Fix.** Two things:

1. Sleep BETWEEN batches, not just on error. Even a successful call should pause:
   ```bash
   sleep "${SONNET_RATE_LIMIT}"   # e.g. 30s for Sonnet, 60s for Opus
   ```
2. Always check the CLI's exit code and skip the checkpoint set on failure:
   ```bash
   set +e
   claude -p "..." > "${out_file}.raw" 2>&1
   EXIT_CODE=$?
   set -e
   if [ ${EXIT_CODE} -ne 0 ]; then
       log "  FAILED ${batch_name}: exit code ${EXIT_CODE}"
       echo "${batch_file},${LLM},exit_${EXIT_CODE},$(date -u)" >> "${FAILED_CSV}"
       sleep "${SONNET_RATE_LIMIT}"
       continue   # do NOT set checkpoint
   fi
   ```

### Pattern 7: Item-key validation (especially for Gemini)

**Bug.** Gemini Flash hallucinated `item_key` values in 7 of 12 Vibe Coding cross-validation batches — 341 of 600 decisions were unusable. Other LLMs do this too at lower rates. If you don't validate, the consolidation step joins on garbage keys and silently produces empty correlations.

**Fix.** After extracting each batch's output, validate that every returned `item_key` exists in the input batch:

```python
def validate_keys(input_csv: str, output_csv: str) -> tuple[int, int, list[str]]:
    """Returns (valid_count, hallucinated_count, hallucinated_keys)."""
    input_keys  = {r["item_key"] for r in csv.DictReader(open(input_csv))}
    output_rows = list(csv.DictReader(open(output_csv)))
    hallucinated = [r["item_key"] for r in output_rows
                    if r["item_key"] not in input_keys]
    return len(output_rows) - len(hallucinated), len(hallucinated), hallucinated
```

If the hallucinated count is non-zero, log it, write to `failed_batches.csv`, and re-prompt that batch. Treat any model with >5% hallucination rate over the run as unreliable for that workflow.

### Pattern 8: `_out` cleanup before phase rerun

**Bug.** Stale `_out` files from a prior crash get treated as valid on rerun. The fix in Pattern 2 prevents them from being globbed as inputs, but the consolidation step still reads them. If they're truncated, you get truncated results.

**Fix.** Add a verification step before consolidation:

```bash
verify_out_files() {
    local dir="$1"
    local expected_count="$2"
    local actual=$(ls "${dir}"/batch_[0-9][0-9][0-9]_out.csv 2>/dev/null | wc -l)
    if [ "${actual}" -ne "${expected_count}" ]; then
        log "  WARNING: expected ${expected_count} _out files, found ${actual}"
        return 1
    fi
    # Sanity-check that each has a valid header
    for f in "${dir}"/batch_[0-9][0-9][0-9]_out.csv; do
        first_line=$(head -1 "$f")
        if [[ "${first_line}" != item_key,* ]]; then
            log "  WARNING: ${f} missing or wrong header"
            return 1
        fi
    done
    return 0
}
```

Call before STEP 5 (Sonnet consolidate) and STEP 9 (Opus consolidate).

## Bundled Scripts

- `scripts/extract_csv_block.py` — header-anchored CSV extraction from raw LLM output (Pattern 4)
- `scripts/validate_batch_keys.py` — item-key hallucination check (Pattern 7)
- `scripts/preflight_check.sh` — pre-rerun audit covering Patterns 2, 5, 8

## Reference Material

For deeper context on individual patterns, see:
- `references/none_guard_cookbook.md` — every variation of the None-guard bug seen across iterations
- `references/checkpoint_pattern.md` — full checkpoint key naming convention and rerun semantics

## Anti-Patterns (Don't Do These)

- **`if row['decision'] == 'keep':`** — crashes on missing key. Use `row.get('decision') == 'keep'`.
- **Catching bare `except:`** in batch loops — masks the None-bug and similar. Catch specific exceptions.
- **Writing checkpoint set BEFORE the work succeeds** — guarantees you'll lose track of failures.
- **Single output file appended across batches** — concurrent writes corrupt; can't rerun a single batch cleanly. One file per batch.
- **Trusting the LLM to copy keys verbatim** — always validate (Pattern 7).
