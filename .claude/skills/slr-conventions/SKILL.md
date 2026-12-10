---
name: slr-conventions
description: >
  Project-specific conventions for the Vibe Coding Governance systematic literature review
  (Zotero group 6505702) — the library's folder grammar, tag vocabulary, screening/triage
  decision rules, and synthesis conventions that layer ON TOP of the generic `zotero` skill.
  Use whenever working on this SLR: screening/triaging items, deciding "is this core or
  context?", applying the relevance criteria, tagging (lineage or synthesis), de-duplicating,
  running the Sonnet/Opus screening pipeline, or reporting corpus counts. The generic `zotero`
  skill handles library mechanics; THIS skill supplies the study-specific rules and judgment.
---

# SLR conventions — Vibe Coding Governance review

Layers on the generic **`zotero`** skill (library access) + **`zotero-merge-prep`**,
**`zotero-pdf-to-text`**, **`openalex`**, **`semantic-scholar`**. This file is the *operative
playbook*; the `memory/` notes are point-in-time recall. When they conflict, verify against the
live library and the methodology docs.

## Review question (the north star)

> How do organizations practice and scale **human oversight of AI-generated code ("vibe
> coding")** so oversight keeps pace with code volume **without sacrificing quality** — including
> the governance/policy landscape and the strengths/limitations of current oversight practices.

Dissertation contribution = an **organizational survey**; the SLR builds the knowledge base that
shapes it. HOS (Human Oversight System) is a *learning vehicle*, not the contribution — its design
needs never drive triage.

## Relevance criteria (the refined §3 bar — tighter than the raw triage rubric)

**Core** requires BOTH: (1) directly about scalable human oversight / governance of AI-generated
code in an org / SE-pipeline context, AND (2) an **operationalizable mechanism, measurement,
framework, or empirical finding**. Two-part frame:
- **Quantify the problem** — incl. the *insufficiency layer* (evidence current oversight doesn't
  close the gap).
- **Characterize the solution** — oversight mechanisms/frameworks.

**Routed to Context** (in scope, abstract-level): behavioral / effectiveness / adoption /
perception / **tool-capability-benchmark** studies; broader-setting oversight/governance that
*transfers*; secondary literature (default context + `lit-review`).

**Boundary rules (memorize — these are the recurring calls):**
- Effectiveness of oversight (augment-vs-replace, signal→attention) = **candidate core**; tool
  capability benchmark = context; bare leaderboard = context/discard.
- Human oversight (review/escalation/risk-triage) = in scope; agent **self-conformance**
  ("make the agent follow best practices") = out of core.
- Secondary lit → context + `lit-review`; promote to core only for a novel central framework, a
  review of the *exact* topic, or an on-scope meta-analysis.
- Framing/definitional sources kept tight — one anchor at core, the rest context.
- **Grey literature generally EXCLUDED** (blogs, vendor posts, benchmark landing pages, docs,
  social) — kept only as a few exceptions of *extreme* relevance, flagged by hand.

**Discard**: weak AND off-core; keyword-only; capability benchmarks with no governance link;
opinion/position without evidence; false-positive classes (blockchain, classroom, pure
productivity with no oversight angle, hardware trojans, general/classic supply-chain incidents).

## The oversight vs. steering vs. guidance discriminator (decisive on edge cases)

A paper is not core merely because a human is "in the loop." Classify the human act:
- **Oversight** — *inspection-and-gating of the produced artifact on quality/risk grounds, with
  the ability to reject or escalate.* Only this makes a paper core on the oversight axis.
- **Steering** — human *directs generation* (prompt → output → re-prompt, "did you mean X or Y?").
  Happens before there's an artifact to judge. NOT oversight.
- **Guidance** — agent asks the human *how to proceed / to unblock it*. Help-to-complete. NOT
  oversight.

This cuts on the **solution** side too: a *generation-improvement* solution (better prompts,
fine-tuning to reduce hallucination, better test generation) is steering, not an oversight
mechanism — it does **not** earn core Part-2. An *oversight* solution detects/gates/escalates on
the produced artifact.

**Quick discriminators (crystallized in the snowball human review, 2026-07-13):**
- **Core** = *measures the AI-code problem* (direct measurement — CWE/defect/persistence/review-gap
  rates) OR *operationalizes an oversight mechanism* (gate / escalation-timing / attention-routing)
  with a model + evidence.
- **Context** = benchmarks a tool/model capability · validates *which measurement tool* is best ·
  surveys developer perception/adoption · argues a position/agenda (`intro-framing`) · proposes an
  *unevaluated* methodology/framework **(subject to the what+how carve-out below)** · general
  transferable theory (automation-bias, trust) · or is merely **applicable/useful to** the core
  without operationalizing it.
- **The recurring trap:** "applicable to / could feed into" the core = **context** (it *informs* the
  solution space). Core requires the paper to *do* the measuring or the gating, not just be usable
  for it — **or to specify the instrumentation (what+how carve-out below)**.
- **What+how carve-out (arbiter ruling, Scott 2026-07-20 — Taxonomy_Changelog §23):** a paper that
  **names the risk/quality elements to track AND defines operationalizable metrics for tracking
  them** (formulas/thresholds/tools — full specification) **clears core bar (2) as measurement,
  even unevaluated**. Rationale: instrumentation *specification* is solution characterization (the
  Triage stage's computed signals have to come from somewhere), not mere applicability. Evaluation
  status is carried by `design-only`, not by demotion; demote stays reserved for its listed
  triggers. **What-only** (risk enumerations, taxonomies without metrics) and **borrowed-how**
  (uses existing measures without defining) remain context candidates. **Exclusion:** metrics
  auditing a measurement tool's/judge's OWN reliability = "validates which measurement tool" →
  context, not the carve-out (`BAWCBT9R`: judge bias-sensitivity metrics, demoted). First ruled on
  `R4WJZBSF` (kept core: four defined compliance-risk indices, design-only).
- **Gate on a computed/independent signal, never the model's self-report** (HOS learning): model
  confidence is saturated (99.9 % at 8–10) and flat vs defect rate; a reviewer's own "approve" can't
  override its findings list. This *bounds* "SNR driving attention" — the routing signal must be
  independent of the producer. (Why `VTDG995V` calibration→*computed* review-intensity is core, but
  "route review by the model's own confidence" is disqualified.)

Worked calls (calibration anchors):
- `59KP8GTP` **core** — measures the oversight gap by its absence (80% of AI PRs merged unreviewed).
- `9H6FWJME` / `F2C2DWSI` / `REZGA5WF` **core** — quantify the problem (issue persistence / review
  burden / persistent complexity).
- `6ZC3H7AF` **core** — empirical quantification (26% of agent skills vulnerable).
- `VP7TS6CX` **context** — LLM-as-security-reviewer *capability benchmark*.
- `CKKGWMRH`, `IM6DJDEE` **context** — vision/vocabulary & interaction paradigms, not the gating act.
- `7BMFG5IK` **context** — general scalable-oversight (summarization), not code-in-an-org.
- `29NBUJWT` **context** (+`survey-input`) — adoption/preference study.
- `DPKKMXSA` **context** — hallucination taxonomy; its "solution" (prompt-enhancement) is steering.

## Library map (group 6505702)

> **READ THIS BEFORE INTERPRETING ANY COLLECTION.** Membership is **provenance, not current state.**
> Each phase creates its own collections, populates them (`00-Queue` draining into `01-Keep` /
> `02-Maybe` / `03-Discard`, or Core/Context/Discard), and then **freezes** them. Later phases never
> edit earlier phases' collections — they express their conclusions in **new collections and/or tags**.
> So a paper demoted in Phase 5 **still sits in Phase 3's `01-Core`**, permanently. That is the audit
> trail working, not an inconsistency.
>
> **Why decisions moved out of folders — cardinality.** Phases 1–3 made **single-valued** calls
> (keep / maybe / discard, one bucket per item), which folders model exactly and Zotero supports with
> **drag-and-drop**. Tagging is **multi-valued** — a paper carries many tags at once — and no folder
> tree can represent that, so the decision layer moved to tags at Phase 4. General rule:
> **single-valued disposition → collection; multi-valued → tag.**
>
> **Current disposition lives in TAGS, and from Phase 4 those tags are authoritative, not aids:**
> - **tier** → the **`demote:context`** tag. **Absent = surviving.** Never infer tier from a folder.
> - **tags** → `cal:human:*` (human decisions) vs `cal:<model>:*` (panel proposals).
> - **Phase 6** will materialise the surviving set (reviewed, no `demote:context`) as a fresh
>   collection — the one place membership means current state, because it is created new.
>
> Full statement: `Methodology/SLR_Methodology_Bootstrap.md` §3 Hard rules.

Folder grammar under `System Literature Review`:
- `Phase 1 - Database Queries/<Source>/` — `01-Import(s)/Q-<SRC>-NN` (raw batches) + `02-Screening/`
  stages `00-Queue / 01-Keep / 02-Maybe / 03-Discard / 04-Superseded` (misspelling `04-Superceded`
  also occurs). Sources: ACM, IEEE, SCOPUS, SSRN, WoS, arXiv, Coursework, Practitioner Network,
  Committee Recommendations.
- `Citation Snowballing/` [G7HHMK45] — `01-Import` [ITWCXPK6], `02-Screening` (Keep [I8ERWQU4] /
  Maybe [R5P2NLSN] / Discard [QVSP4TJW]), `03-Banding` (by `cocite:`), review collections, and
  `Held - No Abstract (review)` [TVXU94Q4].
- `Phase 2` [2PXWECH3] — second screen; `01-Queries` [AZLTYXI5], `02-Snowballing` [EJQHTIRD]
  → Keep [BB4XPCTU] / Maybe [WF4PYEJZ].
- `Phase 3 - Relevance Triage` [X5SUGJ2L]:
  - `01-Queries` [GUDU8UHF] → Core [539H8RBQ] · Context [85JVIR9X] · Discard [JIMGLVAL]
  - `02-Snowballing` [BWX5B9FS] → Core [UPTNJTIS] (**Confirm 75-100** [RZWBRF2T], **Review 70-74**
    [HFD75W94]) · Context [WX9WW6A7] (**Recall 55-69** [ZUUGKPK2], **Below-55 30-54** [MBSRBERI]) ·
    Discard [3GZZNLAR]
  - `03 - Final` [C22VANXU] → Core [3S9B658S] · Context [QE8TWEJQ] · Discard [72SVYQMU] (merged
    stream that feeds Stage-4 extraction)
  - `Dedup` [BNU5TF6V]

## Screening / triage pipeline

Two source streams (Queries, Snowballing) run the identical instrument, kept separate under
Phase 2 / Phase 3, then merged into `Phase 3 / 03 - Final`.
1. **Phase 1** — Sonnet keep/maybe/discard (`stage4_snowball_screen.py --phase 1`, prompt
   `slr-phase-1-2/phase2/pass2_sonnet_prompt.md`). Tag `s1:sonnet:<decision>`.
2. **Phase 2** — Opus binary keep/discard arbiter over the non-discards (`--phase 2`, prompt
   `pass2_opus_prompt.md`, placeholder `[PASTE REVIEW CSV HERE]`). Tag `s2:opus:<decision>`.
3. **Phase 3** — Opus relevance triage core/context/discard + centrality 0-100
   (`stage3/stage3_screen.py`, rubric embedded in the script). Tag `s3:opus:<bin>` + `centrality:<n>`.

**Centrality bands**: core 70-100, context 30-69, discard 0-29. **Human review floor = ≥55**
(exact parity across streams): review Confirm (75-100) + Review (70-74) + Recall (55-69); below 55
auto-dispositioned. Abstract-gate: items with **no abstract** after fetch effort → `hold:no-abstract`
+ Held collection, NOT auto-screened (title-only screening is unreliable). Tooling in
`~/Code/SLR/slr-tools/` (setup_rescreen, load_rescreen_p1/p2, build_snowball_stage3_batches,
load_snowball_stage3). Scripts are resumable; **sanity-check distributions** (an all-one-bucket
result is a bug, not a finding).

## Tag vocabulary

**Screening lineage (durable ground truth):** `source:<db>` · `s1:<screener>:<decision>` ·
`s2:<screener>:<decision>` · `s3:opus:<bin>` · `centrality:<n>` · `cocite:<n>` ·
`superseded-by:<key>` / `supersedes:<key>` · `orig-type:<kebab>` / `orig-date:<date>` ·
`hold:no-abstract`.

**Synthesis tags (why an item matters; orthogonal to core/context; applied in a theme-tagging
pass — see `Methodology/Emerging_Themes.md`):**
- `problem-statement-anchor` — committee-sit-up empirical stat → `Methodology/Problem_Statement_Evidence.md` (seed `59KP8GTP`).
- `theme:<name>` — cross-cutting theme (e.g. `theme:tooling-supply-chain`, seed `6ZC3H7AF`).
- `survey-input` — adoption/preference/RAI-priority findings for the org survey; valuable even at
  context tier (seed `29NBUJWT`).
- `lit-review` — secondary lit / snowball source.

Capture significant items with a **child note** (itemType:note) holding the framing, and the tag.

> **These four are PRE-PHASE-4 forms.** `problem-statement-anchor`, `survey-input`, and `lit-review`
> are now **facets inside the `cal:` instrument** below, and bare `theme:<name>` was superseded by
> `cal:*:theme:<slug>`. Treat the bullets above as history for older items; tag new work in `cal:`.

## Phase 4/5 — theme tagging (the CURRENT apparatus)

**Instrument:** 17 themes + 27 facets = 44 slugs. The **instrument of record is
`slr-phase4/Tag_Prompt_v2.13.md`** (frozen verbatim capture of what the panel actually ran on).
`slr-phase4/Tag_Cheatsheet.md` is the **living arbiter reference** and drifts ahead of it — never
cite the cheatsheet as what the models saw. Rulings accrete in
**`slr-phase4/Taxonomy_Changelog.md`** (§-numbered, ~120 entries); it is the case law and outranks
intuition about a slug's meaning.

**Three-layer namespace** — all decisions are tags, never collections:
- `cal:<model>:…` — panel proposals (`opus` · `codex` · `gemini`). Forms: `cal:<m>:theme:<slug>` ·
  `cal:<m>:facet:<slug>` · `cal:<m>:primary:theme:<slug>`.
- `cal:human:…` — the arbiter's decisions. Same forms, **plus** `cal:human:reject:<kind>:<slug>`.
  A primary gets **both** `cal:human:primary:theme:X` **and** `cal:human:theme:X`.
- `final:*` = **panel modal ∪ human endorsements − human rejections − deprecated vocabulary.**

**Three-state human layer.** endorsement · rejection · **silence**. Modal proposals **stand on
silence** — and in the supervised bands silence means *"scanned, nothing worth discussing,"* a weak
endorsement, **not** "unexamined." Distinct from a tag the arbiter never originated, which carries
**no** signal (he does not hunt exhaustively for misses). Never write his named tags as a complete
set; **omission ≠ rejection.**

**Panel composition is UNIFORM and fixed:** 3 vendors × k=3 runs = 9 runs/paper. **Fable is
excluded** — it was designed as a disagreement tiebreaker, a protocol that was dropped in favour of
k=3 on all vendors. A vendor run on only part of the corpus must not enter the statistics.
Fable is also expensive: **never run it without explicit per-run permission.**

**NEVER delete `cal:<model>:*` tags — superseded runs are PROVENANCE.** When the instrument is
revised and the panel re-run, **rename, don't remove**: prefix the old tags with **`v1_`**
(`cal:opus:theme:X` → `v1_cal:opus:theme:X`), then write the new run in the bare `cal:` form. The
prefix falls outside the `cal:` regex the stats tooling matches, so old runs drop out of the figures
automatically. **Never write a new run alongside an old one un-prefixed** — same prefix means they
silently merge into a union of two instruments and corrupt the band's statistics.

**KNOWN STATE (2026-08-28): Set A [JFN8693L] still holds the v1 model run in Zotero.** All 10 papers
have complete 3-vendor **v2.13** data on disk (`slr-phase4/data/tags-v213/`) that was never written
back — the v2.13 re-run happened precisely *because* the instrument evolved. Until it is written,
any Zotero-derived figure for Set A is a **v1 panel measured against a v2.13-aligned human layer**
and is meaningless (it computes ~54.9% origination; the true figure is ~10.6%). Set B [IURU9UTA] was
written 2026-08-28 and is correct. **Deferred by Scott to the post-Accept re-run pass.**

**Phase 5 reading bands** (`Phase 5 - Reading` [D4JRF4GG]): `01 - Accept` [UIN658B7] ·
`02 - Light Read` [WTKULZ5U] · `03 - Full Read` [2WE2DX36] · `04 - Calibration (Adjudicated)`
[46QVUN7N]. The calibration set is **two halves with different protocols** — `01-AI Calibration Run`
[JFN8693L] = Set A, models tagged first; `02-Human Calibration Run` [IURU9UTA] = **Set B, the arbiter
tagged BLIND**, the only unanchored arm (n=10). Do not treat 46QVUN7N as their union: it drops one
Set A paper and adds a Set C pilot paper.

**Phase 6** = the surviving set, materialised when tagging review closes. Predicate is **reviewed
AND not demoted** — `cal:human:*` present *and* no `demote:context`. "Absent = surviving" alone is
wrong; it sweeps in unreviewed papers.

**How tagging actually runs (the arbiter's own description):** *"human suggests, machine helps
validate. Machine suggests more."* — the arbiter reads and proposes, the assistant checks those
against the instrument and flags omissions **and** misapplications, then the arbiter adjudicates.
The vocabulary exceeds working memory, so this mediation is the method, not a shortcut. Practical
duties: refer to papers **by author surname** (item keys are invisible in Zotero's mobile app);
**wait until Scott says he has read a paper** before offering any analysis; and **Core is the
default** — only write `demote:context` on an explicit statement.

## Default scope

Unless asked otherwise, **only `01-Keep` and `02-Maybe` (and Core/Context at Phase 3) are
in-scope.** Imports = audit material; Queue = unreviewed; Discard/Superseded/Below-55 = excluded.
"What do I have on X?" draws from Keep/Maybe (or Core/Context), never Imports/Discard.

## Standing working rules

- **Ask before running jobs / writing** — brainstorm and confirm the plan first; authorization is
  scoped and expires when the design changes. Scott often works from an iPad and can't run scripts.
- **Zotero writes** need a library backup first (`File → Export Library`). Keys are **split** in
  `.envrc`: **`ZOTERO_API_KEY_RO`** (reads) and **`ZOTERO_API_KEY_RW`** (writes) — use RO for reads,
  RW only for writes (least-privilege). The destructive **merge** is always a manual client action —
  skills only *prep*.
- **One record per study.** Dedupe with `zotero-merge-prep`; the *original / query-stream* record
  is master; preprint→journal keeper = journal; tag `superseded-by:` + preserve `cocite:` on the
  survivor. Cross-check the snowball stream against the query-triaged set before merging streams.
- **Cross-model reality:** Opus over-calls "core" (~64% precision on the full ≥70 review); model
  dissent doesn't predict human judgment — so **every core is human-confirmed** (the ≥55 review).
- Verify counts against `Total-Results` before reporting PRISMA numbers.

## Methodology docs (source of truth)

`Methodology/` in the OneDrive SLR dir: `SLR_Status_Update_2026-07-08.md` (§3 scope refinement —
the authoritative core/context bar) · `Stage3_Relevance_Triage_and_CrossModel_QA.md` ·
`Stage4_Snowball_Enrichment_and_Rescreening.md` · `Problem_Statement_Evidence.md` ·
`Emerging_Themes.md` (themes + synthesis-tag vocabulary).

**Phase 4/5 (the current work) — these outrank the above where they conflict:**
`Methodology/SLR_Methodology_Bootstrap.md` §3 Hard rules (library structure; the
provenance/disposition rules quoted at the top of this skill) · `Methodology/Theme_Tagging_Calibration.md`
(**§10** = the procedure as practised, **§11** = how it evolved and why the confidence gate was
abandoned) · `slr-phase4/Taxonomy_Changelog.md` (**the case law** — §-numbered rulings; check it
before arguing a slug's meaning) · `slr-phase4/Tag_Prompt_v2.13.md` (**instrument of record**) ·
`slr-phase4/Tag_Cheatsheet.md` (living arbiter reference; drifts ahead of the instrument) ·
`Methodology/Validation_Apparatus_Harvest.md` · `handoffs/` (current handoff = session entry point).
