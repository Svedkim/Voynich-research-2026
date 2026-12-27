# Where the preceding line ends

**Study 146 · Independent photographic remeasurement · 15 December 2026 · For author review**

**The strongest result is a change in how high the scribe drew the same kind of sign.** When the line above ended partway across a paragraph opening, the crossbar of a two-legged sign usually sat higher on the open side. One-legged forms also occurred more often there. That second result depends more heavily on two pages and on how we control for horizontal position.

[Plan before joining the readings](PLAN.md) · [Methods and replay](METHODS.md) · [Results](results/tests.csv) · [All matched comparisons](results/pairs.csv) · [Bouchard’s report](https://github.com/alxbouchard/voynich-research/blob/60f94b7a95dd80cea1a5ba2f0c4f37c50a3feabe/research/2026-12-15-blanc-au-dessus/RAPPORT.md)

## What the photographs show

Take a paragraph that begins immediately below a short final line. Compare the two sides of that upper line's endpoint. The examples below show the same transcribed sign, EVA k, twice on each lower line. The brackets measure the height of the connecting stroke above the mean level of the two feet. The lower pair reverses the usual direction.

![Two measured pairs of gallows on f114v and f115v, including a reversal](results/examples.jpg)

Across 97 lines with comparable crossbars on both sides, we compared the median height for each sign separately. Nine lines contributed both signs. The ratios below are medians of within-line ratios. The examples were selected after analysis.

| Sign | Higher on the open side in our reading | Median increase | Bouchard’s corresponding count |
|---|---:|---:|---:|
| k | 60 / 69 | 16.8% | 61 / 72 |
| t | 31 / 37 | 15.7% | 27 / 38 |

Our detector used the feet of the two stems. Bouchard used a local baseline from the surrounding writing. The measurements differ in definition and eligibility. The shared direction matters more than the numerical difference between estimates.

## Two questions, two answers

We used Yale TIFFs of 21 page sides from quire 20, attributed to one hand. The study holds the type of line fixed by selecting interior paragraph openings and excluding the first group. The boundary is the horizontal end of the writing above. A point before it may still lie under an internal gap.

| Position relative to the endpoint | One-legged signs among readable targets | Share | Median whole-sign height, separately readable sample |
|---|---:|---:|---:|
| At least 60 px before | 68 / 510 | 13.3% | 58 px, n = 447 |
| Between the cutoffs | 14 / 61 | 23.0% | 62 px, n = 51 |
| At least 60 px beyond | 114 / 369 | 30.9% | 66 px, n = 267 |

The raw one-legged difference is **17.6 percentage points**. Bouchard reported 13.7% and 30.9%. Raw height mixes different signs. The adjusted comparisons below account for the usual height of each type on each page and compare deviations within lines.

| Photographic outcome | Targets | Positive page sides | Positive bifolios | Shuffles at least as high / 19,999 | One-sided p |
|---|---:|---:|---:|---:|---:|
| One-legged form | 940 | 14 / 21 | 6 / 6 | 8 | .00045 |
| Whole-sign height | 765 | 18 / 21 | 6 / 6 | 0 | .00005 |
| Crossbar height, secondary | 712 | 19 / 21 | 6 / 6 | 0 | .00005 |

Both primary outcomes meet the recorded criteria. Removing any one bifolio leaves a positive score. The smallest remaining scores are 12.68 for form and 6.38 for whole height. Scores have different units. The permutation probabilities assume upper endpoints are exchangeable among eligible lines on the same page side. They address this particular comparison on familiar pages.

## Which finding survives closer scrutiny?

- **Height is more stable.** Remove f104r and f113r, the two largest contributors to Bouchard's form result. Whole-sign and crossbar height still each give p = .00005. The form score drops from 17.97 to 8.44 and p rises to .04165, outside the planned .005 threshold. The two pages contribute 53% of our net form score. Their removal is a sensitivity check, not a fresh test on unseen pages.
- **Position matters.** Assigning the upper endpoint of the previous or next eligible paragraph on that side removes the positive result for both primary measures. An exploratory check subtracting a separate straight-line trend across each opening still supports height. Form gives p = .00725. This adjustment can also remove part of a real effect. It does not isolate a causal mechanism.
- **Cropping matters.** The original ruler views yielded usable class-specific heights for 701/744 double stems but only 64/196 single stems. Wider views independently recovered 146 of 151 missing visual readings. Retaining the original readings and filling eligible gaps increases the analysed sample to 881, including 161 single stems. The adjusted height result holds there and among double stems alone, both p = .00005. These are supplementary checks.
- **Line identification matters.** The upper-line reader supplied 185 of 186 endpoints. Two confident readings diverged by over 400 pixels from the source, at f112r.31 and f114v.8. Crowded or sloping lines can lead the eye onto a neighbouring row. We retained the original decisions. Omitting both lines gives p = .00070 for form and .00005 for height. See [additional checks](results/extra_checks.csv).

## A transcription lead

At **f105r.17, group 8**, both stem readers and the wider-view reader saw a single main downstroke. The pinned table follows ZL’s `qokchedy`. IT has `qopchedy`, consistent with the photograph. At **f107v.32, group 8**, the reader who distinguished loop shapes preferred k, agreeing with IT and RF’s `okedy` where ZL has `otedy`. This second difference preserves two stems. [Yale f105r detail](https://collections.library.yale.edu/iiif/2/1006258/1680,1430,430,260/full/0/default.jpg) · [Yale f107v detail](https://collections.library.yale.edu/iiif/2/1006263/1850,1990,400,255/full/0/default.jpg)

These are localized disagreements among existing readings. No transcription was amended. The single-stem subtype labels in the raw reader file follow a reversed naming convention, explained in [Methods](METHODS.md). The downstroke contrast is unaffected.

## Scientific judgment

The [earlier assessment](../2026-12-14_v8.8.50/README.md#L171-L186) compared opening and later lines. Here the association follows a moving boundary **within** openings. This makes available room a relevant control for graphical comparisons, especially when comparing apparent scribal habits. It leaves open whether a writer selected another sign, placed a different word there, adjusted the previous line or planned both lines together.

The clearest observation is variation **within** k and t. Treating p as a replacement for k, or f as a replacement for t, would require independent evidence that they served the same function in otherwise matched contexts. This study supplies no such equivalence and gives no reading of the text.

**Scope.** This is an independent remeasurement on the same photographs and inherited sample, with separate AI readers and new code. It does not establish transfer to a different hand or quire. The earlier f115r worked example is outside the frame. The decision to resume writing after an illustration remains unresolved. The v8.8.50 corpus, prior decisions, Senior pause and Junior independence are unchanged.
