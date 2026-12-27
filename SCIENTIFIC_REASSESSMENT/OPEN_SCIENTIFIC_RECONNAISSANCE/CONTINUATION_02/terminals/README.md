# Quire 3 · What fits after the last sign?

**The most informative pair is f18v.2 and f21r.9.** Both are uninterrupted second lines of paragraphs that continue. Both reach a descending `y`, then a separate curled `s`. One carries a further loop and descending stroke. The other stops even though the physical margin is much wider and neighboring lines extend about as far past the curl.

![Two line ends, photographed at native pixel scale](pair.jpg)

The red dot in the border identifies the line. The crops preserve the original orientation. In the upper photograph the dark vertical feature is the gutter. In the lower photograph the outer edge lies far to the right. Compare the [full readings and image coordinates](passages.csv).

| ZL ending | Right edge of `s` | Line above reaches past `s` | Line below reaches past `s` | Further writing after `s` |
|---|---:|---:|---:|---:|
| C2 f18v.2 · `qokchy.qokchy.s.g` | 2613 | 54 | 21 | 42 |
| C4 f21r.9 · `cthody.cthy.s` | 1877 | 26 | 57 | 0 |

These are approximate horizontal pixels on Yale 1006109 and 1006114. Read each ink extremity by eye to about five pixels. The second row has room for another 42 pixels before even approaching the page edge. Its nearer neighbor ends 26 pixels beyond the curl, the farther one 57. The corresponding distances on C2 are 21 and 54. A fixed cutoff based on the amount of available parchment or the average reach of the two flanking rows would have trouble explaining the choice.

**An important asymmetry survives.** If the writer followed only the row already above, the extra 42 pixels would fit inside its extent on C2 and overshoot by about 16 on C4. The row below may not yet have existed. Also, the C4 curl itself looks larger, roughly 40 × 53 pixels against 24 × 36. A writer could adjust an ending by changing either its size or the number of marks. The two preceding groups differ, and the photographs do not supply a common intended margin. No substitution, reading or separate hand follows from this pair.

ZL, RF and IT all print the contrast. GC gives `s,*` against `s`. The visible extra mark is more secure than its classification or the status of the gap. The transcriptions describe the same object.

## A helpful comparison on one page

In the bottom row below, f23v.9 and f23v.11 both resume writing to the right of the plant. On .9 the `s` in `chees.g` reaches about x2353. The extra form reaches x2410. On .11 the `s` in `ols` reaches x2410 by itself. The two endings arrive at much the same place by different means. The line immediately above .9 extends to about x2430, the line immediately above .11 only to x2384. This is consistent with fitting an ending into an existing local width. It is equally possible that the groups were chosen or copied intact and happened to align.

![Other curled forms and controls across all four bifolia](contexts.jpg)

The first five tiles plus the opening pair cover **all seven** ZL quire 3 P0 rows ending in a separately delimited `s` optionally followed by a separately delimited `g`, counting dot and comma as delimiters. The remaining three tiles are controls. Only f19v.6 adds a third `y.s` context, beside a leaf and later in its paragraph. A bare `s` also occurs on C2 at the end of f23v.1.

The short paragraph ending f23r.3 deserves attention. Its `g` near x1200 falls roughly **860 pixels short** of the end of .2. The preceding sign is uncertain. A universal explanation in terms of reaching the ordinary right margin fails here. A convention for closing paragraphs, a local flourish or a textual sign remains possible.

## A comparison that loses force under inspection

![Second lines ending in n or n followed by another mark, with a paragraph-ending control](n.jpg)

On f23r.2 the `n` of ZL `dain,g` stops about 65 pixels short of the row above. The extra form uses about 36. On f18r.2 `dain` stops only about 7 pixels short. The close C4 parallels `daiin` on f20r.6, f21r.2 and f21v.2 already reach within 10 pixels of the previous row's end or exceed it. All five are second lines in continuing paragraphs. The flower interrupts f18r.2, where RF and IT also read `diiin`. On f23r.2 those transcriptions join `daing`. This comparison cannot isolate an effect of the sheet. The sixth tile shows another bare `dain` on C2, this time at paragraph end.

## Extent of the comparison

| Bifolium | Folios | P0 rows | `g` | `m` | `y` | `n` | Other |
|---|---|---:|---:|---:|---:|---:|---:|
| C1 | 17, 24 | 70 | 1 | 12 | 19 | 7 | 31 |
| C2 | 18, 23 | 46 | 11 | 6 | 8 | 6 | 15 |
| C3 | 19, 22 | 54 | 0 | 7 | 13 | 16 | 18 |
| C4 | 20, 21 | 44 | 0 | 0 | 21 | 15 | 8 |

These are literal final characters in the project pack's ZL3b-n P0 rows after removing angle-bracket tags. Bracketed alternatives and special codes ending in a semicolon stay in Other. This is an index of readings. It cannot rule out related drawings under different codes. The photographic comparison here concerns `g` after `s` or `n`. Extending it to `m` would require its own controls.

[Check against all eleven C2 cases](UPPER.md) · [The endings after r and rare signs on C4](../details/README.md#other-endings)

[Reach measurements](reach.csv) give absolute horizontal coordinates, numbered reference lines and signed differences. On f23r.2 the next long row is .4 because .3 stops early. For f21r.2 the short .3 is retained explicitly. Neither lower row enters the preceding-row comparison. [Replay script](replay.py) rebuilds the tables and plates from the project pack and original Yale TIFFs with Pillow and DejaVu Sans. Run `python replay.py PACK_PATH TIFF_DIRECTORY`. The script records the manual readings so that their arithmetic can be checked separately from visual judgment. The photographs are native-scale crops re-encoded as JPEG. Pixel distances describe these scans, with no correction for curvature or magnification.
