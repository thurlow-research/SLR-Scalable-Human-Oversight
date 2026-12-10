# Discrepancy report

Generated 2026-09-04 from `extraction/*.json`. Every entry was found by reading the full text against the paper's own abstract, its body, and any existing Zotero note on the item.

**140 discrepancies across 30 of 38 extracted items.** High 66 · medium 49 · low 25.

## What kinds of problem turned up

| Pattern | Count |
|---|---|
| `cited_figures_not_own_results` | 11 |
| `internal_inconsistency` | 5 |
| `prepopulated_field_empty` | 5 |
| `venue_status` | 4 |
| `arithmetic_internal` | 3 |
| `vendor_affiliation_note` | 3 |
| `note_verified` | 3 |
| `no_limitations_section` | 2 |
| `attribution_not_authorship` | 2 |
| `qualifies_zotero_note` | 2 |
| `abstract_vs_body` | 2 |
| `unquantified_claim` | 2 |
| `missing_baseline` | 2 |
| `denominator_shift` | 2 |
| `scope_qualifies_headline` | 1 |
| `sample_size_qualifies_claim` | 1 |
| `arithmetic_unreconcilable` | 1 |
| `record_metadata_anomaly` | 1 |
| `contribution_type_tension` | 1 |
| `unsupported_figures` | 1 |
| `unreported_denominator` | 1 |
| `figure_varies_by_study` | 1 |
| `sample_short_of_target` | 1 |
| `baseline_changes_headline` | 1 |
| `title_vs_sample` | 1 |
| `significance_scope_note` | 1 |
| `no_original_data` | 1 |
| `self_declared_evidence_limit` | 1 |
| `vendor_reported_figure` | 1 |
| `denominator_small_for_headline` | 1 |
| `headline_scope_vs_evidence` | 1 |
| `untested_claim` | 1 |
| `instrument_validity_caveat` | 1 |
| `speculative_mechanism` | 1 |
| `unit_inconsistency` | 1 |
| `contradicts_zotero_note` | 1 |
| `non_refereed_self_published` | 1 |
| `self_citation_evidence_base` | 1 |
| `evidence_base_very_small` | 1 |
| `task_design_confounds_finding` | 1 |
| `framework_untested_in_target_domain` | 1 |
| `domain_scope_mismatch` | 1 |
| `partial_success_rate` | 1 |
| `very_small_benchmark` | 1 |
| `headline_metric_contradicts_preferred_metric` | 1 |
| `metric_artifact` | 1 |
| `ground_truth_validity` | 1 |
| `evaluator_generator_coupling` | 1 |
| `unevidenced_compliance_claim` | 1 |
| `litigation_facts_are_allegations` | 1 |
| `record_date_mismatch` | 1 |
| `denominator_cascade` | 1 |
| `workflow_approval_vs_perceived_accuracy` | 1 |
| `benchmark_to_enterprise_collapse` | 1 |
| `self_reported_not_experimental` | 1 |
| `vendor_evaluates_own_system` | 1 |
| `self_validated_instrument` | 1 |
| `unfilled_placeholders_in_published_text` | 1 |
| `overfitting_signal_vs_claimed_performance` | 1 |
| `sample_size_not_reported` | 1 |
| `self_acknowledged_evaluation_bias` | 1 |
| `unsupported_variance_claim` | 1 |
| `benchmark_integrity` | 1 |
| `selection_effect_in_headline_rate` | 1 |
| `cost_figure_denominators_differ` | 1 |
| `validation_gate_tradeoff` | 1 |
| `cve_status_provisional` | 1 |
| `headline_is_detector_output_not_ground_truth` | 1 |
| `category_rate_self_acknowledged_confound` | 1 |
| `category_differences_not_significant` | 1 |
| `validation_coverage` | 1 |
| `prototype_claimed_without_measurement` | 1 |
| `unquantified_supporting_claims` | 1 |
| `title_claim_vs_where_human_effort_moved` | 1 |
| `results_only_in_figure_no_statistics` | 1 |
| `single_toy_domain` | 1 |
| `model_scope_narrow` | 1 |
| `constraint_set_authored_by_evaluators` | 1 |
| `pooled_rate_hides_extreme_heterogeneity` | 1 |
| `headline_auc_is_best_split` | 1 |
| `recall_reported_precision_omitted` | 1 |
| `unsupported_rhetoric` | 1 |
| `dataset_reconciliation` | 1 |
| `abstract_overstates_comparison` | 1 |
| `recorded_metrics_never_reported` | 1 |
| `self_evaluation_n_of_one` | 1 |
| `conclusion_overclaim` | 1 |
| `task_may_not_discriminate` | 1 |
| `abstract_omits_regressions` | 1 |
| `explanation_induced_automation_bias` | 1 |
| `cost_of_explanation_not_in_abstract` | 1 |
| `participant_composition` | 1 |
| `relative_vs_absolute` | 1 |
| `ground_truth_undefined` | 1 |
| `self_acknowledged_overestimation_risk` | 1 |
| `evidence_transferred_across_domains` | 1 |
| `note_slightly_incomplete` | 1 |
| `non_systematic_method` | 1 |
| `anecdotal_evidence_flagged` | 1 |
| `headline_confounded_with_org_change` | 1 |
| `uncontrolled_before_after` | 1 |
| `no_denominators_anywhere` | 1 |
| `thin_anonymisation` | 1 |
| `composition_qualifies_headline` | 1 |
| `survival_rate_direction_of_bias` | 1 |
| `static_analysis_construct` | 1 |

## The three categories you asked for

- **Abstract disagrees with the body** — 20 entries
- **Disagrees with an existing Zotero dissertation-input note** — 7 entries
- **A comparison baseline changes how the headline number reads** — 13 entries

Everything else is recorded below under its own heading: cited figures misattributable to the citing paper, unreported denominators, unstated limitations, and vendor or self-evaluation conflicts.

---

## 59KP8GTP — Gao et al. (2026) — On Autopilot? An Empirical Study of Human–AI Teaming and Review Practices in Open Source

### [HIGH] Share of non-owner Human+AI PRs merged without explicit review
*Pattern:* `abstract_vs_body`  
**Abstract/headline:** "approximately 80% merged without any explicit review" (Abstract, p.777)  
**Body:** Table 2, Human+AI-Out Merged: # Entries 13,618, # No Human 11,817 = 86.8% (p.780)  
**Why it matters:** The 79.0% quoted in RQ3 is for ALL Human+AI merged PRs (15,219/19,263 = 79.01%), not non-owners. The abstract's ~80% appears to borrow the all-PR figure while attaching it to the non-owner claim.

### [HIGH] 67.5% non-owner share of AI-co-authored PRs
*Pattern:* `missing_baseline`  
**Body:** RQ1 Summary gives the human comparator: "(67.5% vs 61.0%)" (p.779)  
**Why it matters:** Cited alone the 67.5% reads as striking; against the 61.0% human baseline the gap is 6.5 points.

### [HIGH] 86.9% of projects lack AI-agent guidelines
*Pattern:* `denominator_shift`  
**Body:** Derived from RQ2 "13.1% (19/145)" — denominator is 145 sampled repositories (p.779)  
**Why it matters:** Not the 2,253 repositories in the collected dataset. The Introduction states the 86.9% without naming the sampled denominator.

### [HIGH] Non-owner no-review share
*Pattern:* `contradicts_zotero_note`  
**Zotero note(s):** BMQV9HEP, F4U7FUXZ  
**Why it matters:** dissertation-input note BMQV9HEP reads "about 80% of those merge with zero review", attaching the abstract's ~80% to the 67.5% non-owner subset. Table 2 gives 86.8% for that subset. Problem-statement anchor note F4U7FUXZ repeats the same ~80%. Both UNDERSTATE the actual non-owner figure by ~7 points.

### [MEDIUM] 67.5%
*Pattern:* `unit_inconsistency`  
**Abstract/headline:** "over 67.5% of AI-co-authored PRs originate from contributors without prior code ownership" (PRs)  
**Body:** RQ1: "the majority of users (67.5%) initiating AI-assisted PRs possess no prior code ownership" (users)  
**Why it matters:** Same figure described as a share of PRs and a share of users. Table 2 settles it as PRs: (13,618+2,435)/23,765 = 67.55%. The RQ1 body's 'users' is the error.

### [MEDIUM] RQ2 guideline-artefact proportions
*Pattern:* `arithmetic_internal`  
**Body:** "CONTRIBUTING files (13/21, 62.5%)" and "PR templates (5/21, 32.8%)" (p.779)  
**Why it matters:** 13/21 = 61.9%, not 62.5%. 5/21 = 23.8%, not 32.8%. Both printed percentages disagree with their own stated fractions; the second is off by 9 points.

### [LOW] 61.0% human-only non-owner baseline
*Pattern:* `arithmetic_internal`  
**Body:** Table 2 Human-only: (80,396+22,130)/169,250 = 60.6%  
**Why it matters:** Paper reports 61.0%. Recomputation from its own Table 2 gives 60.6%. Possibly a different denominator (the 174,567 pre-exclusion figure) but not reconcilable as printed.

---

## 5VTAJISY — Takerngsaksiri et al. (2025) — Human-In-the-loop software development agents

### [HIGH] Online success rates: 82% plan approval, 25% raised PR, 59% merged PR
*Pattern:* `denominator_cascade`  
**Body:** S I RQ2: 663 issues -> 527 plans generated -> 433 approved (82% of 527) -> PRs raised for 95 of 376 code-generated issues (25%) -> 56 merged (59% of 95).  
**Why it matters:** Each headline rate has a different and shrinking denominator. End to end, 56 of the original 663 issues reached a merged PR -- 8.4%. None of the three quoted rates conveys this. Note also that 433 plans were approved but only 376 issues reached code generation, so 57 approved plans dropped out unexplained, and the 25% PR rate is computed against 376 rather than against 433 or 663. Cite 8.4% end-to-end, or cite each rate with its own denominator stated.

### [HIGH] 82% plan approval rate (RQ2) versus 41% agreeing plans aligned accurately (RQ3)
*Pattern:* `workflow_approval_vs_perceived_accuracy`  
**Body:** RQ2: "practitioners approved the generated plans for 433 out of 527 plan-generated issues, achieving a plan approval rate of 82%". RQ3: "41% of participants agreed that the generated plan by HULA aligned accurately with the issue description".  
**Why it matters:** Practitioners approved 82% of plans in the workflow but, surveyed, fewer than half agreed the plans accurately matched the issue. Approval-in-workflow and judged-accuracy diverge by roughly 40 points in the same deployment. Directly relevant to whether an in-workflow approval click evidences meaningful review. The paper reports both without reconciling them.

### [HIGH] Planner recall 86% (SWE-bench) vs 30% (Atlassian internal); coding similarity 45% vs 30%
*Pattern:* `benchmark_to_enterprise_collapse`  
**Body:** S I RQ1  
**Why it matters:** Performance falls by nearly two-thirds on planner recall when moving from the public benchmark to real enterprise issues. This is arguably the paper's most transferable finding and it cuts against benchmark-based claims generally, but the abstract does not mention it. The authors attribute the drop to shorter internal issue descriptions rather than testing alternative explanations.

