# Sheet composition · Methods and replay

**What did the comparison measure?** It measured how much more spelling material two leaves share when they belong to the same parchment than when matched by hand, Currier variety, illustration class and gathering alone. The result is robust for the four-page inventory count. Its ability to distinguish an original composition unit from a work session or topic is limited. Independent evidence for planned transitions could distinguish those explanations.

[Results](README.md) · [Exploratory outline](PLAN.txt) · [Page endings](endings/ENDINGS.md) · [Review of Layfield and Davis](../../06_EXTERNAL_LITERATURE/LAYFIELD_DAVIS_REVIEW_2026-12-26/README.md)

## Replay

Python 3.10 or later, standard library only. Tested with CPython 3.12. Run from this directory. The first command verifies the manifest, regenerates all analysis tables in temporary space, runs a separate exact check of four-page counts and compares outputs byte for byte. The second, optional command also rebuilds both input tables, checks the worked example and runs a second calculation directly from Step 4A.

```sh
python3 replay.py
python3 replay.py /path/to/voynich_step4a_line_records_v0.6.jsonl
```

The source is the project-supplied Step 4A v0.6 JSONL, 3,177,722 bytes, SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b`. See the [custody record](../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md#dropbox-primary-manuscript-data-and-deferred-migration). The original file stays in its existing location. We used the supplied local copy. No external text, generated language, LSA scores, raw glyph searches or scans entered the calculation. The linked paper uses a different transcription and method. Our numbers do not reproduce its similarity scale.

[extract.py](extract.py) checks the source, derives [eligibility.csv](eligibility.csv) and [inventories.csv](inventories.csv) and verifies the six example forms. Each inventory records type IDs and frequencies within one block only, without spelling strings or line sequences. A type is an exact stored token string, with all Step 4A normalisation decisions inherited. Spaces need not correspond to linguistic word boundaries. The separate [line table](endings/lines.csv) contains lengths and flags. Neither table requires or contains raw text from excluded sheets.

[analyse.py](analyse.py) produces the comparisons. [independent.py](independent.py) rebuilds blocks from raw metadata, uses cyclic rotations for the off-diagonal mean and loops through every combined assignment. It agreed on all four gains and on the two ranks for the opposite-face average. [check_four.py](check_four.py) uses a separate four-bit representation and exact rational arithmetic to convolve assignment frequencies. It agreed on the means, tie counts, upper tails and final bounds from the included inventories. These were separate AI-assisted implementations on shared evidence. See [replay.py](replay.py) and [SHA256SUMS](SHA256SUMS).

## Scope and prior exposure

This is a connected exploration commissioned by Kim on 26 December after the [review](../../06_EXTERNAL_LITERATURE/LAYFIELD_DAVIS_REVIEW_2026-12-26/README.md). The [outline](PLAN.txt) preceded the new measurements. It is a working note, with no confirmatory status. Earlier research had already examined the manuscript, particularly C-2, C-4 and the bathing sheets. Our focus was the opposite-face comparison. We also planned four-page recurrence, comparison of orientations, length, centre, line-edge and distance checks and the ending diagnostic. Specific variants, the second regrouping by face, detailed frequency and incidence checks, orientation flips and example selection were exploratory, including follow-ups after seeing results. The line-ratio check followed a ceiling in the ranks. The archived studies retain their original outcomes.

- Use ordinary gatherings A through G and M in [Table 5](https://ic.unicamp.br/~stolfi/voynich/docs/2026-layfield-davis-2331.pdf), corresponding to Quires 1–7 and 13. Omit T (Quire 20, including f108) and all of M-1 (75 and 84) upstream of any access to token lists for analysis. Other gatherings have foldouts, sparse coverage, mixed formats or cannot supply matched ordinary sheets. The page-ending study uses A–G only.
- From 32 candidate positions, remove B-4 (missing 12), A-1 and M-2 (different illustration classes on the same sheet). Require all four pages to share the same recorded hand, Currier variety and illustration class. Within the same gathering this leaves D-2, F-1, F-3 and G-2 without an eligible counterpart. Hence 25 sheets with 10,637 groups on 100 pages. No required minimum was set after scoring.
- The nine blocks are A234, B123, C1234, D134, E12, E34, F24, G134 and M345, where each digit is the depth of one sheet. E12 is the Hand 2 herbal block. M345 is Hand 2 bathing. The others are Hand 1 herbal. Anatomical details of the plants, page layout, possible changes of pen and fine subject matter have no independent matching labels here. A local change of vocabulary can mimic the proposed process.

## Scores and reference arrangements

Number the pages 1 (earlier recto), 2 (earlier verso), 3 (later recto) and 4 (later verso). The numbering follows an upright sheet without claiming the order in which the maker worked. For each of 73 possible early and late leaf combinations within blocks, compute the intersection of two distinct spelling sets divided by the square root of the product of their sizes. The inventories are binary, so repeating one group on a page leaves this measure unchanged.

| Column | Comparison |
| --- | --- |
| `RR`, `VV` | 1 with 3 and 2 with 4 respectively, on opposite faces |
| `inside`, `outside` | 2 with 3 and 1 with 4 respectively, on the same face |
| `cross`, `both_faces` | Average of RR and VV, and average of inside and outside respectively |
| `overall` | Mean of all four cross-leaf comparisons |
| `four_count`, `four_any` | Distinct spellings on all four pages, and whether at least one occurs |
| `outside_unique` | Outside similarity after excluding the union of every inside-page inventory in the original matched block. This mask stays fixed in subset checks. |
| `X_less_Y` | X minus Y. In `inside_less_others` the second term averages the other three orientations. |

Within each block of size k, let S be the sum of the k assigned cells and T the sum of the entire k by k table. The contribution to the gain is S minus (T − S)/(k − 1). Sum across blocks and divide by the total number of sheets. The reference partners for a given early leaf are the k − 1 alternatives. Permute the later leaves intact, recomputing the alternatives for every assignment. The primary upper fraction includes all ties within 1e−10 of the mean, including the observed assignment itself. Exact counting splits blocks in two sets, enumerates partial sums and counts compatible second sums by binary search.

The product of the nine factorials is 1,492,992. This counts assignments of leaf partners, **not possible reading orders or independent sheets**. Matching the raw mean alone changes block weighting. For example, 135,488 assignments reach the observed raw opposite-face score and 136,981 reach its gain. Both are recorded. There is no random historical assignment mechanism, held-out confirmation or adjustment for searching among these related diagnostics. Reference fractions describe the conditional comparisons. They cannot be read as probabilities of a theory.

[Pair scores](pair_scores.csv) · [Every contrast](effects.csv) · [Each early leaf](by_sheet.csv) · [Each block](by_block.csv) · [Matched distance](equal_distance.csv)

## How much depends on the measure?

| Check | Inner gain | Outer gain | Opposite-face gain |
| --- | ---: | ---: | ---: |
| All Step 4A groups | +.01784 | +.02223 | +.00845 |
| Equal group budget within block | +.01915 | +.01937 | +.00916 |
| P0 lines only | +.01725 | +.02241 | +.00804 |
| Drop first and last group per line | +.02393 | +.00708 | +.00474 |
| Remove each type present on its leaf’s reverse | +.01020 | +.01427 | −.00009 |
| Count cosine, sensitive to repeated groups | +.08041 | +.05415 | +.04817 |
| Only the 22 herbal sheets | +.02079 | +.02168 | +.00718 |
| Only 20 Hand 1 herbal sheets | +.01810 | +.02525 | +.00921 |
| Remove present central sheets, 16 remain | +.02792 | +.01999 | +.00460 |

**Text budget.** Set the number of groups m to the smallest page in the block. For a type appearing c times among N groups, the chance of retaining at least one occurrence in a uniform sample of m positions is one minus C(N − c, m) / C(N, m). Multiply these chances across pages and sum across types for the expected intersection. For the normalised measure divide by the geometric mean of the two expected inventory sizes. This is a ratio of expectations. It avoids simulation and leaves within-page clustering unmodelled. Count cosine instead takes the dot product of frequency vectors divided by their lengths. Different weighting can emphasise a few common forms.

**Position.** Removing line edges also removes text. That check cannot establish why the advantage changes. The masked outside score is .04085 against .02801, gain +.01284. This excludes literal carryover of the inner forms used for the comparison. It leaves common subject or production habits possible. All sheets have equal weight. Their disproportionately high raw counts motivate the separate herbal result.

**Separation.** All one-to-one assignments in a block have the same average folio-number separation. Summing later minus earlier numbers uses each leaf once. The spread of distances can change, and the real assignment pairs outer leaves with outer leaves. Only A-3, B-2, C-2, C-3 and M-4 have alternative early–late pairs at exactly their distance in the same block. All five have a positive overall similarity gain against that restricted comparison, average +.04085. Only four have a positive four-page count difference, average +.4 over all five. These pairs reuse pages and represent intermediate depths only.

Removing central sheets drops depth 4 in A–G and depth 5 in M, then drops unmatched groups. B-4 was already absent. B-3 flanks a surviving singleton and is excluded separately in `also_drop_B3`. That leaves 15 sheets with an opposite-face gain of +.0012. Omitting each gathering in turn gives overall gains from +.0106 to +.0184. Also see the outer-sheet omission and the exclusion of previously highlighted C-2 and C-4. The very small M group has only six assignments.

**Which face?** The two same-face comparisons average .16920 against .16511 across faces on the real sheets, difference +.00409. On alternative sheets the difference is −.00749. Thus the gain in this difference is +.01158 (upper fraction 1.11%). Holding the real sheets intact and flipping which late page meets which early page gives a different reference. Of 33,554,432 possible sign choices, 18.54% reach the observed difference. That diagnostic disrupts recto and verso roles. Neither comparison establishes which face was written first. The inside gain also exceeds the average of the other three by just .00479 (upper fraction 30.03%). [Orientation checks](orientation.csv)

## Can the four-page count tell us more than pairs?

A spelling shared by all four pages appears in the two leaf intersections and in the two face intersections. Reassign whole leaves (1,2 against 3,4), then separately reassign entire parchment faces (1,4 against 2,3). For the former gain, 192 assignments are strictly higher and 48 tied. For the latter, 2,806 are higher and 334 tied. Counting raw totals instead gives 296 and 3,350 at least as high. The observed number of sheets with any match is 24/25 against a mean fraction of .98 for alternatives. The magnitude of the intersection carries the difference.

| Secondary comparison, whole leaves | Observed | Other partners |
| --- | ---: | ---: |
| Expected count at equal text budget | 3.532 | 2.839 |
| Exclude the most frequent type in each block, including ties | 5.240 | 3.927 |
| Retain types on at most half of block pages | .720 | .213 |
| Drop both line edges | 4.760 | 3.760 |
| Cosine of the two repeated-on-both-sides inventories | .354 | .263 |

[Four-page checks](four_checks.csv) · [All leaf and face combinations](four_pairs.csv) · [Individual contributions, omitting zero hits with zero gain](four_contributions.csv)

**Identification check.** For each local spelling, represent one sheet as a four-bit mask of page presences. A block of k sheets allows C(15 + k, k) unordered collections of masks, at most 3,876 here. Keep its four position totals fixed and vary the additional pair totals held constant. Count how many masks contain all four bits in each compatible collection. The ranges below sum the minima and maxima separately for each spelling. Joint page-size constraints could narrow them further. The mean weights each collection by its number of distinct orders, assuming equal weight on compatible labelled arrays for each spelling. It is an illustrative conditional mean. It does not supply a historical probability or an independent trial per spelling.

| Pair totals preserved for each spelling in its own block | Local spellings allowing variation out of 5,137 | Range from summed bounds | Uniform mean |
| --- | ---: | ---: | ---: |
| Both leaves | 87 | 96–183 | 133.50 |
| Both faces | 93 | 96–190 | 138.25 |
| Leaves and faces | 19 | 145–164 | 153.42 |
| All six pairs | 0 | 155–155 | 155.00 |

These constraints preserve per-spelling position and pair frequencies, much more information than the mean similarity of a pair. The 5,137 local spellings count a form separately in every block where it occurs. In blocks of at most three sheets, if any position is absent or occurs just once, its pair counts already settle the four-page count. Otherwise every non-universal position misses one sheet, and pair counts identify which omissions coincide. The four-sheet block was checked by exhaustive enumeration as well. [Bounds by block](four_bounds.csv)

The result explains why a rare rank among reassigned leaves and no identifiable higher-order effect can coexist. Preserving either the leaves or the faces separately changes a different set of associations. Fixing both captures almost all the variation. Adding the two remaining pairs leaves none. This check cannot rule out a single four-page plan.

[Back to the report](README.md) · [Independent page-ending analysis](endings/ENDINGS.md)
