---
name: slr-project-init
description: Bootstrap a new systematic literature review project using Scott's established SLR methodology — Zotero collection structure, environment config, query log template, and methodology reference. Use this skill whenever the user starts a new SLR project, mentions setting up a new literature review, says "new SLR" or "bootstrap a review," wants to scaffold the Zotero collection structure for a multi-source review, or wants to apply the Vibe Coding Governance SLR methodology to a new topic. Also use when the user has a Zotero group library and wants the standard Database Queries / Imports / Screening collection tree created. Trigger eagerly — the user has invested significant effort developing this workflow and re-deriving it from scratch wastes that work.
---

# SLR Project Init

Bootstrap a new systematic literature review using the methodology established for the Vibe Coding Governance SLR: three-tier identification streams (peer-reviewed databases / preprints / curated grey lit), PRISMA 2020 reporting, single-coder with AI-assisted screening, Zotero as the screening platform.

## When to Use

Trigger when the user:
- Starts a new SLR project ("I'm going to do an SLR on X", "bootstrap a new review")
- References the media-metadata SLR, the next SLR, or "another SLR project"
- Wants the standard Zotero collection structure created in a fresh group library
- Asks how to set up the workspace, env file, or query log for a new review
- Wants the SLR methodology bootstrap reference dropped into a new project workspace

## Inputs to Collect Up Front

Before scaffolding anything, ask for these (or read them from the existing conversation):

1. **Project name** — short, used as the workspace directory and the Zotero group library name (e.g. `media-metadata-slr`)
2. **Zotero group library ID** — the numeric group ID; the user must have already created the group
3. **Zotero API keys** — read-only and read-write; the user generates both at https://www.zotero.org/settings/security
4. **Databases to include** — default is IEEE, ACM, Scopus, Web of Science, arXiv; ask whether SSRN, LISA, or other domain-specific databases should be added
5. **Date range** — default is 2020–present; confirm whether the new topic needs a different floor
6. **Local workspace path** — default is `~/slr/<project-name>/`

Do not invent these values. If the user hasn't created the Zotero group yet, stop and tell them to do that first.

## Standing Conventions (carry forward unchanged)

These are decisions already validated in the Vibe Coding SLR. Apply them by default to every new project unless the user explicitly overrides:

- **Items never leave `01-Imports/` collections.** Import membership is permanent provenance.
- **Always merge, never delete** for duplicates. Use `04-Superseded` for inferior cross-source duplicates.
- **Tags are sorting aids only.** Source provenance lives in collections, not tags.
- **Two API keys per project**, kept in `~/.config/claude-zotero/.env` for the active project; read-write swapped in only for confirmed writes.
- **Author-specific exclusions**: documents authored by the reviewer themselves → always Discard. Course-platform URLs (Brightspace, Canvas, Blackboard) → always Discard.
- **Filters allowed at search time**: peer-reviewed yes, date range. Never full-text availability.
- **Default Pass 1 model**: Claude Sonnet (current). Opus reserved for Pass 2 review of low-confidence/maybe items.

## Workflow

### Phase 1: Workspace scaffold (local)

Run `scripts/init_workspace.sh <project-name>` from the user's home directory. The script:

1. Creates `~/slr/<project-name>/` and `~/slr/<project-name>/pass2/`
2. Creates `~/slr/<project-name>/queries/` for RIS exports, organized as `Q-IEX-NN/`, `Q-SCO-NN/`, etc.
3. Drops `Query_Composition_and_Log.xlsx` skeleton (or `.csv` fallback) with the standard column schema
4. Drops `SLR_Methodology_Bootstrap.md` reference into the project root
5. Drops `.env.template` with the standard variable names

Stop after this phase and have the user fill in the `.env` and confirm before any Zotero writes.

### Phase 2: Zotero collection structure (requires write API key)

**Confirm with the user before running any write.** Show the full collection tree that will be created and ask explicitly: "ready to create these N collections in group library M?"

Run `scripts/create_zotero_structure.py --project <name> --databases ieee,acm,scopus,wos,arxiv`. The script:

1. Verifies the API key has write scope (read a known-private endpoint)
2. Creates the top-level structure:
   ```
   Database Queries/
   Other Methods/
   00-Dups/
   04-Superseded/
   ```
3. For each database, creates:
   ```
   Database Queries/<DB Name>/
     01-Imports/
     02-Screening/
       00-Queue/
       01-Keep/
       02-Maybe/
       03-Discard/
   ```
4. For each "other method" (Coursework, Practitioner Network by default), creates the same Imports + Screening structure
5. Records collection keys to `~/slr/<project-name>/.zotero_collections.json` for downstream tooling

The script is idempotent — running it again is safe and will skip collections that already exist.

### Phase 3: First-day checklist (hand off to user)

After Phases 1–2, print this checklist to stdout and tell the user these are theirs to complete before any screening begins:

1. Write the research question(s). Decompose into thematic categories before writing queries.
2. Draft inclusion/exclusion criteria (PICO/SPIDER framing). Carry forward the two author-specific exclusion rules.
3. Run one calibration query per database to verify field syntax and reasonable hit counts. Log results in `Query_Composition_and_Log.xlsx`.
4. Draft Pass 1 rubric (T1 / T2 / auto-keep triggers) with concrete vocabulary specific to the new topic.
5. Document the AI-use statement in the methods skeleton.
6. If grey lit will be a stream: write and date the Practitioner Network protocol prospectively, not retrospectively.
7. Confirm with advisor: solo-coder vs second-screener; publication-as-chapter copyright terms.

Do NOT proceed to query execution until items 1–4 are complete.

## Files in This Skill

- `scripts/init_workspace.sh` — local workspace scaffolding (Phase 1)
- `scripts/create_zotero_structure.py` — Zotero collection tree creation (Phase 2)
- `templates/env.template` — standard `.env` variable names
- `templates/Query_Composition_and_Log_template.csv` — query log column schema
- `references/methodology_bootstrap.md` — the SLR methodology reference (full text)
- `references/checklist.md` — first-day checklist as a standalone file

## Cross-References

After bootstrapping, the user will rely on:
- `slr-pipeline-patterns` skill — defensive coding patterns for the AI-assisted screening pipeline
- `zotero` skill — read/write CLI for the Zotero library
- `zotero-slr-dedup` skill — cross-source duplicate resolution once imports begin
- `zotero-bulk-tagging` skill — applying screening decisions in bulk
- `arxiv-zotero-import` skill — if arXiv is one of the streams
