# What the photographs add

## The repeated beginning on opposite sides of f23

![The sixth lines on both sides of f23 compared with f20v.5](leaf.jpg)

The two f23 openings sit in different surroundings. The first reaches `okol` after four intervening ZL fields, the second after two. Both begin with a conspicuous tall sign. The f20v reading is visibly fainter and GC makes a different distinction there.

The interval after `tshol` measures **20–22 clear columns on both f23 faces** after a 3 × 3 median filter, over four darkness cutoffs and two minimum column counts. The following gaps after `y,kor` and `shor` measure 32–33 and 34–36. Raw images at cutoff 145 and three dark pixels give 22 and 22 for the first intervals. One raw setting on the recto gives only 13. Similar spacing is compatible with ordinary writing practice. These are the same selected examples. The widths do not supply an independent discovery, an exact spacing rule or physical registration through parchment.

![The matching groups lower in the two herbal passages](later.jpg)

There is visible clearance around the interior `ykcho` on f18v.4 and after the initial one on f21v.7. With the median filter, cutoff 145 and three dark pixels per column, the following gaps are 38 and 51 pixels. On f21v.7 the group `otchy` stands close to the single `s` near the flower. The low contrast makes this last measurement sensitive. At cutoff 135 the filter loses enough ink to produce a misleading 90-column gap. The unfiltered and median readings are included to expose these failures.

[Horizontal strip measurements](spacing.csv) · [Chosen split positions and bands](spacing.py). In each 220-pixel strip, locate the last qualifying column left of the chosen split and the first at or right of it. Require at least two or three pixels no brighter than 135, 145, 155 or 165. Count strictly intervening columns. Use the native luminance and, separately, a 3 × 3 median filter. Bands and comparisons were chosen with the writing visible. An interval in projection says nothing definitive about contact between strokes or the status of a word.

## When the same spelling occupies different roles

![Light Aries in scan orientation](light.jpg)

On **Light Aries** the opening loops of `oteos` at f71r.2 and f71r.12 are almost level in the scan. They differ by 260 pixels horizontally and only 3 vertically. But the next o loops differ by about 17 pixels vertically, and their first bearings differ by 10.2°. The label goes on to `arar`. The running inscription continues with `o{ckhh}y`. The raised star sits next to the label, while a patterned box and an intervening `oteody` precede the running occurrence. The label and ring readings of `oteeol` elsewhere on this same panel differ by about 169° and 496 vertical pixels. GC distinguishes those spellings. Neither levelling nor a shared ray consistently locates the corresponding group. Scan orientation is arbitrary. See [the original divider check](../../CONTINUATION_05/dividers/README.md).

![Three locations on Cancer with the outer Dark Aries comparison](cancer.jpg)

On **Cancer** the two first groups compared in the [text audit](../zodiac/README.md) reach very different places. Here “last” means the innermost running inscription.

| Starting form | Earlier ring | Last ring | Shorter angular separation | Range with centre shifted |
|---|---|---|---:|---:|
| `okeos` | Outer .1 at 64° | .34 at 269° | 154° | 137–174° |
| `oteos` | Second .14 at 350° | .34 at 171° | 179° | 162–180° |

The last ring places the two starts on different sides of the red animal, near the left edge and below. Both are immediately followed by the letters `aiin`. Both corresponding earlier passages take extra strokes to reach those letters. A single narrow sector cannot explain both occurrences on the last ring. The near opposition for one pair is striking but was observed after selection. The other pair falls short of a half-turn even on the centre grid. The comparison is concentrated in one short inscription.

**Dark Aries** has a roughly 170° displacement from outer `oteoshey` to inner `oteosaiin`. Cutting through the outer `sh` makes the comparison reading-dependent. The apparent near half-turns here and on Cancer involve different starting roles. Libra provides a direct rival.

![Libra outer occurrences and the disputed inner occurrence](libra.jpg)

On **Libra**, the two outer starts lie about 108° and 11° from the inner candidate. The nearer candidate is the one outside the original five-panel angular cluster. Its neighbour is `alal`. The one in the cluster continues `alar`. The inner reading is disputed. These alternatives are incompatible with choosing a single outer copy to serve both arguments.

[Measurements and coordinates](geometry.csv) · [Calculation](geometry.py) · [Native crop recipes](views.py). Bearings increase clockwise from scan top. Use the shortest unsigned difference. Shift the same centre for both marks by each integer offset in ±40 px on both axes. This stress check does not model uncertainty in individual loop picks. New manual picks are the second o loops on Light Aries, the outer Dark Aries start and the last-ring `okeos` on Cancer. Other coordinates come from [C04 Cancer](../../CONTINUATION_04/cancer/README.md), [C05](../../CONTINUATION_05/angles.csv) and [the assessment archive](../../INDEPENDENT_ASSESSMENT_04_06/Voynich_Evidence_04_06.zip), audit_zodiac/landmarks and libra. Rounding is for relocation. The plates keep scan orientation.
