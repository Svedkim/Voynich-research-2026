# r84 and r346 · Direction and paragraph renewal

The immediate neighbor had a positive advantage on **both** sides of a target line. The controlled comparison found no reliable extra advantage on the past side. At paragraph boundaries, continuity dropped. The new paragraph’s first line showed no reliable advantage over the preceding paragraph’s last line in covering one-edit relatives on line two.

Both studies used strict ZL P0 lines. **ED1** means two different token strings separated by one character insertion, deletion or substitution. It is symmetric. A match identifies neither an ancestor nor a physical act of copying. All intervals here are the original two-sided 95% percentile intervals from 10,000 page-cluster bootstrap draws. The November synthesis reuses these results.

## MU1 v0.2 · Does the past have an extra advantage?

On each side of a fixed target, compare the immediate source line (lag 1) with more distant lines on that side (lags 2 through *K*). For a source type, a hit means any ED1 neighbor appears anywhere on the target line. An exact occurrence alone scores no hit and does not exclude the type. Subtract the more distant hit from the lag-1 hit for each matched source pair. Average those differences **over pairs separately on each side**, then subtract future from past. More heavily matched targets contribute more and their weights can differ between sides. The bootstrap keeps all pairs from each sampled page together.

| Population | Targets / pages | Past / future pairs | Past advantage | Future advantage | Past − future |
|---|---:|---:|---:|---:|---:|
| Primary | 1,096 / 164 | 4,738 / 4,227 | +0.017729 | +0.022238 | **−0.004509** [−0.021418, +0.012233] |
| Currier A | 492 / 92 | 1,930 / 1,714 | +0.017098 | +0.023921 | −0.006822 |
| Currier B | 604 / 72 | 2,808 / 2,513 | +0.018162 | +0.021090 | −0.002928 |

**Eligibility and losses.** The same target fixes page, paragraph, line position, spelling inventory, length, Currier, hand and illustration class. Target metadata had to be complete. At least two lines were needed on each side in the same paragraph. *K* was the minimum of four, lines before and lines after. Of 1,369 candidate centers, 273 lacked a usable match on at least one side, leaving 1,096 in 280 paragraphs. The saved census gives no finer breakdown of the 273 losses. There were 2,025 past and 1,909 future line comparisons, with 15,713 distinct source opportunities across both sides. Lag-1 opportunities could recur against several farther lags. The earlier 501-target v0.1 design stopped before freeze on synthetic power, without real hit inspection.

**Controls.** Within each side, retain a unique source type only if neither it nor any ED1 relative occurs on another candidate source line on that side. For each target, side and farther lag, source lines could differ by at most three tokens. Match types one-to-one, maximizing count then minimizing cost. Global frequency ratio ≤4, character-length difference ≤1, and ED1 vocabulary-neighbor count ratio ≤3 were required. Zero-degree types could match only each other. Cost sums absolute differences in log(1 + frequency), character length and log(1 + degree), weighted 1, 0.7 and 0.7. The largest absolute post-match standardized mean difference was 0.098085 (limit 0.10).

| Mandatory sensitivity | Targets / pages | Past / future pairs | Difference [95% interval] |
|---|---:|---:|---:|
| Exclude pairs with either source exact in target | 1,096 / 164 | 4,547 / 4,019 | −0.010662 [−0.027940, +0.006067] |
| Remove 25 most frequent types | 1,099 / 164 | 4,932 / 4,361 | +0.009916 [−0.006924, +0.026600] |
| Source-line length difference ≤2 | 997 / 154 | 4,225 / 3,737 | −0.002699 [−0.021376, +0.015369] |
| Full four-lag interior | 467 / 70 | 2,396 / 2,182 | +0.001980 [−0.021949, +0.026591] |

The first sensitivity reports targets contributing at least one retained comparison. Removing types can change which remaining types qualify as private. The saved *K* = 2, 3, 4 summaries were +0.037330, −0.063617 and +0.001980 on 369, 260 and 467 targets. These are different target populations with different available controls. No subgroup interval was supplied for the primary breakdown.

**Decision.** The mean had to be positive and ≥+0.020, its lower interval bound positive and both Currier means positive. All failed. Two other conditions passed. Two of three dominant hand/illustration strata were positive (1/H −0.024086, 2/B +0.002919, 3/S +0.014687), and no sensitivity interval was wholly negative. Preserve `NO_CONTROLLED_ED1_MICRO_UPDATE_EVIDENCE`. The interval includes zero and excludes the stipulated positive magnitude. There is no reliable reverse direction either. The Stage 8 exploratory ED1 interpretation loses controlled support. Changed eligibility and weighting preclude attributing the change to a single control. RF and broader relations remained inactive. Other copying, memory and transformation mechanisms remain possible.

