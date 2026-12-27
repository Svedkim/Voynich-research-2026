# Can a familiar text lose its phrases?

**Yes, to a substantial degree.** A direct comparison with nine narratives, three historical cookery texts, Latin prose and Finnish verse leaves Q20 at the bottom of the range for exact triples. Giving some ordinary texts the same distribution of written forms as Q20 can remove most of this contrast. Another difference survives the tested changes. In Q20, the last character of one group and first of the next predict relative order well even where whole-pair counts are silent.

These are exploratory diagnostics designed during the investigation. The three comparisons use the same central 10,093 consecutive tokens of each reference, placed on the Q20 line-length sequence. Layout, page and sheet labels are imposed on the references. No natural paragraph, page break or historical spelling equivalence is assumed. Our [other anonymous test](../grammar/Grammar.md) uses different lengths and fills from the beginning.

## 1 · What repeats at the same sample size?

| Text | Forms | Once | Repeated pairs | Repeated triples | Repeated fours | Same continuation given two chances |
|---|---:|---:|---:|---:|---:|---:|
| Q20 | 3,393 | 2,468 | 394 | 14 | 0 | 3/246 |
| Latin, Gallic War | 3,846 | 2,575 | 471 | 50 | 4 | 29/276 |
| Finnish, Kalevala | 5,377 | 3,870 | 505 | 227 | 121 | 121/283 |
| The Forme of Cury | 1,118 | 579 | 1,072 | 785 | 369 | 109/433 |
| Le Viandier | 1,395 | 683 | 1,164 | 564 | 215 | 110/522 |
| The Accomplisht Cook | 955 | 381 | 1,204 | 860 | 417 | 125/457 |
| Emma | 1,643 | 853 | 1,033 | 330 | 74 | 97/499 |
| Moby-Dick | 2,752 | 1,794 | 724 | 149 | 20 | 46/386 |

A form is a distinct literal spelling. A repeated sequence counts once if it occurs at least twice within the sample, windows remaining on a single line. The last column only considers pairs with exactly two observable next groups. Additional line-final pairs are irrelevant. In Latin, 255 triple starts have both constituent pairs repeated somewhere, close to Q20's 242. Yet 102 of those Latin starts repeat the entire triple against 29 in Q20. The Finnish example shows why vocabulary size alone cannot explain the absolute number of repeated expressions. Genre and formulaic composition can matter.

The nine literary samples have 149–394 repeated triples. This version preserves Unicode letters. The earlier chat comparison used ASCII for the English material, which slightly changes two samples. [All samples and offsets](Panel.csv)

## 2 · What if a familiar word can have several different spellings?

Keep every word in place. Replace occurrences of the same word by several distinct labels, with no label ever assigned to two different words. Knowing the table of labels would recover every original word in order. Match **all 3,393 Q20 frequencies exactly**, from 179 occurrences of the most frequent form down to the 2,468 singletons. This also matches every statistic calculated solely from the sorted frequencies. We do not match the inventory of letters or length distribution.

Take label frequencies from largest down. Assign each to an original word with enough unallocated occurrences. In the first version choose the word with the most occurrences left. In the second, choose the tightest fit, with ties resolved by first occurrence. Both succeed on all nine narratives and three cookery editions. The Latin and Finnish samples already have more forms than Q20, making an exact match by splitting alone impossible. Within each word, assign its labels uniformly without replacement, ignoring context. Repeat 399 times with fresh assignments for each allocation. The two rules are illustrative, with no historical motivation. The tight rule can leave a common word almost entirely in singleton labels. This is an intentionally extreme check.

| Text | Original repeated triples | Most remaining, median [middle 95%] | Tight fit, median [middle 95%] |
|---|---:|---:|---:|
| Emma | 330 | 30 [21–40] | 102 [92–112] |
| Sense and Sensibility | 207 | 15 [8–22] | 65 [58–72] |
| Moby-Dick | 149 | 17 [9–25] | 32 [26–39] |
| The Forme of Cury | 785 | 32 [23–43] | 110 [99–121] |
| Le Viandier | 564 | 62 [49–77] | 158 [147–168] |
| The Accomplisht Cook | 860 | 39 [29–52] | 168 [157–179] |

The count 14 is inside several narrative ranges. None of these cookery ranges includes 14. More importantly, the two allocations have identical frequency distributions and markedly different results. **The distribution of variation over the original vocabulary matters.** No inverse grouping of Voynich forms follows. [Simulation summaries](Split.csv)

## 3 · What still predicts order?

