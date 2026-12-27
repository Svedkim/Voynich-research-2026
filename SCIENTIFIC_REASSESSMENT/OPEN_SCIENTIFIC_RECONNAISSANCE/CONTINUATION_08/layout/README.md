# Which end of a label is closest?

**Z07, R06 and R07 · New photographic comparison.** Look at [the Light Aries strip](../../CONTINUATION_05/dividers/stars.jpg). Each outer label sits between two faces. Pick the nearest face **in angle** from the left edge of the lettering. Now repeat from the right edge. All ten nominal choices reverse. The same comparison on both Taurus panels gives a similar result, with two borderline labels. Clockwise is increasing angle from scan top. No assumption about reading direction or ownership enters this comparison.

| Outer figure labels, ZL .2–11 | Left edge nearer preceding face | Right edge nearer next face | Midpoint nearer preceding face | Midpoint nearer preceding figure's star |
|---|---:|---:|---:|---:|
| Light Aries f71r | 10/10 | 10/10 | 5/10 | 10/10 |
| Light Taurus f71v | 10/10 | 10/10 | 3/10 | 10/10 |
| Dark Taurus f72r1 | 10/10 | 10/10 | 5/10 | 10/10 |

The angle halfway between consecutive faces falls inside every nominal label span. This refers to the extent including any gaps. The mark nearest a midpoint can be blank parchment. On Light Aries .2 the first loop of `oteos.arar` lies about 6.5° before the halfway direction, the last ink about 10.7° beyond. Using the midpoint of the whole entry puts it 1.75° on the next face's side. The first loop therefore picks the opposite neighbour from the midpoint at these settings. Several other midpoint choices lie within one degree of a tie.

**The apparently perfect star result has a geometric rival.** Replace each measured label midpoint with the exact halfway direction between the flanking heads, ignoring the actual lettering and the stars when placing it. This too selects the preceding star 30 times. The star bisectors lie 7.58°–10.92° clockwise from those face bisectors. A system that simply centred labels between faces could therefore generate the apparent preference. This directly limits what we can conclude from the star count. It remains possible that the writer attended to stars.

**Spacing.** Light Aries .6 and .7 each occupy about 12° at these picks, though the interval from the earlier star to the following face grows from 19.6° to 32.7°. The two longest inscriptions .10 and .2 take 22.5° and 17.9°. Their star-to-face intervals are 33.6° and 26.5°. The intervals are reference distances. Neither identifies two hard limits at writing height. We cannot infer how much writing would fit or whether the drawing came first.

## Test and exposure

The Light Aries pattern emerged after seeing [all ten marked starts](../../CONTINUATION_05/dividers/stars.csv). I sent the prediction of reversal and midpoint proximity to the preceding star to the coordinator before unrolling and measuring the two Taurus bands. The reduced image of both panels, the prior research and the [earlier face and star locations](../../CONTINUATION_01/wheel/outer_points.csv) were already available. The work is exploratory. The same investigator hand-picked the endpoints knowing the prediction. All three panels belong to K1. Ten labels on one wheel share the same ten faces and stars. The result has no independent sheet replication.

**Sensitivity.** The last edge on f71v.7 clears the face bisector by just 0.59°, and f72r1.8 by 0.27°. Shifting the circle centre together for each panel over every integer offset from −40 to +40 pixels on each axis leaves just 0.11° in the first case and crosses to −0.38° in the second. Allow a further adverse 1.5° change in each signed comparison after that shift, equivalent for example to 1° at the reference and 0.5° at the ink. **28 of 30** spans still cross securely under these settings. All 30 midpoint-to-star choices persist. These are stress choices, without a calibrated error distribution. The 5/3/5 split is nominal only. The endpoints, eye heights, curved bodies and which extensions of ink count as part of a label warrant independent checking.

## Replay

Run `python check.py` and `python taurus.py` with Python 3. The two scripts replay the arithmetic from the manual picks and write [Aries](picks.csv) and [Taurus](taurus.csv). The latter uses a local [copy](outer_points.csv) of the earlier coordinates. The signed margins are distance in degrees to the angular bisector of adjacent landmarks. Positive values in the last three Taurus columns mean, respectively, that the left ink edge favours the preceding face, the right favours the next, and the midpoint favours the preceding star. The Aries file gives columns in the published strips at 12 columns/degree. Its last two columns use midpoint **minus** bisector. Starts refer to left ink unless explicitly identified as first loops. The loop and the left edge both give 10/10 on Aries.

- [Yale 1006202](https://collections.library.yale.edu/catalog/2002046?child_oid=1006202) SHA-256 `b1a84a9f0341a7c654efa5aba999a6535a051f9302fd0d927a8bb8ae54f5d937`. Use [the 05 projection](../../CONTINUATION_05/dividers/compare.py), centre (1280,1760), radii 1200 down to 841. Eye-level face centres and extreme lettering were picked on the published plate and checked on the TIFF projection with the cut shifted 200 columns. I corrected the wrapped .10 final edge on that view. Plate x starts at 72, with a 1440-column period per strip. Approximate radial heights enter the centre stress only.
- [Yale 1006203](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203) SHA-256 `c52444f1f8eead5b08080ec442979259542500cbb2ace7e2d75204111a7c360c`. Give the TIFF as argument to `python taurus.py` with NumPy, Pillow and SciPy to recreate both full strips. Centres (1430.26,1425.94) and (3231.35,1397.39), radii 990 down to 551. Positions are manually selected, leftmost to rightmost visible label ink, including the complete entry across any divisions. The ten intervals follow the earlier indexed faces. The nearest star comparison uses the stars held by these two faces.

## Limits on earlier claims

| IDs | Narrow disposition and outstanding issue |
|---|---|
| [Z02](../../CONTINUATION_01/joins/JOINS.md) | The selected gap in Leo precedes the chosen opening by about 45°. The Scorpio step follows by about 31°. They cannot both be a preceding seam. Scorpio's ruling shifts with the writing. Neither marks a secure pen start. |
| [Z03](../../CONTINUATION_01/angles/README.md) | Ground, face and star still move together near the Taurus pair. The present study concerns figure labels. It supplies no unique reference for the outer running pair. |
| [Z07](../../CONTINUATION_05/dividers/README.md) | Nearest face is demonstrably sensitive to the endpoint. Star proximity alone cannot discriminate the local rules tested here. The wording and intended attachment remain open. |
| [R06](../../CONTINUATION_07/objects/README.md) | A bare string loses the geometric evidence for these rival choices and for grouping around a stem. No change in sign value follows. |
| [R07](../../CONTINUATION_05/reader/README.md) | Reinspection of [the plant labels](../../CONTINUATION_05/reader/labels.jpg) supplies no independent connector for .4. The angular reversal demonstrates why a proximity rule needs an explicit anchor. It cannot adjudicate this separate horizontal comparison. |

No new identifying trace emerged from the existing [P04 junction record](../../CONTINUATION_03/roots/README.md) or [S07 reverse registration](../../contact/CONTACT.md). For [T10](../../CONTINUATION_05/contexts/README.md), direct review of f28v.5–6 in the native pack confirms that GC has `1ham` versus `1,ham` and IT splits the paragraph. No fresh connecting mark or second corresponding object is supplied by those transcription variants. Keep all three questions open. These are record checks, without fresh pigment or fold evidence.
