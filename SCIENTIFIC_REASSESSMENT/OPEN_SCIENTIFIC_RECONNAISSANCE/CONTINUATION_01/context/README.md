# What survives on the next line?

**Exploratory comparison for author review.** The doubtful immediate repeat on [f75v](https://collections.library.yale.edu/iiif/2/1006209/full/full/0/default.jpg) looks weaker in context. The following paragraph supplies two better comparisons. They show why an apparent change of division need not be a special effect of immediate repetition.

[![Three f75v lines with the preceding writing visible](f75v.jpg)](f75v.jpg)

## Look below the doubtful pair

The ticks mark the gap after `l` on the lower of the two main rows in each strip. The numbers compare the nearest dark stroke edges, then their horizontal separation in parentheses, in native pixels.

| ZL line | Earlier form | Later form | What separates the occurrences |
|---|---|---|---|
| 41 | `ol,shey` 19.2 (17) | `ol.shey` 27.3 (25) | Nothing |
| 44 | `qol.chedy` 26.0 (26) | `qolchedy` 8.1 (2) | `qol,keey` |
| 47 | `ol.shedy` 29.4 (28) | `olshedy` 10.2 (5) | `qokedy.qokeedy.qotar` |

All 24 ZL sequences of `o`, `l` and `sh` or `ch` in paragraphs 38–42 and 43–49 are [listed with measurements](observations.txt). For `l` before `sh`, distances at editorial joins span 9.1–16.3 px, uncertain divisions 19.2–22.1, and dots 21.5–41.6. IT, RF and GC separate **both** occurrences on line 41. Each `o` is about 25 px tall. The difference between those two gaps is smaller than the spread among ordinary dotted cases. For `l` before `ch`, compare the earlier `ol.chedy` on 44 (26 px) with `olchedy` on 45, 46 and 49 (11, 8 and 8 px). The editorial marks already reflect the spacing.

Line 47 is more revealing. Its two `o` bodies are 23 and 22 px tall. The internal gaps differ almost threefold, while the spaces just beyond the respective endings measure 37 and 32 px. Both later compact forms on 44 and 47 come just before the final group, so fitting a line remains plausible. On 44 even the following gap falls from 48 to 24 px. Yet 47 opens `qokain.olshey.qokain` with a 9 px gap inside `olshey`. Compact writing occurs well before the margin too.

Look above each `l` in the middle strip. A descending tail approaches it in **both** versions. At a grayscale cutoff of 125 the left pair of vertically neighboring signs forms one dark component. At 135 both pairs do. Such apparent contacts cannot establish pen continuity. In the bottom left detail a stroke from above points into the wider space. Local avoidance remains possible. The two `sh` marks also differ, especially in their upper curves. Expanded RF preserves the line 47 comparison, while GC reads `oe.2c89` and `oe%c89`. On 44 expanded RF distinguishes `chedy` from `che@152;y`. These are comparisons of placement with imperfectly matched forms.

## A changing gap inside a longer correspondence

[![Upright aligned details on f79v and f81r](parallel.jpg)](parallel.jpg)

| Photograph | ZL passage | Before `ol` | After `ol` | Before `qok…` |
|---|---|---:|---:|---:|
| [f79v.8](https://collections.library.yale.edu/iiif/2/1006217/full/full/0/default.jpg) | `tedyol.sheedy.qokeey` | 7.1 (7) | 27.9 (24) | 33.1 (33) |
| [f81r.12](https://collections.library.yale.edu/iiif/2/1006220/full/full/0/default.jpg) | `tedy.ol.sheedy.qokeey` | 33.0 (32) | 30.8 (29) | 33.0 (33) |
| f79v.9 | `ol.sheey.qokeedy` | Different context | 46.8 (44) | 58.4 (58) |

The [first report](../../spacing/passage.md#on-the-other-side-of-f81) already measured both sides of `ol` on the first two rows. The next gap also stays similar. Scaling by the height of the `o` (20 and 22 px) gives **0.35 versus 1.50** before it, **about 1.4 in both** after it. Earlier in f79v.8 the same EVA edge `y` to `o` in `qotey.okedy` spans **52 px**. Uniform compression of that line fits poorly. Selective spacing or distinct constructions both fit. On f81r.11, `oltedy` reverses the parts. GC flags its internal division as uncertain.

**The new comparison is one line down on f79v.** Starting inside `tedyol` on line 8, read `ol.sheedy.qokeey`. On line 9 read `ol.sheey.qokeedy`. In ZL, IT and reduced RF the two 14-character runs differ only in which of two `ee…y` endings contains a `d`. The spacing opens up on this paragraph-final row. This could be local reuse with variation. It is easy to overread. Line 7 already contains `qokeedy` twice. Expanded RF has `shee@152;@222;` on 8 and `sheey` on 9. GC has `2cc7(.4ohC9` and `3C9.4ohcc89`. The idea of physically transferring one identical mark goes beyond the evidence.

The [earlier full-line alignment](../../spacing/passage.md#what-the-whole-lines-add) retains 27 characters only after disregarding divisions, setting aside `qotey.okedy` and `qoteedy` on f79v.8 and dropping the last `y` of `loly` on f81r.12. Those choices followed inspection. The central match was already exposed in Recovery 1-03 and [Stolfi’s concordance](https://www.ic.unicamp.br/en/~stolfi/EXPORT/voynich/Notes/037/vms-pages/065.html). The next row on f81r starts `dchol.shedy.qotedy`. The longer agreement does not continue intact. The photographs support a sequence whose spacing varies at one particular junction. Copying direction, meaning and identity of historical units remain open.

## Recheck

[Native passages, hashes and measurements](observations.txt) · [Replay and crop coordinates](context.py) · [Source files and Yale TIFF locations](../../SOURCES.md)

Run `python context.py PACK.txt YALE_TIFF_DIRECTORY > observations.txt` with Python 3, NumPy, SciPy, Pillow and DejaVu Sans. Manual windows isolate opposing bodies. D measures minimum Euclidean distance between dark pixel centers. X subtracts the rightmost left x from the leftmost right x. The number of wholly empty columns is X minus one when positive. The table uses grayscale below 125. Cutoffs of 115 and 135 preserve the main contrasts. Heights use the eight-connected dark component containing a selected point in the loop. Read tenths only as a way to identify the calculation.