### [HIGH] "Atlassian software engineers perceive that HULA can minimize the overall development time and effort"
*Pattern:* `self_reported_not_experimental`  
**Body:** Abstract; RQ3 is a satisfaction survey with no control condition, no time measurement, and no baseline comparison.  
**Zotero note(s):** dissertation-input (medium/practice, batch sweep 2026-08-16), Tag review - Set B, 2026-08-29  
**Why it matters:** The time-and-effort claim is perception, not measurement -- no development time was recorded with or without HULA. Confirms the existing dissertation-input note ('engineers report reduced dev time, but evidence is self-reported, not experimentally validated'). The Zotero tag-review note further records that the survey was rejected as survey-input because the instrument exists to validate the authors' own tool, with Likert items written under a heading the authors chose ('The performance of HULA').

### [MEDIUM] All online and survey results
*Pattern:* `vendor_evaluates_own_system`  
**Body:** Seven of ten authors are Atlassian employees; the deployment, the issue population and the survey respondents are all internal to Atlassian.  
**Why it matters:** The paper declares the collaboration and includes a disclaimer, so this is disclosed rather than hidden. Recorded because the survey population are colleagues of the authors evaluating an internal tool their employer built, with a 75% response rate among users who had already completed the workflow at least once -- a sample that excludes anyone who abandoned HULA before completing it.

### [MEDIUM] LLM-as-a-Judge code similarity scores (45% / 30%)
*Pattern:* `self_validated_instrument`  
**Body:** S VIII: validated against human scores on 203 JIRA issues, "a high correlation coefficient of 0.7"  
**Why it matters:** The similarity metric is itself LLM-produced. The 0.7 correlation is offered as validation, but the correlation type is not stated (Pearson/Spearman), nor is the number of human raters, their agreement with each other, or whether they were blind to the LLM score. A 0.7 correlation also leaves roughly half the variance unexplained.

---

## 6DXZGHD9 — Al-Hashimi (2026) — A generative AI cybersecurity risks mitigation model for code generation: using ANN-ISM hybrid approach

### [HIGH] Kendall's W, Fleiss' Kappa, CVR range, S-CVI/Ave -- the entire expert-panel reliability evidence
*Pattern:* `unfilled_placeholders_in_published_text`  
**Body:** 'Survey/panel reliability' subsection, verbatim: "The value of Kendall's W (0.__) indicated substantial agreement, while Fleiss' Kappa (k = 0.__) confirmed consistency in expert evaluations beyond chance levels... The CVR values ranged from __ to __, and the overall S-CVI/Ave was __, suggesting a strong level of expert consensus. This multi-measure approach establishes that the expert input used for model development was reliable and valid."  
**Zotero note(s):** Tag review - Set B, 2026-08-29  
**Why it matters:** Four reliability statistics are named and interpreted -- 'substantial agreement', 'strong level of expert consensus', 'reliable and valid' -- while every value remains an unfilled template placeholder in the published Scientific Reports article. The reliability conclusion is therefore asserted with no reported evidence whatsoever. This directly qualifies the Zotero tag-review note, which cites 'Kendall's W, Fleiss' k and content validity' as evidence supporting the expert-validated facet: those statistics are named but never reported. The expert-validated Evaluation basis should be read with this in mind.

### [HIGH] ANN RMSE 0.902 (test) vs 0.329 (training); accuracy reported as 0.92
*Pattern:* `overfitting_signal_vs_claimed_performance`  
**Body:** "results presented an average RMSE of 0.902 for the model testing set and 0.329 for its training set"; separately "The ANN achieved a mean accuracy of 0.92 (+/- 0.03)... AUC of 0.93"  
**Why it matters:** Test RMSE is 2.7x training RMSE, the classic signature of overfitting -- and this despite the paper stating the 70/30 split and tenfold cross-validation were used 'to avoid over-fitting'. The paper does not comment on the gap. Note also that RMSE is a regression error metric while accuracy/precision/recall/AUC are classification metrics; the two sets are reported in different sections without reconciliation, so it is unclear whether they describe the same model and the same test set.

### [HIGH] Questionnaire survey respondent count; MLR final source count
*Pattern:* `sample_size_not_reported`  
**Body:** Phase 2 methodology states only "Fig. 3 presents descriptive statistics of the respondents of the questionnaire"; Phase 1 states "The PRISMA Flowchart of the final sample size is shown in Fig. 2."  
**Why it matters:** Neither the survey N nor the MLR final N appears anywhere in the prose -- both are relegated to figures. For a paper whose risk taxonomy (CR1-CR14) is derived from these two phases, the sample sizes underpinning the taxonomy cannot be read from the text. Sample size field records this gap rather than guessing.

### [HIGH] Case study validation
*Pattern:* `self_acknowledged_evaluation_bias`  
**Body:** Limitations: "The feedback collected from the internally company team may have some bias because the team members might have an interest in serving as a fair representative or may not be able to reveal all aspects."  
**Why it matters:** The framework's real-world validation is a single short pilot at one company, evaluated by that company's own team, which the author acknowledges may be biased and recommends supplementing with outside review. The abstract's claim that 'the framework efficiently handles the primary cybersecurity challenges' rests entirely on this.

### [MEDIUM] "CR1, CR12, and CR14 accounted for nearly 80% of the predictive variance"
*Pattern:* `unsupported_variance_claim`  
**Body:** Results and analysis, referring to Fig. 7 normalized importance  
**Why it matters:** Normalized importance in a neural-network sensitivity analysis is not variance explained; the two are different quantities. The 80% figure is read off an importance plot and described as predictive variance without a stated computation. Transcribe the claim, not the interpretation.

---

## 74GE3TF7 — Minh et al. (2026) — Early-Stage Prediction of Review Effort in AI-Generated Pull Requests

### [HIGH] Overall ghosting rate
*Pattern:* `internal_inconsistency`  
**Body:** S2.1 Label Audit: "We analyzed 2,364 PRs with human feedback: overall ghosting rate is 3.8%." S3.2 repeats "yielding an overall ghosting rate of 3.8%". But the Finding 2 callout box states: "agents are perfect at discrete tasks (28% instant merges) but fragile in iterative loops (10% ghosting)."  
**Why it matters:** 10% is Codex's ghosting rate from Table 2, not the overall rate. The paper's own headline callout box misstates its central figure by a factor of 2.6. The correct overall figure is 3.8% of PRs that were rejected AND received human feedback -- itself a narrow subset, since the denominator is 2,364 not 33,707. Cite 3.8% with the conditioning stated, and never the 10% as a general rate.

### [HIGH] 28.3% of agent PRs merge instantly
*Pattern:* `pooled_rate_hides_extreme_heterogeneity`  
**Body:** Table 2 Instant %: Codex 42.9, Claude 3.5 2.9, Devin 1.0, GitHub Copilot 0.1  
**Why it matters:** The instant-merge rate ranges from 42.9% to 0.1% across the four agents -- a 429-fold spread -- and Codex alone supplies 21,799 of 32,166 PRs in Table 2, so the pooled 28.3% is essentially Codex's behaviour. It is not a property of 'AI agents'. The same applies to ghosting (10.0% Codex vs 0.9% Devin). Any claim about agent behaviour from this paper must be stated per agent.

### [HIGH] AUC 0.96
*Pattern:* `headline_auc_is_best_split`  
**Abstract/headline:** "our model identifies the 'expensive tail' of contributions with AUC 0.96"  
**Body:** Table 3: LightGBM Temporal split 0.9571; LightGBM Repo-Disjoint 0.8345. Size-Only alone reaches 0.9330 on the temporal split.  
**Why it matters:** Two issues. First, 0.96 is the chronological-split figure; the repo-disjoint split, which tests whether the model transfers to unseen repositories -- the actual deployment condition -- gives 0.83. Second, a size-only baseline reaches 0.9330 on the same temporal split, so the 35-feature model adds roughly 0.024 AUC over simply counting lines changed. The paper notes size-only collapses to 0.65 repo-disjoint, which is the stronger argument, but the abstract's 0.96 overstates both generalisation and incremental value.

### [HIGH] "At a 20% review budget, this approach captures 69% of the high-effort PRs"
*Pattern:* `recall_reported_precision_omitted`  
**Body:** Table 5 Precision@20% for the full model within size quartiles: Small 0.035, Medium 0.144, Large 0.504.  
**Why it matters:** 69% is RECALL at a 20% budget. The corresponding precision is not stated in the abstract, and Table 5 shows it is very low in the smaller size quartiles -- in the small-PR quartile only 3.5% of the flagged PRs are actually high-cost. Note also that 'High Cost' is defined as the top 20% by effort score, so the target prevalence is 20% by construction. A reviewer operating this gate on small PRs would be triaging almost entirely false positives.

### [MEDIUM] "agents are perfect at discrete tasks"
*Pattern:* `unsupported_rhetoric`  
**Body:** Finding 2 callout box, S3.2  
**Why it matters:** 28.3% of PRs merging instantly does not establish that agents are 'perfect' at discrete tasks -- it says nothing about the other 71.7%, nor about the correctness of the instantly-merged code, which by definition received no review. Given the corpus theme, note the inverse reading: 28.3% of agent PRs merged with no human review interaction at all.

### [LOW] Total PRs
*Pattern:* `dataset_reconciliation`  
**Body:** S2 states 33,707 agent-authored PRs; Table 2 per-agent totals sum to 32,166 (21,799 + 523 + 4,827 + 5,017).  
**Why it matters:** 1,541 PRs (4.6%) are unaccounted for in the per-agent breakdown, with no 'other' row and no explanation. Minor, but it means per-agent percentages and the pooled rates are computed over slightly different populations.

---

## 7SH86C2W — Lipsanen et al. (2026) — Shift-up: a framework for software engineering guardrails in AI-native software development -- initial findings

### [HIGH] Three-way comparison
*Pattern:* `abstract_overstates_comparison`  
**Abstract/headline:** "Preliminary findings from our exploratory evaluation compare unstructured vibe coding, structured prompt engineering, and the Shift-Up approach in the development of a web application."  
**Body:** S5.1: "Due to these reasons, this approach was left on the prototyping level and out of the larger comparison."  
**Why it matters:** The unstructured arm was abandoned at prototype stage and excluded from the main comparison, so the evaluation is effectively two-way (structured prompt engineering vs Shift-Up), not three-way as the abstract states. Table 1 still lists three columns, which obscures the exclusion.

### [HIGH] Implementation time and all quantitative outcomes
*Pattern:* `recorded_metrics_never_reported`  
**Body:** S5 Data collection: "Quantitative metrics such as implementation time were recorded for all approaches." No time figures, counts or measurements appear anywhere in the paper.  
**Why it matters:** The paper claims Shift-Up has 'slower development speed' and 'higher workload in upfront investment' -- both quantitative claims -- while the implementation times that were explicitly recorded are never reported. The speed/workload tradeoff, which is the paper's central finding, rests entirely on the authors' qualitative self-assessment in Table 1.

### [HIGH] All comparative findings
*Pattern:* `self_evaluation_n_of_one`  
**Body:** S5: "The authors worked as human developers, one author working through a single approach"; analysis was inductive coding in which "authors... analyzed, and categorized their own prompts" with cross-validation between authors.  
**Why it matters:** Each arm has a single developer who is an author of the framework being evaluated, with no blinding and no independent participants. The developer running the Shift-Up arm knew the hypothesis. Self-reported journals and self-coded prompts are the evidence base. This is appropriately labelled exploratory by the authors but cannot support comparative claims.

