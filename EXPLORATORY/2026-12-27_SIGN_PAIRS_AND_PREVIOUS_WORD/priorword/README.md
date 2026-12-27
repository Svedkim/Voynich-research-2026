# Can the previous group predict the next initial on another sheet?

**A small association survives a change of transcription. Its usefulness on a new sheet depends strongly on the prediction rule.** On the 95 Hand 1 herbal pages, the previous group's next-to-last sign carries more information about the next initial than expected when initials are reassigned locally. A simple predictor using it loses to one using just the final sign. After stronger smoothing chosen on training sheets, the gain is about three thousandths of a bit per boundary. On Bouchard's 12 focal sheets that simple extra-sign gain is absent in both readings.

**Confidence is high in the tabulations and moderate in the broad association.** Confidence is low that the same process accounts for the physical-sheet result. The strongest rival is a mixture of length, recurring phrases and local composition. Matching length reduces the apparent excess, but random partitions of the same sizes do nearly as much. A predictor fixed before seeing a new set of sheets that improved consistently across both rare and frequent combinations would strengthen the case for a transferable rule.

Completed exploration, 27 December 2026. All pages were previously exposed. ZL and IT are two readings of the same artifact. This is a separate probe using the Hand 1 sample, with different eligibility and coding from [Epilectrik 825](https://github.com/epilectrik/voynich/blob/c300af6dd773a1e842dfcabb50f22dc3afee13ae/phases/PHASE_825_COPYING_SCRIBE_ROUTING/INDEX.md). The concern about previous length also appears in [826](https://github.com/epilectrik/voynich/blob/c300af6dd773a1e842dfcabb50f22dc3afee13ae/phases/PHASE_826_COPYING_SCRIBE_ON_B/INDEX.md). We ran no new Currier B or generator test here.

## What survives local reassignment?

Measure the conditional mutual information between the penultimate sign and the following initial, given the final sign. Subtract its average under 499 local rearrangements. This subtraction matters. In ZL, sparse counts give 0.15781 bits directly, but the local reference already gives 0.14732. The difference is 0.01048.

| Measure in bits per boundary unless marked | ZL3b-n | IT2a-n |
| --- | ---: | ---: |
| Certain adjacent pairs, all eligible P0 groups | 5,621 | 6,087 |
| Excess over local reference | +.01048 | +.01326 |
| Rearrangements at least as high | 0/499 | 0/499 |
| Excess with previous length also fixed | +.00376 | +.00329 |
| Pairs in cells varying in both signs, original → length matched | 1,158 → 334 | 1,240 → 342 |
| Excess for two eligible Bouchard-style interior groups | +.01538 | +.01154 |
| Interior excess with previous length also fixed | +.00660 | +.00239 |

In a second simulation, imposing **random partitions** with precisely the same within-cell sizes as the length split yields +.00428 and +.00422. The loss of movable rows can do much of the work. This exercise cannot estimate a percentage caused by length. A further check removes pairs containing either of the 30 most frequent types. The broad excess stays positive at +.00792 and +.00814. Within the strict interior sample, it falls to +.00261 and +.00199, reached by 176 and 204 of 499 reassignments. Only 143 and 167 rows can contribute to that last shuffle. The focal sheets by themselves give a broad excess of +.00476 and +.00939, reached by 59 and 2 of 499 reassignments. These are exploratory ranks without multiplicity correction.

## A different question about prediction

For every sheet, train on the other 23 sheet identifiers and score the initial sign on the withheld sheet. The table gives the increase in average log probability in bits. Positive means better prediction. Re-pairing excess and held-out gain are different quantities.

| Added information and model | ZL | IT |
| --- | ---: | ---: |
| Penultimate sign beyond final, fixed smoothing 32 | −.01793 | −.01547 |
| Same comparison, fixed smoothing 128 | −.00135 | +.00030 |
| Same comparison, nested selection | +.00262 | +.00347 |
| Same nested comparison, 12 focal sheets scored | −.00195 | −.00014 |
| Penultimate sign beyond final and length, nested selection | +.00230 | +.00494 |
| Same length-adjusted comparison, 12 focal sheets scored | +.00162 | +.00487 |

The fixed model overfits rare endings. The nested model was added after inspecting this problem. Every outer sheet is excluded during parameter selection, but the decision to try stronger smoothing was informed by the overall results. These are estimates on development data. Neither the direction nor magnitude establishes that the writer made a choice using the penultimate sign.

### An apparent repetition effect mostly follows selection

At fixed strong smoothing with the previous length included, gains are much larger when the exact ordered pair of written groups occurs on another sheet. But calling a pair “seen” requires knowing the answer. After every local reassignment we therefore reclassified which ordered pairs had been seen elsewhere. The difference between seen and new pairs was .02721 bits in ZL and .02996 in IT. Reassignment alone gave .02772 and .03046. This split does not establish a repeated-phrase mechanism.

Across all rows the same fit improved over that length-matched reference by +.00108 and +.00109 bits. Among Bouchard-style interior pairs the advantage fell to +.00072 and +.00084, reached in 52 and 19 of 499 trials. The latter comparison is particularly relevant to the proposed link with the sheet result. The interior trials reuse the same pages. None measures a share of the 78.8% sheet statistic.

## Reproducible details

- The [working plan](PLAN.md) preceded the first fit. Read the pack verified in [previous.py](previous.py). The frame is the same 95 Hand 1 herbal pages as the independent Hand 1 reproduction. There are 24 sheet identifiers including incomplete or folded references. The 12 focal identifiers are A1–3, B1–3, C1–3, D3, E3 and G3. The other 12 are comparison material. M1 and all of T are excluded at headers. For each P0 line take first offered readings and group ch, sh, cth, ckh, cph and cfh as single signs. Discard pairs touching an unreadable sign. Require precisely one period separator, preserving original group positions. Never bridge a line, drawing, comma or skipped group.
- The raw arm keeps leading q. The normalized arm removes q before o on groups longer than two signs. Interior additionally requires both groups to retain three or more signs, neither at a line edge nor adjacent to drawings. The long arm requires at least three previous signs on raw groups. A one-sign predecessor receives a dedicated missing penultimate symbol.
- The local shuffle holds page side, first/interior/final boundary zone, paragraph-opening line flag, previous first sign and previous last sign fixed. The first boundary takes precedence for a two-group line. The length check adds exact preceding sign count. Reassign the successor initial within each cell, skipping cells constant in either relevant sign. Trials preserve pair-table margins and do not generate coherent synthetic lines. [Reference results](reference.csv) include the number of eligible rows and one-sided ranks with add-one correction. [Secondary controls](controls.csv) use a different fixed seed, a fresh random split of the same sizes on each trial, and separate reruns on focal pages or after corpus-wide exclusion of the 30 most frequent types by combined predecessor and successor appearances.
- The last-sign model smooths the training marginal with half a count per possible initial over a fixed 32-slot alphabet including spare slots. For any context with n training cases, probability is (initial count + a × parent probability) / (n + a). The last sign uses a = 16. Fixed extensions use 32, with 8 and 128 sensitivities. The length model adds length to the final sign, and the next extension also adds the penultimate sign. See [prediction](prediction.csv) and [sheet contributions](sheets.csv). The last column pair in prediction.csv removes one sheet from scoring only. Frequency filters there use training counts.
- [Nested selection](controls.py) compares omission with 8, 32, 128, 512 and 2048 pseudo-counts by inner leave-sheet-out summed log score. In each outer training set, choose penultimate and length extensions separately, then the additional penultimate extension over the chosen length fit. See [nested results](nested.csv) and [fold choices](nested_folds.csv). The short labels pen, len and extra name the three gains in that order. [Separate counting code](check.py) verifies each held-out score at the selected settings and computes [training-defined strata](strata.csv).
- The [selection check](repeats.py) reassigns entire successor groups and refits the prediction counts with smoothing held fixed at 512 for penultimate and 2048 for length where included. These values were chosen after seeing the nested selections. Because the seen classification uses the whole spelling, the check permits swaps whenever whole groups vary on both sides. Every trial reclassifies the ordered pair relative to the training sheets. [Full results](repeats.csv) include observed counts and the mean of the simulated counts.
- The second fitting pass, random-size control and reclassification check followed inspection. No fresh sample was reserved. A higher score than shuffled data can coexist with a loss against a simpler predictor. A shuffle result is conditional on its exchangeability assumptions. Dependence between overlapping pairs and within-page drift remain possible.

### Replay

Python 3.12.16 and NumPy 2.3.5 were used. Run beside the scripts. Generated CSVs are overwritten. The optional second argument to check.py is the directory containing the preceding sheet study's hand1.py and verifies every normalized line against that reader.

```sh
python3 -B previous.py /path/to/voynich_transliteration_corpus_pack_v1.txt
python3 -B controls.py /path/to/voynich_transliteration_corpus_pack_v1.txt
python3 -B repeats.py /path/to/voynich_transliteration_corpus_pack_v1.txt
python3 -B check.py /path/to/voynich_transliteration_corpus_pack_v1.txt /path/to/directory/containing/hand1
```
