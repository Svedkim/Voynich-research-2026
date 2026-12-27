# Two labels beside outstretched arms on Gemini

**Exploratory comparison on a single [Yale photograph, Beinecke MS 408, image 1006203](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203)**

In the [Gemini arc](gemini_arc.jpg), follow the figures clockwise from the upper left. At each of the two ends, a figure reaches sideways with the hand free of the star. Read the short labels immediately clockwise of each figure. The two end labels also appear on [dark Taurus](taurus_pair.jpg), just to the left on the same foldout.

| [ZL loci](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3633-L3691) | Gemini outer band | Taurus |
|---|---|---|
| f72r2.7 | `otaraldy` | f72r1.8 outer |
| f72r2.8–11 | `okalar` · `okal` · `okaly` · `okal` | No exact counterpart on f72r1 |
| f72r2.12 | `okeey.ary` | f72r1.16 inner |

The [literal comparison](pairs.txt) paired all 15 dark Taurus labels with all 29 Gemini labels. These two pairs are the only complete label matches in ZL, RF (including its reduced version) and IT. Both occur among the 15 labels on Gemini’s outer band. GC agrees on the second pair and reads the first as `okayae89` versus `okay,ae89`. [Earlier readings](https://www.ic.unicamp.br/~stolfi/EXPORT/00-EXPORT/98-02-01-lotsa-labels/labels-a.html) also disagree over spacing and a glyph. The transcriptions share the same inscriptions.

A [2016 comparison with the Lapidario](https://voynichattacks.wordpress.com/2016/10/13/alfonso-xs-lapidario-stones-stars-and-colours/) lists both repeats. [Jorge Stolfi’s Gemini table](https://www.voynich.ninja/archive/index.php/thread-4836-2.html) posted 1 August 2025 gives the two most lateral free arms at outer figures 1 and 6, directed approximately toward 8:30 and 8 o’clock relative to the body. The observation here joins these two descriptions. In the [shuffled plate](plate.png), the figures are J and M. Crop selection, rotations and masks came from an investigator who knew the hypothesis.

## What a reader saw without the key

An AI reader without the hypothesis or label key received the sixteen shuffled, rotated and masked figures. Asked to describe the arm on the viewer’s left and pick the clearest reaches, the reader chose J and M first, then E. The approximate directions were 8:15, 8:00 and 7:25 relative to an upright body. [First readings, summarized](reader.csv) can be joined by letter to the [location key](gemini_widths.csv). This checks the visibility of the poses. The pair was already selected, the masks were hand-made and the judgement comes from one reader.

![The upper arc and the two extended arms](gemini_arc.jpg)

The labels used here are on the **star side** of each figure. The free hands reach back toward the preceding inscriptions. The five figures above the circle give some support to the star-side reading because the last inscription sits beyond the end figure. Under the opposite assignment, the two matching inscriptions belong to D and O, neither selected by the reader.

**Why hesitate?** The Taurus arms differ. Counting every fifth label also reaches E, the first clothed figure, at .17, but there are 16 figures and only 15 labels. F apparently lacks one between .19 and .20. Counting figures gives runs of 5, 5 and 6. Counting stars gives 5, 4 and 6 because the star is missing by L at .14, elsewhere than the missing label. See [the folio description](https://www.voynich.nu/q11/index.html) and the [full trace](trace.jpg). The angular intervals between the heads of J, M and E are roughly 117°, 145° and 97°. The neat equal spacing belongs to the label count alone. E’s `otar{cr}` has no exact Taurus match.

**Space is a serious alternative.** Only .7 and .12 have eight lowercase EVA letters on this band. The longest, .15, has nine. These counts depend on the encoding. The [measurements](gemini_widths.csv) put .12–15 in the four widest gaps. The .7 gap ranks sixth. Both repeat labels are long enough that comparing them to arbitrary pairs ignores a plausible layout constraint. Among just the three longest labels, there are only three possible pairs. Layout, reuse of a list and visual grouping remain alternatives. A convincing case would need the label assignment and grouping unit fixed from independent evidence, then another example in which comparable poses accompany short labels too.

## Replay

Run [gemini.py](gemini.py) with Python 3 and the [project text pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) in a fresh directory. The optional photo step uses ImageMagick 7 and Helvetica.

```sh
python3 gemini.py voynich_transliteration_corpus_pack_v1.txt --photo 1006203.tif
```

The [unrolled band](trace.jpg) runs clockwise in three rows of 1,500 columns. The estimated centre is (5158, 1400) in the 8865 × 3018 TIFF from top left. Each 50 columns spans 4°. The CSV records approximate head positions, adjacent figure outlines on the lower red line at radius 680 px, and label extents at their own heights including internal gaps. These are hand estimates made with ink visible. A single transect cannot measure all the available space. The text can extend beyond the gap at that radius. Decimal places report arithmetic precision only.
