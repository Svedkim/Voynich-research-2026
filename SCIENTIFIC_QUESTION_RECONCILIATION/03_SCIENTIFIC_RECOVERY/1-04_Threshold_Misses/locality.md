# r146 · Does exact spelling favor the same paragraph?

**Yes, at the level of direction. The primary estimate missed the frozen practical requirement.** ZL recognized the same paragraph with accuracy **0.5790291563275434** against 0.500 chance. The shortfall from 0.580 was 0.000970844, about **0.0971 percentage points**. The interval excludes chance but spans the threshold. The decision rule required the point estimate to reach 0.580. It did not require the interval to exclude 0.580, and the data do not establish that the underlying effect lies below that value.

## Frozen comparison

The study screened 707 paragraphs from 3,986 line records. It retained 178 query paragraphs on 87 simple pages, 54 folios and 33 physical bifolios. ZL 3b strict supplied the primary readings. RF 1b reduced used the same paragraph and line assignments on the same manuscript, so it checks sensitivity to transcription.

- The query and same-paragraph candidate came from disjoint sets of lines. The split favored balance and interleaving. Both sets had to supply at least 20 tokens in both transcriptions. The control was another paragraph on the same page with at least 20 tokens in both.
- Control selection used paragraph token and line counts, mean token length and first/middle/last line proportions across the two transcriptions. It did not use spelling or family identity. For each of five deterministic samples per query and source, hash ranking chose 20 query tokens. Minimum-cost assignment selected 20 tokens for each candidate using absolute length difference plus 1.5 for a line-role mismatch, with hash tie-breaking.
- Matching was approximate. In the archived preflight the control matched the query **more closely** than the within-paragraph candidate on mean absolute length difference (0.200 vs 0.318 characters) and line-role mismatch (7.56% vs 38.15%). These controls leave physical distance and paragraph membership entangled.
- Binary cosine divided the number of shared distinct types by the geometric mean of the two type counts. A within-paragraph win scored 1, a tie ½ and a loss 0. Each query contributed its mean across five samples. Each of four strata contributed 25% to the final score, irrespective of size.

## Results

The counts are raw outcomes among 890 comparisons per row. They illustrate ties and sample size. **Pooling them would change the weighting.** The estimates below use the original equal-stratum calculation.

| Representation | Wins / ties / losses | Macro accuracy | Physical-bifolio 95% interval | One-sided sign-flip p |
|---|---:|---:|---:|---:|
| Exact ZL | 467 / 91 / 332 | 0.579029 | 0.532292–0.628124 | 0.005965 |
| Exact RF | 507 / 68 / 315 | 0.611876 | 0.562590–0.660534 | 0.000070 |
| Three-layer ZL | 433 / 29 / 428 | 0.501020 | 0.455160–0.554185 | 0.484000 |
| Three-layer RF | 431 / 48 / 411 | 0.516651 | 0.464201–0.579486 | 0.256640 |

| Frozen stratum | Queries | Exact ZL | Exact RF | Profile ZL | Profile RF |
|---|---:|---:|---:|---:|---:|
| H_A1 | 40 | 0.502500 | 0.605000 | 0.442500 | 0.515000 |
| H_B2 | 24 | 0.612500 | 0.629167 | 0.516667 | 0.545833 |
| B_B2 | 62 | 0.524194 | 0.580645 | 0.506452 | 0.500000 |
| S_B3 | 52 | 0.676923 | 0.632692 | 0.538462 | 0.505769 |

The secondary calculation replaced spellings with known Step 4B three-layer profiles. Unknowns were omitted. The saved coverage corresponds to 52,733/53,400 sampled token positions in ZL and 51,417/53,400 in RF, counting reuse. Neither interval resolves a preference for this representation. There was no direct test of the difference between exact and profile effects.

**Small numerical qualification.** The saved RF profile output counts four strata above chance because B_B2 is stored as 0.5000000000000001. Exact arithmetic on the saved half-credit scores gives ½ for that stratum. The RF profile sign count enters no decision. All four primary ZL strata genuinely exceed ½, though H_A1 barely does.

