# Which of two heads gets the writing?

On f75v look at the first stack, `okshy` above `saral`. It lies between two narrow streams descending to two heads. The point where the **second** stream reaches a head is horizontally closer to the centre of the writing. Now start from the other end of the picture.

[![All ten streams, with unmarked close views at both ends](streams.jpg)](streams.jpg)

The **tenth** stack, `olkchy` over `otoly`, lies beyond the last stream. Suppose each stack goes with an adjacent stream and each stream gets exactly one stack. Stack 10 can go only with stream 10. Stack 9 must then go with stream 9. Working back, the first stack goes with **stream 1**. Every stack lies to the right of its assigned stream at writing height.

This inference needs both assumptions. If a stack describes the space between streams, if the edge stack is exceptional, or if a figure can take two entries while another has none, the assignment no longer follows. No visible stroke directly connects a stack of writing to a head. The lines connect the upper drawing to the heads. The manuscript supplies no independent check on whether the writing concerns people, streams, spaces or something else.

## Three versions of the same passage

| Version | What a reader could recover |
|---|---|
| Plain sequence | The beginning reads `okshy saral dokal darol daldy dal,shd` in ZL order. Taking every two entries together would recover the first three stacks, given the correct starting point and grouping. The list itself has already inherited an editor’s order. |
| Annotated transcription | ZL records twenty loci at f75v.18–37. Ten repetitions of `@Ln` then `+Ln` put the second item generally below the first. The editor explicitly describes two-word labels. Nothing in these codes specifies a left or right stream. The designation `Ln` already assigns the text to a kind of figure. |
| Photograph | Ten stacks accompany ten streams. The right edge resolves which **side** to use under the local one-to-one rule. Once those conventions are given, an ordered annotated list and an ordered row of figures suffice to reproduce this assignment. The photograph lets a reader check the conventions. |

The records are more stable than the number of editorial words. At stacks 3 and 8 the top reads `daldy` in ZL, with `dal,shd` and `qoted` below. IT divides the top of stack 3 as `dal.dy` and its lower line as `dal.shd`. Counting successive pairs of dot-delimited groups in IT would split this stack. [All five related readings](readings.csv). The upper spelling alone cannot select a unique destination in ZL.

## A check on proximity

For stack 1, the midpoint of the combined horizontal extent is x = 357 in the crop. Streams 1 and 2 reach the heads at approximately x = 235 and 435. The horizontal distances are 122 and 78 pixels. **For each of the first nine stacks this nearest-horizontal rule selects the next stream.** The last two choose the same head and the first head receives nothing. The narrowest winning margin is 20 pixels. Moving each midpoint and each landing by up to four pixels horizontally can change such a margin by at most sixteen.

Using straight-line distance from a point between the two rows instead, stacks 6 and 9 change choice and stacks 3, 8 and 9 have margins under three pixels. The first stack still favours stream 2. This is a comparison of explicit rules chosen after inspection. Shortest distance to an entire contour or a differently chosen centre could behave differently. There is no evidence that a historical reader performed a distance calculation.

The familiar scene and editorial pairing predate this comparison. Its lesson is that **a distant edge can disambiguate a local choice under a convention of completeness**. The [Gemini example](../../CONTINUATION_05/zodiac/README.md) gives a reason to check that convention afresh on each page. Neither result establishes a positional value for a sign.

## How much work does completeness do?

Keeping just the adjacent choices gives two possibilities for each of stacks 1 through 9 and one for the last. Of the [512 assignments](omissions.csv), only one covers all ten streams. If exactly one stream can be left empty and another used twice, there are **45 additional assignments**. Nine send the first stack to stream 2, including the nearest-horizontal assignment. The gap could therefore matter anywhere along the band. These are counts of allowed mappings on the observed arrangement, with no probability model. The apparent missing label on Gemini makes this a serious alternative to consider, without proving an omission on f75v.

## Replay

From this directory run `python -B reader.py PACK TIFF_DIRECTORY` with Python 3, Pillow, DejaVu Sans and the project transliteration pack v1. Use [Beinecke MS 408, Yale 1006209](https://collections.library.yale.edu/catalog/2002046?child_oid=1006209) from part 08 under the numeric filename `1006209.tif`. The script checks the file hashes. The pack’s IVTFF specification, table 8 and the locus type list, explains the editorial codes. In particular `@` leaves the relation to the preceding item unspecified and `+` indicates generally below.

[Geometry](geometry.csv) uses hand picks in the unscaled crop starting at full-scan x = 315, y = 995 with x increasing rightward and y downward. For each stack, the first two coordinates identify the same-rank stream’s landing. The other picks locate the approximate outer ink extents of the stack and the flanking stream centres at a representative height between the two rows. The two gap columns give runner-up minus winner in pixels, rounded for replay. The script enumerates all adjacent one-to-one assignments. These picks are exploratory, with the text and drawing visible together.
