# Z07 · Where is the gap on f73?

**Body geometry predicts much of the early shift.** In 12 gaps the two masked readers independently put the estimated gap centre more than 1.5° before the halfway direction between eyes. The lettering fell closer to the body estimate in all 12. Mean absolute error fell from **4.68° to 1.55°**. A common shift on each side also worked well. Whether the writing follows individual bends remains open.

[Question](../../CONSOLIDATION_THROUGH_09/WORKLIST.md#z07) · [Earlier photographs and measurements](../../CONTINUATION_09/zodiac/README.md) · [Plan before scoring](plan.md)

![Two examples of straight interpolation across the masked band. The shift recovers the position on f73v.11 and misses much of it on f73r.11.](gap.jpg)

These examples were chosen after scoring. The green lines join the readers’ mean marks across the hidden interval. The dark dots on the right are a separate, unmasked tracing. The red bracket preserves the earlier ink limits, including the decision to omit an isolated dot on f73v.11. The crops show the same angular scale. Red brackets and triangles project positions vertically for clarity.

## What survived the mask?

All 32 label midpoints in the two circular sequences were already known to precede the eye split. Two separate AI readers saw [only the task](read.txt) and full-width masked strips for this comparison. Neither reported seeing lettering from the hidden band. Both worked from the same enhanced views. They marked each body's flanks just above and below the mask. **The mask also conceals the contours at writing height.** The test uses straight interpolation across that loss.

Of 32 gaps, 14 lacked at least one required mark. Three more exceeded the 25-column agreement limit on at least one crossing (f73r.9–10 and f73v.9). That leaves 9 of 16 on the front and 6 of 16 on the back. Among these 15, the estimates separated by more than 1.5° for both readers in the same direction on f73r.6, .12, .14–15, .18–20 and f73v.7, .10–11, .14–15. Three stayed closer together (f73r.11, .13 and f73v.6). All 15 estimates moved earlier.

**All three earlier secure misses fall outside the primary comparison.** The entire ink span on f73r.17, f73v.8 and f73v.9 fell short of the eye split even under the prior stress test. The first two lack crossings here. The third has a 35-column disagreement. Only f73v.9 returns at the looser threshold.

Signed error is the label midpoint minus the prediction, in degrees clockwise. A negative value puts the writing to the left in the strips. Each pair below gives **eyes → interpolated gap** with no fitted offset.

| Same gaps | n | Mean signed error | Median signed error | Mean absolute error |
|---|---:|---:|---:|---:|
| Separated on f73r | 7 | −4.29 → −1.66 | −3.94 → −0.90 | 4.29 → 1.66 |
| Separated on f73v | 5 | −5.24 → −1.20 | −5.25 → −1.01 | 5.24 → 1.41 |
| All separated | 12 | −4.68 → −1.46 | −5.00 → −0.96 | 4.68 → 1.55 |
| All eligible | 15 | −4.45 → −1.74 | −4.78 → −1.37 | 4.45 → 1.82 |

On the 12 separated gaps each reader alone gave mean absolute error 1.55° to two decimals. Moving the interpolation height from 360 to 340 or 380 gave 1.65° and 1.48° on those same 12. Allowing disagreements up to 50 columns gave 18 usable gaps and 15 separated, with mean absolute error 4.51° → 1.39° on the latter. All 15 primary gaps improved at the central height, yet **14 still fell early**.

The common height range is an approximation. The earlier `ink_y` picks lie outside 340–380 for six eligible labels, f73r.12 (385), .14 (391), .18 (397), .19 (392), f73v.6 (333) and .14 (391). A follow-up restriction to the nine within range gave 4.10° → 1.59° mean absolute error. Keeping a common range avoids tuning the hidden estimate to each label.

## A common lean or a local fit?

A follow-up check used only the masked geometry. Shift each eye split by the average displacement of the **other** eligible gaps on its side. This too improved all 15 relative to eyes alone. Mean absolute error was **1.96°**, just 0.14° above the local estimate. On the 12 separated cases the comparison was 2.07° versus 1.55°. Those cases were selected on the size of the local shift.

A second check asks whether the geometry tracks local differences once we know the usual position of the **writing**. Withhold one label. Add the median signed error on the other eligible labels of its side, separately for each predictor. Repeat for all 15. On f73r the corrected eyes gave 1.59° mean absolute error and the corrected interpolation 1.74°. On f73v the figures were 0.82° and 1.06°. After this correction the eyes performed slightly better on both sides. The differences are small and masked interpolation may miss real bends. Adjacent gaps share drawings, both panels belong to one leaf and the excluded poses could differ systematically.

## Checking the hidden shape

The analyst had already seen the writing and [traced visible body edges](open.csv) at y = 360 before receiving the readers’ results. In all 13 eligible gaps with both open edges readable, the straight estimate lay later than this tracing, by 1.95° on average. On f73r.11 the two readers agreed to within one column on all four crossings, yet their reconstruction missed the visible midpoint by 4.23°. Agreement on visible endpoints can coexist with a large error inside the mask. Across the 25 readable open gaps, the observed contours gave mean signed error +0.44° and mean absolute error 1.06°. This exposed check can share bias with the lettering measurements. It supplies no additional blind observations. No result establishes order of execution, ownership by a figure or star, or transfer to another leaf.

## Audit

[Reader A](readerA_Z.csv) · [Reader B](readerB_Z.csv) · [Predictions before joining the ink](predictions.csv) · [All rows](results.csv) · [Metrics](metrics.csv)

* Use Python 3 and run `python check.py --predict` then `python check.py` in this directory. [The calculation](check.py) verifies [the prior picks](../../CONTINUATION_09/zodiac/picks.csv). The first pass uses the face coordinates and IDs. The second joins the fixed endpoints and unmasked tracing. The analyst knew the earlier result throughout.
* [Generate the reader views](views.py) with `python views.py TIFF_DIRECTORY VIEWS_DIRECTORY`, then [recreate the plate](plate.py) with `python plate.py TIFF_DIRECTORY VIEWS_DIRECTORY`. Use Pillow, NumPy, SciPy and DejaVu Sans. Original scans from Yale University Library, Beinecke MS 408, [1006206](https://collections.library.yale.edu/catalog/2002046?child_oid=1006206) and [1006207](https://collections.library.yale.edu/catalog/2002046?child_oid=1006207). The script verifies the TIFF hashes.
* Same centres as in Continuation 09. Radius is 1100 − y in scan pixels. A on f73r starts 110 columns before north and B on f73v starts 85 before north. Add 1440 times the zero-based strip index, subtract the starting offset and divide by 16 for degrees. Reader and open coordinates refer to these strips. The [plan](plan.md) defines the common range. The hidden rows run from 282 through 425 on A and 282 through 417 on B. Contrast enhancement uses only the visible pixels on each side. The boundaries were chosen on exposed panels for coverage, fixed around each entire wheel.
* The fields `precedingR` and `followingL` give mean interpolated flanks at y = 360 in degrees. `missing` counts absent marks out of eight. `p360` is the mean projected centre over y = 340, 360, 380 by linearity. `visible` is the unmasked midpoint. `paired` requires primary eligibility and a readable open midpoint. `loo_mae` uses the median correction on the remaining rows of the specified side and subset. Rounding in the CSVs serves display only.

Reader JPEG hashes (SHA-256, Pillow 13.0.0, NumPy 2.3.5, SciPy 1.17.0)

- A.jpg `00b6e76a43dcb707ce6f7691761c879184f744cfebf638ec1777c9fd2aa08173`
- B.jpg `8549bc4d503edbfe297ec960009c956ebc7abfc83e88f30bae3cce4c3f669abb`
