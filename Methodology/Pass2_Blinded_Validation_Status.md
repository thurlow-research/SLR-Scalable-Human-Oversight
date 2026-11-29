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
