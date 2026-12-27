# Where does the writing circle close?

[Scorpio photograph](https://collections.library.yale.edu/iiif/2/1006206/full/full/0/default.jpg) · [Leo](https://collections.library.yale.edu/iiif/2/1006204/full/full/0/default.jpg) · [Libra](https://collections.library.yale.edu/iiif/2/1006205/full/full/0/default.jpg) · [Transcriptions and TIFFs](../../SOURCES.md) · [Measurements](measurements.txt)

The [first report](../../rings/SECTOR.md) located a step on Scorpio and a gap on Leo. Here I compare the lettering with the lines and star points immediately around it, then compare the spacing of the two passages with another on Libra. All readings refer to running outer inscriptions. The new observations below are new to this comparison. Historical priority is untested.

## Scorpio has a second line beneath the writing

[![Scorpio outer inscription, two fine tracks and an upright detail](scorpio.jpg)](scorpio.jpg)

Follow the fine inner boundary under `alcheky` on f73r.5. It runs past the long downward stroke and appears to end in a dark point **under the next group's first loop**, around (719, 944) in Yale 1006206. A fainter line already crosses the interval above it, then continues beneath `ypolcheey`. Look between 322° and 324°, where both can be seen together. There is little reason for a smooth error in the choice of circle centre to make two tracks there.

| Part of the band | Inner rule | Short strokes | Outer rule |
|---|---:|---:|---:|
| 312–317°, within `alcheky` | 945 | 967 | 1011 |
| 321.6–324°, across the interval | 945 and 966 | — | 1011 |
| 330–335°, within `ypolcheey` | ~974 | 995 | ~1029 |

Figures are radii in source pixels, increasing outwards. The two short stretches around `che` rise by **28 pixels**. The inner boundary moves by about **29**. The writing sits about 22 pixels above that edge on one side and 21 on the other. The outer rule is less certain, particularly beside the tall sign. The star below the second stretch complicates measurement. At 333–337° the same two boundary levels are clearer.

This is a good candidate for **overlapping ends of a ruled band**. An interrupted or corrected arc could leave a similar trace. Writing begun here could meet itself at the offset, or a writer proceeding through this point could simply follow the available band. The step in the writing and the change in the ruling carry much of the same information. I cannot identify an order of strokes from the photograph. The beginning of `oteos.alar` at 291.6° is well before the step under either account.

## Leo allows writing very close to a star

[![Leo break and three other stars on the same circle](leo.jpg)](leo.jpg)

The space between `chokary` and `soees` on f72v3.1 spans roughly 258–264°, about 128 source pixels at radius 1220. The most intrusive point on the star comes close to the **far side** of this interval under the opening sign. Most of the blank remains available at the height of the other small strokes. The inner rule drifts from about 1204 through 1197 to 1194. The outer one fades, so a smaller discontinuity remains possible.

Across the top of the same drawing, three successive stars sit beneath tall EVA `k` signs in `shedykeal`, `okoleeolar` and `okeey`. On the first and third, the left stem looks almost continuous with a ray. A neighbouring point also comes up to the writing. **The middle example leaves daylight** between the ray and the stem. The alignment was noticed while looking for intrusions, and a star offers several rays to choose from. One cannot infer deliberate joining or order of execution from these contacts. The comparison does show that the same ring accommodates writing directly over a projecting star.

The Leo gap therefore remains a plausible place for unused space at closure. An obstacle alone explains its width poorly. Local avoidance, surface wear or a pause are still possible. The gap falls about 45° before the selected `oteos`, while the Scorpio step is about 31° after it. Neither establishes where the pen first touched the ring.

## The pair drifts in angle while retaining similar spacing

[![Aligned Libra and Scorpio details with the other Libra occurrence](pair.jpg)](pair.jpg)

The first `o` and first `a` come from the [original comparison](../../rings/Zodiac.md). I marked the second of each on the photographs, then checked the other Libra passage. These four landmarks remain usable with either `oteos` or RF's `oteeos` on faint Libra. The table gives straight-line distances **from the opening loop** in original image pixels. The views rotate each chord to the horizontal with the same enlargement throughout.

| Passage | Opening angle | Second o | First a | Second a | Arc through second a |
|---|---:|---:|---:|---:|---:|
| Libra f72v1.1, faint `oteos.alar` | 290.9° | 89 | 174 | 233 | 11.4° |
| Scorpio f73r.5, `oteos.alar` | 291.6° | 90 | 170 | 237 | 14.1° |
| Libra f72v1.1, `oteos.alal` | 27.7° | 76 | 172 | 225 | 10.9° |

The first two have strikingly similar cumulative widths. Yet even the other Libra occurrence reaches its first `a` at **172 pixels**, after a shorter first group and wider space. The closing `r` of Scorpio has a much higher curl than the faint terminal stroke on Libra. Comparable writing size and normal spacing variation can account for much of the visual agreement. A shared exemplar or remembered sequence remains possible. Scan pixels alone cannot establish equal physical lengths on separate leaves.

The larger Libra radius gives the first passage a smaller angular span. Moving each estimated centre by −40, 0 or +40 pixels on each axis gives spans of 10.9–12.0° and 13.3–14.9° respectively. Those ranges address centre choice alone. Exact registration of each successive letter to a common angular template looks unlikely. A shared sector followed by free writing remains credible. The faint Libra rules move only a few pixels across its editorial cut. I see no Scorpio-like step there. The [separated Taurus reading and other Scorpio candidates](../../rings/SECTOR.md) remain reasons for caution about selecting a close pair.

## How to check

The best next close examination is of the fine tracks at **(689, 966) and (676, 950)** on Scorpio. Are they both drawn boundary lines, and is either visibly retraced? A higher-resolution independent capture could distinguish construction marks from local surface damage. Stroke sequence would require more evidence.

Run [joins.py](joins.py) with the [Yale TIFFs](../../SOURCES.md) and Python, Pillow, NumPy, SciPy and DejaVu Sans.

```sh
python joins.py TIFF_DIRECTORY > measurements.txt
```

Unrolled strips sample radii from the earlier centres, clockwise from the top. The guides and search intervals were placed after inspection. The [log](measurements.txt) records image coordinates and search limits. The track check looks for thin dark lines by comparing lightly smoothed green values to those four pixels above and below, clipping contrast at ±22 and averaging along the arc. Peaks in chosen intervals need visual confirmation. For the short strokes I took the median radius of dark pixels after excluding the first eight pixels above each inner rule to reduce contamination by the rule and star. Changing the green threshold from 155 to 145 or 165 changes the principal medians by at most one pixel. These describe selected pieces of ink, including any residual interference. They are approximate guides to the photograph, with no independent inference about the writer's baseline.