### [HIGH] "the framework proves that future autonomous AI-native systems must remain grounded in established software engineering design knowledge"
*Pattern:* `conclusion_overclaim`  
**Body:** S7 Discussion and conclusion  
**Why it matters:** 'Proves' is unsupportable from a single exploratory project with one developer per arm, no quantitative results, and a partially answered RQ2. The abstract is more measured ('findings indicate', 'suggest'); the conclusion is not. Cite the abstract's phrasing, not the conclusion's.

### [MEDIUM] Agent drift reduction (RQ2)
*Pattern:* `task_may_not_discriminate`  
**Body:** S6: the evaluation "was intentionally limited to a small project in a relatively common application domain. This likely made the project more feasible with a vibe coding approach, but this commonality could be a reason for preventing" [drift from appearing]  
**Why it matters:** The authors identify that an online snack-bar app is common enough in training data that the baseline approach may succeed without guardrails, so the study may lack the difficulty needed to detect the effect it set out to measure. This is a candid and important self-limitation.

### [LOW] Contribution type and Evaluation basis
*Pattern:* `prepopulated_field_empty`  
**Why it matters:** Both prepopulate blank -- no design-only, lit-review, method-* or evaluated-* cal:human facet on this item. On reading, the nearest Codebook values are Contribution type = Design-only framework (a DSR artifact with only exploratory demonstration) and Evaluation basis = Synthetic or None. Flagged as a tag-coverage gap; values not written since the derivation is authoritative per protocol.

---

## 7V7SRG43 — Tang et al. (2024) — CodeAgent: autonomous communicative agents for code review

### [HIGH] Vulnerability detection improvement
*Pattern:* `relative_vs_absolute`  
**Body:** S1 states both "achieving a 41% increase in hit rate for detecting vulnerabilities" and, one paragraph later, "CodeAgent outperforms GPT-4 and CodeBERT by 3 to 7 percentage points in terms of the number of vulnerabilities detected."  
**Why it matters:** The headline 41% is a RELATIVE increase in hit rate; the absolute gap is 3-7 percentage points. Both appear on the same page describing the same result. A 41% relative gain on a small base is a much weaker claim than it reads. Cite the percentage-point figure, or state the baseline hit rate alongside the 41%.

### [HIGH] Vulnerability set overlaps
*Pattern:* `internal_inconsistency`  
**Body:** S4.1: CodeBERT confirmed 212, GPT-3.5 confirmed 317. "the intersections of vulnerabilities confirmed by CodeBERT, GPT-3.5, and GPT-4.0 with CodeAgent are 212, 317, and 334". Figure 4 shows disjoint Venn regions labelled 32, 10, 73, 75, 89, 11.  
**Why it matters:** If CodeBERT's intersection with CodeAgent is 212 and CodeBERT confirmed exactly 212, then CodeBERT's findings are a strict subset of CodeAgent's -- CodeAgent missed nothing CodeBERT found. The same holds for GPT-3.5 (317 of 317). Perfect containment for two independent detectors is implausible, and it contradicts Figure 4, which shows non-empty regions outside CodeAgent. The overlap figures and the Venn diagram cannot both be correct.

### [HIGH] "confirmed vulnerabilities" (449 / 345 / 317 / 212) and Hit Rate
*Pattern:* `ground_truth_undefined`  
**Body:** S3.2 defines Hit Rate as "the rate of confirmed vulnerability issues out of the found issues" but the paper does not state who confirms, by what procedure, or against what oracle.  
**Why it matters:** Every vulnerability-detection number depends on an unspecified confirmation step. Without a stated ground-truth procedure or inter-rater agreement, the counts and the hit rate are not interpretable, and the possibility that the authors' own system participated in confirmation cannot be excluded from the text.

### [HIGH] All performance claims
*Pattern:* `self_acknowledged_overestimation_risk`  
**Body:** Limitations: "the baseline test used in the study might be insufficient... This could result in an overestimation of the system's capabilities and an underestimation of its limitations."  
**Why it matters:** The authors state directly that their evaluation may overestimate the system. Unusually candid and worth carrying with any citation of the 41%, 14% or 30% figures. No statistical testing is reported anywhere in the paper, so none of the comparative claims has a significance test or confidence interval.

### [MEDIUM] Contribution type and Evaluation basis
*Pattern:* `prepopulated_field_empty`  
**Why it matters:** Both prepopulate blank -- no design-only, lit-review, method-* or evaluated-* cal:human facet on this item. On reading, the nearest Codebook values are Contribution type = Empirical and Evaluation basis = Benchmark. Flagged as a tag-coverage gap; values not written since the derivation is authoritative per protocol.

---

## 399HN438 — Dutta et al. (2025) — Turbocharging pull request reviews: exploring generative AI for code review

### [HIGH] Agent roster
*Pattern:* `internal_inconsistency`  
**Body:** S6.2 Model Components lists six agents: Code Review, Bug Report, Code Smell, Code Optimization, Security Vulnerability Detection, and Style and Convention Enforcement. S7.1 Quantitative Results reports on: Code Review, Bug Report, Code Smell, Code Optimization, Documentation Enhancement, and Security Vulnerability Detection.  
**Why it matters:** A 'Documentation Enhancement Agent' is scored at 85% in the results but is never defined in the architecture; the 'Style and Convention Enforcement Agent' is defined but never evaluated. The results section does not correspond to the system described.

### [HIGH] All S7.1 accuracy figures (92%, 95%, 88%, 90%, 20%, 85%, 87%, 80%, 75%)
*Pattern:* `unsupported_figures`  
**Body:** S7 is titled 'Preliminary Results and Analysis'; S5.2 describes only data collection and preprocessing.  
**Why it matters:** No evaluation protocol is described anywhere: no held-out test set, no train/test split, no ground-truth annotation procedure, no baseline measurement method, and no statistical testing. The percentages are asserted rather than derived. Table 1 compares against Transformer/T5/CodeT5 without stating the benchmark or dataset used. These numbers should not be cited as measured performance.

### [HIGH] Developer satisfaction and adoption rates (80% found refactorings useful; 75% of suggestions implemented)
*Pattern:* `unreported_denominator`  
**Body:** S7.2: "Developer surveys revealed high satisfaction with the AI-generated feedback"  
**Why it matters:** No survey population, sample size, instrument, or recruitment is reported. The 80% and 75% adoption figures have no stated denominator.

### [MEDIUM] Threats to validity
*Pattern:* `no_limitations_section`  
**Why it matters:** The paper states no limitations at all. Recorded as 'None stated' per protocol. Given the absence of an evaluation protocol, the lack of any stated threat to validity is itself notable for appraisal.

---

## 5RLPIA3K — Swidey (2026) — Adversarial verification as reference architecture for EU AI act article 14 compliance in employment AI

### [HIGH] Vendor white paper with patent interest; no evaluation of any kind
*Pattern:* `note_verified`  
**Body:** Title page: 'A Technical White Paper', 'Thirty Seven Inc.', 'Author: Eric Swidey, Founder & CEO', 'Patent References: USPTO 63/916,064 (November 12, 2025), USPTO 63/931,683 (December 5, 2025)'. No results, methods, evaluation, or data section exists anywhere in the 10 pages.  
**Zotero note(s):** Conflict of interest - vendor white paper with patent interest  
**Why it matters:** The existing Zotero conflict-of-interest note is CONFIRMED in every particular against the full text: commercial white paper not independent research, author is Founder & CEO of the selling company, both patent numbers and dates correct, single author, and no study, measurement, comparison or deployment data appears. The note's usage guidance -- cite the mechanisms as an industry proposal, never the claims -- is the correct handling.

### [HIGH] "a reference architecture that satisfies Article 14 requirements"
*Pattern:* `unevidenced_compliance_claim`  
**Body:** S1 Executive Summary asserts satisfaction of Article 14; S5 provides a requirement-to-feature mapping table.  
**Why it matters:** The Article 14 mapping is an assertion by the vendor, not a legal determination, a conformity assessment, a notified-body opinion, or an empirical demonstration. No regulator, auditor, or independent party has evaluated the claim, and the document does not say otherwise. Claims that VARI satisfies Article 14, reduces bias, or prevents rubber-stamping are all in this category.

### [HIGH] Mobley v. Workday: 1:00 AM rejections, rejections within minutes, 100% rejection rate across 100+ applications
*Pattern:* `litigation_facts_are_allegations`  
**Body:** S3.2: "The plaintiffs presented evidence that Workday's AI system operated autonomously"; S3.1: "alleging that Workday's AI-powered hiring platform discriminated"; "The class was certified on May 16, 2025."  
**Why it matters:** These are plaintiff allegations in an ongoing class action, not adjudicated findings. Class certification is a procedural ruling on whether the case may proceed as a class, not a finding of liability. The document itself concedes 'Workday's defense will likely argue' the point. If the 1:00 AM detail is used as evidence of oversight collapse, it must be attributed as an allegation and sourced to the case record rather than to this white paper.

### [MEDIUM] Publication date
*Pattern:* `record_date_mismatch`  
**Body:** Document header and footer read 'December 2025'; the later of the two patent filings is dated 5 December 2025. Zotero records the item date as 2026-01-16 with itemType journalArticle.  
**Why it matters:** The Zotero date is roughly a month later than the document's own date, likely the SSRN posting date rather than authorship date. Item type journalArticle is also inaccurate for a self-published vendor white paper; prepopulate maps it to 'Working paper (SSRN/OSF)' because no publication title is recorded, which is the closest available and reasonable value. The Zotero note records 'SSRN downloads: 21'.

### [LOW] Contribution type and Evaluation basis
*Pattern:* `prepopulated_field_empty`  
**Why it matters:** Both prepopulate blank because this item carries no design-only, lit-review, method-* or evaluated-* cal:human facet. On reading, the nearest Codebook values are Contribution type = Design-only framework (or Position or vision) and Evaluation basis = None. Flagged as a tag-coverage gap; values not written, since the derivation is authoritative per protocol.

---

## 6NTZ85CW — David & Gervais (2025) — Multi-agent penetration testing AI for the web

### [HIGH] "up to 40% of AI-generated code contains vulnerabilities"
*Pattern:* `cited_figures_not_own_results`  
**Body:** Abstract, cited to [21]  
**Why it matters:** This is the framing statistic for the paper's entire motivation and is the most quotable number in it, but it is second-hand and hedged ('up to'). MAPTA measures nothing about AI-generated code -- its targets are XBOW CTF challenges and mature open-source projects, none of which are characterised as AI-generated. Do not cite this paper for the 40% claim, and note the paper provides no evidence linking its own findings to AI-authored code.

### [HIGH] 76.9% success on the 104-challenge XBOW benchmark
*Pattern:* `benchmark_integrity`  
**Body:** S1.1: the authors contribute "fixes for 43 out of 104 outdated XBOW Benchmark Docker images to enable reproducibility"  
**Why it matters:** 41% of the benchmark's container images were outdated and required repair by the authors before evaluation. The paper does not report whether success rates differ between repaired and unmodified challenges, nor whether the repairs altered challenge difficulty. The 76.9% is therefore measured partly against an environment the evaluating team reconstructed.

