# ASTRA 563 · Mirror order and adjacent endings

[Valery35's original study](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/studies/563.html) gives two claims with different denominators. We independently implemented both from the published description. The checks below are exploratory.

## One mirrored increase

The opening of f78v.8 reads `qokedy otedy qokain oteedy qokeedy` in both transcriptions. After reducing each run of e to a single e, the outer pair and the inner pair match. Going left to right, each right-hand form adds one e to its counterpart. **Only this site** has that mirrored double increase in every reading below. No mirrored double decrease appears.

| Reading | Eligible five-word windows | Mirrors | Eligible centres reading qokain in Hands 2 and 3 | Same-order repeats |
|---|---:|---:|---:|---:|
| ZL split | 16,410 | 10 | 179 | 10 |
| ZL split, drawing barrier | 15,040 | 9 | 171 | 10 |
| ZL joined | 14,192 | 8 | 166 | 8 |
| ZL joined, drawing barrier | 12,957 | 7 | 160 | 8 |
| IT split | 18,164 | 9 | 191 | 12 |
| IT split, drawing barrier | 16,392 | 9 | 183 | 12 |

The drawing barrier removes the ZL mirror on f78v.25, where the transcriber flags intrusion from another line. For a same-order comparison, match the first two words to the fourth and fifth in that order. Some windows qualify in both orders. The only same-order double decrease is IT f102v2.36, where IT reads chey and ZL reads eeey at the crucial fourth position. Neither ordering provides enough coordinated changes to establish an orientation preference.

## Neighbouring forms agree less surprisingly once page differences are retained

Excluding f78v.8 entirely, classify each word ending in edy by whether the final run before dy has one e or at least two. Strip that entire ending to define the stem. Count pairs of neighbouring eligible words with equal classes. All four reported ZL counts reproduce, including 422/652 and 210/341 with same-stem pairs included. The table restricts to different stems. Excess is observed agreement minus the shuffle mean, in percentage points. Parentheses give one-sided permutation tail fractions.

| Reading | Hand | Agree / eligible | Shuffle within sheet | Shuffle within page |
|---|---:|---:|---:|---:|
| ZL | 2 | 375/582 | +3.75 (.0164) | +2.05 (.1096) |
| IT | 2 | 374/584 | +3.49 (.0268) | +1.75 (.1470) |
| ZL | 3 | 181/297 | +7.95 (.0008) | +4.63 (.0246) |
| IT | 3 | 183/302 | +8.12 (.0008) | +5.75 (.0046) |

Hand 2 weakens under page control. At a distance of two positions, its page-controlled excess is +1.38 and +2.13 points, similar in size to immediate adjacency. Hand 3 retains a clearer adjacent excess under page control. A separate sheet-level sensitivity omitting M4 and T6 weakens its evidence (.0612 ZL and .1300 IT). Restricting shuffles further to individual lines leaves only 65 and 25 ZL different-stem pairs with variable agreement across draws. This gives little leverage on line effects.

**Interpretation.** Page composition accounts for part of the apparent agreement under the broader control. Shared class within an adjacent pair does not establish a coordinated change between two passages. The unique mirror and the aggregate agreement measure different properties.

## Replay and audit

Run `python mirror.py /path/to/voynich_transliteration_corpus_pack_v1.txt` with Python 3.12 and NumPy 2.3.5. The script checks the SHA-256 of each source in the pack and writes the four tables beside itself. It reads ZL3b-n and IT2a-n, all P loci, including inline hand changes on f115r. Only plain lowercase fields qualify. Unreadable fields break a window. Split mode treats both commas and periods as boundaries, join mode removes commas. The ASTRA-compatible reading treats a drawing gap as a separator. Hard mode makes it an uncrossable extra slot. Indexing starts at one in the resulting line. A face here means the exact transcribed page or panel ID.

Within each hand, illustration class, stem and selected spatial unit, shuffle the binary class among all eligible tokens, preserving each position and sharing the same draw across overlapping comparisons. We used 4,999 draws per test, seed 563, with a plus-one correction. Our simulations have their own random sequence and do not target identical Monte Carlo values. These are multiple exploratory checks without multiplicity correction on two readings of one manuscript. The mirror was selected in advance by ASTRA. No tail probability is assigned to its uniqueness.

- [Window counts](windows.tsv) and [all matches](sites.tsv) show orders, locations and signed length differences for each pair.
- [Adjacent pairs](pairs.tsv) includes both same and different stems after removal of the example line.
- [Controls](controls.tsv) includes the spacing, barrier, distance, spatial grouping and sheet exclusions. A lag of two requires a readable intervening word.
