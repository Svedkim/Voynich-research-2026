# r140 · How the writing changes toward the end of a line

**The surface profile has two scales of change.** Later interior tokens resemble final tokens slightly more than early interior tokens do. A much larger distinction appears at the final position. At the same ordinal position on comparable lines, the penultimate token shows little extra resemblance to a final. This evidence supports interior drift alongside a distinct final form. It does not establish a smooth ramp, a forecast of the endpoint from one penultimate form, or two separate operations performed by the writer.

## What the score measures

LC1 used strict ordinary prose (P0, P1, Pc, Pr), at least five tokens, no drawing boundary and no paragraph-final line. The primary ZL sample contained 22,580 tokens from 2,488 lines on 173 pages and 50 physical bifolios. The classifier learned to distinguish 2,488 finals from 12,628 deep-interior tokens at positions 2 through L−3, where L denotes line length. Positions 1, L−2 and L−1 supplied no training labels. Five folds held out entire physical bifolios.

The balanced logistic classifier used token length, literal prefixes and suffixes of one to three characters, and Step 4B profiles, patterns, component categories and slots. The literal checks kept only length and those prefixes and suffixes. No dedicated token-identity feature, page, ordinal or line length went into the scorer. Short forms can still be exposed in full by their edges. A higher score means a more final-like surface form. The score is not a calibrated chance that writing will stop.

| Score | Eligible lines | Pages / bifolios | Held-out AUC | Lowest fold AUC |
|---|---:|---:|---:|---:|
| ZL primary | 2,488 | 173 / 50 | 0.824097 | 0.807388 |
| ZL literal | 2,488 | 173 / 50 | 0.823850 | 0.799550 |
| RF1b-er literal | 2,508 | 173 / 50 | 0.815356 | 0.807941 |

All satisfied the ≥0.65 overall and ≥0.60 every-fold requirement. The addendum was frozen **after ZL discovery and before literal scoring**. RF used its own token sequence and eligibility with ZL locus metadata. Its parser joined 3,986/3,986 loci. First-token and full-sequence agreement counts each differed from the earlier parser record by one locus. The two readings share manuscript material.

## Estimated score contrasts

![Comparison of the archived LC1 estimates and confidence intervals](profile.svg)

Each estimate is followed by its original 95% percentile interval from 10,000 page-cluster bootstrap draws. Numbers in the last column are matched target tokens / control tokens / cells, or paired lines for the interior comparison.

| Scorer | Contrast | Difference | Interval | Denominator |
|---|---|---:|---|---:|
| ZL primary | Interior | +0.050255 | +0.037605 to +0.062807 | 2,299 lines |
| | Third from last | −0.016303 | −0.029793 to −0.002340 | 1,937 / 4,162 / 614 |
| | Penultimate | +0.002525 | −0.020295 to +0.026076 | 1,401 / 2,406 / 431 |
| | Final | +0.305521 | +0.268727 to +0.340585 | 783 / 1,164 / 263 |
| ZL literal | Interior | +0.050381 | +0.038694 to +0.062003 | 2,299 lines |
| | Third from last | −0.013904 | −0.027220 to −0.000482 | 1,937 / 4,162 / 614 |
| | Penultimate | +0.011349 | −0.010633 to +0.034453 | 1,401 / 2,406 / 431 |
| | Final | +0.290077 | +0.255413 to +0.322840 | 783 / 1,164 / 263 |
| RF literal | Interior | +0.049956 | +0.038057 to +0.061971 | 2,333 lines |
| | Third from last | −0.007915 | −0.019934 to +0.003753 | 1,987 / 4,204 / 644 |
| | Penultimate | +0.008103 | −0.010624 to +0.027779 | 1,479 / 2,425 / 457 |
| | Final | +0.290205 | +0.256470 to +0.323266 | 911 / 1,164 / 284 |

- **Interior progression (H2)** averages score at L−3 minus score at 2 within each line of at least six tokens, one vote per line. The primary comparison covers 164 pages. It measures net movement between two positions. Intermediate steps need not be monotonic.
- **The other three contrasts** subtract the mean deep-interior score in longer lines from the target mean in each cell matched on page, paragraph-start status, locus type and absolute token ordinal. Only cells containing both contribute, weighted by target count. ZL primary comparisons cover 150, 137 and 100 pages respectively. The third-from-last effect is negative in ZL and less certain in RF.
- The samples and reference points differ. The final estimate is neither a paired final-minus-penultimate difference nor an amount to add to the interior contrast.

## Why the decisions coexist

