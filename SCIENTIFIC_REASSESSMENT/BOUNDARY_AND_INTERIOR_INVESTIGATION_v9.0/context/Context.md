# Do the middle characters track a page or a star entry?

**Nearby rows favour the same interior, even across a marked star.** The two comparisons fixed in advance did not establish a distinct entry effect or a consistent page effect at longer distances. A second way to shuffle the writing does detect longer-range concentration. It depends heavily on one physical sheet.

For example, f103r.32 has `shedy` in position 2 and `shety` in position 5. The next row begins a new marked entry and has `shedy` in position 8. Both candidates fit a five-character group beginning in `s` and ending in `y`. The first repeats its middle across the mark and the second does not. This kind of comparison asks which recorded spellings recur locally. It cannot identify what the rows discuss.

## Two primary comparisons

Use 7,509 Step 4A groups of at least three EVA characters, excluding the first and last group of every row and the ten groups before the first marked start on f104r. We use the 322 provisional ZL star starts, ending each entry at the next mark or page edge. Every compared pair shares length and **both** outside characters. Under this restriction, matching all intervening characters is mathematically identical to matching the entire spelling. No partial similarity credit is given, and identical middles in different frames never count as a match.

**Page side.** Compare groups in distinct entries on one side at least eight recorded rows apart. Rearrange interiors within physical sheet, hand code and frame, preserving the exact frequencies of spellings. The 15,504 pairs contain 5,247 matches (33.84%). The exact conditional expectation is 5,172.12 (33.36%), one-sided permutation p = .1096. The sixth sheet contributes +97.05 matches to an overall excess of +74.88. The remaining five together give −22.17. The 478 forced matches and 256 forced mismatches contribute zero excess. Of 5,378 distinct positions in these pairs, 4,614 participate in a pair that can change. Hand code `@` occurs on f115r alone, so that stratum only supports relocation on the same side.

**Star entry.** To keep distance comparable, use adjacent rows only. Compare pairs inside one entry with pairs crossing a marked onset. Match exactly by page and frame, binning the gap in original group indices into 1–5, 6–11, 12–17 and so on. Keep the 89 cells with both kinds of pair. Weight each difference of match rates by the product of its two sample sizes divided by their sum. Shuffle separately within page, frame and whether the row opens a marked entry. This allows onset rows to have their own spelling preferences.

- Only 376 of 992 adjacent-row pairs survive matching. The raw counts are 99/246 within and 43/130 across. There are 355 changeable pairs involving 500 positions in just 22 frames. Three frames supply 196/376 pairs.
- The weighted difference is **+6.71 percentage points**, against +1.63 expected. The middle 95% of shuffled differences spans −7.69 to +10.71 points, p = .1484. The direction is suggestive. Support is too limited to exclude a real entry effect.
- Independently rotating each page's start indicators with the writing untouched gives p = .0752. This preserves local recurrence while losing the original relationship of starts to layout. The Step 4A paragraph version gives p = .1176. Removing the gap bins gives p = .0622. These are sensitivity checks.

## An exploratory comparison at shorter distances

After scoring the two primary tests, we counted matching pairs by proximity with the page, frame and onset-row shuffle. The first and second rows of this table are disjoint. The last two split the second row and have different mixes of distances and spellings. Only the primary star comparison directly contrasts rates on matched support.

| Where the two groups occur | Pairs | Matches | Exact expectation | Upper-tail p |
|---|---:|---:|---:|---:|
| Same row | 545 | 220 | 190.25 | .0010 |
| 1–3 rows apart | 2,909 | 1,141 | 1,034.01 | .0002 |
| 1–3 rows, same entry | 1,304 | 521 | 477.74 | .0016 |
| 1–3 rows, different entries | 1,605 | 620 | 556.28 | .0002 |

At 1–3 rows the rate is **39.22% against 35.55%**. All six sheets contribute positive excess. It persists without the sixth sheet (711 against 648.47), without any initial `q` (700 against 640.62) and after additionally restricting shuffles to consecutive 12-row bands (1,141 against 1,103.90, p = .0026). The smaller excess within bands suggests a contribution from broader local variation. Fixing two characters on each side, with at least one remaining, leaves 919 against 895.62, p = .0310, with only 796 changeable pairs. Support changes with the frame definition.

## Move complete entries

Reassign whole entries among slots of the same sheet, hand and approximate length (1, 2, 3, 4 or 5+ rows). This preserves each entry's internal repeats and its mixture of frames. It changes which frames have opportunities to meet on a page. For each same-frame pair in different entries on one side, score a match as 1 and a mismatch as 0, then subtract the match probability for two groups drawn without replacement from that sheet, hand and frame. Sum these residuals. The all-distance score is +252.59 against a shuffle mean of −34.21 (p = .0002).

For the distance breakdown, require exact entry length so original row slots remain fixed. Negative shuffle means can arise because the probability used for centering includes pairs in the same entry while the score excludes them. The relevant comparison here is with the distribution after moving entries.

| Row gap | Observed residual | Shuffle mean | Upper-tail p | p excluding sheet T-6 |
|---|---:|---:|---:|---:|
| 1–3 | +88.91 | −1.17 | .0002 | .0026 |
| 4–7 | +88.80 | −4.89 | .0006 | .0052 |
| 8 or more | +74.88 | −37.87 | .0180 | .4460 |

At eight or more rows the observed residual is identical to the primary page excess. The reference distribution changes. The weaker long-range finding depends on the shuffle and T-6, whereas the short-range concentration survives these checks.

## Reach and limits

A separate check uses 95 herbal sides coded hand 1, Currier A. They offer a possible proxy for distinct pictured subjects. Require a row index difference of at least two because many sides are short. With sheet, hand and frame fixed the observed 898/1,681 matches fall below 906.77 expected (p = .8090). Only 874 pairs can change. The comparison has different support and is no direct test of plant identity.

Neither the star marks nor the illustrated sides provide independently verified subject labels. The results permit local copying, changes of writing habit, shared subject matter, and combinations of these. Exact recurrence can miss relationships among different spellings. Pair counting gives more influence to common frames and spellings, and overlapping pairs are dependent. Each randomization moves the writing or marks once for the entire comparison, preserving overlap in the scoring. The tests assume exchangeability under the specified restrictions. None reconstructs the original writing process.

## Replay

Run `python Context.py /path/to/project_sources` with Python 3.10+ and NumPy (tested with 2.3.5). The script verifies hashes for inputs 01 and 04. `Plan.md` records the design before scoring. The two primary comparisons use a one-sided .025 cutoff each. This is a previously studied source. All other tail areas are exploratory and unadjusted. Each uses (1 + number at least as large as observed) / 5,000 for 4,999 shuffles. Null ranges summarize the shuffled scores.

- `Comparisons.csv` gives pair and distinct position counts, exact expectations, Monte Carlo summaries and changeable support. A pair is changeable when its conditional match probability lies strictly between zero and one. Scores for adjacent comparisons are weighted differences in proportions. Other scores are match counts.
- `Frames.csv` and `Locations.csv` split the scores and exact expectations by frame, side and sheet. Adjacent contributions keep the full comparison's normalization.
- `Intact.csv` gives rotations and complete-entry reallocations. The latter use residual counts.
