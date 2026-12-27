# A rare return on two fifth rows

**The most interesting comparison starts in the first paragraph of two herbal pages.** On f33r and f39v the writing follows `or.aiin` with a different stretch, then comes back to `ol.kor`. The two shared ends have very different frequencies. In expanded RF the first pair occurs 44 times. The returning pair occurs only here.

| Sheet and row | Shared opening | Intervening writing | Return | What immediately follows |
|---|---|---|---|---|
| E1 · f33r.5 | or.aiin | otaiin | ol.kor | aiin.okal |
| E2 · f39v.5 | or.aiin | okaiin.ckhol | ol.kor | otor.opchy |

The table uses RF. Both RF versions, IT and GC support the two pairs in their own alphabets. ZL has `ol,kor` on f33r.5, so the comparison fails its strict dot filter. The pictures show a real gap in both places. The passages occupy different parts of the fifth row, beginning after `pair` and after `otar`. Their ordinal coincidence was noticed after the search. Even within these paragraphs `or.aiin` recurs on f33r.7 and f39v.1. No rare continuation persists beyond the return.

[![The two passages and four close-ups of the returning letters](passages.jpg)](passages.jpg)

## What happens when divisions are relaxed?

In each of the five renderings only **two more P0 sites** have this complete string when allowing a dot, comma or no break between the parts, with an outer dot, comma, drawing or line edge on each side. Both are on the same foldout face. One begins f95r1.8 as `olkor`. The other begins f95r2.6 with `y,olkor` in ZL and a firmer division after the first sign elsewhere. None splits `olkor` internally at these sites. Longer strings containing these letters are excluded. The shared opening pair is absent immediately upstream here.

| Row | Blank columns inside, gray below 155 | Inside at cutoffs 145–165 | Gap to next group at 155 |
|---|---:|---:|---:|
| f33r.5 | 19 | 15–26 | 22 |
| f39v.5 | 17 | 17 | 20 |
| f95r1.8 | 4 | 3–5 | 25 |
| f95r2.6 | 0 | 0 | 29 |

The gap following the compact examples is substantial. This is a local change in spacing. A zero means no blank projected column at the chosen split. It does not establish contact between strokes. The two quire E examples are medial in Hand 2, the two Q2 examples at or near line starts in Hand 3. All are Herbal B. Placement, hand, sheet and surrounding writing change together. We cannot equate the undivided reading with the same historical expression.

## Search and failures

I compared uninterrupted P0 windows of five through nine whole alphanumeric groups separated by dots. I required two identical groups on each end across different folded sheets, with one to five groups between. Both the first and last intervening groups must differ across the comparison. The middle lengths may differ. This explores a different possibility from [the earlier fixed-length comparison on f84r](../../INDEPENDENT_ASSESSMENT_02_03/Assessment_02_03_reading_copy.pdf) on page 12. It makes no claim of historical priority or calibrated significance.

[All returns](returns.csv) · [Overlapping window counts](counts.csv) · [Source lines](readings.csv)

There are four distinct location pairs across the files. None meets the strict rule in all five. The example above is the only one retained in GC. The remaining three are transcription leads.

- f77v.36 and f84r.22 share `shedy.qokedy` and `raiin.chey` in ZL and IT. This is the only equal-length comparison. It reuses the previously studied f84r row. RF questions the division inside `raiin` on f77v and expanded RF also distinguishes the opening pair.
- f111v.39 and f82v.22 return to `shey.qokain`. The detailed readings distinguish the earlier `chedy`. The final group repeats the first.
- f86v4.6 and f99v.34 begin with `ol.ol` and return to the common `or.aiin` in RF only.

The evidence supports a short local resemblance after different material. A shared longer model, independent reuse of familiar combinations and coincidental convergence remain possible. Different opening and closing neighbours give no secure direction of copying.

## A plant label contains the same compact sequence

After the masked plant comparison was opened, we noticed `olkor` at f101v.15, outside the predicted candidates. It is a complete Lf record in ZL, RF and IT, with GC `oehoy`. It lies between a scalloped cluster and a pair of green leaves. No visible leader identifies its intended subject. The label is on the same physical sheet as f100. It cannot count as a successful prediction for the proposed reversal.

[![The f101v label and all four regular prose examples](label.jpg)](label.jpg)

A [search across record types](roles.csv) finds those five bounded sites in every file. IT alone adds f85r2.5, a Pb record where ZL has `olkar`. The search requires a start, end, dot, comma or drawing boundary outside the sequence, and permits a dot, comma or no division within it. It removes inline comments and paragraph tags. Longer forms such as `cholkor` and `olkory` are excluded. Under a strict dot-only exterior rule the ZL `y,olkor` case is no longer secure. Possible bracket readings were not expanded.

Using the same method as the four details above, the [label has no clear projected column](label_gap.csv) at cutoffs 135–165, with three at 125. The five examples therefore split by context, with wider intervals in the two medial E examples and compact intervals in two Q2 openings and the S2 label. The drawings, hands, section and placement also differ. Same written run and different spacing are directly observable. A common plant name, reading value or scribal rule is unestablished. This search was prompted by seeing the label. It supplies no independent frequency test. Run `python -B label.py PACK TIFF_DIRECTORY` with the three preceding scans and 1006251.

## Replay

Run `python compare.py PACK TIFF_DIRECTORY` here with Python 3, NumPy, SciPy, Pillow and DejaVu Sans. The [script](compare.py) reads the project v1 pack, takes sheet IDs from ZL headers, and uses numeric TIFFs 1006138, 1006151 and 1006241 from Yale MS 408 parts 04, 05 and 11. It prints SHA-256 digests. [Measurements](gaps.csv) give manually selected bands and splits in original upper-left pixels, upper limits excluded. Retain eight-connected dark components of at least seven pixels, then count clear columns between the retained edges on either side of each split. Cutoffs were explored with the passages visible. Pale strokes on f33r drop out at 125, inflating the interval to 61. No pixel-perfect width is implied. The top crops show native pixels and the four lower crops are doubled before JPEG encoding.
