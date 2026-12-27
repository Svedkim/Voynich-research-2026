# Two lines begin with nearly the same sequence and reverse the spacing

[Full f20v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006113) · [f21v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006115) · [f22v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006117) · [All five readings](readings.tsv)

The [first report](../../spacing/passage.md) showed two contrasts on f20v. Following the unusual `sho.cthy` brought us to a second line opening two folios later. The first part is particularly revealing. **The same `sho` and `cthy` at the start of a line can sit almost together or far apart even when the opening sign is read the same way.**

[![Three photographed sections from f20v, f21v and f22v. Pointers mark the o to cth intervals.](versos.jpg)](versos.jpg)

## The first two stretches of writing

| Reading | f20v.7 | f22v.15 |
|---|---|---|
| ZL, reduced RF, IT | `shocthy.sho.cthy` | `sho.cthy.chocthy` |
| Expanded RF | `shocthy.{ch'}o.cthy` | `sho.cthy.chocthy` |
| GC | `2oK9.5o.K9` | `2o.K9.1oK9` |
| Nearest edges after each `o` | 8.0 then 22.4 px | 50.0 then 13.9 px |
| Empty columns at those edges | 7 then 21 | 48 then 12 |
| Nearest distance in heights of the preceding `o` | 0.36 then 1.02 | 1.72 then 0.56 |

The first raised curve and the following crossed tall sign are visible on both pages. The little oval before that tall form is about 22 pixels high in the first line and 29 in the second at the main cutoff. A roughly sixfold difference in the gap survives that difference in size. The narrow sites still have visible space between the signs. The second opening mark on f20v.7 is especially doubtful as a repetition of the first. On f22v.15 the second opening lacks the raised curve. The continuations diverge immediately, `daiin` versus `qokchy`.

The pattern is a repeated frame with different central marks. Calling it a pair of identical strings loses the most interesting difference. It also matters that these two examples reverse the wide and narrow intervals. A fixed habit of squeezing the second copy cannot cover both.

**How these examples were found.** In the 3,885 ZL `P0` prose records, the literal substring `sho[.,]?cthy` occurs 14 times on 13 rows. Eleven have no internal separator. The only two dots and the only comma occur on three successive versos. That observation suggested looking more closely at the double sequences. A [second search](twins.tsv) for `cthy` followed by one of the observed versions of `sho` or `cho`, then `cthy` again, allowing a dot, comma or no separator at each junction, retrieves these same two lines anywhere in the supplied prose in all five files. The alternatives were chosen after seeing the lines, including GC’s three different opening codes. The five files describe the same manuscript and the two RF files are versions of one reading.

The [full search output](search.tsv) matters. IT also divides `sho.cthy` on f49v.4 where ZL reads `sho.ckhy`, and inside `olsho.cthy` on f9r.8 where ZL marks an uncertain final sign. The regex searches substrings, not cleaned words. It does not resolve alternative readings or cross comments. This is a local observation discovered while searching. There is no probability claim.

## The intervening verso tests the boundary

On f21v.5, the first sign is again a raised form. ZL has `sho,cthy.daiin`. IT splits, RF joins, and GC gives `2oK9.8am`. The nearest distance measures 24.7 pixels, or 1.07 preceding oval heights. Smoothing and a more permissive cutoff give 17.7 pixels. Its appearance helps explain the editorial disagreement. In the ZL search the only two of the 14 instances immediately followed by `.daiin` are this one and the second on f20v.7. Expanded RF and GC distinguish those opening marks.

## The cleaner comparison is still on f20v

All five readings preserve `cho.cthy.chol` and `chocthy.chol` on rows 9 and 10 in their own notation. GC gives `1o.K9.1oe` versus `1oK9.1oe`. These two are the only literal `o[.,]?cthy[.,]?chol` passages in ZL, reduced RF and IT prose.

| Projected widths, in source columns | `cho` | Gap | `cthy` | Gap | `chol` | Total |
|---|---:|---:|---:|---:|---:|---:|
| f20v.9 | 87 | 25 | 106 | 42 | 113 | 373 |
| f20v.10 | 88 | 7 | 106 | 46 | 108 | 355 |

Here the first gap loses 18 columns and the entire passage loses 18. The remaining small changes cancel at this cutoff. The next gap even widens slightly. At other cutoffs the total decrease is 16–22 and the first gap loses 17–18. Nearest edges at the first gap are 26 and 8 pixels. Localized spacing fits far better than uniform reduction. The repeated ending supplies an observable context for comparing the two arrangements. What precedes and follows the full passage changes.

## Is the distance unusual?

[![Fourteen photographed junctions with the nearest separation and empty columns](edges.jpg)](edges.jpg)

Ordinary nearby joined `chocthy` gives 3.2 px on f19v.6 and 12.0 just before a drawn obstruction on f22r.8. The f19v surface is mottled. Smoothing takes that estimate to 9.0. An embedded `pchocthy` on f20r.5 gives 13.9. Joined `shocthy` on f15r.8 and f16r.5 gives 14.9 and 7.1. On f5r.3–4, IT divides the first example only, while the distances are 12.2 and 12.1 and ZL joins both. These are selected examples from the same hand classification. They establish no universal cutoff. The 50-pixel interval stands apart here. It cannot be assigned a linguistic function from distance alone.

## Look at the pages together

[![Full pages f20v, f21v, f22v, in manuscript order](plants.jpg)](plants.jpg)

There are blue touches above runs of green elements on all three pages. On f20v there are long parallel strokes, on f21v and f22v three levels of paired, divided leaves with very different tips. The roots differ markedly. Hand, quire, style, adjacent working material and page side all travel together here. The [quire guide](https://www.voynich.nu/q03/index.html) and the pack put the first two folios on one sheet and the third on its neighbor. Consecutive versos are separated by rectos.

One unprompted picture reader paired f20v with f21v, the other f21v with f22v. Neither proposed the entire trio. **Both instead put the same other pair first.** [Follow that observation to the two sides of a single sheet](../leaves/README.md).

## Reproduce

[Measurements](distances.tsv) · [Horizontal widths](widths.tsv) · [Measurement code](compare.py) · [Page plate code](pages.py) · [Sources](../SOURCES.md)

Run here with the native five-file pack and the directory holding the TIFFs. Python 3, Pillow, NumPy, SciPy and DejaVu Sans are sufficient. Both scripts accept more TIFF directories as additional arguments.

```sh
python compare.py PACK TIFF_DIRECTORY
python pages.py TIFF_DIRECTORY
```

The main values use unfiltered Pillow grayscale below 125 inside fixed facing boxes. The nearest value is between dark pixel centers. Empty columns are the horizontal distance between the extreme x coordinates less one, within these windows. The oval’s thresholded height is a local scale, vulnerable to stray pixels. The width calculation excludes a stroke from the next row. In the tables, 120 and 135 are unfiltered checks. Rows at 140 and 150 use a Gaussian of 1.15 source pixels to reduce sensitivity to single flecks. For example, the wide and narrow f22v intervals are 49.0 and 13.3 after smoothing at 150. The reported precision identifies the computation. Faint ink and the selection of edges limit interpretation.
