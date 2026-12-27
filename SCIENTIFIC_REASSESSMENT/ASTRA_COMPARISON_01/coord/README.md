# Do two positions change together?

We tested three distinct properties. How often do both positions differ between two passages? When they differ, how often do they move in the same direction? Does the state of one position improve predictions of another on a different sheet? One positive answer does not imply the others.

## 1 · Matched passages

[All comparison totals](comparisons.tsv) · [Every double change with split spacing](changes.tsv) · [Analysis](change.py)

Read P lines of Hands 2 and 3. Honor inline hand changes and exclude f78v.8 before any new test. Require plain lowercase EVA tokens. Break at invalid groups, line ends, <code>&lt;-&gt;</code> and <code>&lt;~&gt;</code>. Slots include barrier placeholders. Split at commas in both primary readings and repeat with uncertain ZL spaces erased. Sheet means quire plus bifolium code. Two transcriptions reuse one manuscript.

Within a line take two positions separated by zero, one or two readable groups (distance 1, 2 or 3). Leave intervening forms unrestricted. Each selected position must fit one binary contrast.

| Code | State 0 | State 1 | What stays fixed |
|---|---|---|---|
| e | edy | eedy | preceding characters, excluding any longer e run |
| i | ain | aiin | preceding characters |
| d | ey | edy | preceding characters, including any additional e |
| ch | initial ch | initial sh | nonempty remainder |

Compare e/e, e/i, i/i, d/d and ch/ch separately. The last two use separate passes, so a token can enter several analyses. e/i includes both orders. Require different bases within each pair. A base includes its contrast code. Match the two bases at identical distance on a different sheet, allowing either the same order or the reverse. Count unordered pairs of occurrences once. In the double-change ledger, A2 and B2 follow **alignment** to A1 and B1. For reverse matches, slot2 gives the leftmost position on the second line, which contains B2. A sign indicates a difference in file order, never historical direction.

Each pair contributes to one class. Stable means neither state changes. One means a single change. Parallel and opposite are the two possible directions if both differ. Net is parallel minus opposite. The test compares the observed count of double changes and the observed net separately to 1,999 shuffles. Shuffle the states within hand × page/panel × base, keeping all base positions fixed. Apply the same shuffle at every reuse of a token. All tails include the observed arrangement. Each pair can share groups with many others. Counts describe comparisons, not sample sizes for a binomial test.

**Example.** With ZL split spacing, adjacent e/e in the same order gives 826 unchanged pairs, 1,163 single changes, 314 parallel and 121 opposite. Of the 435 double changes, 72.2% are parallel. They involve 186 distinct lines and 71 sheet pairs. The net is 193 versus a shuffle mean of 58.1 (upper tail .023). IT gives 305 versus 121 and a net of 184 (tail .027). After excluding M4 and T6, the net tails rise to .141 and .1285. The corresponding adjacent reversed tests on all sheets give .1025 and .085. This comparison alone does not establish a difference between orientations. Mixed e/i pairs yield same-order tails .4625 and .5305. We have no basis for generalizing from e/e to all changes.

## 2 · Does one intervening group explain the d pattern?

[Pair-preserving results](skip.tsv) · [Computation](skip.py)

For d/d at distance two we found the most consistent directional excess in both orders. An ordinary ZL comparison with matching base order gave 334 parallel to 139 opposed, or net 195, compared with 65.7 under the page-and-base shuffle. The total of 473 double changes was close to 470.9 expected. With the base order reversed we obtained 328 parallel to 134 opposed.

We then used ASTRA's stronger idea. Collect every readable three-group window, holding left and middle fixed. Within page, hand and exact middle group, shuffle the right members. This preserves left–middle and middle–right pair counts in the window table. Only the right member's d base and state, or ineligibility, need be stored. Rebuild the eligible comparisons at each draw. Their total can change. Overlapping windows need not form a single realizable sequence.

| Reading | Base order | Net observed | Mean with page and base fixed | Mean with both adjacent pairs preserved | Upper tail under pair control |
|---|---|---:|---:|---:|---:|
| ZL | Same | 195 | 65.7 | 202.7 | .582 |
| ZL | Reversed | 194 | 64.2 | 211.2 | .663 |
| IT | Same | 263 | 86.1 | 256.2 | .433 |
| IT | Reversed | 222 | 83.9 | 237.9 | .632 |

The stronger control accounts for the apparent excess at this distance. Removing the high-frequency che/she base pairing leaves all four tails above .24. These comparisons test whether the two edges add evidence beyond the two adjacent pairs. They do not identify the cause of those pairs.

## 3 · Prediction on other sheets

