# B3 · Frozen RS1 roster recovered

**One marginal star supplies an entire sheet on both sides of the comparison.** At f104r the first red star's centre is closer to row 2, while the tall hooked opener is on row 1 (BK01–02). ZL assigns the star to row 2 and the paragraph start to row 1. Those are exactly the two examples on T-2. The alternative attachment is a sensitivity check. The photograph agrees with the recorded vertical offset and cannot prove a mistaken assignment.

## Direct verification

The native Dropbox archive is `/Voynich Manuscript/02_CORE_RESEARCH_LINEAGES/03_BOUNDARY_AND_POSITION/RS_RRT/RS1/voynich_RS1_complete_execution_bundle_v0.1.zip`, 37,488 bytes. Its SHA-256 `561da6b3a0401734f5e708fe6039218c075f821b52e5ae85245a408b68be379e` matches the v9.0 RS1 root. The internal frozen hash manifest and three source hashes in the feasibility record also match.

| Locus | Frozen use | Controls on same page | Recorded wins |
|---|---|---|---:|
| f104r.1 · pchdar | Paragraph-only diagnostic target | 31, 33, 37, 40, 41, 44 | 6/6 |
| f104r.2 · oar | Star-only primary target | 6, 7, 8, 23, 32, 45 | 1/6 |
| f106r.36 · psheodalo | Joint start, absent from both | — | — |
| f106r.37 · tchodaiin | Continuation, absent from both | — | — |

None of these four appears as a control. Within the ZIP, see `preregistration/voynich_RS1_STAR_ONLY_primary_mapping_v0.1_FROZEN.csv` rows 5–10 and `preregistration/voynich_RS1_PARAGRAPH_ONLY_diagnostic_mapping_v0.1_FROZEN.csv` rows 2–7. The corresponding rows in `voynich_RS1_primary_mapping_scores_v0.1.csv` and `voynich_RS1_PARAGRAPH_ONLY_diagnostic_mapping_scores_v0.1.csv` give the comparisons. The primary wins only against .6. The two target START scores are 0.987632 for .1 and 0.042407 for .2 in `voynich_RS1_row_scores_v0.1.csv`, rows 6–7. These rows were matched against separate controls, never directly against each other.

## Why the earlier reconstruction differed

The full preregistration requires at least five tokens, P0 or P1 lines and a valid Step 4b three-layer analysis of the first token in both target and control, in addition to page, state and exact length requirements. Applying the complete rules reproduces **all 245 primary pairs for 36 targets and all 33 diagnostic pairs for nine targets**. This resolves the earlier uncertainty in Exchange.md. No model was retrained or scored. The following hypothetical counts apply the same eligibility filters to alternative marker locations only.

| Assignment | Primary targets / pairs | Diagnostic targets / pairs |
|---|---:|---:|
| Historical | 36 / 245 | 9 / 33 |
| f104r .2 to .1 | 35 / 239 | 8 / 27 |
| f106r .36 to .37 | 36 / 245 | 10 / 39 |
| Both changes | 35 / 239 | 9 / 33 |
| Separately count f106r .7 companion, otherwise historical | 37 / 246 | 9 / 33 |

The two changes together leave all raw RS0 state counts and even the diagnostic pair count unchanged. Their statistical consequences differ. The two-token .37 can never replace .2 under the frozen rule. The newly paragraph-only .36 would have six comparisons (.19, .20, .23, .44, .45, .46), all on T-4. Their scores are unknown. Treating the tiny companion as a separate marker at .7 would add .9 as the only eligible comparison. The ZL record itself already describes the companion.

## How much does one sheet matter?

The historical primary mean is 0.581638 with three of five sheet means above 0.5. The table is arithmetic on the written sheet summaries, omitting each in turn so that the highlighted case is judged alongside equally weighted alternatives.

| Sheet | Targets | Sheet mean | Mean of the other four |
|---|---:|---:|---:|
| T-1 | 1 | 1.000000 | 0.477048 |
| T-2 | 1 | 0.166667 | 0.685381 |
| T-3 | 4 | 0.299107 | 0.652271 |
| T-4 | 1 | 0.857143 | 0.512762 |
| T-6 | 29 | 0.585274 | 0.580729 |

Removing T-2 crosses the 0.60 magnitude threshold. Only three of four remaining sheets favour transfer. Even four of four could reach only 0.0625 on a one-sided exact sign test, above the required threshold of 0.05. Removing T-1 instead pushes the average below 0.5. This is evidence of sensitivity to sparse sheets. It supplies no basis to alter the frozen decision. Dropping T-2 alone leaves the secondary diagnostic at 0.930556 versus 0.947917. No new interval or promoted test was calculated.

## What was already known?

- RS0's `calibration/voynich_RS0_structural_crosswalk_feasibility_closeout_v0.1.json` explicitly listed f104r among the five pages with both unmatched states. It calibrated star order on f103r, f104v, f112r and f115v. The RS1 `preregistration/voynich_RS1_core_feasibility_closeout_v0.1.json` field `yale_outcome_blind_visual_preflight.scope_note` describes a check of register layout and states that exact assignment was inherited from ZL. The files do not document a separate decision between the two top rows.
- DP1 had already recorded uncertain alignments. In Dropbox `/Voynich Manuscript/02_CORE_RESEARCH_LINEAGES/05_INFRASTRUCTURE_AND_REVALIDATION/DP/DP1/02_FINAL_BLIND_REVIEW_B3_C3/`, the two `DP1_reviewer_[B3 or C3]_annotation_completed_v0.1.3.csv` files contain 311 clear and 11 possible judgments for B3, 317 clear, four possible and one unaligned for C3. B3-0024 flags a clear marker with less direct alignment. C3-0095 places a marker above a visible entry. These anonymized entries do not establish which page or row they came from. The existing DP1 alignment agreement measures category agreement, not agreement on exact row numbers. No attempt was made to identify masked reviewers' crops.
- The incremental observation is how a specific visible offset connects two separately reported scores through one assignment and the equal weight of a single-target sheet. The other one-target sheets show why this cannot explain the overall result on its own.

## Replay

Run `python3 check_roster.py EXECUTION_ZIP STEP4A_JSONL STEP4B_CSV TRANSLITERATION_PACK` using the unmodified ZIP and sources 01, 02 and 04 in that order. The utility verifies hashes, compares both frozen rosters with the written scored pairs and an independent reconstruction, then averages existing comparisons only. The hypothetical placements are reported separately.
