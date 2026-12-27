# Light Aries • The opening of a label and the choice of its wording

**The strongest control for the label at 302° is on the same page.** Check the two adjacent labels. Their first signs fall about 1.7° and 1.9° clockwise from their respective stars. The `oteos` in between falls 1.8° after its star. Its placement is ordinary for this ring.

[![All ten outer figure labels and the corresponding stars](stars.jpg)](stars.jpg)

All ten outer figure labels on [Light Aries](https://collections.library.yale.edu/catalog/2002046?child_oid=1006202) begin within about 5° of their associated star centres. Nine openings are slightly clockwise. One, f71r.6, falls just counterclockwise. The positions follow the ZL order. I identified each star by its connection to a raised hand and took the label in the interval towards the next figure, using both the photograph and the transcription. This is a descriptive check. The text was visible and figure associations partly depend on proximity.

The result separates two questions. Given that `oteos.arar` occupies **this** figure's label space, the star and the available gap already account for the rough position of the first loop. Why this wording occurs beside this particular figure is still open. Only one exact label instance is available, so its content cannot be tracked as a star moves between panels.

## Two patterned boxes and a stripe

[![Light Aries dividers and first groups compared with Libra](boxes.jpg)](boxes.jpg)

The outer box borders the raised star. The next box sits against the blue-striped tub of the same figure. The face is near 290°, the star near 300°. The clockwise edges of the boxes and the first loops following them shift almost equally, by −6.9° and −7.1° respectively. Each box is followed by a different group. On [Libra](https://collections.library.yale.edu/catalog/2002046?child_oid=1006205) a thinner cross-line gives a more distant comparison.

| Running text | Clockwise edge or stripe | Next group in ZL | First loop | Offset |
|---|---:|---|---:|---:|
| Light Aries f71r.1 | 301.4° | `olkeeody` | 304.4° | +3.0° |
| Light Aries f71r.12 | 294.5° | `oteody` | 297.3° | +2.8° |
| Libra f72v1.22 | 251.1° | `otar,ar` | 254.7° | +3.5° |

The ZL notes explicitly identify the two Aries markers, and describe using the Libra stripe in preference to another proposed start. This comparison therefore illustrates local spacing. Editorial cuts cannot independently establish the order of inscription. The three observations do not establish a 3° convention. The Libra stripe is faint, the structures differ, and the opening loops themselves take space. RF prints `otar.ar` and IT `otariir` on Libra.

**A tempting alignment fails a sensitivity check.** The second group after the middle box, `oteos` at 312.0°, is almost on the same ray as the innermost ZL opening `oteeol` at 312.2°. That inner opening follows a gap without a comparable patterned box. Moving the common centre by up to 40 pixels per axis changes the apparent difference from −5.8° to +6.4°. Conversely, the two exact `oteos` starts on Aries, the label and the middle inscription, remain 9.1°–11.2° apart. They are distinct in bearing despite the broad resemblance of their locations.

## Replay

Run `python compare.py TIFF_DIRECTORY` here with Python, NumPy, Pillow, SciPy and DejaVu Sans. Use Yale MS 408 images named `1006202.tif` and `1006205.tif`. The script prints their hashes. [Picks](picks.csv) use full-image x right and y down from top left, box edge midpoints, approximate face and star centres, and initial loop centres. [Changes](changes.csv) use the IDs in that table, destination minus source. Bearings run clockwise from scan top with the panel centres from Continuation 04. The sensitivity grid uses integer displacements from −40 to +40 in both axes jointly on each panel. This is an illustration of reference dependence, without a calibrated error model.

[All ten labels](stars.csv) use a separate manual reading from the three equal-angle strips at 12 columns per degree, restricted to radii 841–1200 pixels. Use the centre of the first loop or the first small curve for `cheary`. The small difference from the native `oteos` estimate reflects picking and rounding. Coordinates are observational inputs. Crops and angles are reproducible. The selected examples and the measurements do not assign meanings to signs.