[All gains and coverage](performance.tsv) · [Per target](predictions.tsv) · [Per sheet](sheets.tsv) · [Randomized refits](refit.tsv) · [Refit code](refit.py)

Hold out one complete sheet. Use the same hand elsewhere, with the same ordered bases and distance. Score only occurrences with at least two training examples. The outcome is the second position's binary state. Conditioning on the bases means the experiment assumes they are already given. It cannot predict which word or which position comes next.

The baseline estimates state 1 with a half-count for either outcome. The first alternative estimates the frequency when the first state also matches, shrinking toward the baseline by four observations. The second, added after seeing sparse training data, pools an association across ordered base pairs for that hand, distance and family. Within each training stratum form the two-by-two table of states. Compute a common odds ratio by summing each diagonal product divided by stratum size and dividing these sums, adding 0.5 to each sum. Fit an intercept per pair to retain the baseline marginal prediction at the smoothed training frequency of the first state. The parameters are recomputed in each fold. Gain is log base two of the probability assigned to the actual outcome divided by the baseline probability. Negative is worse.

| Adjacent group | Tested / eligible ZL | Pair-specific gain | Pooled gain | Tested / eligible IT | Pair-specific gain | Pooled gain |
|---|---:|---:|---:|---:|---:|---:|
| e/e Hand 2 | 236/565 | −.018 | +.003 | 225/567 | −.040 | +.003 |
| e/e Hand 3 | 71/289 | −.104 | +.081 | 70/293 | −.102 | +.061 |
| d/d Hand 2 | 339/1,105 | −.037 | +.016 | 331/1,119 | −.021 | +.017 |
| d/d Hand 3 | 243/941 | −.033 | +.024 | 250/979 | −.014 | +.017 |

The adjacent pooled e/e result for Hand 3 exceeds most page-and-base randomizations (one-sided tails .0035 and .0075 after refitting). T6 contributes 5.48 of 5.73 total ZL bits and 4.42 of 4.26 IT bits. The remainder in IT loses slightly against baseline. Refitting after omitting both M4 and T6 changes the training pool and the eligible targets. It leaves just 24 Hand 3 targets per reading and gains of .068 and .058 bits. This asks a different question from subtracting T6's scores. For d/d the gains are smaller and distributed over more sheets. Split-reading upper tails range from .030 to .063. Joining ZL uncertain spaces gives .2255 for Hand 2 and .0915 for Hand 3.

The pooled fit and targeted refits are exploratory extensions. Each randomized refit permutes token states within hand, page and base before rebuilding every training fold and scoring the identical targets. No formal correction was applied for model exploration, distances, families or readings. These diagnostics leave page, line and section influences plausible. Neither the pattern nor the chosen prediction method is an independently validated rule.

## 4 · From triples to overlapping passages

[All 42 ASTRA occurrences](network.tsv) · [Route pairs](routes.tsv) · [Join script](crosswalk.py) · [Overlap scan](bridge_scan.tsv) · [Feasible events](bridge_support.tsv) · [Scan script](bridge.py)

The crosswalk uses the unmodified [Passage Networks 03 explorer](../../PASSAGE_NETWORKS_03/Voynich_Gradual_Explorer.html) included here as [explorer.html](explorer.html). Match line identity and complete adjacent groups, checking uniqueness of the triple on each ASTRA line. Keep both windows that include f103r.53. Thus 12 node memberships cover 11 occurrences of five triple types. All 11 agree with IT at those lines. A co-occurrence in a route does not imply that every two nodes on it are directly linked.

The overlap scan reuses the late-study parser. Take every distinct four-group bathing sequence with different first and last triples. Count each combination of that sequence and an ordered pair of different starred pages where the first triple is on the first page and the second on the second page. Repeat restricting destinations to opposite faces of the same leaf. Bathing text stays fixed. Shuffle right neighbours separately within page and middle word on the starred side. The expected count sums exact occurrence probabilities over feasible events. For a desired triple with left count m and right count k among n slots, its probability is 1 − C(n−m,k)/C(n,k). The probabilities for two different pages multiply. For an upper tail, 9,999 joint draws retain dependencies between events.

In ZL only 11 combinations are possible under those pair margins across 4,056 distinct eligible spans. Just one can reach opposite sides of a single leaf. IT has 14 and two respectively. The observed overlap is one in both. Unrestricted different-page upper tails are .5017 and .6362. Opposite-face tails are .0550 and .0787. That restriction was chosen after seeing the example. These are diagnostics of opportunity, not evidence for a planned connection. No pair-preserving calculation here says that one manuscript passage was copied from another.
