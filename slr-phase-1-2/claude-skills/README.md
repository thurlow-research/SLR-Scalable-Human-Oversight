# claude-skills (Phase 1–2 archive)

The study-specific skills that used to be packaged here as `.skill` zips now live unpacked,
as Claude Code **project skills**, in [`.claude/skills/`](../../.claude/skills/):

| Skill | Was | Now |
|---|---|---|
| `slr-pipeline-patterns` | `slr-pipeline-patterns.skill` | `.claude/skills/slr-pipeline-patterns/` |
| `slr-project-init` | `slr-project-init.skill` | `.claude/skills/slr-project-init/` |
| `slr-conventions` | (global install only, never committed) | `.claude/skills/slr-conventions/` |

They load automatically when Claude Code runs in this repo, and their contents show up in diffs.
The original `.skill` packages remain in git history (removed in the commit that added this file).

The remaining `.zip` files here are the Phase 1–2 generic Zotero/arXiv tools, since superseded by
the ResearchClaudeCodeSkills repo (`zotero`, `zotero-merge-prep`, `arxiv`, …); kept as provenance.
