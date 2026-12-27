# Can a straight depth trend account for the alignment between the halves?

This exploratory calculation uses three existing CSVs from [the 25-sheet study](../../2026-12-26_SHEET_COMPOSITION/). It changes neither the sample nor the original measurements. Run the following with Python 3.10+ and pass the directory containing `pair_scores.csv`, `four_pairs.csv` and `inventories.csv`. Both scripts verify the relevant input hashes. Tables are regenerated beside the scripts.

```sh
python3 curvature.py /path/to/2026-12-26_SHEET_COMPOSITION
python3 check.py /path/to/2026-12-26_SHEET_COMPOSITION
```

## Keep each physical sheet intact

Imagine moving the intact sheet containing folios 3 and 6 deeper into its gathering, exchanging it with another suitable sheet. All the writing that belonged together still belongs together. The depth labels, including their relation to other sheets, change. If vocabulary drifts steadily in the same way on both halves, the actual order should align their changes more strongly than most alternatives. A benefit specific to each sheet can persist in any arrangement.

In each original matched block we assign the observed depth labels to intact sheets in every possible way. We retain the gaps in the observed depths and keep orientation fixed. A two-sheet block has a single contrast and any assignment gives exactly the same linear alignment. Such blocks contribute a constant, so we omit their duplicate labelings. Five three-sheet blocks and a four-sheet block allow 6⁵ × 24 = 186,624 joint assignments of labels, including ties. They represent 19 sheets across six gatherings. The full 25-sheet scores retain original sheet weighting. No claim is made that historical binding was random, that these assignments are independent or that a rank is a probability of a proposed history.

## Scoring

Let Sᵢⱼ be the score for earlier half i against later half j, in a block of k sheets. For the four-page count this is the dot product of binary vectors recording which spellings occur on both pages of each leaf. For overall cosine use the average of the two unit-length binary page vectors on each leaf. The inner and outer comparisons instead use single page vectors. In the whole-face variant the vectors describe spellings common to both pages on one parchment face.

Let c contain the physical depths minus their block mean. Let I be the identity and J the matrix with every entry equal to 1/k. Define

- H = I − J, the centring matrix.
- L = ccᵀ/(cᵀc), the orthogonal projection on the linear trend.
- R = H − L, the projection retaining departures from a straight line.

The original diagonal minus off-diagonal mean is trace(HS)/(k−1). By addition, this is exactly trace(LS)/(k−1) plus trace(RS)/(k−1). The two pieces are recorded in `by_group.csv` as `trend_component` and `residual_component`. Their sheet-weighted averages appear in `summary.csv`. If every true pair scores an extra unit, that alone contributes 1/(k−1) to the first component. With these block sizes it puts 59.33% of the total in the linear direction. **An allocation to that direction does not measure the share caused by a gradient.** The average across orderings is the sheet-weighted average of each block's actual gain divided by k−1.

For k ≥ 3, `residual_score` is trace(RS)/(k−2), on the scale where a constant one-unit diagonal increment gives one. This is the residual association per remaining direction after fitting separate straight lines for each spelling to the two halves. For three equally spaced sheets the residual direction is proportional to (1, −2, 1). For depths 1, 3, 4 it is proportional to (1, −3, 2). Only C has four depths, so it alone can remove a quadratic and still retain one contrast, proportional to (−1, 3, −3, 1). Those values appear in `cubic`. The secondary `reversal` score is minus the average dot product of successive first differences on different halves over triples of consecutive available depths, averaging in both directions. Positive values indicate changes that tend to reverse across the two intervals. Neither score can exclude curved or abrupt depth effects, changes in topic, correlated residuals or chance. Straight change refers to expected spelling features on the chosen scale, a stronger condition than a generic smooth process.

The `block_mean_residual` column weights informative blocks equally. `omit_one_min` and `omit_one_max` give its range dropping one informative block. `ordering_mean` and `upper_fraction` refer to the weighted trend component only. All comparisons count ties within 1e−10. The `hand1` and `herbal` ordering ranks coincide because the additional Hand 2 herbal block has only two depths.

## What changed

| Score | Original gain | Linear component | Other component | Linear mean over orderings | At least as aligned |
| --- | ---: | ---: | ---: | ---: | ---: |
| Four-page count | 1.35333 | 0.88962 | 0.46371 | 0.81444 | 26.20% |
| Overall cosine | .01424 | .00851 | .00573 | .00878 | 56.03% |
| Inside | .01784 | .00696 | .01088 | .00979 | 91.57% |
| Outside | .02223 | .01884 | .00339 | .01436 | 5.70% |
| Opposite faces | .00845 | .00413 | .00433 | .00548 | 69.99% |

The actual order is ordinary on the broad measures. Four-page residual scores are positive in five of six gatherings and overall cosine residual scores in four of six. The bathing group raises the mean count residual from 0.476 to 1.230. The herbal-only count ordering rank is 8.23%. This is a small sample with just seven residual directions. A position effect capable of differing arbitrarily at each depth and a sheet-specific effect remain mathematically inseparable.

**Follow-up selected after seeing the face ranks.** Outside minus inside linear alignment is .01188, versus an ordering mean of .00456. Only 560 of 186,624 arrangements equal or exceed this difference. The upper fraction ranges from 0.41% to 0.90% on omission of one informative block at a time. Equalising text budgets gives 3.06% and excluding line edges gives 3.40%. Weighting by frequency gives 20.14% and excluding types found on a leaf's reverse gives 62.05%. This orientation contrast concerns how association is distributed over depths. It does not show an overall outside advantage or establish writing order. It was selected retrospectively among many related diagnostics. Treat as a lead.

## Verification

`check.py` independently reconstructs the main scores from the inventories, bypasses rounded pair-score files and enumerates the Cartesian product directly. For each unordered pair i,j it computes the total loss from exchanging the two late leaves, Dᵢⱼ = Sᵢᵢ + Sⱼⱼ − Sᵢⱼ − Sⱼᵢ. The block gain is half the mean loss. The trend score is −Σ₍ᵢ<ⱼ₎ cᵢ cⱼ Dᵢⱼ / Σᵢ cᵢ², where the numerator sums over unordered pairs. The script checks the six main gains, trend components and ordering ranks. `check.csv` includes omissions and the fraction whose absolute distance from the ordering mean is at least the observed distance. This is a computational check on shared data.