## GM1 · Does line one seed line two?

From 3,986 records, 3,885 P0 lines formed 701 paragraphs on 203 pages. Of 498 consecutive same-page paragraph boundaries, 497 provided **old** (last line), **seed** (next paragraph’s first line) and **next** (its second). Match old and seed by sampling equal occurrence counts within global frequency bins 1, 2–4, 5–15, 16–63 and ≥64. Take the smaller available count per bin without replacement, averaging 200 fixed subsamples. At least three occurrences per source were required. This retained 411 triples on 118 pages, all with eligible next-line targets.

**Primary renewal** asks which source covers more of the same next-line occurrences whose exact spelling appears in neither full source. Each occurrence counts once if any sampled source token is an ED1 neighbor. Subtract old coverage from seed coverage and weight events equally. The exact-identity control uses all next-line occurrences.

**Continuity** measures the fraction of all sampled-source × full-target occurrence pairs at ED1. The broad question comparing seed’s two neighbors corresponds most closely to the secondary outgoing-minus-incoming density contrast. It differs from primary renewal. Calibration uses outgoing density on 2,186 eligible within-paragraph triples among 2,484 candidates. Differences against this baseline use a joint bootstrap across 203 pages.

| Measure | Events | Estimate [95% interval] |
|---|---:|---:|
| Primary ED1 renewal | 411 | **−0.008639** [−0.019921, +0.002544] |
| Exact-token control | 411 | −0.001039 [−0.006400, +0.004520] |
| Incoming · old → seed | 411 | 0.020497 [0.017723, 0.023466] |
| Outgoing · seed → next | 411 | 0.022458 [0.019456, 0.025623] |
| Within-paragraph adjacency | 2,186 | 0.030138 [0.027882, 0.032431] |
| Incoming − baseline | 411 vs 2,186 | −0.009641 [−0.012760, −0.006378] |
| Outgoing − baseline | 411 vs 2,186 | −0.007681 [−0.010698, −0.004565] |
| Outgoing − incoming | 411 | +0.001960 [−0.001077, +0.005048] |

| Mandatory sensitivity | Events / pages | Renewal [95% interval] |
|---|---:|---:|
| Equal source sizes without frequency matching | 477 / 144 | −0.026591 [−0.039086, −0.013987] |
| Unique types | 409 / 118 | −0.008806 [−0.019874, +0.002379] |
| Remove 25 most frequent types | 323 / 100 | −0.011359 [−0.024266, +0.000891] |
| Old paragraph ≥2 lines, new ≥3 | 353 / 118 | −0.006312 [−0.018669, +0.005461] |

**Decision.** The mean failed positivity, positive lower bound and frozen +0.011 minimum. Currier A (78) averaged −0.003852 and B (332) −0.010221, with one unclassified event. Both had to be positive. None of the three largest hand/illustration strata was positive (two required). The equal-size-only interval was wholly negative, failing the sensitivity condition. Reset specificity required incoming density below baseline with its difference interval wholly negative, outgoing closer to baseline, and a positive lower bound for outgoing minus incoming. Only the first two held.

Preserve `NO_PARAGRAPH_RENEWAL_EVIDENCE`. Both sides show reduced shallow continuity. The modest rebound remains uncertain and the primary interval excludes the stipulated positive renewal magnitude. Line roles, layout or different local repertoires remain possible explanations. No RF or page-start extension was activated.

## Native records and verification

Use MU1 v0.2 and GM1 v0.1 closeout ZIPs. Each contains the frozen preregistration, preflight census, analysis code, execution results, score CSV and bounded synthesis. MU1 uses `primary.summary`, `sensitivities` and `gate_evaluation`. GM1 uses `primary`, `secondary`, `reset_specificity`, `mandatory_sensitivities` and `decision_gates`. GM1’s v0.1.1 implementation repair retained the original seed anchor. The v8.8.49 roots are `mu1_matched_directional_single_character_micro_update_v0_2` and `gm1_paragraph_local_state_reset_v0_1`.

Run [check_mu_gm.py](check_mu_gm.py) with `python3 check_mu_gm.py MU.zip GM.zip`. It verifies the archives and their internal manifests, then checks saved matched-pair weighting from target summaries and the recorded boundary-event means against the native results. The calibration mean and all uncertainty are taken from the archive. No new fitting, matching, scoring or resampling.
