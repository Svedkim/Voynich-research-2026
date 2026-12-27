# Can a full daiin pass below the blue petal?

**Two wider examples clear the petal in this reconstruction. The narrowest hits it.** The final return stroke rises at different places in the five examples. A horizontal measurement from the opening sign to the first blue pixel misses the space immediately underneath the petal.

[![The original flower, both endings on row 8 and five translated masks](fit.jpg)](fit.jpg)

## What was held still

On [f23v, Yale MS 408, image 1006119](https://collections.library.yale.edu/catalog/2002046?child_oid=1006119), rows 6 and 7 approach the flower with `okol.daiin` and `qokol.daiin`. Row 8 has `okal,g.dam` before the flower and `chor.olol.dam` after it in ZL. A second `dam` thus occurs on the same row without the adjacent blue petal. RF questions its preceding separation and GC joins it to the preceding group. Its high open loop differs visibly from the ambiguous path by the petal. [Earlier comparison](../../CONTINUATION_03/sheets/README.md)

I used all five separately delimited ZL `daiin` examples on this page, including both sides of the drawing in rows 3 and 7. The left one on row 3 is joined to the preceding material in IT. The right one and the example on row 6 are separate in the EVA readings. Placing a group here tests physical opportunity only. No assumed interchangeability of `dam` and `daiin` is needed.

The placements translate the full dark-pixel masks without resizing, rotation or changing any internal spacing. Each first `d` occupies the same left and bottom limits as the first `d` of row 8's left `dam` at x 1569, y 1063. The left and bottom limits need not coincide in one pixel. I traced an approximate exclusion area around the blue tip and brown outline and excluded everything beyond the faint oblique stroke farther right. The hypothetical replacement removes the existing group, including the disputed downstroke below the tip.

| Donor on f23v | Width, px | At this alignment, gray 125 | Clear placements within ±5 px on both axes |
|---|---:|---|---:|
| Row 3 left | 141 | 21 pixels inside | 1/121 |
| Row 3 right | 158 | 5 px clear | 112/121 |
| Row 6 left | 160 | 1.4 px clear | 70/121 |
| Row 7 left | 131 | 73 pixels inside | 0/121 |
| Row 7 right | 144 | 26 pixels inside | 17/121 |

## What changes the answer

- The same two examples clear at gray 115, 125 and 135. With more than four pixels of clearance required at gray 125, only row 3 right passes at the original position. It passes that stronger condition at 67 of the 121 offsets. Aligning the median dark coordinates of the initial signs leaves the same two clear by just one pixel each. The offsets illustrate sensitivity, with no probability attached.
- Measuring only the connected blue area, ignoring brown contours and nearby lines, leaves four examples clear. Only row 7 left intersects the blue at both tested colour thresholds. Conversely, **retaining the disputed descending stroke as a fixed obstacle blocks all five**, even across the small offsets. Counting a stroke belonging to the ending being replaced would bias the result toward failure.
- The blue tip is clear evidence for a tight approach, especially for the form immediately above. The photographs do not establish the order of writing and painting, what clearance a writer would require, or whether the descending path is wholly part of the writing. The nearest successful placements allow very little room for error. A claim of necessary shortening based on width alone is weak. A local preference for extra clearance or a particular form remains plausible.

## Replay

Run `python fit.py /path/to/tiffs` here with Python, Pillow, NumPy, SciPy, DejaVu Sans and the native file named `1006119.tif`. [Script](fit.py) · [Placements](fit.csv) · [Alternate alignments and colour test](sensitivity.csv).

Coordinates start at the upper left. Crop boxes exclude the upper bounds. Masks retain eight-connected components of at least seven pixels below each Pillow grayscale cutoff. A descending trace above the row 6 example was masked out. The polygons are manual photographic estimates. Distances use nearest pixel centres. The extended mask adds the vertical descent beneath the petal. Drop columns report the first downward shift in 0–20 px that clears the model at the indicated margin, leaving blanks for none. Larger drops only explore geometry and need not preserve line alignment. The blue check takes the eight-connected component containing (1690,980) with blue minus red greater than 5 or 10 in the local scan crop. These colour thresholds are sensitivity probes. They cannot identify the original edge of the drawing.
