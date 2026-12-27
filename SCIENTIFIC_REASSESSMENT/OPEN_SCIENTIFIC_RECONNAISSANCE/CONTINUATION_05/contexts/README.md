# A two-group repeat on the row below

In [B.jpg](B.jpg), find the bottom panel. Start at the green bar and read from the third group of f28v.5. Then look down one row, far to the right. The two groups `daiin.chkaiin` reappear there by themselves. The second opening is about 870 scan pixels to the right of the first. Four groups intervene in transcription order. The long downstroke from above comes close to the lower opening. The photograph alone does not establish a join or the order of the strokes.

[Pair close-ups](pair.jpg) compare the two with the end of f21r.12. These are the three P-class hits under the literal search below. Only two pages contribute evidence. Including the short, right-aligned Pr row changes what we see locally. A P0-only search cannot find it.

* In ZL, f28v.6 closes the paragraph. IT marks a paragraph end on .5 and a new paragraph on .6. The physical offset survives this disagreement. Calling it a refrain, correction, heading or musical direction would require more evidence.
* Only f28v.6 among 12 ZL Pr rows shares an adjacent pair of plain alphabetic groups with the preceding P row. This check was chosen after seeing the example. The small, heterogeneous set gives no calibrated probability.
* The opening of f28v.3 also reads `chor.chol`. A paragraph break and a whole intervening row separate it from .5. Joining these fragments would manufacture the f21r quartet.

## What happens at the plants

| Photograph | What repeats | What happens next |
|---|---|---|
| [A](A.jpg) · f15v.12 and f19r.10 | Both start with `daiin.cthor.chol`. | f15v ends with `chor`, leaving a gap before the blade. f19r has `ykchor.chordy` before the stem. The next row starts `qotchy`. Only two rows down does `ykchor` return. |
| A · f9v.2 | The last three of f15v.12 recur inside the line. | `cphol.dy` follows before the blue flower. Writing resumes with `oty` across it. The next row starts `ykey`. |
| A · f17v.19 | The final strokes by the green leaf read `cthor.cholchom` in ZL and `cthor.chol.chom` in IT. | Neither gives a final `chor`. The next row starts `ykeey.okeey`. The leaf is near the ending, with no secure evidence that it caused the change. |
| B · f21r.12 and f32v.10 | `chor.chol.daiin` occurs in both. | f21r finishes with `chkaiin` and open space. f32v continues `cpho,l.cthol.da` before the stem, then `ar` beyond it. The short next row reads `ol.sho.chy`. |
| B · f28v.5 | The last three of f21r.12 recur. | `shoiin.qotchey.qotshey.daiiin` follows before the short row described above. |

The repeated groups occur in different positions. Neither the flower on f9v nor the stem on f32v cuts through the shared triple. These examples leave the question of a drawing break moving *within* a repeated sequence open.

## Replay

From this folder run `python plates.py /tmp/src05 /path/to/voynich_transliteration_corpus_pack_v1.txt` with Pillow and DejaVu Sans installed. Omit the pack to regenerate just the images and coordinates. Yale MS 408 TIFFs use the numeric filenames in [coordinates.tsv](coordinates.tsv) plus `.tif`. Crop edges are native pixels from upper left, right and bottom exclusive. Bar endpoints and target heights are visual estimates. Common pixel scale does not establish equal physical dimensions.

[Matches](matches.tsv) retain the literal lines in five supplied snapshots, which are dependent readings. The search strips inline tags, preserves drawing gaps and accepts dot, comma, drawing gap or line edge around the pair. The internal separator is a dot or comma. GC uses `8am.1ham` with an optional comma after 1. Unresolved alternatives are not expanded. [Controls](controls.tsv) compare the immediately preceding P row with each ZL Pr row, splitting on dots, commas and drawing gaps and retaining plain alphabetic neighbors. These are checks on transcription conventions, not counts of every possible visual variant.
