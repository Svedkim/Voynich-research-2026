# What survives a change of transcription?

**The Q20 facing-character score stays close to 72%. Which interior exchanges qualify depends heavily on how one counts written units.** We can demonstrate both effects on the very same positions. All checks here are exploratory. The readings describe the same manuscript, and two RF versions share a source.

## Keep positions separate from eligibility

Hold out each of six physical sheets in turn, train on the other five in Q20, and compare the recorded order with each swap of distinct equal-length groups interior to one line. For each changed adjacency multiply one plus its training count. Count a tie as half. The facing rule uses just the last unit before a space and first after it. Whole pairs use the complete spelling on each side.

| Unit convention | Fresh equal-length swaps | Facing score | Original swaps still length matched | Step 4A on retained | New units on retained |
|---|---:|---:|---:|---:|---:|
| Step 4A characters | 4,901 | 71.88% | 4,901 | 71.88% | 71.88% |
| Group `ch`, `sh` | 4,830 | 71.81% | 2,539 | 69.24% | 69.22% |
| Also group benched gallows | 4,817 | 71.73% | 2,403 | 69.85% | 69.75% |
| Also group selected runs | 5,761 | 70.07% | 2,071 | 68.35% | 67.75% |

The combined rule scans left to right, taking `[cs][ktpf]h` first, then `ch` or `sh`, otherwise one character. The runs rule also groups `ee+` and `i+[nrml]`. Each sequence retains its identity. These are stress tests of character counting, with no commitment to an alphabet or glyph boundaries.

Scoring **all** 4,901 original sites in combined units, including those losing equal length, gives 71.89%. Of these, 4,816 keep the same win, loss or tie and 78 switch directly between win and loss. The lower scores in the retained columns largely reflect which comparisons survived.

### Same text in three readings

Require the complete joined ZL sequence from one group before the first swap position to one after the second, inclusive, to occur exactly once on that locus in each of ZL, RF reduced and IT. Use unnormalized alphanumeric groups after resolving alternatives and spaces. The test permits a position shift caused by different breaks elsewhere. It selects more stable spans and can discard sound matches with a single intervening difference.

The **2,312 shared comparisons** on 671 lines score 71.93% in Step 4A, 71.93% in RF reduced and 71.58% in IT. The identical first two percentages conceal 28 win–loss reversals. Here the local input is fixed, so the changes arise from training counts. Requiring the same span in just Step 4A and split ZL gives 3,434 comparisons and scores of 72.10% and 72.13%.

## What remains inside?

The original 325 swaps with identical first and last characters use 597 positions on 257 lines across all 23 pages and six sheets. They involve 217 unordered spelling pairs. Of the lines, 208 supply just one swap. Two supply five each, the maximum. Swaps sharing a position are dependent.

| Requirement on the original 325 | Swaps | Lines | Whole wins / ties / losses | Grid | Local similarity |
|---|---:|---:|---:|---:|---:|
| One character fixed at each end | 325 | 257 | 78 / 187 / 60 | 51.69% | 56.46% |
| Two characters fixed at each end | 87 | 71 | 13 / 62 / 12 | 50.00% | 52.30% |
| Equal combined length, one combined unit fixed each end | 259 | 202 | 70 / 140 / 49 | 53.28% | 57.34% |
| Equal combined length, two combined units fixed each end | 57 | 43 | 12 / 38 / 7 | 56.14% | 50.88% |
| Last row plus exact three-reading span | 39 | 29 | 8 / 27 / 4 | 56.41% | 53.85% |

Each row scores in its stated units. The grid multiplies the count factors for all nine pairs of positions one to three units from the space, with a missing-position symbol where needed. Local similarity favors lower summed Levenshtein distance over the changed joins. It has no training component. On the last 39 comparisons the grid in literal characters instead gives 47.44%. The reduction in available evidence and the change of units both matter.

