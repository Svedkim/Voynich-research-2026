# The contact moves one group to the right

**On f75v, follow the next group.** Both .14 and .46 contain two consecutive groups rendered `qokedy.qokedy` in ZL. In .14 the first of the two penultimate signs meets a fine line from above. In .46 the second has an equally interesting encounter. A long tail from .45 runs right into the side of its upper loop. This time the detailed transcriptions give ordinary RF `d` and GC `8`.

![Both rows and the four details. The lower strip pairs the original colors with a single grayscale cutoff below 145.](across.jpg)

| f75v | First penultimate sign | Second penultimate sign |
|---|---|---|
| .14 | Meets ink above · RF `@152;` · GC `7` | Clear · RF `d` · GC `8` |
| .46 | Clear · RF `d` · GC `8` | Meets ink above · RF `d` · GC `8` |

The contact changes place. The special reading disappears. This example challenges the idea that contact alone produces the unusual code. The contact on .46 runs along the side of an open loop, whereas the one on .14 meets a dark cap. Their point of contact and the initial forms could matter. This is a comparison found after examining the first pair, outside the masked exercise below.

## Try the narrow view first

Two fresh AI readers separately described [nine central forms with adjacent rows cropped away](view1.jpg) before seeing [the same forms with surroundings](view2.jpg). They recorded initial judgments before the reveal. [Reader 1](R1.txt) · [Reader 2](R2.txt). The cuts preserve the full central area, including any fragments of strokes that intersect it. Some traces are thus already visible in the first view. The supplied images and model background are shared. These are descriptive observations with no human paleographic adjudication.

Both readers picked out the **same three visual families** by upper appearance. Both were less confident about distinctions in the paths through the waist. Here is the key, grouped after reading their notes. Codes refer to the target in expanded RF and GC. The group names use convenient reduced readings.

| Upper appearance | Tile · place | RF / GC |
|---|---|---|
| Broad dark cap | A · f77v.38 end of `dolcheedy` | `d` / `8` |
| | E · f75v.13 last `tedy` | `@152;` / `7` |
| | G · f75v.14 first `qokedy` | `@152;` / `7` |
| Taller pale-centered oval | B · f77v.38 first `qokedy` | `@152;` / `7` |
| | D · f75v.46 first `qokedy` | `d` / `8` |
| | F · f77v.38 last `qokedy` | `d` / `8` |
| Rounder pale-centered loop | C · f75v.13 first `tedy` | `@152;` / `7` |
| | H · f77v.16 `qokedy` | `d` / `8` |
| | I · f75v.13 `otedy` | `@152;` / `7` |

**Every visual family contains both codes.** One of the strongest comparisons is B and F, on the very same line in the same reduced form. The pale-centered heads are similar. The lower bowls differ, with B meeting the ink below and F having a particularly heavy waist. In D both readers noticed an unusually oblique band through the waist. Silhouette alone leaves the route of the pen unresolved.

With the surrounding ink visible, both readers attributed apparent extensions above C, G and I to possible descenders from above. They also identified ink rising into B from below. E has clear space around the head and base despite the special code. Both readers noticed that E and G have dark heads on a tall sign to their left too. In the new .46 second example a tall sign has a dark head while the target retains a large pale center. A simple explanation by local fill would miss this difference.

If .39 followed .38 in time, the lower loop in B could have changed how a *later viewer* sees a completed sign. It could hardly have caused the earlier pen movement unless anticipated. At G the descending stroke could already have been present. The image establishes neither order. There is still room for genuine variants, responses to existing ink and classification effects. These observations alone give no grounds to merge codes or infer historical equivalence.

## Checking the apparent contacts

I measured the two earlier junctions again alongside the new example on the original Yale TIFFs. Within a local window, increase the grayscale cutoff until a continuous dark path exists between the specified points in the two strokes. The values below are the first cutoffs with pixels strictly below that value on a 0–255 scale.

| Junction | Side neighbors only | Including diagonals |
|---|---:|---:|
| f75v.14 first, G | 135 | 128 |
| f77v.38 first, B | 107 | 103 |
| f75v.46 second | 139 | 134 |

Allowing any starting and ending points within five-by-five boxes around the seeds gives the same six values. At a cutoff of 145 all three have a path even without diagonal steps. At 130 the new one lacks a path even with diagonals. This observation concerns image continuity at stated gray levels. It cannot establish deliberate joining, the order of crossing or a physical connection at microscopic resolution.

[Measurements](junctions.tsv) · [Native comparison and seed locations](junctions.py) · [Reader plate assembly](compare.py) · [Earlier readings and controls](../../CONTINUATION_02/details/README.md#a-different-kind-of-change-with-intact-neighbors)

Run `python junctions.py TIFF_DIR > junctions.tsv` here with Pillow, NumPy and SciPy. The script verifies the native scans by hash. Run `python compare.py ../../CONTINUATION_02/details` with Pillow and DejaVu Sans to reproduce the two reader views from the previous JPEG plates. The prior plates differ in magnification and interpolation. Their cropped details use integer enlargement to display four pixels per source pixel along each axis. All path measurements use the native photos. Codes were checked in the project v1 pack, in RF1b-e and GC2a-n rows for the indicated loci. The original pair on f77v holds the neighbors in those two readings, while IT disputes the right neighbor at .38. The transcriptions represent the same ink.

Photographs from Beinecke Rare Book and Manuscript Library, Yale University, MS 408, images 1006209 and 1006213, canonical part 08.
