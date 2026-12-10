#!/usr/bin/env bash
# init_workspace.sh — scaffold a new SLR project workspace locally.
#
# Usage:
#   init_workspace.sh <project-name> [--root ~/slr] [--force]
#
# Idempotent: existing directories are left alone, existing files are NOT
# overwritten unless --force is passed.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "${SCRIPT_DIR}")"

# --- args ---
if [ $# -lt 1 ]; then
    echo "Usage: $0 <project-name> [--root DIR] [--force]" >&2
    exit 2
fi
PROJECT="$1"; shift
ROOT="${HOME}/slr"
FORCE=0
while [ $# -gt 0 ]; do
    case "$1" in
        --root)   ROOT="$2"; shift 2 ;;
        --force)  FORCE=1; shift ;;
        *) echo "Unknown arg: $1" >&2; exit 2 ;;
    esac
done

WS="${ROOT}/${PROJECT}"

# --- create directories ---
echo "Creating workspace: ${WS}"
mkdir -p "${WS}/pass2/batches/sonnet"
mkdir -p "${WS}/pass2/batches/opus"
mkdir -p "${WS}/queries"
mkdir -p "${WS}/exports"
mkdir -p "${WS}/cross_validation"

# --- drop reference files ---
copy_if_absent() {
    local src="$1" dst="$2"
    if [ -e "${dst}" ] && [ "${FORCE}" -ne 1 ]; then
        echo "  SKIP (exists): ${dst}"
    else
        cp "${src}" "${dst}"
        echo "  WROTE:        ${dst}"
    fi
}

if [ -f "${SKILL_DIR}/references/methodology_bootstrap.md" ]; then
    copy_if_absent "${SKILL_DIR}/references/methodology_bootstrap.md" \
                   "${WS}/SLR_Methodology_Bootstrap.md"
fi
if [ -f "${SKILL_DIR}/references/checklist.md" ]; then
    copy_if_absent "${SKILL_DIR}/references/checklist.md" \
                   "${WS}/FIRST_DAY_CHECKLIST.md"
fi
if [ -f "${SKILL_DIR}/templates/Query_Composition_and_Log_template.csv" ]; then
    copy_if_absent "${SKILL_DIR}/templates/Query_Composition_and_Log_template.csv" \
                   "${WS}/Query_Composition_and_Log.csv"
fi
if [ -f "${SKILL_DIR}/templates/env.template" ]; then
    copy_if_absent "${SKILL_DIR}/templates/env.template" \
                   "${WS}/.env.template"
fi

# --- print next steps ---
cat <<EOF

Workspace ready at: ${WS}

Next steps:
  1. Fill in ${WS}/.env.template with your Zotero credentials, then move it
     to ~/.config/claude-zotero/.env (or set ZOTERO_ENV_FILE to point at it)
  2. Confirm Zotero group library exists and you have its numeric group ID
  3. Run scripts/create_zotero_structure.py to scaffold the collection tree
  4. Open ${WS}/FIRST_DAY_CHECKLIST.md and work through items 1–4 BEFORE
     running any database queries
EOF