### [HIGH] Early-stopping thresholds derived from success-cost correlation
*Pattern:* `selection_effect_in_headline_rate`  
**Body:** "median cost of $0.073 for successful attempts versus $0.357 for failures"; correlations tools r = -0.661, cost -0.606, tokens -0.587, time -0.557  
**Why it matters:** The negative correlation between success and resource use is close to definitional for agentic runs -- a run terminates when it succeeds, so successful runs are necessarily shorter and cheaper. Reading it as 'resource efficiency predicts success' inverts the causality. The early-stopping rule may still be operationally useful, but the correlations are not evidence that cheap runs are more capable.

### [MEDIUM] Median cost per challenge
*Pattern:* `cost_figure_denominators_differ`  
**Abstract/headline:** "median cost of $0.073 for successful attempts versus $0.357 for failures"  
**Body:** S1.1: "$21.38 total) with a median cost of $0.117 per challenge"  
**Why it matters:** Three medians appear for related quantities -- $0.073 (successes), $0.357 (failures), $0.117 (all challenges) -- plus $3.67 average for real-world assessments. Not contradictory, but a reader quoting 'median cost $0.073' is quoting the best-case subset. The $3.67 real-world figure is 50x the benchmark median and is the relevant number for practical deployment cost.

### [MEDIUM] 19 vulnerabilities found in 10 open-source applications
*Pattern:* `validation_gate_tradeoff`  
**Body:** S2.3: the Validation agent design "could also potentially result in false negatives, where theoretical findings are valid and could materialize under a different state space"  
**Why it matters:** The 19-vulnerability count is a post-validation figure -- findings that failed concrete PoC execution were discarded. The authors are candid that this suppresses genuine vulnerabilities that would only manifest in other states. The count is therefore a lower bound conditioned on the validation gate, not a complete finding set, and is not comparable to scanner counts that report unvalidated candidates.

### [LOW] 10 pending CVE assignments; 14 high or critical severity
*Pattern:* `cve_status_provisional`  
**Body:** Abstract: "10 findings are under CVE review"; S1.1: "10 pending CVE assignments"  
**Why it matters:** CVE assignment was pending at publication, so neither the count nor the severity ratings had been externally confirmed at the time of writing. Severity classification appears to be the authors' own. Re-check current CVE status before citing these as confirmed vulnerabilities.

---

## 6ZC3H7AF — Liu et al. (2026) — Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale

### [HIGH] 26.1% of skills contain at least one vulnerability
*Pattern:* `headline_is_detector_output_not_ground_truth`  
**Body:** Detection performance: "86.7% precision and 82.5% recall on a 200-skill validation set"; replication variance "10-15% total variance under replication"  
**Zotero note(s):** Theme anchor: AI-tooling supply chain  
**Why it matters:** The 26.1% is the output of an imperfect, partly non-deterministic detector, not a verified count. At 86.7% precision roughly one in seven flagged skills is a false positive; at 82.5% recall some are missed. The authors' own stated 10-15% replication variance means a re-run could plausibly report anywhere from roughly 22% to 30%. Cite 26.1% as a detector-estimated prevalence with those bounds, never as a measured proportion. The existing Zotero theme-anchor note states the 26.1% without this caveat.

### [HIGH] 67.4% vulnerability rate for Security/Red-team skills
*Pattern:* `category_rate_self_acknowledged_confound`  
**Body:** S1: "though this conflates legitimate security tool functionality with actual vulnerabilities"; Internal Validity: "False positives arise from legitimate uses of flagged patterns (e.g., security skills accessing credentials)"  
**Why it matters:** The highest and most alarming category rate is one the authors say is contaminated by design -- a penetration-testing skill legitimately reads credentials and executes shell commands. This is the single most quotable figure in the paper and the least defensible. Do not cite 67.4% as a vulnerability rate.

### [HIGH] Per-category vulnerability rates
*Pattern:* `category_differences_not_significant`  
**Body:** Statistical Conclusion Validity: "Per-category detection metrics have wide confidence intervals (+/-10-14%) due to small sample sizes (n=28-45 per category), meaning differences between categories are not statistically significant at alpha = 0.05."  
**Why it matters:** Any claim that one skill category is riskier than another is unsupported by this paper's own statistics. Only the aggregate figure and the scripts-vs-instructions odds ratio (which is tested, p < 0.001) carry statistical weight.

### [MEDIUM] Whether the paper compares SkillScan against existing static analysis tools
*Pattern:* `internal_inconsistency`  
**Body:** Internal Validity section: "A limitation is the absence of direct comparison to existing static analysis tools (e.g., Semgrep, Bandit, Snyk)... future work should benchmark against standard scanners to quantify incremental value." Appendix F: "we compared performance against three established static analysis tools on a 100-skill subset (50 vulnerable, 50 benign per ground truth)" -- naming Bandit, Semgrep and Snyk Code, with results in Table 16.  
**Why it matters:** The threats section declares the comparison absent and defers it to future work; Appendix F performs exactly that comparison against exactly those three tools. One of the two sections was not updated. If the incremental-value question matters, use Appendix F Table 16, not the threats statement.

### [MEDIUM] Dynamic validation of flagged skills
*Pattern:* `validation_coverage`  
**Body:** Appendix: "This validation covers only 0.3% of flagged skills and only high-confidence cases."  
**Why it matters:** 0.3% of 8,126 flagged skills is roughly 24 skills, and only the easiest ones. The claim that flagged patterns are exploitable in practice rests on that sample. Static detection plus a 200-skill annotation set is the real evidentiary base.

### [MEDIUM] 7.2% of MCP servers vulnerable; 5.6% of 52,000 VS Code extensions suspicious; 24 CVEs in AI IDEs; 80-90% autonomous tactical operations in GTG-1002
*Pattern:* `cited_figures_not_own_results`  
**Body:** S2.1 and S2.2, cited to [15], [10], [18], [6]  
**Why it matters:** All second-hand context figures. The GTG-1002 '80-90% of tactical operations running autonomously' in particular is an attractive oversight-collapse statistic but originates in a vendor threat report cited here, not in this study.

---

## 72W6R4JG — Töpfer et al. (2026) — Vibe-coding: feedback-based automated verification with no human code inspection, a feasibility study

### [HIGH] "with no Human Code Inspection"
*Pattern:* `title_claim_vs_where_human_effort_moved`  
**Body:** S5.3: "constraints are treated as the formalization of the intended strategy... they operationalize the domain expert's intent... the approach is only as good as the constraint set and run coverage."  
**Why it matters:** Human inspection of code is indeed removed, but it is replaced by a human expert authoring formal temporal constraints and designing a test suite with adequate state coverage. The oversight effort is relocated upstream, not eliminated, and the authors say the method's validity depends entirely on that human-authored artefact. Any use of this paper to argue that human review can be dropped must carry that relocation.

### [HIGH] Convergence comparison across the three feedback variants
*Pattern:* `results_only_in_figure_no_statistics`  
**Body:** S5.2 reports distributions in Figure 2 over 10 attempts per variant with no summary statistic, no significance test, and no effect size; conclusions are stated as 'typically', 'less effective', 'often stalls'.  
**Why it matters:** The paper's central claim -- that diagnostic specificity drives convergence -- rests on three histograms of n=10 each, described qualitatively. No number in the text quantifies the difference between variants. There is no quantitative anchor available to cite for the headline result.

### [HIGH] External validity of the convergence finding
*Pattern:* `single_toy_domain`  
**Body:** All experiments use one example domain, 'Dragon Hunt', a game-like collective adaptive system with villagers, farmers, warriors, wheat and a dragon.  
**Why it matters:** A single synthetic game domain, with constraints written by the authors for that domain. Evaluation basis prepopulates as Synthetic, correctly. The paper does not claim generalisation, but the abstract's framing as a vibe-coding feasibility study invites broader reading than one toy CAS supports.

### [MEDIUM] Reported results
*Pattern:* `model_scope_narrow`  
**Body:** Footnote 3: "The results in Figure 2 are for GPT 5 nano; furthermore, the results for GPT 5 mini are available at [repository]"  
**Why it matters:** All in-paper results come from GPT 5 nano, the smallest model in that family. Whether feedback granularity matters as much for stronger models -- which may recover from coarse feedback unaided -- is untested in the paper, and the mini results are only in the repository. The effect size of feedback precision is likely model-capability dependent.

### [MEDIUM] Acceptance criterion
*Pattern:* `constraint_set_authored_by_evaluators`  
**Body:** S3.4: "A candidate AM is accepted only if it passes all checks across the suite of test runs"; the functional constraints are the authors' own encodings of the intended Dragon Hunt strategy.  
**Why it matters:** The oracle and the target strategy were written by the same team, so 'passes verification' means 'matches the authors' specified strategy', not 'is correct'. The authors acknowledge this in S5.3. Relevant when reading the method as an automated reviewer: it enforces conformance to a prior specification rather than detecting unanticipated defects.

---

## 8MXATG38 — Karuppuchamy (2026) — AI-augmented software engineering for rapid feature delivery and operations automation

### [HIGH] 20x deployment frequency increase
*Pattern:* `headline_confounded_with_org_change`  
**Abstract/headline:** "We deployed this blueprint at a global e-commerce company ('RetailCo') and achieved a 20x increase in deployment frequency without any loss of reliability."  
**Body:** S V.A: "With service-level autonomy and AI integration, deployment frequency increased from 1 -> 20 per week (approximately 20x)."  
**Zotero note(s):** dissertation-input (high/practice, batch sweep 2026-08-16)  
**Why it matters:** The body attributes the 20x jointly to SERVICE-LEVEL AUTONOMY -- an organisational/architectural change -- and AI integration. The abstract attributes it to the AI blueprint alone. Moving from a coordinated release model to service-level autonomy would by itself be expected to raise deployment frequency substantially, independent of any AI. The paper offers no decomposition between the two causes. This also qualifies the existing dissertation-input note, which credits the 20x to the governance template.

### [HIGH] All Table I improvements
*Pattern:* `uncontrolled_before_after`  
**Body:** S V Limitations: "Observational bias and parallel process improvements (e.g., refactoring, on-call rotations) may contribute to gains"; "randomized studies were not feasible in production".  
**Why it matters:** Single organisation, no control group, no counterfactual, one-year before/after window in a period of rapid industry-wide tooling change. The author acknowledges parallel process improvements may contribute. Every figure in Table I is a co-occurrence, not an attributed effect. Note in particular test coverage rising 40% -> 95%, which is a deliberate engineering programme rather than a passive outcome of AI adoption, and which would independently depress defect density and change failure rate.

### [HIGH] Every reported metric
*Pattern:* `no_denominators_anywhere`  
**Body:** No team count, developer count, service count, PR count, ticket count, or number of repositories appears in the paper.  
**Why it matters:** Deployment frequency of '1 per week' before and '20 per week' after is reported without stating whether this is per service, per team or organisation-wide -- and 1 deployment per week organisation-wide would be extraordinarily low for a company of eBay's scale, suggesting a per-service reading that is never made explicit. Without denominators none of the deltas can be interpreted or compared.

### [MEDIUM] Study site identity
*Pattern:* `thin_anonymisation`  
**Body:** The site is anonymised as 'RetailCo, a global e-commerce company'; the sole author's affiliation is stated on the title page as eBay Inc., San Jose, CA.  
**Why it matters:** The anonymisation is nominal -- a single-author industrial case study by an eBay engineer describing 'a global e-commerce company' identifies the site by implication. Recorded because it bears on independence: this is an employee reporting favourable outcomes for his own organisation's programme, with no declared funding or competing-interest statement.

