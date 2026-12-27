# One row participates in two different comparisons

**T04 · T03 · T06.** The opening on f75v.47 (M1) recurs at the end of f80v.31 (M5). Farther along the same f75v row a second passage resembles f84r.22 on M1. All three rows are classified Hand 2, Currier B. These are known, selected passages. The new comparison measures neighbouring gaps together and checks the detailed readings.

![Six original photograph details at common scale, labels in ZL](rows.jpg)

## Same flanking groups, different places on the row

On the first two strips the ZL, IT and both RF readings give `qokain.olshey.qokain`. GC gives `4ohan.oe2cc9.4ohan` versus `4ohan.oe2c9.4ohan`. Both outer groups survive in the detailed comparison. The middle differs by a curve in GC.

| Projected clear columns | Before ol | Inside ol·shey | After shey |
|---|---:|---:|---:|
| f75v.47a, row start | 52–59 | 9–13 | 43–44 |
| f80v.31, row end | 53–76 | 11–12 | 26–29 |

**The clearest change is just outside the middle.** The right gap is smaller on f80v even relative to the local o height, 1.37–1.61 versus 1.79–2.00. The internal ranges overlap. A setting giving 12 columns in each also gives different local heights, 23 and 19. No calibrated equivalence tolerance was available. The first gap is unreliable because a descending stroke on f75v and the top of a tall sign from below on f80v intrude. Keeping all ink gives 34–35 and 0–76 there. At f80v the mask alone forces at least 41 columns of absence. Neither treatment settles the first gap.

Look back one group in the last two strips. ZL and IT give `olchedy` at the end of f75v.46 versus `ol.chedy` on f80v.31. The internal interval is 7–9 versus 15–32 columns. This is a real local counterpoint to the smaller right gap farther on. But the line break intervenes on f75v, the left neighbour changes, reduced RF gives `al.chedy` on f80v and expanded RF and GC distinguish further details. This cannot prove that one gap compensated for another.

## Three gaps change together on the same sheet

The middle two strips show the ZL frame `ol.shedy.qokedy.qokeedy`.

| Projected clear columns | ol to shedy | shedy to qokedy | qokedy to qokeedy |
|---|---:|---:|---:|
| f75v.47b | 29–30 | 36–58 | 28–30 |
| f84r.22 | 16–19 | 20 | 20–22 |

All three intervals are smaller on f84r across these settings. The result survives division by the local o height and retaining the overhanging stroke at the first gap. The middle distance is 37 versus 20 at the reference setting. The highest f75v estimate loses faint ink on the initial q. The change across several gaps makes a local spacing habit plausible. Expanded RF distinguishes `shedy` from `{ch'}edy` and `qokedy` from `qoke@152;y`. GC distinguishes all three groups after `ol`. The f84r row begins a paragraph, f75v.47 continues one. The following groups differ too.

**Decision.** The repeated flanks support a comparison even when every broad transcription keeps the internal division unchanged. Here they do not establish a large internal switch with identical detailed signs. The same-sheet example shows several smaller spaces together under broad readings. Neither gives two independent limits on usable space. Keep T04 unresolved. Earlier measurements on f75v reuse this ink, including the [compact olshey site](../../CONTINUATION_01/context/README.md).

## Replay

From this directory run `python3 measure.py TIFF_DIRECTORY` and `sh crops.sh TIFF_DIRECTORY` with Pillow, NumPy, ImageMagick 7 and DejaVu Sans. See [measurement windows](measure.py) and [all results](widths.csv). The final two photograph details correspond to f75v.46 and f80v.31p in the table. Readings use the v1 native pack at the printed loci. The source photographs are from Yale archive parts 8 and 9.

For each visible join I chose a horizontal band through the writing body. Count columns strictly between the nearest columns with enough dark pixels on each side of the split. Local height counts rows with enough dark pixels in the small o box. This is a scale check on one nearby shape. Neither measure recovers pen motion. Ranges cover raw and 3×3 median images, luminance below 115, 125 or 135, two or three dark pixels and 15 or 21 rows. Reference uses raw, 125, two pixels and 15 rows. The main ranges omit selected adjacent-row strokes using fixed masks. The CSV repeats the calculation without masking and uses nan for unmeasured joins. The extreme values illustrate sensitivity to plausible choices. They have no assigned confidence level. All windows were chosen after viewing.

| Yale source | TIFF SHA-256 |
|---|---|
| [f75v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006209) | `fddea36e4b932714a70d8b542a37ba7ed56a06c696fa19644e8678d6e7346ec5` |
| [f80v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006219) | `7712f1fa5b464584c9c7a24bbc5bd4884675f6162f892647f7fd4ddd5bdce0fb` |
| [f84r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006226) | `013e6128d569ae63bd5d0f759b6b47c81f457db1a489053bb1ace57e5ca27e77` |