Divide Q20 into its six physical sheets. Learn adjacent-pair counts on five and evaluate the sixth, rotating through all six. Hold both line ends fixed. Compare recorded order to every swap of two distinct equal-length interior forms on that line. Score each order by multiplying one plus the training count of each changed transition. Ties count half. All columns in a row see the same comparisons.

| Text | Swaps | Last → first character | Whole group → whole group |
|---|---:|---:|---:|
| Q20 | 4,901 | **71.88%** | **54.94%** |
| Gallic War | 2,707 | 60.27% | 63.76% |
| Kalevala | 3,707 | 52.94% | 58.62% |
| The Forme of Cury | 4,045 | 75.88% | 90.66% |
| Le Viandier | 3,475 | 65.76% | 86.95% |
| The Accomplisht Cook | 4,356 | 71.09% | 91.20% |
| Emma | 4,033 | 64.06% | 83.44% |
| Moby-Dick | 3,658 | 61.69% | 73.59% |

In all 14 unaltered references the whole-pair table beats the character table. In Q20, whole pairs give 1,142 wins, 3,101 ties and 658 losses. The edge rule gives 3,015 wins, 1,016 ties and 870 losses. It can decide more comparisons. The reference comparison confounds how frequently forms recur with how they combine. It tests two deliberately simple count rules, leaving better whole-group models open.

**When all affected whole pairs of both alternatives are absent from training**, edge choices still score 72.21% over 2,889 exchanges. With both swapped spellings absent, 170 wins, 35 ties and 40 losses give 76.53% on 245 comparisons. Those subsets overlap. Holding even the first and last characters of both swapped groups identical gives the edge table no choices by construction. Whole-pair scores there give 52.77% over only 325 swaps.

On all Q20 exchanges, comparing first to first gives 56.24%, last to last 52.72% and first to the next last 49.32%. The two characters facing each other across the space therefore matter particularly. Reversing the reading direction and reversing the paired features would leave the score unchanged. This does not identify a reading direction.

### One correct choice and one miss

On f106r.11 groups 8 and 9 sit in `chokar cholky okeees aiin`. Neither middle spelling occurs on the other five star sheets. The observed transitions `r→c, y→o, s→a` have counts 185, 718 and 58 there. The swapped transitions `r→o, s→c, y→a` have counts 307, 17 and 47. Multiplying after adding one favours the recorded version. On f114v.24 the same method would incorrectly reverse `sheoeed qodeedy` between `qokod` and `yteedy`. Both examples were selected after scoring.

### Does the result survive a change of reading?

Use the [independent reading reconstruction](../critical/challenge.py). Require every group on a retained line to be alphanumeric, excluding remaining markup and code symbols. The filter can remove real distinctions and changes the roster, especially in expanded RF. The normalized Step 4A keeps its historical `x` convention. Compare lengths and characters within each encoding only.

| Reading | Swaps | Last → first | Whole → whole |
|---|---:|---:|---:|
| Step 4A | 4,901 | 71.88% | 54.94% |
| Split uncertain ZL separators | 5,752 | 73.25% | 56.29% |
| RF expanded | 1,696 | 73.05% | 52.71% |
| RF reduced | 5,332 | 72.59% | 55.97% |
| GC | 4,880 | 70.64% | 53.69% |
| IT | 5,742 | 73.19% | 55.13% |

The direction travels across these related readings. The [manuscript-wide map](../map/Map.md) instead trains on all other sheets in the manuscript and gets 72.25% on the same 4,901 Q20 comparisons. These are overlapping analyses. [Details and sheet scores](Edges.csv)

### Can alternative labels reverse the ranking too?

Yes. Repeat whole-pair scoring after the frequency match, on exactly the same swaps as the unaltered text. Preserve source lengths and characters and change only the identity labels used by the whole-pair table. Assume every label retains its parent’s visible facing letters. This explicitly gives the character comparison ideal stability. It does not simulate actual spellings. On the first 99 most-remaining draws the median whole-pair score falls to 65.49% in Cury and 66.59% in May, below their original edge scores. In Emma it remains at 66.51% against 64.06% for edges.

None of the 24 median whole-pair results falls as low as Q20’s 54.94%. This comparison is a demonstration of sensitivity, not a fitted explanation of the manuscript. It shows that losing recognizable whole-form identities while keeping the exteriors stable can produce both sparse phrases and an advantage for the exteriors in ordinary writing. [All 24 results](Retention.csv)

The aggregate differences motivate looking for an independently predictable transformation. They cannot tell us whether related spellings really share a word, what the signs meant, or why a writer selected one spelling. [Sources and replay](../Replay.md)