### [MEDIUM] 55% faster task completion; up to 50% faster merges; 25-35% acceptance rates; one-third of engineer time on triage
*Pattern:* `cited_figures_not_own_results`  
**Body:** S I and S II.A, cited to [1],[3],[4]  
**Why it matters:** All second-hand. The paper explicitly aligns its own ~40% task-time reduction with the external ~55% figure, which invites conflation. The 25-35% suggestion acceptance rate is a useful practitioner anchor but belongs to the cited source, not to this deployment -- the paper tracked accept/reject telemetry but never reports its own acceptance rate.

---

## 9H6FWJME — Liu et al. (2026) — Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild

### [HIGH] 22.7% of AI-introduced issues survive at HEAD; >15% of commits introduce an issue
*Pattern:* `missing_baseline`  
**Body:** S VIII External Validity: "We also do not compare AI-authored commits against a baseline of purely human-written commits."  
**Zotero note(s):** dissertation-input (high/survey-insight, batch sweep 2026-08-16)  
**Why it matters:** There is NO human comparator anywhere in this study, and the authors say so explicitly and explain why they judged one infeasible. So neither 22.7% nor 15% can support a claim that AI code is worse than human code, or that AI-introduced debt persists more than human-introduced debt. Human-written commits also introduce smells that survive to HEAD, at an unknown rate. Cite these figures as characterising AI-introduced debt in absolute terms only.

### [HIGH] 484,366 issues
*Pattern:* `composition_qualifies_headline`  
**Body:** Abstract: "code smells are by far the most common type, accounting for 89.3% of all issues"  
**Why it matters:** Roughly 89% of the 484k issues are maintainability code smells; correctness and security issues together make up about 11%. Citing '484,366 issues introduced by AI' without the composition implies a severity the data does not support. The same applies to the 22.7% survival figure, which is dominated by surviving smells rather than surviving vulnerabilities -- the paper does not report survival broken down by issue type in the abstract.

### [HIGH] 302.6k 'verified AI-authored commits'
*Pattern:* `attribution_not_authorship`  
**Body:** S VIII: identified via "bot actor logins, AI author emails, or Co-authored-by trailers"; "some commits may still include both AI and human contributions"; framed as analogous to self-admitted technical debt research.  
**Why it matters:** 'Verified' means the AI involvement is declared in Git metadata, not that the code was verified as AI-written. Commits are frequently co-authored, so an issue attributed to an AI commit may originate in the human's edits within it. The dataset is also a self-selected subset -- teams that label AI commits may differ systematically from those that do not.

### [MEDIUM] 22.7% survival rate
*Pattern:* `survival_rate_direction_of_bias`  
**Body:** S VIII Internal Validity: "a file may be deleted or entirely rewritten between the introducing commit and HEAD. In such cases, the issue is classified as resolved, even though the resolution may not be a deliberate fix. Our reported survival rates may therefore slightly underestimate the true persistence of AI-introduced debt."  
**Why it matters:** Useful and unusual: the authors identify the direction of their own bias. Issues erased by wholesale file deletion or rewrite count as fixed, so 22.7% is a floor, not a point estimate. This cuts in favour of the oversight argument rather than against it.

### [MEDIUM] 84% developer adoption; 20%+ of Google/Microsoft new code; 1.1M repositories; 40% of AI code vulnerable
*Pattern:* `cited_figures_not_own_results`  
**Body:** S I Introduction, cited to [1],[2],[3],[4],[7]  
**Why it matters:** All second-hand framing statistics. The Google/Microsoft '20% of new code' figures are company disclosures, not independent measurements. The Pearce 40% figure is the same one circulating through several other items in this corpus and is specific to security-sensitive prompts in a controlled setting -- it is not a general rate for AI code.

### [MEDIUM] All issue counts
*Pattern:* `static_analysis_construct`  
**Body:** S VIII Construct Validity: static analysis "can produce false positives, flagging code that is technically correct but matches a known risky pattern"; security findings "include both active vulnerabilities and latent unsafe patterns (i.e., security debt). We do not separate these quantitatively".  
**Why it matters:** Issue counts are static-analysis findings, not confirmed defects, and the security subset conflates exploitable vulnerabilities with latent risky patterns. Architectural debt, design erosion, documentation debt and test adequacy are excluded entirely, so the study bounds code-level debt only.

---

## 3SU9QZ6F — Parris (2026) — AIRA: AI-induced risk audit: a structured inspection framework for AI-generated code

### [HIGH] 1.80x high-severity differential between AI-attributed and human-control files
*Pattern:* `attribution_not_authorship`  
**Body:** S7: "The framework cannot determine that AI wrote the flagged code. The hypothesis predicts a higher rate of these patterns in AI-assisted codebases; aira measures the patterns, not the authorship."  
**Why it matters:** The AI arm is ATTRIBUTED, not verified as AI-authored. The headline 1.80x therefore compares a proxy-labelled population against controls, not confirmed AI output against confirmed human output. Any citation should say 'AI-attributed' rather than 'AI-generated'.

### [HIGH] AI-vs-human high-severity differential
*Pattern:* `figure_varies_by_study`  
**Body:** Study 2 (600 files): 1.32x overall, 3.18x JavaScript. Study 3 (1,910 files): 1.80x overall.  
**Why it matters:** Three different multipliers are available in this paper for what reads as the same claim. The 3.18x JavaScript figure is the most striking and the least defensible: it comes from the pilot the author himself says is repo-imbalanced (126 vs 21 repositories) and 'should still be interpreted as a directional precursor rather than the final corpus estimate'. Cite 1.80x from Study 3, not 3.18x.

### [MEDIUM] 1.8x rate vs human controls
*Pattern:* `qualifies_zotero_note`  
**Zotero note(s):** dissertation-input (high/practice, batch sweep 2026-08-16)  
**Why it matters:** dissertation-input note is accurate on the multiplier and correctly attributes it to the matched replication. Two qualifications the note omits: the measure is high-severity findings PER FILE (0.435 vs 0.242), not a detection rate over incidents; and the author explicitly narrows the claim in S8 -- 'The strongest replicated evidence is not that AI-attributed code fails every check more often; it is that AI-attributed code shows higher rates of high-severity fail-soft patterns'.

### [LOW] 955 files per arm
*Pattern:* `sample_short_of_target`  
**Body:** S7: "The final strict comparison is 955 files per arm, not the originally targeted 1,000 files per arm, because a four-file repository cap and scanner filtering reduced the analyzable matched subset."  
**Why it matters:** Recorded because the shortfall is attributable to filtering that could interact with the outcome measure, and the author discloses it rather than reporting the target.

### [LOW] 62.6% runtime vs 37.4% compile-time failures
*Pattern:* `cited_figures_not_own_results`  
**Body:** S3 Related Work, attributed to [MSR, 2026]  
**Why it matters:** Cited from another paper, not measured here. Do not attribute to AIRA.

---

## 4FGIVVTG — Omidvar-Tehrani et al. (2024) — Evaluating human-AI partnership for LLM-based code migration

### [HIGH] 1000 Java 8 applications upgraded in two days; 10 minutes average; longest under one hour vs 2+ days previously
*Pattern:* `vendor_reported_figure`  
**Body:** S3: "On Amazon's reported internal benchmark... [28]"  
**Why it matters:** This is Amazon's own internal benchmark for Amazon's own product, reported in a paper written by three Amazon/AWS employees, and cited to a company source rather than measured in this study. It is not an independent measurement and no methodology is given. The paper's actual empirical contribution is the 11-participant qualitative study, which reports no migration-speed figures at all. Do not cite the 1000-apps/10-minute figures as study findings.

### [HIGH] Threats to validity
*Pattern:* `no_limitations_section`  
**Body:** S6 Conclusion: "we believe the identified themes are generalizable for code migrations of other programming languages like Python and Rust"  
**Why it matters:** No limitations section exists, and the conclusion instead claims generalisation beyond the studied language on the basis of belief rather than evidence. With n=11 across two conditions (so roughly 5-6 per condition), a single tool, and a single language pair, the generalisation claim is materially stronger than the design supports.

### [MEDIUM] Six of eleven participants abandoned review and restarted from scratch
*Pattern:* `denominator_small_for_headline`  
**Body:** S5.2.1: "This participant, like 5 others, gave up trying to review the code generated by AI and started working on the upgrade from scratch."  
**Why it matters:** A striking oversight-abandonment finding, but the count is stated obliquely ('like 5 others') rather than tabulated, and the paper never reports it as a proportion or breaks it down by condition (E1 successful vs E2 unsuccessful migration). Since E2 participants saw a build failure by design, the abandonment rate is likely condition-dependent and the undifferentiated 6/11 may overstate the rate for successful migrations.

### [LOW] 4.8% SWE-Bench issue resolution with Claude V2
*Pattern:* `cited_figures_not_own_results`  
**Body:** S2 Related Work, cited to [14]  
**Why it matters:** Cited from the SWE-Bench paper, not measured here, and by 2026 badly out of date as a statement of agent capability. Do not attribute to this paper.

---

## 4T5QFWZE — Huang et al. (2026) — More code, less reuse: investigating code quality and reviewer sentiment towards AI-generated pull requests

### [HIGH] 1.87x redundancy differential (AMR 0.2867 vs 0.1532)
*Pattern:* `headline_scope_vs_evidence`  
**Abstract/headline:** Abstract states generally: "LLM Agents frequently disregard code reuse opportunities, resulting in higher levels of redundancy compared to human developers"  
**Body:** S2.1: the redundancy analysis uses Dataset B only -- "617 PRs from the crewAI repository"; S6: "we only analyzed the crewAI repository for RQ1 due to computational costs... it may not represent all coding styles and results might not generalize"  
**Why it matters:** The headline redundancy finding rests on a SINGLE repository (crewAI, 617 PRs), not the 3,858-PR dataset. The abstract states it as a general property of LLM agents. The authors disclose the limitation in Threats but not where the claim is made. Cite the 1.87x as a single-repository case-study result.

### [HIGH] Reviewer sentiment difference (RQ2)
*Pattern:* `untested_claim`  
**Body:** S3.2 and Figure 3 report proportions of each emotion for Human-PRs vs Agentic-PRs with no statistical test, no confidence intervals, and no effect size. RQ1 by contrast reports Mann-Whitney p<0.001.  
**Why it matters:** The paper's central contribution is the DISCONNECT between quality and sentiment, which requires both halves. The quality half is significance-tested; the sentiment half is not tested at all. The sentiment scores in Figure 3 are also small in absolute terms (most emotion scores under 0.10 against a neutral score near 0.8-1.0). The 'reviewers react more positively to AI code' claim is therefore substantially weaker than the redundancy claim it is paired with.

### [MEDIUM] Sentiment classification
*Pattern:* `instrument_validity_caveat`  
**Body:** S6: "our sentiment analysis model is trained on general English text. It may misinterpret technical discussions in code reviews as neutral or negative emotions."  
**Why it matters:** The finding is that Agentic-PRs draw MORE neutral responses. The authors concede their instrument may spuriously classify technical discussion as neutral. Since neutral is the dominant class and the direction of the headline claim, this threat runs directly at the result rather than around it.