* **Five apparent interiors actually expose a different first combined unit.** At f114r.24 groups 5 and 6, `chcphey` and `cphochy` become `ch cph e y` and `cph o ch y`. Both have four units. GC writes `1Jc9` and `Jo19`. At f103r.3 groups 3 and 6, `cheoty` and `chckhy` retain identical ends but have five and three units. Of 325, 320 keep equal combined endpoints and 259 also keep equal length.
* **The strictest sample is narrow.** Of the 39, 33 compare two `qo` forms and 18 differ only by `k` versus `t`. There are 26 unordered pairs. All 12 whole-pair decisions concern `qo` forms. Three wins share f108v.38 group 9 against groups 2, 3 and 5. At f112r.11 groups 2 and 6, the whole table favors the recorded `qoteey … qokeey`. At f115v.15 groups 3 and 4 it would reverse `qotain qokain`. Both verdicts persist in RF reduced, RF expanded and IT.
* **Markup has little leverage over the 72% result.** Four of the 325 touch a ZL question mark or rare code and 18 touch a braced sequence, counting immediate neighbors. Removing those affected sites from evaluation leaves 303 with 56.44% local similarity. Applying that filter to the broader 4,901 leaves 4,609 with 72.07% facing accuracy. Retaining rare codes and braced sequences as individual units and masking uncertain groups throughout training and evaluation gives 71.68% over 4,810 new swaps.

### A warning about a high interior score

The runs grid scores **63.55%** on 203 exchanges satisfying both the original and runs length and endpoint rules. It scores **49.30%** on the other 214 exchanges admitted by the runs rule, or 56.24% pooled. Local similarity gives 57.14%, 46.03% and 51.44%, respectively. Adding just the `ee+` grouping to combined units already gives a similar split for similarity, 57.11% versus 46.51%. Adding just `i+[nrml]` gives 57.23% versus 56.54%. These last two variants were chosen after seeing the runs result. A hypothesis about repeated `e` strings should specify both the units and the length control before a new test.

## Reading the files

Rebuild both tables with `python3 readings.py /path/to/project_sources` using Python 3.10 or later. The script verifies the five embedded transcription digests in source 04, uses the source 05 parser and checks that normalized ZL reproduces the Q20 records in source 01. It joins uncertain spaces and takes the first bracketed reading unless labeled split or last. The normalized ZL variants follow Step 4A in removing braces and apostrophes and replacing each rare code or question mark with `x`. For raw variants a code such as `@152;` counts once, as does a braced sequence. A question mark or isolated apostrophe masks the group and all touching transitions, without joining across the gap. Other GC symbols are counted literally. This preserves usable parts of lines excluded by prior all-alphanumeric filters.

* [ReadingScores.csv](ReadingScores.csv) uses `native` for newly selected sites and `original_positions` for re-scoring the original positions where possible, even if new lengths differ. `retained` requires both original and new eligibility. `fixed1` or `fixed2` adds one or two equal units at each end in that reading. For retained fixed rows, the original must also have one equal character at each end. `new_fixed1` counts native fixed sites outside the original 325. `RF_IT_span` rows project the shared ZL, RF reduced and IT sample. Their `combined1` and `combined2` subsets require matched combined length and endpoints at the stated depth in both Step 4A and combined units. Expanded RF is mapped by the reduced RF positions after checking equal group counts per line. GC is in a different alphabet, so its retained rows use only equal line counts of groups and the same ordinal positions. Those are approximate and excluded from the shared sample.
* [Sites.csv](Sites.csv) records each original exchange, one-based positions, and verdicts in the order facing, whole, two-unit facing strings, grid, similarity. W favors recorded order, L the exchange and T a tie. Direct recodings score even where equal length fails. For mapped readings, blanks mark unavailable or ineligible comparisons, `_ij` gives mapped positions and `_fixed` indicates equal outer units. `shared_strict` selects the 39 cases above. A reading-specific win can depend on rare codes. At f103r.45 groups 2 and 6, `qokeedy` and `qoteedy` become `qokee@152;y` and `qotee@152;y` in expanded RF, which favors the recorded order by whole pairs while reduced RF, Step 4A and IT prefer the exchange.
