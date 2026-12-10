# Checkpoint Pattern

Conventions for resumable, idempotent batch pipelines. Established in `pass2_orchestrate.sh`; carry forward unchanged.

## File Layout

```
${WORKDIR}/
├── checkpoint.json            ← single source of truth for resume state
├── pass2_orchestrate.sh       ← orchestrator
├── pass2_orchestrate.sh.bak   ← always make this before editing
├── batches/
│   ├── sonnet/
│   │   ├── batch_001.csv       ← input (immutable once split)
│   │   ├── batch_001.csv.raw   ← LLM raw response (kept for forensics)
│   │   ├── batch_001_out.csv   ← extracted/validated CSV
│   │   └── ...
│   └── opus/   (same structure)
├── failed_batches.csv         ← any batch that failed or had row mismatch
├── sonnet_results.csv         ← phase consolidate output
└── opus_results.csv
```

## Key Naming Convention

The checkpoint is a flat key-value JSON. Hierarchy is encoded in key names:

```
export_done                          # Step 1
export_count                         # Side-channel data from Step 1
randomize_done                       # Step 2
sonnet_split_done                    # Step 3
sonnet_batch_count                   # Side-channel: how many batches we made
sonnet_done_batch_001                # Per-batch flag for Step 4
sonnet_done_batch_002
...
sonnet_consolidate_done              # Step 5
sonnet_route_done                    # Step 6
opus_split_done                      # Step 7
opus_batch_count
opus_done_batch_001                  # Per-batch for Step 8
...
opus_consolidate_done                # Step 9
opus_route_done                      # Step 10
```

Rules:
- One flag per batch (NOT one flag per phase covering all batches).
- Per-batch keys must sort lexicographically. `batch_001` not `batch_1` — matches the `:03d` padding from split_batches.py.
- One side-channel `*_count` key per phase to detect partial state.

## Helper Functions

```bash
checkpoint_get() {
    local key="$1" default="$2"
    if [ ! -f "${CHECKPOINT_FILE}" ]; then
        echo "${default}"
        return
    fi
    python3 -c "
import json, sys
try:
    print(json.load(open('${CHECKPOINT_FILE}')).get('${key}', '${default}'))
except Exception:
    print('${default}')
"
}

checkpoint_set() {
    local key="$1" value="$2"
    python3 -c "
import json, os
try:
    d = json.load(open('${CHECKPOINT_FILE}'))
except Exception:
    d = {}
d['${key}'] = '${value}'
tmp = '${CHECKPOINT_FILE}.tmp'
with open(tmp, 'w') as f:
    json.dump(d, f, indent=2)
os.replace(tmp, '${CHECKPOINT_FILE}')
"
}
```

The `tmp + replace` pattern is critical — direct writes can leave a half-written file if interrupted by SIGKILL. `os.replace` is atomic on POSIX.

## Rerun Semantics

After a crash, rerunning the orchestrator should:

1. **Skip everything that succeeded.** Per-batch flags mean only the failed/missing batches re-execute.
2. **Re-run anything past the failure point.** Phase consolidates without a `*_consolidate_done` flag re-execute automatically.
3. **Never corrupt prior outputs.** Outputs are written to `${tmp}` and atomically replaced, or written to a per-batch file (never an append-shared file).

To force re-execution of a specific phase, manually clear its flag:

```bash
python3 -c "
import json
d = json.load(open('checkpoint.json'))
for k in list(d):
    if k.startswith('opus_consolidate'):
        del d[k]
json.dump(d, open('checkpoint.json', 'w'), indent=2)
"
```

## Anti-Patterns

- **Setting the checkpoint before the work succeeds.** The set must be the LAST step in a batch's success path. Anything that can fail comes before.
- **A single flag covering N batches.** "sonnet_done: true" forces all-or-nothing reruns. Use per-batch flags.
- **Reading checkpoint values as truthy.** Strings "false" and "true" — always compare explicitly: `[ "${done}" = "true" ]`, never `[ -n "${done}" ]`.
- **Writing the checkpoint from inside the inline Python that does the work.** Keep state mutation in shell, computation in Python. Makes the rerun path obvious.
