# A stem falls inside a repeated sequence

**On f27r the stem separates `chy` and `daiin`. On f32v all three groups sit to the left of the flower.** The long narrow stem of f27r keeps the two portions of writing fairly close. With the drawing retained, the location of the third row on the opposite side is easy to see. The comparison survives detailed transcription.

[![Two herbal rows with enlarged details](stem.jpg)](stem.jpg)

| Row and sheet | ZL context in the same line | First interval | Second interval |
|---|---|---:|---:|
| f27r.3 · D3 | `…chy.shol.chy<->daiin.chey.dam` | 113 px including stem | 36 px |
| f32v.2 · D1 | `daiin.odar.chy.daiin.chey.tch[y:o].l,dy<->dain.teor` | 48 px | 45 px |

The intervals run from the right edge of one selected ink span to the left edge of the next. The first f27r interval breaks down into **33 columns before the stem, 43 across the two outlines including the interior, and 37 before the writing resumes**. Each text-to-stem margin resembles the next gap between groups. This is one way to accommodate an obstruction while leaving a recognizable short sequence in reading order. The intervening stem is a real object in the photograph. No inference about intentional spacing units follows from the similar numbers.

**Could a different row intervene?** On f27r both stretches are third among six at the top. The median vertical position of the retained ink in the selected `chy` is 748 px. Facing it, `daiin` centres at 750. The nearby alternatives above and below centre at 682 and 834. Across all five cutoffs, the selected continuation remains within 8 px, both alternatives at least 66 px away. A second `daiin` begins the fifth right-hand row, which continues `dair`. These observations support a row-wise reading without establishing the historical order of execution or excluding reading down a column.

ZL, both RF versions and IT mark the same interruption in the first example. GC preserves the three groups as `19.8am.1c9` in both places and has no intervening drawing code here. Removing the drawing mark erases the contrast. Requiring uninterrupted writing excludes f27r. The same group sequence does not require a plant between its first two elements. This observation says little about the meaning of any particular group. The immediate flanks differ, the plants differ, and an independently identifiable longer passage is lacking. The two records share Hand 1 and Currier A metadata.

## A less diagnostic repetition

[![One qokedy at left and three to the right, compared with a continuous triple](repetition.jpg)](repetition.jpg)

At f75r.13 (M1), ZL has `pchedy.keedy.qokedy<->qokedy.qokedy.qokedy.qokain.olshedy`. The first portion ends beside a sloping blue line. A green field containing figures separates the portions. One triple crosses the drawing. An overlapping triple lies wholly beyond it. Both share the first two right-hand groups. Expanded RF distinguishes the last of the four as `qoke@152;y`, as does GC with its own code. The **crossing triple** retains the detailed match to the three consecutive groups in f79v.19 (M5), even though the entirely right-hand triple loses it in these readings. GC does not record the interruption. The f79v flanks in ZL include uncertain divisions on the left and `dar.olkain` on the right.

Across the illustration on f75r, 466 columns intervene between short bodies, followed by 23 and 24. At f79v the corresponding two ordinary intervals are 11 and 29. The nearest right-hand opening on f75r has a median ink height 16 px below the last left group. Its alternatives are 42 px above and 77 px below. This alignment is less decisive than f27r because of the longer crossing and possible slope. A run of identical groups gives little independent information about where the writing should resume. It cannot distinguish continuing a passage from repeating a nearby form.

## Measurement and replay

Run `python bridges.py TIFF_DIRECTORY` here with Python 3, Pillow, NumPy, SciPy and DejaVu Sans. Use files named by [Yale ID](sources.txt) in the original orientation. The first pair is from parts 03 and 04. The other pair comes from 08 and 09. [Measurements](measurements.csv) give all upper-left coordinates and bounds in original pixels. Right and bottom bounds are exclusive. Sampling boxes were placed by eye with the text known. They cover the main forms, with narrower bands around short bodies in the crowded second comparison to limit intrusion from other lines. These are local summaries of ink extent, with no classification of each stroke.

The script converts RGB to Pillow grayscale, retains pixels strictly below 155 in eight-connected components of at least 12 pixels and repeats at 145, 150, 160 and 165. Faint strokes can vanish. The two herbal first intervals range over 108–118 and 47–50 columns respectively. The second intervals range over 35–37 and 43–50. The stem envelope uses y = 732 through 774. Ink spans can include incidental marks and the margins are horizontal projections. Pixel counts from different exposures cannot establish a shared physical scale. The images are cropped directly from Yale Beinecke MS 408 with ticks or brackets outside the photographs.