**Original primary decision — `MIXED_OR_INDETERMINATE`.** The scorer passed. The final contrast and its lower confidence limit were positive, so the no-signal branch did not apply. Interior progression passed H2 with a positive lower bound and 16.45% of the matched final difference against ≥5% required. Penultimate H1 needed a positive effect, positive lower bound and ≥10% of the final contrast. The lower bound was negative and the ratio was just 0.83%. Ordering alone did not suffice. The gradual cycle needed H1 and H2 plus ordering, a late transition needed H1 without H2, and abrupt closure alone required both to fail. The observed combination satisfied none of those branches.

**Frozen follow-up — cross-source pattern passed.** Both literal scorers cleared the integrity gate. RF showed positive lower bounds for interior and final contrasts, while its penultimate contrast missed H1 (2.79% of final, versus 3.91% for literal ZL). Third-from-last direction was outside the rule. This reproduces the bounded profile. Failure of H1 is insufficient to prove the true penultimate effect is zero.

The existing synthesis is `SUPPORTED_CROSS_SOURCE_LINE_INTERNAL_POSITIONAL_DRIFT_PLUS_DISCRETE_FINAL_CLOSURE_NO_GENERAL_PRETERMINAL_COMPLETION_SIGNAL`. No new combined rule was applied.

The original box sensitivity used the final score minus the **same line's mean deep score**. The low and high right-edge quartiles gave +0.364854 (487 lines, 95% interval +0.332999 to +0.393490) and +0.366231 (500, +0.338972 to +0.393120). These estimates show the terminal distinction even on rows ending relatively far left. They cannot measure available writing space or prove equivalent effects. Under that within-line reference, penultimate differences were +0.084584 and +0.047959 respectively. The baseline includes earlier positions, so these positive contrasts can coexist with the near-zero same-ordinal result. The contrast on text-only pages was +0.319148 for finals (80 lines on three pages, 95% interval +0.284413 to +0.339374).

## LC2 asked a different question

After token k (2 through L−1), would the next token be final? LC2 concealed the final token, future text, eventual length and completed width. It compared held-out scores within page × paragraph-start status × locus type × k, requiring at least two continuing controls. Matched AUC gives each target equal weight after averaging wins over its controls with half credit for ties. The intervals below use 10,000 page-cluster draws.

| Design | Targets / controls / cells | Model vs baseline AUC | Difference [95% interval] |
|---|---:|---|---|
| LC2 ZL · text vs role | 1,625 / 4,012 / 464 | 0.7652 vs 0.5695 | +0.19565 [+0.16490, +0.22564] |
| LC2 RF | 1,687 / 4,050 / 490 | 0.7723 vs 0.5718 | +0.20050 [+0.16938, +0.23278] |
| LC2B ZL · full nonlength vs mass and role | 482 / 997 / 289 | 0.6391 vs 0.6963 | −0.05726 [−0.09088, −0.02153] |
| LC2B RF | 522 / 1,091 / 306 | 0.6441 vs 0.7024 | −0.05832 [−0.08587, −0.03066] |

LC2 passed in both readings (AUC ≥0.56, gain ≥0.020 and lower bound >0). A subsequent diagnostic isolated mean prefix token length as highly predictive (ZL 0.7948, RF 0.7951 AUC). At fixed k it ranks prefixes exactly as their total literal character count does.

LC2B added three-character bins of that total, excluding spaces, and retained exact mass in the baseline. Its positive rule required AUC ≥0.55, gain ≥0.020 and lower bound >0. Both failed with the upper bound below +0.020, satisfying the frozen practical negative for these residual features. The comparison concerns a smaller eligible sample. This is evidence for prefix-length information before the final, without resolving physical width, intent, a historical budget or a universal reset.

The LC2 closeout records `SUPPORTED_CROSS_SOURCE_PRESTOP_EXTENT_SIGNAL_DOMINATED_BY_CUMULATIVE_PREFIX_MASS_NO_RESIDUAL_NONLENGTH_TRIGGER_EVIDENCE`. Its stop-and-reset sequence is a model sketch.

**Original sources.** In the LC1 bundle, use files with prefix `voynich_LC1_` and version v0.1, specifically `line_completion_preregistration`, `line_completion_results`, `RF_cross_source_replication_addendum`, `RF_cross_source_replication_results`, `line_completion_closeout_synthesis`, the three matched-cell CSVs and `deep_progression_lines`. In the LC2 bundle use the LC2 and LC2B frozen preregistrations, RF addenda, ZL and RF results JSONs and `voynich_LC2_line_stop_trigger_closeout_synthesis_v0.1.json`. [Readback script](check_lc1.py) checks LC1 arithmetic from saved cells and lines, with no training or new intervals.