### [LOW] Total file pairs in the complexity analysis
*Pattern:* `arithmetic_internal`  
**Body:** S3.1 text: "only 3,333 from 22,311 pairs (14.94%)" and "18,968 pairs (85.02%)". Table 2 rows sum to 18,968 + 3,322 + 11 = 22,301 (Human 8,643+1,463+6 = 10,112; Agent 10,325+1,859+5 = 12,189).  
**Why it matters:** The text's denominator of 22,311 is 10 higher than its own Table 2 totals. The percentages were computed against 22,311. Using the table's 22,301 gives 85.05% and 14.95%. A small discrepancy, but it means the text and table cannot both be right.

### [LOW] RLHF/sycophancy explanation
*Pattern:* `speculative_mechanism`  
**Body:** S4.1: "This counter-intuitive disconnect may stem from the training objectives of current LLMs... Existing studies observed that LLMs tend to prioritize sycophancy over maximizing the accuracy of truthful statements or code quality"  
**Why it matters:** Offered as speculation ('may stem from') supported by citation to other work, not tested here. The paper measures no model-training variable. Do not cite this paper as evidence for an RLHF-causes-redundancy mechanism.

---

## 59ZW4R58 — Maes (2025) — The gotchas of AI coding and vibe coding. It’s all about support and maintenance

### [HIGH] Venue and review status
*Pattern:* `non_refereed_self_published`  
**Body:** "Cite as: Stephane H. Maes, (2025) ... https://doi.org/10.5281/zenodo.15343349, https://shmaes.wordpress.com/2025/04/28/the-gotchas-of-ai-coding-and-vibe-coding-its-all-about-support-and-maintenance/"  
**Why it matters:** This is a single-author blog post deposited to Zenodo for a DOI, not a preprint of a submitted paper. There is no venue, no review, and no methodology section. Venue type prepopulates to 'Preprint (unrefereed)', which is the closest available value but slightly flatters the record -- 'self-published' would be more accurate. The Zenodo DOI should not be read as a publication credential.

### [HIGH] 65.2% and 46.3% correct-code rates for ChatGPT and GitHub Copilot
*Pattern:* `cited_figures_not_own_results`  
**Body:** S4.5, cited to [25,26]  
**Why it matters:** Not measured here, and cited without stating the benchmark, task set, language, or definition of 'correct'. A bare correctness percentage with no task population is not usable as evidence. If this claim matters, retrieve [25]/[26] and transcribe from the primary source.

### [MEDIUM] Reference list composition
*Pattern:* `self_citation_evidence_base`  
**Body:** References [1], [2], [13] and [14] are the author's own prior blog posts on the same WordPress site with Zenodo/viXra deposits; [3]-[12] are vendor product pages (GitHub, Google, IBM, AWS) retrieved April 2025.  
**Why it matters:** The evidence base is largely vendor marketing pages and the author's own self-published prior work. The paper also repeatedly claims priority for its own earlier work ([13]) as having anticipated vibe coding. Relevant to how much independent support the argument carries.

### [MEDIUM] "consistent outages in production, directly attributed to inadequately tested AI-generated implementations"
*Pattern:* `unquantified_claim`  
**Body:** S4.5, cited to [25]  
**Why it matters:** A strong causal claim about production incidents with no figures, no incident population, and no attribution method. Directly relevant to the oversight-failure argument, which is why it needs the primary source rather than this paper.

---

## 5BAZZWHG — Catalan et al. (2026) — "I'm not reading all of that": understanding software engineers' level of cognitive engagement with agentic coding assistants

### [HIGH] "cognitive engagement consistently declines as tasks progress"
*Pattern:* `evidence_base_very_small`  
**Body:** S3: four participants, one code generation task each; S1 and S6 describe the work as a 'formative study' and a 'workshop contribution'.  
**Why it matters:** The abstract states the decline as a general finding. It rests on 4 participants performing a single, closed-ended Excel-manipulation task, with no statistical analysis of any kind. The authors label the study formative and plan to recruit more participants, but the abstract does not carry that qualification. Treat as a hypothesis-generating observation, not a measured effect.

### [HIGH] Decline in engagement during evaluation phase
*Pattern:* `task_design_confounds_finding`  
**Body:** S6: the authors plan to "add a software engineering task that is much more open-ended that would reward cognitive engagement"; S4.1.3: "the Excel file served as the final output, while the code constituted the underlying process"  
**Why it matters:** The authors themselves identify that the task did not reward cognitive engagement. With a task whose correctness is verifiable by glancing at an output file, low process-level engagement may be a rational allocation rather than a cognitive failure. The 'greedy allocation strategy' interpretation and the disengagement finding are partly artifacts of task design, which the authors acknowledge only in future work.

### [MEDIUM] Publication venue
*Pattern:* `venue_status`  
**Body:** Header: "CHI-Tools for Thought Workshop"; ACM ISBN placeholder "978-x-xxxx-xxxx-x/YYYY/MM" and DOI placeholder "10.1145/nnnnnnn.nnnnnnn"  
**Why it matters:** A CHI workshop contribution, not a full refereed paper, and the copy carries unfilled ACM template placeholders. Venue type prepopulates to 'Preprint (unrefereed)' from itemType, which is defensible; note the Codebook's separate 'Peer-reviewed workshop' value would overstate the review status given the placeholders.

### [LOW] Author affiliation
*Pattern:* `vendor_affiliation_note`  
**Body:** Three of four authors are at Samsung R&D Institute Philippines; the fourth is at York University. Participants were recruited 'from a large software company in the Philippines'.  
**Why it matters:** Recorded as a factual scope observation, not as a declared conflict: the participant pool appears to be drawn from the authors' own employer, which bears on independence and on how the four experience bands were selected. The paper declares no funding or conflict of interest, so the COI field is left blank per protocol.

---

## 5NZ2EDEK — Karakaya et al. (2026) — Understanding the Limits of Automated Evaluation for Code Review Bots in Practice

### [HIGH] Degree of alignment between automated evaluators and human labels
*Pattern:* `headline_metric_contradicts_preferred_metric`  
**Abstract/headline:** "both evaluation strategies achieve only moderate alignment with human labels. Agreement ratios range from approximately 0.44 to 0.62"  
**Body:** Table 2 MCC for the best-agreement configuration: GPT-5.2 -0.0020, GPT-4.1-mini -0.0590, Gemini-2.5-pro 0.0106. S4: "We report MCC in addition to the other metrics because the dataset is imbalanced, and MCC provides a more reliable evaluation measure under class imbalance".  
**Why it matters:** MCC at -0.06 to +0.01 is chance-level agreement, and negative for two of three models. By the paper's OWN stated criterion for the more reliable metric under imbalance, the automated evaluators carry essentially no signal. 'Moderate alignment' materially overstates the result. Anyone citing the 0.44-0.62 agreement range without the MCC will convey the opposite of what the data show. Note also the inversion: GPT-4.1-mini has the HIGHEST agreement (0.62) and F1 (0.76) but the WORST MCC (-0.0590), because recall of 0.90 against an imbalanced set inflates the surface metrics.

### [HIGH] F1 scores of 0.68-0.76
*Pattern:* `metric_artifact`  
**Body:** Table 2: precision 0.66-0.67 across all three models with recall 0.69-0.90; MCC near zero.  
**Why it matters:** Precision is nearly constant at ~0.67 across models, which is close to what a majority-class predictor would achieve on an imbalanced set. The F1 spread is driven almost entirely by recall. These F1 values should not be read as evaluation capability.

### [MEDIUM] 33.4% of bot comments incorrect, misleading, or not applicable
*Pattern:* `cited_figures_not_own_results`  
**Body:** S1, attributed to Cihan et al. [4]  
**Why it matters:** Cited from the prior study that also supplied this paper's dataset, not measured here. Frequently the most quotable number in this paper; attribute it to Cihan et al.

### [MEDIUM] fixed/wontFix developer labels as ground truth
*Pattern:* `ground_truth_validity`  
**Body:** S5: labels 'may reflect workflow constraints such as time pressure, prioritization, or scope rather than the semantic usefulness of a comment'; corroborated by the director interview.  
**Why it matters:** This cuts both ways and the paper is careful about it: near-zero MCC could mean the evaluators are useless, or that the ground truth is not measuring usefulness. The paper cannot separate the two, which is itself the substantive finding -- there is no clean automated proxy for whether AI review output helped. Important qualification for any claim that 'LLM judges fail at code review evaluation'.

### [MEDIUM] Cross-model performance comparisons
*Pattern:* `evaluator_generator_coupling`  
**Body:** S5: the ACR bot is GPT-4 Turbo while evaluators are GPT-5.2, GPT-4.1-mini and Gemini-2.5-pro; 'evaluators closer in model family or training period may better align with the generator's output style'  
**Why it matters:** Two of three evaluators share a vendor and lineage with the generator. Any reading of Gemini vs GPT differences as evaluation-capability differences is unsupported, as the authors state explicitly.

---

## 6ZW9QNQH — Mitchell & Shaaban (Octo) — Position: vibe coding needs vibe reasoning: improving vibe coding with formal verification

### [HIGH] "Results were promising"
*Pattern:* `prototype_claimed_without_measurement`  
**Body:** S5: "We created a small proof-of-concept implementation written in TypeScript... we integrated our proposed side-car with Claude Code... Results were promising; for example, the prototype system can emit the lines in red in Listing 1, flagging and fixing both bugs."  
**Why it matters:** The only evidence offered for the prototype is that it handled a single toy example authored by the authors to demonstrate exactly the bug class the tool targets. No dataset, no baseline, no false-positive rate, no developer study. The Evaluation basis prepopulates as 'None (evaluation stated as future work)', which is correct -- but note the paper does contain a working prototype, so a reader skimming for 'proof-of-concept' may over-read its evidential status.

### [HIGH] "the strongest model generates secure and correct code at a rate of only 28%" over 318 benchmark programs
*Pattern:* `cited_figures_not_own_results`  
**Body:** S1, cited to [4]  
**Why it matters:** Second-hand and the single most quotable statistic in the paper. NOTE FOR CROSS-CHECK: this 318-program / 28% figure is NOT the same as the Zhao et al. benchmark cited in the TECH646 problem statement (200 feature-request tasks; 61% functionally correct, 10.5% secure). Two different benchmarks with different denominators and different joint criteria are circulating in this corpus; verify which source is being cited before combining them.

### [MEDIUM] Constraint-reconciliation decay
*Pattern:* `unquantified_supporting_claims`  
**Body:** S2: multi-turn benchmarks 'steeply decline' [44]; repository-level evaluations 'reveal similar cross-file integration and dependency breaks' [10,22]; SWE-bench Verified success does not carry to SWE-bench-Live [24,43]; long-term recall 'is unreliable and degrades under complexity' [17,39]  
**Why it matters:** The paper's central mechanism -- that success degrades as sessions lengthen -- is supported entirely by citation without reproducing a single figure. The claim is plausible and well-referenced but this paper contributes no evidence for it. Retrieve the primaries if the decay claim is load-bearing.