## Decision and uncertainty

All four requirements applied jointly to exact-token scores. ZL accuracy ≥0.580 **failed**. ZL interval lower endpoint >0.500, all four ZL strata >0.500 and RF accuracy >0.500 **passed**. The one-sided p values were supplementary. Neither RF nor the secondary profiles could replace the failed requirement.

**CLOSED-13 stands.** The native decision is `NO_CONTROLLED_PARAGRAPH_LEVEL_REPERTOIRE_CONCENTRATION_AT_FROZEN_GATE`. The preflight’s synthetic 200 runs per setting reached 0.580 in 2% of null runs and 100% at 20% planted paragraph-private vocabulary. This calibration describes a constructed model, independent of the manuscript inference.

Use the saved **v0.1.1** uncertainty estimates. After outcomes were seen, the original team documented that v0.1 clustered inference had averaged bifolios without preserving the four equal stratum weights. The frozen correction resampled whole physical bifolios and recomputed the macro score. Of 20,000 draws, 19,802 contained all four strata. The sign-flip calculation used one sign per bifolio’s centered contribution, 199,999 assignments plus the observed one. The correction left pair scores, point estimates, thresholds and disposition unchanged.

## How far does the result travel?

- **Stage 7C** retained exact inventory recognition after balancing candidate size (17 pairs, ZL 0.660152 and RF 0.666255). Residual adjacency failed. This supports local repertoire information.
- **Stage 7D** excluded both sides of the query folio. Across 426 queries in 15 matched pairs, opposite-folio exact recognition reached ZL 0.554878 and RF 0.565174. Family recognition reached ZL 0.576036 and RF 0.569731. Both ZL estimates missed 0.580 despite Holm-adjusted p values of 0.021941 and 0.000549 respectively. Keep **CLOSED-04**. The family-only and exact-within-family diagnostics stayed inactive. The latter retained only 37.53% of ZL and 46.07% of RF query replicates against 60% required.
- **NOV26-R117/118** separate proximity from direction and renewal. The previous line exceeded older length-matched lines in near-match rate by 0.036775 on 3,254 targets (November bifolio interval 0.03142–0.04244). The matched past-minus-future contrast was −0.00451 (−0.02142 to 0.01223) and paragraph renewal was −0.00864 (−0.01992 to 0.00254). These are different endpoints on related writing.

Stage 7D and OPEN03 were adaptive follow-ups to the block finding. These scores cannot be ranked as a common distance curve. Keep WT-03’s broad locality constraint and CV-03’s proximity finding. The data permit a gradual change in repertoire with distance. Establishing a distinct paragraph boundary would require evidence at comparable distances within and across paragraphs. No reading here establishes copying direction, a reset or a historical paragraph unit.

## Evidence trail

The native OPEN03-P1 ZIP uses the common prefix `voynich_OPEN03_P1_`. See `preregistration_v0.1_FROZEN.json`, `implementation_preflight_v0.1.json`, `post_freeze_inference_defect_addendum_v0.1.json`, `analysis_v0.1.1.py` (read only), `execution_results_v0.1.1.json`, `execution_validation_v0.1.json` and `closeout_v0.1.json`. All 15 listed SHA-256 identities matched. [Retrospective script](check_locality.py) accepts the original ZIP and reaggregates the saved exact and family pair-score CSVs against the roster and occurrence manifest. It reads the saved intervals without new draws.

The corpus roots `open03_p1_paragraph_vs_page_repertoire_concentration_v0_1` and `open03_dp2_branch_reconciliation_v6_3` preserve the result. The v6.3 merge retained DP2-M1 v6.2 and integrated the OPEN03 closeout without rerunning it. The sibling proposed v6.2 patch has no authority. See also `stage7c_status_v4_0`, `stage7d_status_v4_1`, graph edges 5–6, E07, L06 and the November rows above.
