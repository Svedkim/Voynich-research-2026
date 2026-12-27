# Four groups return, then the two middle groups return again

On [f75v.47](https://collections.library.yale.edu/catalog/2002046?child_oid=1006209) and [f84r.22](https://collections.library.yale.edu/catalog/2002046?child_oid=1006226) the same four groups in ZL survive a change of surroundings. Compare the marks above the beginning of `shedy` and look at the upper loop near the end of `qokedy`. Two rows farther down f84r, **the middle pair returns with a mixture of the two earlier readings**.

![Four groups in the second row of each strip, the shorter echo and an ink contact](echo.jpg)

## What the repetition holds fixed

The full neighborhood changes on both sides. The ZL excerpts are

- f75v.47 · `dar.ol.shedy.qokedy.qokeedy.qotar`
- f84r.22 · `qokal.ol.shedy.qokedy.qokeedy.qokeedy.chedy`

The second line quoted opens a paragraph according to ZL. The first is well inside one, with adjacent `qokedy.qokedy` on the row above. In f84r.22 the immediate extra `qokeedy` repeats the fourth group in all five supplied readings in their respective alphabets. IT gives `qokar` for the divergent f75v continuation. There is no secure longer shared passage here.

| Place | Expanded RF | GC |
|---|---|---|
| f75v.47 | `ol.shedy.qokedy.qokeedy` | `oe.2c89.4ohc89.4ohC89` |
| f84r.22 | `ol.{ch'}edy.qoke@152;y.qokeedy` | `oe.5c89.4ohc79.4ohcc89` |
| f84r.24 | `tar.shedy.qoke@152;y.okal` | `kay.2c89.4ohc79.ohae` |

The raised mark looks like a thin hook on f75v.47, a heavy compact head on f84r.22 and a thin hook again on f84r.24. In the following group the upper loop of the penultimate sign has an appreciable pale center on f75v.47 and a much smaller one in both f84r examples. GC also distinguishes the penultimate pair of low strokes before `89` in the fourth group across pages. The photographs show a closer join on f75v. The shorter echo has different flanks and an uncertain ZL division, `shedy,qokedy`. Its two features need not change together. These are readings of the same ink across transcription systems. They leave the intended identity of the signs open.

**Check the row below.** The first `q` of f84r.22's `qokedy` runs down into the top of a loop in the following line's `qote@152;y`. Yet the `@152;` in the very group from which this descender comes has visible clearance above and below. The bottom right enlargement puts both in view. A dark path connects the descender to the lower loop at all three cutoffs tested. Across the upper sign's head and body (x1180–1204), multiple clear pixel rows separate it from adjacent writing vertically. Contact somewhere in a group is a poor proxy for contact at a particular sign. A photographic connection cannot date the strokes.

Darkness also varies within a code. The first `qokeedy` on f75v.47 has an almost solid upper head at expanded RF `d`. At the corresponding place in the *second* `qokeedy` on f84r.22 the same code has a conspicuous opening. At gray below 125 the largest enclosed pale patches in these head windows have 1 and 58 pixels. Some other heads change sharply with cutoff as a thin contour opens. The [complete measurements](measurements.txt) illustrate the hazard of using enclosed area as a sign classifier.

## Following the overlapping triples one step further

The three groups beginning at `shedy` also occur on f84r.15. Extend that comparison two groups to the right and align the **row with three successive q-initial groups** below. The triangle marks the low curves enlarged at right.

![A five-group near match on f84r](five.jpg)

- .15 · `shedy.qokedy.qokeedy.qokedy.chedy`
- .22 · `shedy.qokedy.qokeedy.qokeedy.chedy`

In ZL, IT and reduced RF one more `e` in the fourth group changes which central form returns. The three central groups go A–B–A on .15 and A–B–B on .22. One low curve versus two is visible, but expanded RF also changes its penultimate-sign reading in groups three and four, and GC marks an uncertain division inside the fourth on .15. This nearby comparison was discovered by following a known match. It makes a useful case for studying the selection of repeat forms without assuming that one row was copied from the other.

The first three groups of the original four also occur on f81v.18, followed by another `qokedy`. Continuing to the right on f84r.22, the triples beginning at the first `qokedy` and at the first `qokeedy` recur separately on f108r.48 and f108v.52 as discussed [in Continuation 02](../../CONTINUATION_02/details/README.md). Each overlap shares ink with the next. They cannot serve as independent confirmations.

## What happens to the gaps?

| Distance in native pixels | Before ol | ol to shedy | shedy to qokedy | qokedy to qokeedy | Next junction |
|---|---:|---:|---:|---:|---:|
| f75v.47 | 39.8 | 29.4 | 37.1 | 29.6 | 29.2 |
| f84r.22 | 20.2 | 19.0 | 21.0 | 21.2 | 31.0 |

All three internal gaps and the entry gap are narrower in the second photograph. The direction reverses slightly where the continuations diverge. On f84r the space between the two immediate copies is wider than any of the three inside the match. This gives a local run of closer spacing with all three divisions retained. There is little reason to single out a changed division in the middle.

Rust markers show the five junctions. Each distance is between the nearest dark pixel centers in hand-selected opposing stroke windows after removing eight-connected components smaller than seven pixels within each window. The table uses gray below 125. The comparisons retain direction at 115 and 135. Curvature, stroke shape and photographic scale remain uncontrolled. Upper head measurements use four-connected pale areas entirely inside small fixed windows. Neither procedure identifies pen lifts.

## How exceptional is the four-group case?

[Recounting](recount.py) the [strict search](../../CONTINUATION_02/gaps/README.md) recovers **88 distinct repeated ZL keys in 182 windows**, including 87 keys with one interior group and this single key with two. Each key holds the complete left and right groups and the concatenated interior fixed. Rows are P0 only. Windows stay inside a single line and drawing-delimited clause, use at least three dot-separated groups and accept only letters and digits in each group. Comma-bearing groups fail that filter. Nested windows overlap. The four-group case contributes shorter matching windows too.

No key changes its internal dot divisions in any file under these restrictions. The [five counts](counts.tsv) refer to overlapping renderings. Both RF versions derive from one source. The count of 88 describes what passed a stringent editorial filter. It cannot estimate how often a historical reader regrouped writing. The loss of the four-group match in expanded RF and GC is itself important when choosing what to compare.

[All repeated ZL windows](zl.tsv) · [Native surrounding rows](native.tsv) · [Photographic windows and replay](compare.py)

Run `python recount.py PACK > counts.tsv` and `python compare.py TIFF_DIRECTORY > measurements.txt` here with Python 3, Pillow, NumPy, SciPy and DejaVu Sans. Use the native v1 pack and Yale MS 408 TIFFs from parts 08 and 09, filenames ending in 1006209.tif and 1006226.tif. Both scripts verify SHA-256 inputs. Coordinates start at the top left. The plate uses unaltered rectangular crops before JPEG encoding, with pixel replication in the two enlargements. Photographs courtesy of the Beinecke Rare Book and Manuscript Library, Yale University.
