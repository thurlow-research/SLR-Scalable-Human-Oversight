#!/usr/bin/env bash
# preflight_check.sh — audit a pass orchestration workspace before rerun.
#
# Verifies:
#   1. checkpoint.json is well-formed and readable
#   2. expected batch files exist (zero-padded 3 digits) and have valid headers
#   3. no stray _out files that aren't anchored to a real input batch
#   4. no zero-byte or truncated output files
#   5. globs in the orchestrator are properly anchored
#
# Usage:
#   preflight_check.sh /path/to/workspace
#
# Exits 0 if clean, 1 if issues found.

set -uo pipefail   # NOT -e — we want to collect all issues

WORKDIR="${1:?Usage: $0 <workspace-dir>}"
ISSUES=0

note()  { echo "  [INFO]    $*"; }
warn()  { echo "  [WARN]    $*"; ISSUES=$((ISSUES + 1)); }
err()   { echo "  [ERROR]   $*"; ISSUES=$((ISSUES + 1)); }

if [ ! -d "${WORKDIR}" ]; then
    err "workspace not found: ${WORKDIR}"
    exit 1
fi

echo "=== Preflight: ${WORKDIR} ==="
echo

# ----- 1. checkpoint -----
CK="${WORKDIR}/checkpoint.json"
echo "1. Checkpoint file"
if [ ! -f "${CK}" ]; then
    err "checkpoint.json missing at ${CK}"
else
    if ! python3 -c "import json; json.load(open('${CK}'))" 2>/dev/null; then
        err "checkpoint.json is malformed JSON"
    else
        note "checkpoint.json well-formed"
    fi
fi
echo

# ----- 2 & 3 & 4. Batch files -----
echo "2-4. Batch files"
for phase in sonnet opus; do
    DIR="${WORKDIR}/batches/${phase}"
    if [ ! -d "${DIR}" ]; then
        note "${phase}: no batches dir, skipping"
        continue
    fi

    # Expected inputs
    INPUTS=$(ls "${DIR}"/batch_[0-9][0-9][0-9].csv 2>/dev/null | wc -l)
    OUTS=$(ls "${DIR}"/batch_[0-9][0-9][0-9]_out.csv 2>/dev/null | wc -l)
    note "${phase}: ${INPUTS} input batches, ${OUTS} output batches"

    # Stray files: anything matching batch_*.csv that's not 3-digit-anchored
    STRAY=$(ls "${DIR}"/batch_*.csv 2>/dev/null | \
            grep -Ev '/batch_[0-9]{3}(_out)?\.csv$' || true)
    if [ -n "${STRAY}" ]; then
        warn "${phase}: stray batch files not matching standard format:"
        echo "${STRAY}" | sed 's/^/         /'
    fi

    # Zero-byte or truncated _out files
    for f in "${DIR}"/batch_[0-9][0-9][0-9]_out.csv; do
        [ -e "${f}" ] || continue
        if [ ! -s "${f}" ]; then
            err "${f} is zero bytes"
            continue
        fi
        first_line=$(head -1 "${f}" 2>/dev/null || true)
        if [[ "${first_line}" != item_key,* ]]; then
            err "${f} missing/wrong header (got: '${first_line:0:60}')"
        fi
    done

    # Orphan _out files (no matching input)
    for f in "${DIR}"/batch_[0-9][0-9][0-9]_out.csv; do
        [ -e "${f}" ] || continue
        base=$(basename "${f}" _out.csv)
        if [ ! -f "${DIR}/${base}.csv" ]; then
            warn "${f} has no matching input batch ${DIR}/${base}.csv"
        fi
    done
done
echo

# ----- 5. Glob audit in orchestrator -----
echo "5. Glob anchoring in orchestrator script(s)"
for sh in "${WORKDIR}"/*.sh "${WORKDIR}"/pass2/*.sh; do
    [ -f "${sh}" ] || continue
    LOOSE=$(grep -nE 'batch_(\*|\[0-9\]\*)\.csv' "${sh}" || true)
    if [ -n "${LOOSE}" ]; then
        warn "${sh}: loose batch glob(s):"
        echo "${LOOSE}" | sed 's/^/         /'
    fi
    UNGUARDED=$(grep -nE "\.get\(['\"][a-z_]+['\"],\s*['\"]['\"]\)\.lower\(\)" "${sh}" || true)
    if [ -n "${UNGUARDED}" ]; then
        warn "${sh}: unguarded .get(...).lower() — None will crash:"
        echo "${UNGUARDED}" | sed 's/^/         /'
    fi
done
echo

# ----- Summary -----
if [ "${ISSUES}" -eq 0 ]; then
    echo "OK — no issues found. Safe to rerun."
    exit 0
else
    echo "FOUND ${ISSUES} issue(s) — fix before rerunning."
    exit 1
fi
