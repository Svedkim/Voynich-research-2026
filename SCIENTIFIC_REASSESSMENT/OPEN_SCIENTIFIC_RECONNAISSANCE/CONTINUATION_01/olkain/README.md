# f81v · Where the second `olkain` gets shorter

The [first report](../../spacing/passage.md) found **31 and 10 pixels** between the facing strokes in `ol.kain.olkain`. The new result is where the width goes. The second rendering occupies **14 fewer columns**. The gap alone loses **18**. The writing on the two sides together takes up four more.

[![Rows 1–5 on f81v and the two occurrences at equal magnification](pair.jpg)](pair.jpg)

## The second gap loses eighteen columns

Each piece spans the columns from its leftmost dark pixel through its rightmost. The adjoining gap counts only the empty columns *between* the pieces on this line. Nearest distance instead runs from one pixel centre to another in any direction. All distances are in the original scan.

| Row 2, after `sar` | Width of `ol` | Empty columns | Width of `kain` | Total | Nearest | Median horizontal at body height |
|---|---:|---:|---:|---:|---:|---:|
| First | 60 | 27 | 117 | 204 | 30.8 | 40 |
| Second | 65 | 9 | 116 | 190 | 10.0 | 21 |

In both cases the `l` and `k` are separate. The first `l` has a visible light centre in its upper loop and a long shallow tail. The second has a dark, nearly filled head and a steeper tail. The first pair comes closest high on the loop, the second near the foot. Yet the difference survives comparison across the body of the writing. Divide the horizontal medians by the height of the preceding `o` (22 and 25 pixels) and they are **1.82 and 0.84**. Uniform reduction fits poorly.

The [surrounding gaps](neighbors.tsv) help locate the contrast. From `sar` to the first `ol` the distance is 43, between copies 58 and from the second `olkain` to `al` 34. The first internal space approaches the last of these. Four short groups still follow the pair. There is no immediate collision with the line end.

## How unusual is that change?

[![All nine other prose occurrences on the page with the same preceding o and facing l and k](page.jpg)](page.jpg)

- **A near match outside the tandem.** Compare row 4 `dy.ol,kaiin` and row 23 `ykaiin.olkain.shedy`. The body medians are 31 and 13, a difference of **18 pixels** against **19** inside row 2. Both preceding circles are 19 pixels high. The normalized difference is 0.95 against 0.98. The comparison was chosen after inspection. Row 4 has an extra `i`, a doubtful division and lies within the same local run. This shows how large the contrast can be elsewhere without requiring an immediate repeat. It cannot establish the range of accidental variation within one construction.
- **Same spelling, less change.** ZL reads `olkeedy` on rows 3, 26 (second site) and 27. The medians are 25, 13.5 and 17. Where ZL runs row 3 together, RF marks uncertainty and GC divides. The two successive beginnings in row 26 `olkeol.olkeedy` give just 16 and 13.5. The first circle there lies close to writing below. The pale `k` on row 19 yields only four shared scan lines at the main cutoff, so I set it aside.

The wide member on row 2 is the widest of the readable sites here. The compact member has several neighbors. All five [native renderings](passages.tsv) preserve the row 2 contrast, including GC’s `oe.han.oehan`, and run the row 23 counterpart together. These are readings of one manuscript. The two RF files represent a single source. Neither the agreement nor the resemblance establishes a shared historical unit.

## A physical constraint worth keeping

[![Left stem of the first k meets a loop below. The second pair remains separate.](contact.png)](contact.png)

The first `k` in row 2 sits between the descending `p` of row 1 and the rising `k` of `dykain` in row 3. Its left foot **meets the loop below** near (1784, 502). A continuous path of dark pixels persists even below gray level 100. Under the second `k`, the loop of `shek` is 12 pixels away. This is [photographic contact](contact.tsv). It cannot decide stroke order or prove a continuous pen movement.

Could the descending stroke above force the wider space? Translating the first `k` top 18 pixels left in the calculation would match the second gap in empty columns. Its clearance from the `p` would fall from 8.6 to 3.6 pixels. It still clears. Avoiding a near miss remains plausible, although the measured strokes would fit at this height.

Look down the [first four rows](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L4777-L4780). At this position ZL has `ol,pchedy.shek,dain`, `ol.kain.olkain`, `dykain.shek`, then `dy.ol,kaiin.dain`. Several fragments recur, but the flanking sequence changes. Visual reuse with fresh spacing, variable ordinary gaps and two different groupings remain viable. The useful next comparison would hold the adjoining strokes **and the overhead clearance** alike while changing the surrounding sequence.

## Replay

[Full Yale photograph](https://collections.library.yale.edu/iiif/2/1006221/full/full/0/default.jpg) · [source pack and image index](../../SOURCES.md) · [measurements](edges.tsv) · [widths](widths.tsv) · [script](olkain.py)

Run `python olkain.py PACK.txt 1006221.tif` in an empty directory with Python 3, Pillow, NumPy, SciPy and DejaVu Sans. The script checks both SHA-256 hashes. It selects every literal `ol[,.]?k` in the 27 ZL prose rows, excluding the separate label, and reports the same sites at Pillow gray levels below 120, 125 and 135. The tables above use 125. For each scan line occupied by both facing marks within the local `o` height, take the distance between the rightmost `l` and leftmost `k` pixel centres and then the median. Coordinates start at the upper left. The script supplies the hand-selected boxes and tests eight-neighbor connectivity at the contact. No image enhancement enters the measurements.
