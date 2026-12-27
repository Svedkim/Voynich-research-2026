# Sources and reproducibility

[Senior repository at input commit](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-2573602827) · [Repository inputs](repository.csv) · [Native archive manifest](archives.csv)

The repository manifest fixes Git blob IDs for navigation, authority v1.8, the v8.8.49 compendium, the historical priority list, dated Batch I changes and the reviewed recovery chapters. The active compendium SHA-256 is `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. Its current register governs interpretation. Original studies retain their historical versions.

## Corpus locators

| Root | Relevant evidence |
|---|---|
| `scientific_question_reconciliation_v1_1` | `recovery.routes` item 1-10, r353–355, r358, r364, r371, adjacent r352 and r359, dependency notes D03, D04, D06 |
| `senior_november_reconciliation_evidence_v0_1` | NOV26-R201–205 design, weighting and gain. R206–210 checks, attribution and limits. R211–216 profiles and updates. R217–220 loss accounting. R221–225 objections, unused proposal, prior results and classifications. |
| `senior_late_november_december_research_v0_1` | NEURAL-STAGE2, NEURAL-STAGE2B, NEURAL-STAGE3, NEURAL-POSITIONAL-AUDIT, GROK-NEURAL-STEP1, GROK-SECTION-SUBGROUP, MASKED-GROUPS, FINAL-REVIEW and source snapshots |
| `senior_external_evidence_reconciliation_eer1_v0_1` | EER-P04 reported evidence and EER-P05 cross-reference only |
| `senior_postfreeze_current_scientific_view_v0_3` and `active_research_state_v1_78` | CV-02, CV-04, CV-07, CV-09 and WT-03 constraints, interpretation and measurement limit |

## Native evidence

The [archive manifest](archives.csv) identifies 17 retrieved files by exact Dropbox path, revision, size, SHA-256 and provider content hash. All local copies matched the provider hashes. The November predictor ZIP also matched the SHA-256 in the forensic reproduction notes. The historical Grok Bot Input path has moved to `/Voynich Manuscript/Grokbot archive/Voynich neural sequence step1/`. Reports, companion ZIP and saved evaluation summary came from that location. The 1 December reconciliation came from the separate Final Review package.

- **19 November.** The original experiment supplied frozen settings, development and evaluation ledgers and intervals. Forensics supplied readbacks of fitted parameters, updates, masked populations and component scores. The independent objections and reproducibility notes document the reviewer disagreement, prior checks and material required by the unexecuted proposal. These are different inspections of the same forecasts. See [prediction](prediction.md), [profiles](profiles.md) and [loss](loss.md) for member paths.
- **20–21 November and 1 December.** [Neural records](neural.md) include the official decision and evaluation, the separate implementation and the target-identity reconciliation. No Grokbot per-character loss archive was available for the 708. The separate positional audit's 82% figure is carried at summary scope from the corpus. The standalone audit file could not be retrieved. No target losses were imputed.
- **24 November.** [Masked Groups and Returns](masked.md) uses the PDF, saved predictions, comparison summaries and original review inside the reproducibility ZIP. The displaced context scores use fewer masks than the primary results.

## Reproduce the bounded work

Use Python 3.10 or later with assertions enabled. From this directory, place native inputs in a separate `inputs/` directory using the paths in the manifest's first column. These commands use only the standard library. Each wildcard below selects one file.

```sh
python3 check_prediction.py inputs/predict/*.zip inputs/forensic/*.zip
python3 check_profiles.py inputs/forensic/*.zip
python3 check_loss.py inputs/forensic/*.zip
python3 check_neural.py inputs/neural/*Stage3*.zip inputs/neural/*Final*.zip inputs/neural/*Small*.zip
python3 check_masked.py inputs/masked/*.zip
python3 check_overlap.py inputs/predict/*.zip inputs/neural/*Stage3*.zip inputs/neural/*SECTION*.md inputs/masked/*.zip
python3 plot.py inputs/predict/*.zip > reproduced.svg
```

The checks read saved log probabilities, labels and scores, sum existing contributions and compare published records. They do not run archived model code, load checkpoints for inference, refit, resample, choose windows or generate forecasts. The original intervals are reused. The retrospective joins include the overlap of eligibility masks without a new score, common sheet roles and denominators, higher-support profile roster sums and the 45 existing sheet-by-representation rows. A source-code trace identifies a limitation in a previously discounted Grok control. The [chart](gains.svg) displays only the archived bifolio intervals. Quire intervals and the decision envelope remain in the [performance table](prediction.md).

[Prediction check](check_prediction.py) · [Profile check](check_profiles.py) · [Component check](check_loss.py) · [Neural check](check_neural.py) · [Restoration check](check_masked.py) · [Roster check](check_overlap.py) · [Plot](plot.py)

A separate scientific reviewer checked the five quantitative chapters against the earlier reports, code and records. Independent analysis of the same evidence supplies no new manuscript replication. All proposed wording remains subject to author review.
