# r84 · Which directional signal did Stage 8 find?

**The choice of comparator changes the answer.** The previous line supplied slightly more one-edit relatives than expected under paragraph shuffling. The raw rate was higher in reversed paragraphs. A forward advantage appeared when each direction used its own older lines as a baseline. The later matched MU1 comparison did not sustain the single-character lead.

## Experiment 6 · Transformed forms

The Step 4A ZL export contains 3,986 lines. E6 used 3,885 P0 lines to define a vocabulary of 7,955 types. It compared lines within 635 page-by-paragraph groups containing at least three P0 lines. Each target from the third line onward had two to four preceding candidates. Lag 1 is the nearest candidate. Lags 2–4 are the available older ones. **Reverse** repeats this procedure after reversing line order within each paragraph, preserving spelling and order inside lines. The two directions share paragraphs but can use different targets, source opportunities and edge positions.

A candidate contributes a source type at most once per target. It is *private* if neither it nor any relative occurs in the other candidate lines. It scores a hit when at least one relative occurs in the target. Exact repetition alone earns no hit here. Each relation defines its own private set.

| Relation | Definition | Types with a relative | Lag-1 private opportunities F / R | Eligible source rankings F / R |
|---|---|---:|---:|---:|
| ED1 | One transcription-character insertion, deletion or substitution | 6,451 | 13,406 / 13,517 | 2,480 / 2,472 |
| Sibling | Distinct valid Step4B types of like pattern matching all but one active component, at character distance ≤2 | 4,582 | 13,327 / 13,495 | 2,475 / 2,477 |
| Union | Either relation, overlapping hits counted once | 6,797 | 11,555 / 11,766 | 2,460 / 2,457 |

Sibling patterns require valid three-layer and soft/hard parses with filled active components. HS uses midfix and suffix, SH uses prefix and midfix, and SHS uses all three. ED1 uses ordinary characters. Step 4C's analytical EVA edit units and exact-inclusive proximity measure differ.

### Original comparisons

| Relation | Measure | Forward | Reverse | F − R [paired 95% interval] | Shuffle mean |
|---|---|---:|---:|---:|---:|
| ED1 | Lag 1 | 0.121214 | 0.125176 | −0.003961 [−0.010023, 0.001802] | 0.115226 |
| Sibling | Lag 1 | 0.104300 | 0.113968 | −0.009669 [−0.015252, −0.003910] | 0.100501 |
| Union | Lag 1 | 0.167200 | 0.175081 | −0.007880 [−0.015678, −0.000198] | 0.159390 |
| ED1 | Lag 1 − older mean | 0.044213 | 0.035740 | **+0.008473** [0.000842, 0.015747] | 0.032398 |
| Sibling | Lag 1 − older mean | 0.041967 | 0.043815 | −0.001848 [−0.008446, 0.004946] | 0.031453 |
| Union | Lag 1 − older mean | 0.064902 | 0.055526 | **+0.009376** [0.000387, 0.018627] | 0.048277 |
| ED1 | Lag 1 − best older | −0.035867 | −0.053240 | **+0.017372** [0.007523, 0.027077] | −0.049979 |
| Sibling | Lag 1 − best older | −0.032525 | −0.040632 | +0.008107 [−0.001752, 0.017919] | −0.044877 |
| Union | Lag 1 − best older | −0.049131 | −0.064625 | **+0.015493** [0.001559, 0.029131] | −0.064219 |
| ED1 | Source hit | 0.394993 | 0.380191 | +0.014802 [−0.003835, 0.032528] | 0.369672 |
| Sibling | Source hit | 0.381818 | 0.389416 | −0.007598 [−0.026376, 0.011186] | 0.362563 |
| Union | Source hit | 0.399763 | 0.389228 | +0.010535 [−0.008335, 0.029424] | 0.377624 |

