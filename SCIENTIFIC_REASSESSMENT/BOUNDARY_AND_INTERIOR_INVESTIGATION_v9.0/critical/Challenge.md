# Can a shared condition explain the two facing letters?

**Yes, as a statistical description.** Four types of gap, each with independent distributions for the two facing letters, reproduce nearly all the ordering score. Neither the number of actual historical categories nor a direction of influence is identified. Ordinary position, length and paragraph effects by themselves have a harder time explaining the association.

## Is the advantage really at the join?

Take two observed pairs of groups, AB and CD. Ask which pairing the other sheets favour, AB with CD, or AD with CB. Count **only the two joins in question**. Every left ending and every right beginning appears once on either side of the choice. Any model based on separate marginal frequencies therefore ties. For each pair, multiply the two relevant counts after adding one to each. A tie earns half.

Cut at drawings and omit the first and last groups of each uninterrupted stretch as test sites. Match lengths of A with C and B with D. Use all other physical sheets to learn the table, including joins near ends. A paragraph here means the same Step 4A paragraph index on the same page side. Matching row role requires agreement on the paragraph start and last flags. Ordinal means exact group position from the left of the row.

| Matched choices | Wins | Ties | Losses | Score |
|---|---:|---:|---:|---:|
| Same row, disjoint joins in one stretch | 414 | 607 | 149 | 61.33% |
| Different rows of same paragraph | 4,240 | 6,712 | 1,623 | 60.41% |
| Also same row role and ordinal | 424 | 706 | 152 | 60.61% |
| Also same total number of groups in row | 150 | 244 | 53 | 60.85% |
| Same paragraph, role and ordinal, using the two **outward** letters | 286 | 737 | 259 | 51.05% |

For the last row, pair the end of B with the start of A and learn that relation afresh. It uses the same 1,282 placements as the third row. Of 48 contributing sheets, 34 scored above half on the inward comparison. The 356 Q20 comparisons scored 60.53%.

**Skip one group.** Require that the next two groups are also interior and both lengths match across rows, keeping paragraph, row role, and ordinal fixed. Just 202 comparisons from 269 rows remain. For the immediate next beginning, the result is 70 wins, 106 ties and 26 losses (60.89%). Learning anew for the beginning one group farther away gives 45 wins, 110 ties and 47 losses (49.50%). This is evidence for proximity. These searches cannot exclude a local condition changing at each gap.

[Crossed.csv](Crossed.csv) gives all tests, including distances three and four. Lag −1 uses the outward letters. The two `ordinal_common` rows use identical starting positions. The `outer` suffix instead matches the two outward letters while scoring the inward ones. Forced ties have identical two endings or identical two beginnings.

## What if we hold every other letter fixed?

Demand that both left spellings agree up to the final letter and both right spellings agree after their first. For example, `qotal shedy` on f103r.1 and `qotar chedy` on f104v.9 allow the alternative `qotal chedy` with `qotar shedy`. Here the table slightly prefers the wrong pairing. This is a selected illustration.

Across different rows of one paragraph there are **159 comparisons and only 13 decisions**, six right and seven wrong. All 39 Q20 comparisons tie. Expanding to the same physical sheet while matching illustration, Currier and hand gives 37 right and 47 wrong among 1,300 comparisons. Such restrictions select specific families of spelling variants.

To find more opportunities, compare across different sheets within section, Currier and hand. Exclude both sheets from training. The table gets 193 right and 156 wrong, with 3,523 ties. In Q20 it gets 64 right and 55 wrong with 943 ties. Restricting both groups to at least three letters leaves 116 right and 88 wrong across the manuscript. The evidence is much thinner than the original swap count suggests. With most placements tied, neither the absence nor the size of a direct letter effect is settled.

[CrossSheet.csv](CrossSheet.csv) counts each comparison and also gives equal weight to each distinct pair of retained letter strings among decisions. The model confidence is the larger product divided by the sum of both products. It assumes the two placements would otherwise be equally likely. [Alternatives.csv](Alternatives.csv) records all 349 decisive examples and one-based group positions. A positive sign favours the manuscript.

## How little joint structure will work?

Suppose a gap has a hidden type. Given the type, draw its left ending and right beginning separately. Mixing these distributions lets the two letters be associated even though neither is drawn from the other. In one two-type fit to all the data, one type favours endings `n` and `r` (64% combined) and beginnings `c` and `o` (58% combined). The other favours ending `y` (70%) and gives beginning `q` a 28% share. These profiles are illustrative and nonunique.

Refit on other sheets for each prediction. Return to the original test of exchanging two unequal, equal-length interior spellings, scoring all affected joins. Also score the probability assigned to each held-out join, in bits gained over a single independent distribution. These test different things. A close decision counts as much as a strong one for swaps, while probabilities matter for bits.

| Gap model | All 11,979 swaps | Bits/join¹ (27,314) | Q20 only, 4,901 swaps | Bits/join¹ (9,009) |
|---|---:|---:|---:|---:|
| One type | 50.00% | 0 | 50.00% | 0 |
| Two | 66.66% | .1227 | 69.35% | .1436 |
| Three | 68.14% | .1311 | 71.03% | .1690 |
| Four | 69.18% | .1479 | 71.66% | .1924 |
| Six | 69.31% | .1549 | 72.11% | .2121 |
| Full joint table | 69.74% | .1554 | 71.88% | .2103 |

¹ Mean gain **per join**, with join counts shown for scale. The Q20 columns train on the other five star sheets alone. The first two columns use all other manuscript sheets. In Q20, four types and the full table disagree on 239 choices. The four-type version gets 114 of those right and 125 wrong. Six types win 44 disagreements and lose 33. Small differences across this exploratory range give no secure ranking.

The mixture learns from the same pairs as the full table. It compresses the association without supplying independent evidence that a gap type existed. It models individual joins only. It cannot by itself generate plausible whole groups, enforce agreement of the two ends of a single-letter group or explain the sequence of types. A distinguishing test would require a third observable feature predicted by the proposed shared condition independently of those two letters.

## Replay and limits

Run `python challenge.py /path/to/project_sources [output_directory]` with Python 3.12 and NumPy 2.3. [challenge.py](challenge.py) checks the 01 JSONL digest. [Mixtures.csv](Mixtures.csv) uses `Q20_only` for training solely on star sheets and `Q20` for star evaluations trained on all other sheets. [Profiles.csv](Profiles.csv) gives full-data descriptive fits only.

The end and start alphabets are fixed to those observed in Step 4A. Add one per cell. Fit each mixture to that smoothed joint table by 180 expectation-maximization iterations from each of three deterministic starts, choosing highest training likelihood. The model probability sums the products of type share and two type-specific letter frequencies. The independent baseline multiplies the smoothed table margins. Scores use overlapping rows, repeated spellings and overlapping training sets. These are exploratory diagnostics, without independent-trial significance claims. EVA letters and spaces are transcription units.
