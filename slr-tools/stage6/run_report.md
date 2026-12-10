# Stage 6 run report

Generated 2026-09-04.

## Corpus

- Collections queried: 5 (Phase 6 Kept Core, 01 Primary, 02 Supporting, 03 Queue, 04 Validation Apparatus)
- **Unique items after dedupe by item key: 105**
- Items with a local TXT: 97
- Items with no TXT: 8
- **Extracted so far: 38 / 105**

## Extraction basis

- Full text: 30
- Abstract only: 8

## Items with no TXT (Abstract only)

Full-text fields left blank per protocol. Stated problem / purpose / key finding filled from the Zotero abstract where one exists.

| Key | Type | Abstract chars | Title |
|---|---|---|---|
| 2HZS46T9 | conferencePaper | 1279 | ChatDev: communicative agents for software development |
| D3ZU22JC | preprint | 1448 | A survey on code generation with LLM-based agents |
| G3FF4MDW | preprint | 1633 | AgentCoder: Multi-agent-based code generation with iterative |
| GGKFBJKH | preprint | 1246 | Improving factuality and reasoning in language models throug |
| H2BEFSP9 | conferencePaper | 1626 | MetaGPT: meta programming for multi-agent collaborative fram |
| ING3D89M | journalArticle | 1784 | Complacency and bias in human use of automation: an attentio |
| XH58CVEM | journalArticle | 0 | How to review code written by AI |
| Z56N5GNP | preprint | 162 | MapCoder: Multi-agent code generation for competitive proble |

## Items with more than one TXT (version precedence applied)

Rule: journal > conference > preprint, latest wins.

**59KP8GTP** — On Autopilot? An Empirical Study of Human–AI Teaming and Review Practi
- chose `RPIQ6R4W` — Gao et al. - 2026 - On Autopilot An Empirical Study of Human–AI Teamin
- reason: selected RPIQ6R4W (journal-DOI filename=False, arxiv-marker=False, year=2026) over 1 other TXT(s) by version precedence journal>conference>preprint
- not used: `NTRMVDZR` — Gao et al. - 2026 - On Autopilot An Empirical Study of Human-AI Teamin (30,887 bytes)

**UDVHQ5HR** — Are LLMs reliable code reviewers? systematic overcorrection in require
- chose `E3ZF7SI8` — Jin and Chen - 2026 - Are LLMs reliable code reviewers systematic over
- reason: selected E3ZF7SI8 (journal-DOI filename=False, arxiv-marker=False, year=2026) over 1 other TXT(s) by version precedence journal>conference>preprint
- not used: `35QRCZPV` — Jin_and_Chen_-_2025_-_Uncovering_systematic_failures_of_LLMs_in_verify (32,580 bytes)

**ZGST9CY6** — Designing meaningful human oversight in AI
- chose `FS2DYI46` — s43681-026-01147-7.pdf.txt
- reason: selected FS2DYI46 (journal-DOI filename=True, arxiv-marker=False, year=2026) over 1 other TXT(s) by version precedence journal>conference>preprint
- not used: `BTSHNDQC` — Liming_Zhu_et_al._-_2025_-_Designing_meaningful_human_oversight_in_AI. (66,724 bytes)

## Duplicate TXT files in ~/Zotero/storage

4 titles appear under more than one attachment key. Reported only — nothing was merged or deleted.

- **x5** Gao et al. - 2026 - On Autopilot An Empirical Study of Human–AI Teaming 
  - `NTRMVDZR` 30,887 bytes
  - `RPIQ6R4W` 29,995 bytes
  - `UKIPGGUX` 30,887 bytes
  - `YE4AM2EK` 30,887 bytes
  - `YPXSCMQ2` 29,995 bytes
- **x2** Zhao_et_al._-_2025_-_Is_vibe_coding_safe_Benchmarking_vulnerability_of_a
  - `EGK95498` 88,104 bytes
  - `MDWG5NXK` 88,104 bytes
- **x2** Branco et al. - 2026 - LGTM! Characteristics of Auto-Merged LLM-based Ag
  - `USNBI4FF` 27,534 bytes
  - `YRLG7KPB` 27,534 bytes
- **x2** Fu et al. - 2025 - Security Weaknesses of Copilot-Generated Code in GitH
  - `AKC47SQB` 126,363 bytes
  - `AQ8KJRT9` 126,363 bytes

## Per-field fill rate

Which fields the corpus actually supports.

| Field | Filled | of extracted | % |
|---|---|---|---|
| stated_problem | 36 | 38 | 95% |
| stated_purpose | 36 | 38 | 95% |
| study_type | 30 | 38 | 79% |
| method | 30 | 38 | 79% |
| population_unit | 30 | 38 | 79% |
| sample_size | 30 | 38 | 79% |
| ai_tool_studied | 30 | 38 | 79% |
| key_finding | 38 | 38 | 100% |
| quantitative_anchor_verbatim | 30 | 38 | 79% |
| anchor_location | 30 | 38 | 79% |
| limitations_stated_by_authors | 30 | 38 | 79% |
| conflict_of_interest_funding | 7 | 38 | 18% |

### Prepopulated fields (from prepopulate_extraction.py derivations)

| Field | Filled | of 105 | % |
|---|---|---|---|
| Zotero key | 105 | 105 | 100% |
| Short cite | 105 | 105 | 100% |
| Year | 105 | 105 | 100% |
| Venue | 38 | 105 | 36% |
| Venue type | 105 | 105 | 100% |
| Primary theme | 97 | 105 | 92% |
| Contribution type | 74 | 105 | 70% |
| Evaluation basis | 40 | 105 | 38% |
| Conflict of interest / funding | 3 | 105 | 3% |

## Discrepancies

140 recorded across 30 items — see `discrepancies.md`.

## Checkpoints

- batch_000: 10 items validated
- batch_001: 10 items validated
- batch_002: 10 items validated