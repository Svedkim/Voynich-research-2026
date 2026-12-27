# The stars stand nearly still. The writing changes place.

[Virgo, Yale 1006204](https://collections.library.yale.edu/catalog/2002046?child_oid=1006204) · [Scorpio, Yale 1006206](https://collections.library.yale.edu/catalog/2002046?child_oid=1006206) · [All measurements and readings](measurements.txt)

**Look above the second face in each strip.** On Virgo it lies almost directly below the first loop of `oteos`. On Scorpio that loop is farther left, just past star A. The writing above the face is now the following group, `alar`. The two nearby stars hardly change position. The star within the central drawing moves about 45° the other way around the circle from the writing.

[![Equal angular scales on both photographs. Teal brackets locate the repeated group. Rust circles mark two stars, with the separate central star at right.](sector.jpg)](sector.jpg)

The [first report](../../rings/SECTOR.md) found this group in the upper left of five panels. [Continuation 01](../../CONTINUATION_01/angles/README.md) already compared the central stars. The new comparison uses the **two consecutive outer stars bracketing the 300° direction** on the two panels with a measured central star. This direction was chosen in the known sector. The letters A and B indicate positions in these pictures only. The figures have no established identity across pages.

| Bearing clockwise from scan top | Virgo f72v2.1 | Scorpio f73r.5 | Change |
|---|---:|---:|---:|
| Star inside the emblem | 316.9° | 2.0° | +45.1° |
| Outer star A | 290.3° | 291.3° | +1.1° |
| Face holding B | 302.4° | 303.9° | +1.5° |
| Outer star B | 309.2° | 311.1° | +1.9° |
| Initial `o` | 302.4° | 293.2° | −9.3° |
| Midpoint from that loop to the end | 305.5° | 297.3° | −8.1° |
| Clockwise edge of final `s` | 308.5° | 301.5° | −7.0° |
| First loop of next group | 310.5° | 302.7° | −7.9° |

Differences use unrounded inputs. The initial loop sits **64% versus 9%** of the way from star A to B. Both ends shift. Compare ZL `oty.oteos.oty` with `ykeydam.oteos.alar`. All five supplied renderings preserve the selected groups, with GC `okcos`. IT and GC also offer additional Scorpio occurrences elsewhere under their divisions. The positions were inherited from the original ZL comparison, without choosing among those alternatives.

**What survives?** A broad interval between two stars fits these occurrences. An exact attachment to either star or to the intervening face fails. Rotating with the central star would place the initial loop near 347.5°, about 54° away. Because the outer stars themselves stay near the same scan bearings, page sector and figure interval remain confounded. The sector was how these examples came to attention. We have no independent evidence that the writer aimed at this interval. Different subjects can also use the same written form differently.

The first loops come from [the original points](../../rings/sector.py), with [Continuation 01 medallion centers](../../CONTINUATION_01/frame/landmarks.csv) used for every bearing here. That explains the small changes from 301.6° and 291.6°. I picked the faces, outer stars and final edges while knowing the match. A displacement of 15 pixels perpendicular to a radius of 850 pixels amounts to about 1°. Independently moving each center by 0 or ±40 pixels along each axis leaves the change in loop relative to face B between −11.6° and −10.0°. This checks center choice only. The star in the central drawing has a much shorter radius and the earlier investigators estimated uncertainties of about 2° and 5° there. The two stars may play different roles in those drawings.

## Aries gives an instructive false lead

[Dark Aries, Yale 1006201](https://collections.library.yale.edu/catalog/2002046?child_oid=1006201) · [Light Aries, Yale 1006202](https://collections.library.yale.edu/catalog/2002046?child_oid=1006202)

The two Aries outer rings share just one exact group longer than a single character under the original ZL rule, `oteody`. It occurs once on f70v1.1 and twice on f71r.1. All five renderings maintain those matches, including expanded RF `oteo@152;y` and GC `okco79`.

[![All three Aries occurrences and the region on the light panel predicted by the ground and fifth star.](aries.jpg)](aries.jpg)

From dark to light, the normal to the scalloped ground chord turns +11.1°. The back and planted hooves give +10.7° and +17.0°. The fifth outer star, counting clockwise after scan top, turns +3.9°. The references differ modestly compared with the uncertainty of the ground. Starting at 147.0°, these rules point to about 151–164°. **Neither copy lands there.** They begin at 11.6° and 201.6°. The last strip shows the predicted region.

Yet the first two strips alone offer a seductive match. The dark loop follows its nearest star by **4.54°** and the first light loop follows one by **4.47°**. The match requires pairing star five with star one. No independent feature justifies that change of index. The other light copy is 19° past its nearest star. With many candidate stars and a choice of written occurrence, even agreement finer than the precision of the marks deserves little weight.

A separate AI reader marked [the emblem chords](independent_landmarks.csv) and [stars](independent_stars.csv) from the two photographs without the target text, as described in the [method note](independent_method.txt). The text itself was visible. My approximate medallion centers in full TIFF pixels are (1670, 1672) and (1280, 1760). Only outer stars enter the calculation. Neither Aries nor the sector comparison settles how the specific Taurus pair `al.oteey` was placed.

## Replay

Run [wheels.py](wheels.py) here with Python 3, NumPy, SciPy, Pillow and DejaVu Sans. Use the v1 transliteration pack and a folder containing the four Yale TIFFs named by numeric ID. The script checks their hashes. The point choices are observational inputs. Coordinates start at upper left with x right and y down. The strips sample one column per 0.05° and one row per radial pixel. Use the linked photographs for shapes. Only the four cited running circles enter the text extraction. The script takes first bracket alternatives and joins comma divisions.

```sh
python wheels.py PACK TIFF_DIRECTORY > measurements.txt
```