### [LOW] Publication venue and date
*Pattern:* `venue_status`  
**Body:** Proceedings of the 1st ACM SIGPLAN International Workshop on Language Models and Programming Languages (LMPL '25), Singapore. Zotero records the date as 'October 9, 2025'; the ACM reference format inside the paper reads 'October 12-18, 2025'.  
**Why it matters:** A first-edition workshop paper, peer-reviewed but at workshop rather than conference standard, and explicitly a position paper. The Zotero date (October 9) differs from the conference dates printed in the paper (October 12-18); the Zotero value is likely the publication date rather than presentation date. Venue type prepopulates from itemType conferencePaper to 'Peer-reviewed conference'; the Codebook's 'Peer-reviewed workshop' value would be more accurate.

---

## 7UB2MD8Z — Kang et al. (2024) — Explainable automated debugging via large language model-driven scientific debugging

### [HIGH] Effect of explanations on reviewer accuracy
*Pattern:* `abstract_omits_regressions`  
**Abstract/headline:** "Participants with access to explanations judged patch correctness more accurately in five out of six real-world bugs studied."  
**Body:** S5.4: accuracy improved "in seven cases" out of 12 randomly sampled problems, "with five of them being concentrated in the real-world BugsInPy benchmark", AND "there are two cases where the use of explanations lead to a drop in accuracy: ARHE105 and BIP003".  
**Zotero note(s):** dissertation-input (medium/theory, batch sweep 2026-08-16), Theme anchor: oversight-explanation  
**Why it matters:** The abstract reports only the favourable BugsInPy subset (5 of 6). Across the full 12-problem study the tally is 7 improved, 2 worsened, 3 unchanged. The two regressions are omitted from the abstract entirely. The overall effect is still statistically significant (Mann-Whitney U, p < 0.05), so the finding stands -- but the '5 of 6' framing overstates consistency.

### [HIGH] ARHE105 accuracy drop
*Pattern:* `explanation_induced_automation_bias`  
**Body:** S5.4: "for ARHE105 the participants who answered incorrectly accepted the reasoning of AutoSD without significant scrutiny. While this was a somewhat rare incidence that happened in one of the 12 randomly sampled problems, it highlights the need of further research to identify potentially misleading reasoning." S6.1: "we note that AutoSD can at times generate misleading explanations".  
**Why it matters:** Directly relevant to the oversight-explanation theme and cuts against the headline: in one of twelve problems the explanation actively degraded review quality by inducing uncritical acceptance of the tool's reasoning. This is the automation-bias failure mode operating through the explanation channel itself. The counter-evidence in the same section -- accuracy improved on the two incorrect BugsInPy patches (BIP002, BIP004), so developers were not blindly accepting -- means the effect is conditional rather than general. Both halves should travel together.

### [MEDIUM] 4.66x slower patch generation
*Pattern:* `cost_of_explanation_not_in_abstract`  
**Body:** S6.2: "AutoSD took on average 4.66 times longer to generate a patch when compared to LLM-Base... 9 minutes and 22 seconds, while LLM-Base would take 1 minutes and 59 seconds."  
**Why it matters:** The abstract reports AutoSD as 'competitive with other program repair baselines' without noting it is nearly five times slower. The 'roughly constant review time' finding concerns the human's time, not the tool's; the total wall-clock cost of getting an explained patch is substantially higher.

### [MEDIUM] 20 participants
*Pattern:* `participant_composition`  
**Body:** S1: "20 participants, including six professional developers"  
**Why it matters:** Only 6 of 20 are professional developers; the remaining 14 are described only as Python developers. Since the claim concerns whether explanations help reviewers judge AI patches, and professional reviewers are the population of interest, the effect is measured largely on non-professionals. The paper does not report results split by professional status.

### [LOW] Author affiliations
*Pattern:* `vendor_affiliation_note`  
**Body:** Two of four authors at Microsoft Research Asia; first author states the work was done during an internship there.  
**Why it matters:** Recorded as a factual scope observation, not a declared conflict. The paper discloses the internship. No funding or competing-interests statement was located in the read text.

---

## 22JBEZNK — Virk & Liu (2025) — Non-programmers assessing AI-generated code: a case study of business users analyzing data

### [HIGH] "business professionals cannot reliably verify AI-generated data analyses on their own"
*Pattern:* `scope_qualifies_headline`  
**Body:** S III: "Participants see only natural language descriptions, with code hidden. Thus, code-only issues-like hallucinated API calls-are out of scope."  
**Zotero note(s):** Dissertation note - Primary (§109a named uses)  
**Why it matters:** The headline negative result is about verifying natural-language EXPLANATIONS of code, not about reviewing code. Participants never saw code. Used as evidence about widening the reviewer pool for AI-generated CODE, the claim needs that qualification stated, since the study deliberately excludes the code-inspection task.

### [MEDIUM] Effect of formatting and alternatives
*Pattern:* `sample_size_qualifies_claim`  
**Body:** S VII: "Our surveys are limited by their small sample sizes, especially in the second survey, which limit our ability to draw definitive conclusions about the effects of formatting and alternatives"; S V.B: "Given the unclear mechanism and small sample size, this remains early evidence."  
**Why it matters:** The headline verification-failure result rests on n=10; the formatting/alternatives result on n=18 with 9 per cell. The authors twice decline to draw definitive conclusions from the second study.

### [LOW] Flaw category percentages
*Pattern:* `arithmetic_unreconcilable`  
**Body:** "Of the 79 total flaws ... 72.2% ... 33.3% ... 40.7%" (S IV.B.1)  
**Why it matters:** 72.2% reconciles to 57/79 (72.15%). 33.3% and 40.7% do not resolve to integer counts out of 79 (26/79=32.9%, 27/79=34.2%; 32/79=40.5%, 33/79=41.8%). Categories are explicitly multi-label so the sum exceeding 100% is expected, but the denominator for the latter two is not recoverable as printed. Transcribe the fraction, not the percentage, if citing.

---

## 3Z45M3V3 — Fu et al. (2023) — Security weaknesses of copilot generated code in GitHub

### [HIGH] 55.5% of security issues fixable by Copilot Chat
*Pattern:* `baseline_changes_headline`  
**Abstract/headline:** "up to 55.5% of the security issues can be fixed"  
**Body:** S4: slash-command fix 19.3%; basic prompt 31.8%; enhanced prompt 55.5%.  
**Why it matters:** 55.5% is the BEST of three conditions and requires feeding Copilot Chat the static-analysis warning message. The rate for Copilot Chat used as a developer would use it out of the box (slash command) is 19.3% -- under a fifth. The abstract's 'up to' is technically honest but the 36-point spread is the finding. Also note the repair denominator is 295 weaknesses (163 Python + 132 JavaScript), not the 628 weaknesses identified overall.

### [MEDIUM] Number of distinct CWEs identified
*Pattern:* `internal_inconsistency`  
**Body:** S1 finding (2): "the security weaknesses are diverse and related to 43 different CWEs". S1 finding (3), the very next clause: "among the 38 CWEs identified, eight CWEs belong to the currently recognized 2023 CWE Top-25".  
**Why it matters:** 43 and 38 appear one line apart describing the same set. 43 is used consistently elsewhere (Abstract, S4, S5). The 38 appears to be a stale figure. If citing the CWE breadth, use 43 and be aware the Top-25 subset claim is stated against 38.

### [MEDIUM] Overall share of AI-generated snippets containing security weaknesses
*Pattern:* `abstract_vs_body`  
**Abstract/headline:** Abstract reports only the per-language rates (29.5% Python, 24.2% JavaScript) and no overall figure; S1 finding (1) says "around 30% of code snippets have security weaknesses".  
**Body:** S4: "out of the 733 generated code snippets, 27.3% of them contained security weaknesses" (200 of 733).  
**Why it matters:** The headline 'around 30%' rounds up from 27.3%. The precise overall figure is 27.3%; the ~30% is the Python-only rate generalised. Cite 27.3% (200/733) for the corpus-wide rate.

### [MEDIUM] Python vs JavaScript comparison
*Pattern:* `significance_scope_note`  
**Body:** S4: "We can see that Copilot Chat's ability to fix security weaknesses in Python and JavaScript snippets does not differ significantly."  
**Why it matters:** This 'not significant' statement is about REPAIR rates across languages, not about the 29.5% vs 24.2% incidence difference. The paper reports no significance test on the incidence gap, so the 5.3-point Python/JavaScript difference in weakness rates should not be described as a significant language effect.

### [LOW] 'Copilot-Generated Code'
*Pattern:* `title_vs_sample`  
**Body:** S3.3.2: "733 distinct code files, with 672 from Copilot, 38 from CodeWhisperer, and 23 from Codeium"  
**Why it matters:** The title and most in-text framing say Copilot, but 61 of 733 snippets (8.3%) came from CodeWhisperer and Codeium, and the reported rates are computed over the full 733. Attributing the 29.5%/24.2% to Copilot specifically slightly overstates the tool attribution.

---

## 5DCQDB4C — Langer et al. (2024) — Effective human oversight of AI-based systems: a signal detection perspective on the detection of inaccurate and unfair outputs

### [HIGH] Applicability of SDT to unfairness detection
*Pattern:* `framework_untested_in_target_domain`  
**Body:** S4: there are few empirical studies using an SDT perspective for detection of inaccurate AI outputs "and none we are aware of using an SDT perspective for the detection of unfair outputs of AI-based systems"  
**Why it matters:** The paper's distinctive extension -- SDT for unfairness detection -- has, by the authors' own statement, zero empirical instances. The sensitivity/response-bias decomposition can be cited as a conceptual instrument; it cannot be cited as a validated measurement approach for oversight.

### [MEDIUM] Applicability to AI-generated code
*Pattern:* `domain_scope_mismatch`  
**Body:** Worked examples throughout are hiring, medical diagnosis, autonomous driving, judicial decisions and loan/benefit fairness. No code-generation or code-review example appears.  
**Zotero note(s):** arbiter (2026-08-24)  
**Why it matters:** Corroborates the arbiter's Context demotion recorded in the Zotero note. The framework is general-AI output evaluation; applying sensitivity/response-bias to code review requires defining what counts as signal and noise in a diff, which this paper does not do. Any use in a code-oversight argument is an extension by the citing author, not a claim of this paper.

### [LOW] SDT sensitivity/response-bias distinction and moderator levels
*Pattern:* `note_verified`  
**Body:** S3 defines d' and c; Table 2 and S4 present task-, system- and person-related factors affecting each.  
**Zotero note(s):** dissertation-input (high/theory, batch sweep 2026-08-16), arbiter (2026-08-24)  
**Why it matters:** dissertation-input note ("distinguishing detection sensitivity from response bias and naming task/system/person-level moderators of each") is CONFIRMED against the full text. The arbiter note's quoted strings "a common measure of sensitivity is d'" and "a common measure of the response bias is c" are also verbatim accurate, as is the attribution to Stanislaw (Stanislaw & Todorov 1999).

### [LOW] Contribution type and Evaluation basis
*Pattern:* `prepopulated_field_empty`  
**Body:** cal:human facets on this item are general-ai, intro-framing, risk-bias, risk-overreliance -- none of which maps to a contribution type or evaluation basis in prepopulate_extraction.py.  
**Why it matters:** Both fields prepopulate blank. On reading, the paper is a theoretical/conceptual contribution with no evaluation. Flagged so the blank is understood as a vocabulary gap rather than an extraction miss; the Codebook dropdown has no 'Theoretical' value, with 'Position or vision' the nearest fit.

---

## 5DI9B43K — Sistla et al. (2025) — Towards verified code reasoning by LLMs

### [HIGH] 6/8 program-equivalence result
*Pattern:* `denominator_shift`  
**Abstract/headline:** "for the program equivalence queries, the formal verification step successfully caught 6/8 incorrect judgments made by the agent"  
**Body:** S8: "successfully caught 6/8 incorrect agent judgments and validated the agent's response in 9/20 cases. For the remaining five cases, the analysis and model prompting can be improved."  
**Why it matters:** The 8 is the number of queries the agent got WRONG, not the benchmark size. Read from the abstract alone, 6/8 looks like a 75% success rate over the program-equivalence benchmark; it is actually 6 of the 8 errors within a 20-query set. The complete picture only appears in the conclusion: 20 queries = 8 incorrect (6 caught, 2 missed) + 12 correct (9 validated, 3 not), which is the only reading under which 'the remaining five cases' (2 missed errors + 3 unvalidated correct answers) reconciles to 20. Cite the full breakdown, not 6/8.

### [MEDIUM] 13/20 uninitialized-variable validation
*Pattern:* `partial_success_rate`  
**Body:** Abstract and S8 both report 13/20 validated  
**Why it matters:** The complement is not discussed: 7 of 20 were not validated, and the paper does not break those down into verification failures versus genuine agent errors versus tool limitations. The headline reads as a capability result but the failure mode composition is unreported.

### [MEDIUM] 40 queries total
*Pattern:* `very_small_benchmark`  
**Body:** 20 uninitialized-variable errors + 20 program-equivalence queries  
**Why it matters:** Both benchmarks are 20 items. With n=20, a single case shifts a rate by 5 points, and the program-equivalence error subset is n=8. The paper reports no confidence intervals and makes no statistical claims -- appropriately -- but the figures should not be treated as stable performance estimates.

### [MEDIUM] Contribution type and Evaluation basis
*Pattern:* `prepopulated_field_empty`  
**Why it matters:** Both prepopulate blank -- this item's cal:human facets do not include design-only, lit-review, a method-* facet, or any evaluated-* facet, so neither derivation fires. On reading, the paper is Empirical (a built system evaluated on a benchmark) with Evaluation basis Benchmark. Flagged as a tag-coverage gap rather than an extraction miss; the values are not written since the derivation is authoritative per protocol.

### [LOW] Author affiliations and model under test
*Pattern:* `vendor_affiliation_note`  
**Body:** Authors are at Google DeepMind, Google (x2), Meta Platforms, and UT Austin (intern at Google). The models whose reasoning errors are illustrated are Gemini 1.5 Pro and Gemini 2.0 Flash.  
**Why it matters:** Recorded as a factual scope observation, not a declared conflict -- the paper declares no funding or competing interests, so the COI field is left blank per protocol. Noted because the work evaluates Google's own models on Google's internal codebase examples, which bears on independence and on whether the error taxonomy generalises beyond Gemini.

---

## 84D2AMVM — McKay (2024) — Realizing the promise of AI governance involving humans-in-the-loop

### [HIGH] All factor evidence (conformity, complacency, persuasion, error asymmetry)
*Pattern:* `evidence_transferred_across_domains`  
**Body:** S2 surveys human-human conformity research (Asch, 1950s), earlier human-automation research, and behavioural economics; S1.3 draws on a fighter-pilot simulator example and structured anecdotal evidence about lower-skill staffing.  
**Why it matters:** Every empirical claim is imported from human-human or pre-AI automation settings and argued to be relevant by analogy. The author is transparent about this -- the paper's stated purpose is to assess 'potential relevance' and it 'reveals gaps' -- but the resulting factor list is a hypothesis set, not measured AI-oversight risk factors. Cite it as a framework for what to ask, never as evidence that these factors operate at any particular magnitude in AI code review.

### [MEDIUM] Factor list
*Pattern:* `note_slightly_incomplete`  
**Body:** Abstract: "Factors identified as relevant include: complacency, persuasion, workload, conformity, unequal treatment of different kinds of error, and organizational polices and norms which may deter thorough review and human challenge of AI recommendations."  
**Zotero note(s):** dissertation-input (high/theory, batch sweep 2026-08-16)  
**Why it matters:** The dissertation-input note records four factors (complacency, workload, conformity, unequal error treatment) but omits persuasion and organisational policies/norms. The latter two are the most directly relevant to an organisational survey -- the paper's argument that org policy and performance measurement can themselves deter challenge is the part closest to a governance instrument. Worth adding to the note.

### [MEDIUM] Literature coverage
*Pattern:* `non_systematic_method`  
**Body:** S5 Appendix: Methods: "A modified legal research approach was taken. This reflects the breadth of disciplines and materials involved in addressing the core research question".  
**Why it matters:** Contribution type prepopulates as Literature review, but the method is a modified legal research approach rather than a systematic or scoping review -- no search strings, databases, inclusion criteria, or screening counts are reported. Coverage is selective by design. This does not undermine the synthesis, but it means the factor list is not claimed to be exhaustive and absence of a factor implies nothing.

### [MEDIUM] Deskilling and lower-skill staffing alongside AI
*Pattern:* `anecdotal_evidence_flagged`  
**Body:** S1.3: "Structured anecdotal evidence suggests that the introduction of AI tools has in some cases already coincided with a move to employing lower-skill humans to work with the AI. This is despite concerns among those subject to the AI's decisions that... the lower-skill employees simply defer to the AI [11]."  
**Why it matters:** Directly on-theme for the oversight-scaling argument -- widening the reviewer pool to less-skilled staff who then defer -- but the author labels it 'structured anecdotal evidence' and attributes it to a single source. Treat as a hypothesis worth testing in an organisational survey, not as an established finding.

---

## 2KPHQ5IV — Wang et al. (2026) — Scaling human-AI coding collaboration requires a governable consensus layer

### [MEDIUM] 456,000 agent-produced PRs; 11% vs 74% benchmark gap
*Pattern:* `cited_figures_not_own_results`  
**Body:** S2 Related Work attributes these to AIDev [17] and FeatureBench [29] respectively  
**Why it matters:** Both figures are transcribed from other papers, not measured here. This item is a position/vision piece with no original data. Citing either number to this paper would misattribute it.

### [LOW] Publication year
*Pattern:* `record_metadata_anomaly`  
**Body:** Document carries unedited ACM submission-template placeholders: "Conference acronym 'XX, Woodstock, NY", "(c) 2018 Copyright held by the owner/author(s)", "ACM ISBN 978-1-4503-XXXX-X/2018/06", and an ACM Reference Format dated 2018.  
**Why it matters:** The arXiv stamp reads arXiv:2604.17883v1 [cs.SE] 20 Apr 2026 and Zotero records 2026-04-20. The embedded 2018 dates are template boilerplate, not a real publication year. Flagged so the 2018 strings are not mistaken for a version history or an earlier release.

### [LOW] Contribution type = Design-only framework (prepopulated from cal:human:facet:design-only)
*Pattern:* `contribution_type_tension`  
**Why it matters:** The paper self-describes as making four arguments and proposing benchmark task families; it specifies no buildable thresholds or decision procedure and reports no instantiation. On the form ladder it sits closer to Position or vision than to Design-only framework. Prepopulated value retained per protocol (Read me A16: copy the adjudicated tag, do not re-decide); flagged for your call.

---

## 3ZVMBGPB — Kamalı et al. (2026) — Rethinking code review in the age of AI: a vision for agentic code review

### [MEDIUM] All quantitative figures in the paper
*Pattern:* `cited_figures_not_own_results`  
**Body:** S1: >50% coding speedup [13]; S2.2: Fagan up to 80% defect detection [34]; S2.4: over 1,000 FindBugs issues at Google [59]; S5.1.1: 40%-51.24% of generated programs contain security flaws [218,219]  
**Why it matters:** This is a vision paper with no data collection. Every number is second-hand. The 40%-51.24% security-flaw range in particular is a synthesis of two other studies (Pearce et al.; Tihanyi et al.) and should be cited to them.

### [MEDIUM] "PR reviewers surface more low-severity issues but not additional high-severity defects"
*Pattern:* `unquantified_claim`  
**Body:** S1, cited to [16] with no figures reproduced  
**Why it matters:** This claim is directly relevant to the oversight-scaling argument but is asserted without numbers in this paper. If it is to be used as evidence, the underlying source [16] must be retrieved and transcribed rather than cited through this vision paper.

### [LOW] Publication status
*Pattern:* `venue_status`  
**Body:** Zotero note: "Submitted to ACM Transactions on Software Engineering Methodology (TOSEM). A shorter version of this work has been presented at ICSE-JAWs 2026"  
**Why it matters:** Venue type is prepopulated as Preprint (unrefereed) from itemType. Accurate as of extraction -- submitted, not accepted -- but a shorter refereed version exists at ICSE-JAWs 2026. Worth re-checking before citing, and note the workshop version may differ in content.

---

## 4AXDVW7J — Migliarini et al. (2026) — Ethical prompt engineering for AI-driven SE: evidence-informed interaction-time governance roadmap to 2030

### [MEDIUM] All claims
*Pattern:* `no_original_data`  
**Body:** S2.1: "we construct the roadmap via a focused rapid review aimed at decision-relevant synthesis rather than exhaustive census"; S7: "treating the contribution as a synthesis (not a census)"  
**Why it matters:** No original measurements. The paper is a roadmap over other people's evidence and says so twice. Nothing here can be cited as a finding about practice; it can be cited for the capability model, the reporting kit, or the boundary claim about what prompt-layer governance cannot achieve.

### [LOW] Strength of the evidence base
*Pattern:* `self_declared_evidence_limit`  
**Body:** S1: "evidence remains fragmented: disclosures are often incomplete, robustness regimes vary, and overhead is rarely co-reported"; S7 double counting: "Surveyed works may share primary studies, inflating perceived support."  
**Why it matters:** The authors state the underlying literature is fragmented and potentially double-counted through shared primary studies. Useful corroboration for a claim that the field lacks comparable evidence -- and a caution against treating the roadmap's propositions as settled findings.

### [LOW] Publication status
*Pattern:* `venue_status`  
**Body:** Zotero notes read 'Just Accepted' (recorded twice). Item type is journalArticle; venue ACM TOSEM; DOI 10.1145/3801980; copyright line dated 2026.  
**Why it matters:** Venue type prepopulates to Peer-reviewed journal, which is correct, but the article is in ACM's Just Accepted state, so pagination and possibly wording are not final. Page numbers in the anchor field come from the Just Accepted PDF and may shift.

---

## 6F3S8IB7 — Bara (2026) — HAIF: a human-AI integration framework for hybrid team operations

### [LOW] 20% starting sample rate
*Pattern:* `qualifies_zotero_note`  
**Body:** S7: "For Tier 3 sampling rates: teams without historical data should begin at 20%, adjusting downward as"  
**Zotero note(s):** BNT7IBMJ  
**Why it matters:** Zotero note BNT7IBMJ records "20% starting sample rate with an adjustment rule". Correct, but the 20% is scoped to Tier 3 specifically, not a general starting review rate. S12 further states all threshold recommendations are "reasoned estimates requiring empirical calibration".

### [LOW] 30-60% of original human effort at Tier 2
*Pattern:* `note_verified`  
**Body:** Appendix B.2 step 4: "Tier 2 items require review time comparable to 30-60% of original human effort. Add this to the sprint capacity calculation." Tier table (S6) also lists "Spec (15-30%) + Gen + Validation (30-60%)".  
**Zotero note(s):** FI754NDS  
**Why it matters:** dissertation-input note FI754NDS is CONFIRMED against the full text. Recorded here because the figure sits in Appendix B, not the main body, and is a proposed budgeting heuristic rather than a measured result.

---
