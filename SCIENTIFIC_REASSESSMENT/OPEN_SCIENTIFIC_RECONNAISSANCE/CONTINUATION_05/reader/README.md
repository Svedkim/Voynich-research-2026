# What would a reader lose without the drawings?

A reader given the two short entries in order **and** told to match one to each of two drawings from left to right can recover the likely pairings on f102r2. The drawing supplies a check on that convention. It also shows why a reader applying a fixed rule such as “look just right of the shoot” would miss one.

![Short labels and their neighbouring drawings on f102](labels.jpg)

## Two labels, two bodies

- Plain text preserves the succession `koldarod`, `odalydary` in ZL. The page has no text-only instruction we can identify that specifies a left-to-right pairing. Even the order of these isolated entries in the file reflects a transcriber’s reading of the page.
- With annotations, f102r2.20 closes a paragraph. The separate `Lf` entries .21 and .22 already carry editorial numbers 212 and 213. Using those numbers to verify the match would be circular. On the same page .13–15 are three `Lc` entries stacked on one jar. Counting entries across classes can mislead.
- In the photograph each short entry lies wholly above the horizontal span of a different long root. The first sits to the **right** of the bulbous shoot, the second to the **left** of the faint branching stem near the crease. The left cut shoots reach closer to the start of the final paragraph line than to .21. Choosing the closest writing to those tips would pull in paragraph text.

This supports an association at the level of the drawings. It leaves open whether the writing refers to a whole specimen, a part, an operation or something else. RF reads the second entry `odalydyry`. The spatial observation survives that difference.

## A case where the cues disagree

On f102v1 count the striped root, tiered fan, double orange bulb, pale cylinder and ochre cluster as five bodies. Ignore the jar. Pair the five `Lf` entries .2–6 one per body in horizontal order. Then **.4** (`daiisaly` in ZL) goes with the **bulb on its left**. But the **cylinder on its right** has the smaller horizontal gap at the height of the lettering. At native y = 594 I read the main outlines at about x = 1520 and 1760 and the outer writing at 1551 and 1746. That gives roughly 31 and 14 pixels. A fainter stroke near 1526 reduces the left gap to 25. These are visual picks along one selected horizontal line. They do not measure a global minimum, and moving each of the four picks by five pixels in adverse directions could reverse the comparison.

At .5 the descending strokes appear to meet contours on both sides. A stain obscures how the first two bodies connect above. Even distinguishing their labels by spelling is uncertain. ZL and RF read .2 and .3 alike as `okeody`, while IT reads `ykeody` then `okeody`. The photograph establishes competing cues, with no independent answer key. A visible connector or a repeated row with the same objects reordered would be more informative. These examples give no evidence that placement changes a glyph’s value.

## Replay

The selected cases are exploratory. Coordinates are native pixels from the upper left. Sources are Beinecke MS 408, Yale [1006251](https://collections.library.yale.edu/catalog/2002046?child_oid=1006251) and [1006253](https://collections.library.yale.edu/catalog/2002046?child_oid=1006253), and the project transliteration corpus pack v1. Run [reader.py](reader.py) with the TIFF directory and optionally the pack path to regenerate [loci.csv](loci.csv). Python, Pillow and DejaVu Sans are required. The script verifies the inputs and redraws the plate from manual picks. The CSV retains inline comments and both RF versions, which are related readings.