- **Lag 1 − older mean** subtracts the unweighted mean of three separately pooled rates at lags 2, 3 and 4 from the pooled lag-1 rate. For the union those older rates were 0.120753, 0.097687, 0.088456 forward and 0.142273, 0.113607, 0.102786 reverse. Reversal raises the older baseline more than lag 1. That explains the sign change. **+0.9376 percentage points** measures this difference of contrasts. It does not estimate a copying frequency.
- **Lag 1 − best older** compares private-type hit fractions within a target and averages the differences. **Source hit** credits lag 1 for the highest fraction, splitting ties equally. Both require scorable lag 1 and at least one scorable older candidate. The mean lag-1 score falls below the mean best-older score in both directions for each relation. None of the source-hit directional intervals excludes zero.
- The **shuffle** baseline used 100 within-paragraph reorderings with opening and final lines fixed for lengths above three. Three-line groups could shuffle fully. The census used 500 paragraph bootstraps for the forward metrics. The **directional addendum** used 2,000 paired paragraph bootstraps for the displayed differences. Its exploratory forward criterion required a positive difference and an interval excluding zero. The raw sibling and union intervals favor the reversed ordering on this metric. Reversal also changes the comparison population, so this cannot identify reverse copying. The relations and measures overlap.

## Exact repetition and calibration

The earlier [Step 4C comparison](november.md) measured exact single-token carryover. **E6 had no separate exact-token arm.** E5 addressed ordered exact transfer on the same P0 base and 635 paragraphs. Across 2,484 target comparisons it ranked the preceding line against up to three older lines. Ordered overlap combined same-position token matches divided by longer line length (weight 0.35) and bigram and trigram set Jaccard (0.40, 0.25). A private phrase was a distinct contiguous n-gram on the preceding line absent from those older lines.

| E5 measure | Observed | Reverse order | Shuffle mean | Upper-tail p |
|---|---:|---:|---:|---:|
| Previous overlap − best older | −0.002521 | −0.002547 | −0.002775 | 0.2709 |
| Previous source hit, split ties | 0.339942 | 0.341519 | 0.338270 | 0.3466 |
| Private bigrams pooled | 0.001342 | 0.001128 | 0.001325 | 0.4781 |
| Private trigrams pooled | 0.000062 | 0 | 0.000031 | 0.4024 |

The symmetric E5 check required two outer context lines on each side of the adjacent pair and private material in both directions. Mean forward minus backward inheritance was +0.000106 [−0.000137, 0.000410] over 1,036 bigram pairs and 0 [0, 0] over 1,022 trigram pairs. The latter resampling result reflects no observed hits. E5 used 250 paragraph shuffles and 500 paragraph bootstraps. No substantial corpus-wide exact near-copy footprint emerged. Weak, occasional or transformed reuse remains possible.

E1–E4 were synthetic. Slow drift mimicked adjacency, paragraph-organized state could mimic boundary effects, and weak direct transfer remained hard to separate. The **directional-copying bundle is E4**. In that calibration the predecessor score separated a planted strength of 0.35 from rivals with AUC 0.9997, falling to 0.7818 at 0.10. These figures apply only to those simulations.

## Disposition and verification

Retain `EXPLORATORY_COMPLETE` for E1–E6 and `EXPLORATORY_SEQUENCE_MERGED_PAUSED` for the sequence. Preserve the suspended large design and invalid R0 nonresult. FIND-04 is exploratory history. [MU1](mu_gm.md) held the target fixed while matching source opportunities and clustering by page. The matched ED1 estimate was −0.004509 [−0.021418, +0.012233]. It does not establish direction or explain which adjustment changed the result. The union overlaps ED1 and has no positive matched extension.

The [saved comparison extract](stage8.csv) includes all eight E5 summary rows and twelve E6 directional rows. E5 symmetric rows already represent differences. Forward bootstrap columns refer to the original 500 draws, paired columns to the E6 addendum. The paired tail is the addendum's add-one fraction of nonpositive bootstrap differences. Blank cells are inapplicable or unavailable. The E6 export gives lag 2–4 rates without those lags' opportunity counts. E5 gives pooled private rates without their total phrase counts. Its top-100 file is selective. No missing denominators were inferred.

The v8.8.49 roots `stage8_small_experiment_sequence_v0_1` (experiments and source_artifacts) and `stage8_status_v4_4` preserve the scope. The E5 `directional_inheritance_census` and E6 `transformed_inheritance_complete` ZIPs contain the census JSON files and original definitions in `paragraph_measurements`, `paragraph_statistics` and `aggregate`. The E6 ZIP also holds the directionality JSON and complete synthesis. [extract_stage8.py](extract_stage8.py) checks the three JSON digests and original arithmetic. It reads no manuscript records.

```sh
python3 extract_stage8.py voynich_stage8_directional_inheritance_census_bundle_v0.1.zip \
  voynich_stage8_transformed_inheritance_complete_bundle_v0.1.zip > stage8_check.csv
cmp stage8_check.csv stage8.csv
```
