# Pass 2 Blinded Methodology Validation (N = 100) — Status

**Checked:** 2026-11-29 · **Status: NOT RUN — no citable blinded Pass-2 κ exists.**

## 1. Finding

The blinded validation sample that the Pass 2 design specified (random N = 100, seed = 42, no
stratification, AI decision withheld until human coding is complete) was **generated but never
coded**. As a result there is **no** observed agreement (Po), Cohen's κ, 95% CI, per-category
agreement, confidence-stratified agreement, or confusion matrix to report.

| Check | Result |
|---|---|
| `slr-phase-1-2/phase2/verification/validation_blind.csv` | present, 100 rows (generated 2026-06-03) |
| `slr-phase-1-2/phase2/verification/validation_key.csv` | present, 100 AI decisions |
| `human_decision` cells filled in `validation_blind.csv` | **0 / 100** |
| Merged file (`validation_merged.csv`) or results output | none in the repo |
| AI decision distribution in key (the only side that exists) | 75 discard / 21 keep / 4 maybe |

This agrees with `Screening_Reliability_Statistics.md` §3.2 ("NOT RUN") and settles the open item
in `screening_multimodel_results.md` §6, which had recorded the status as "not confirmed complete".

**Blinding is intact.** The human coder has not seen the key's per-item AI decisions, so the
sample can still be run as designed. Only the aggregate distribution above has been looked at.

## 2. What must not be substituted for it

The Pass 2 **Trust Check** (stratified 20 keep / 20 discard / 20 maybe, unblinded) gave
Po = 86.2%, κ = 0.79, with per-category agreement of discards 100%, keeps 85% and maybes 72%
(`Knowledge Xfer/SLR_CONTEXT.md`; `Screening_Reliability_Statistics.md` §3.1). It is a **gate,
not an IRR estimate**, for two reasons:

- **Stratified:** it over-represents maybes and under-represents discards relative to the
  population, which shifts chance agreement (Pe) and so biases κ.
- **Unblinded:** the reviewer saw the AI decision and rationale, so anchoring inflates agreement.

The 0.79 must not appear in the methods chapter as the Pass 2 inter-rater reliability.

## 3. Options for the methods chapter

1. **Run it (recommended if Pass 2 reliability is to be claimed).**
   - Code all 100 rows of `validation_blind.csv` (`human_decision`, `human_confidence` and
     `human_rationale`) using the Pass 2 rubric, **with `validation_key.csv` left closed**.
   - Budget about 1–2 h, split over more than one sitting.
   - Then merge with the key on `item_key` and report: Po; Cohen's κ with a bootstrap 95% CI and
     its Landis & Koch label; per-category agreement; the full 3×3 confusion matrix (rows = human,
     columns = AI); and confidence-stratified agreement.
   - The protocol and the drop-in methods paragraph are in `verification_methodology_notes.md`.
2. **Don't run it.** Report Pass 2 reliability as a gating check only (Trust Check, with the
   §2 caveats), and say explicitly that no blinded IRR estimate was made for Pass 2.

Whichever option is chosen, the standing rule in `screening_multimodel_results.md` §7 still
applies: the two-file blinding design is not to be collapsed into one file.

## 4. Prior human decisions on the 100 sample items (checked 2026-11-29)

This search asked whether any of the 100 items already had a human code that could be reused
instead of re-coding. **The answer is no: all 100 still need blind Pass-2 coding.**

**How the search was done.** Every CSV/XLS/XLSX under the SLR folder was scanned for the 100
`item_key`s: 882 files, including `slr-phase-1-2/`, `slr-tools/`, `Working-Files/` and `Backups/`.
Zotero tags (`s*:human:*`) were checked for the same keys. Only human-decision columns were read
out. AI-decision columns were tested for presence only and their values were never printed.
`validation_key.csv` was not opened. "AI shown" below means an AI decision column was filled in
next to the human one in the same file.

### 4.1 Summary

| # | Category | Count | Usable for blind Pass-2 κ? |
|---|---|---:|---|
| 1 | Pass-2 human decision made blind | **0** | — |
| 2 | Pass-2 human decision made with the AI call visible | **1** (`M9RPA7DW`) | No |
| 3 | Pass-1 human decision only (different rubric) | **11** | No |
| 4 | No Pass-1/Pass-2 human decision | **88** (6 with later-stage calls only, 82 with nothing) | — still to code |

### 4.2 Pass 2

| item_key | Source | Human decision | Date | AI shown |
|---|---|---|---|---|
| M9RPA7DW | `slr-phase-1-2/phase2/verification/trust_check.csv` | discard | 2026-06-03 | yes |

### 4.3 Pass 1 (different rubric)

The main source for the non-SSRN items is `slr-phase-1-2/nonssrn-decisions-2026-05-25.csv`. The same
values appear in `non-ssrn.3/validation_workbook.csv/.xls`, `pass2/validation_workbook.xls` and the
Zotero `s1:human:*` tags. **Note:** despite its folder name, `pass2/validation_workbook.xls` is a
copy of the Pass-1 non-SSRN validation workbook (same columns, same values). It is not Pass-2 data.

| item_key | Human decision | Date | AI shown |
|---|---|---|---|
| 6237UYZI, 7UASJDLI, 8MXATG38, CI9BRU7M, G9QRERTM, SDIMSRMI, TI4RF68X, U3IQJ4VK, XZEHQYNZ | keep | 2026-05-25 | yes |
| MFSG8J76 | maybe | 2026-05-25 | yes |
| D2YMP782 (SSRN: `ssrn-decisions-2026-05-25.csv` / `ssrn-decisions.xlsx`; also `conflicts_ssrn-decisions-2026-05-25.csv`) | maybe | 2026-05-25 | yes |

### 4.4 Later stages (Stage 3 / re-exam core-context-discard rubric, not Pass 2)

| item_key | Source | Human decision | Date | AI shown |
|---|---|---|---|---|
| 4VM5FRXQ, EVIRWHTD, GMKAC37M | Zotero `s3:human:context` | context | 2026-07 | not recorded (tag only) |
| BAWCBT9R, GCZQTNBD, VG8PSMM7 | Zotero `s3:human:core` | core | 2026-07 | not recorded (tag only) |
| 6237UYZI, U3IQJ4VK | `slr-tools/stage3/work/review/B_core_review_70-74.xlsx` (`human_bin`) | context | 2026-07-08 | yes |
| G9QRERTM | `Working-Files/reexam_2026-11-02/review_all_2026-11-03.xlsx`; Zotero `s4:human:context` | context | 2026-11-02 | yes |

8MXATG38, MFSG8J76, U3IQJ4VK and XZEHQYNZ also carry Stage-3 human tags.

### 4.5 Sources with no matches, and gaps

- **No matches:** `phase2/human_decisions.csv`, `phase2/human_review.csv`,
  `phase2-2026-06-02/human_review.csv` and `phase2/verification/human_review_enriched.csv` contain
  none of the 100 keys.
- **Zotero:** 99 of the 100 items still exist, and **none** has an `s2:human:*` tag.
- **`Y3FIWH34` was merged into `P4P4EB2R`** (resolved 2026-11-29). `Y3FIWH34` is in the Zotero
  trash (`deleted = 1`). The surviving record `P4P4EB2R` is the published TSE version (DOI
  10.1109/TSE.2025.3572056) and carries `dc:replaces` for both `Y3FIWH34` and `AUMAQ43S`. This
  reverses the canonical choice proposed in `dedup_proposal.csv`. `P4P4EB2R` has no human tags and
  is not in the sample.
  **Coding sheet updated 2026-11-29:** in `validation_blind.csv` the row's `item_key` was changed
  from `Y3FIWH34` to `P4P4EB2R`. Only that cell changed, before any coding. `validation_key.csv` was
  not opened or edited and still carries `Y3FIWH34`. The scorer translates keys through its
  `MERGED_INTO` map on load and records `merged_from` in `validation_merged.csv`. Any write-back of
  a human Pass-2 tag goes to `P4P4EB2R`.

### 4.6 Partial exposure: decide before computing κ

- **12 items already seen at a later stage.** These are the six later-stage-only items plus
  6237UYZI, 8MXATG38, G9QRERTM, MFSG8J76, U3IQJ4VK and XZEHQYNZ. The coder handled them past
  Pass 2, so they are not fully blind.
- **`M9RPA7DW`.** Its AI Pass-2 call has been seen, in the Trust Check.

Suggested handling: code all 100, then report κ twice, on the full sample and with these items
excluded (sensitivity analysis). For `M9RPA7DW`, dropping it or replacing it with a fresh random
draw are both defensible. Record whichever choice is made here.

## 5. Decisions (Scott, 2026-11-29)

1. **Run it (option 1 of §3).** Blind coding of the existing sample started 2026-11-29.
2. **Reuse the seed = 42 sample.** No fresh draw.
3. **No 500-item cross-model sample.** This differs from the Pass-1 design of 500 random + 100
   human (see `screening_multimodel_results.md` §5). If other models are run at all, it will be
   later, with **GPT-5.5 and Gemini 3.1 Pro on the same 100 items only**. Never Gemini Flash.
4. **Keep `M9RPA7DW` in the sample.** Its exposure, and the 12 later-stage items' exposure, is
   covered by the sensitivity κ (all 13 removed, n = 87), reported alongside the full-sample κ.
5. **Report prevalence-robust coefficients next to κ.** With about 75% discard, κ is pulled down
   by its chance-agreement term (the kappa paradox). PABAK and Gwet's AC1 are reported with κ.
   κ stays the headline number for comparison with the literature.

## 6. Scoring procedure

`slr-tools/pass2_validation_score.py` (standard library only):

- **Blinding guard.** The script refuses to open `validation_key.csv` until all 100 rows of
  `validation_blind.csv` have a valid `human_decision`. It has no override.
- **Statistics, full and sensitivity samples:**
  - Po, Cohen's κ (Landis & Koch label), PABAK and Gwet's AC1, each with a percentile-bootstrap
    95% CI (10,000 resamples, seed 20261129).
  - Marginals, 3×3 confusion matrix (rows = human), per-category specific and conditional
    agreement, confidence-stratified agreement (human and AI), a retain-vs-discard collapse, and
    the list of disagreements.
- **Extra raters.** `--rater NAME=PATH` adds a rater (e.g. GPT-5.5, Gemini 3.1 Pro) and computes
  every human–rater and rater–rater pair. A missing key is a hard error. Keys not in the sample
  (hallucinations) are ignored with a warning.
- **Outputs:** `validation_merged.csv` and `validation_report.md` in `phase2/verification/`.
- **Verification.** Tested on synthetic data, where κ, AC1 and PABAK (Brennan–Prediger) matched
  scikit-learn and irrCAC exactly on the full and sensitivity samples. Run on the real, uncoded
  file, the guard stopped before opening the key.
