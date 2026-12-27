# What travelled between Dark Taurus and Gemini?

The same two complete label readings recur on neighbouring panels of f72r. **One moves almost halfway around the page. The other changes both angle and ring.** In Gemini they sit beside two figures with unusually far outstretched arms. Neither pose is repeated with its label in Dark Taurus. The poses caught our attention after the labels were known.

[![Four native-scale details from Yale image 1006203](labels.jpg)](labels.jpg)

## Geometry and the neighbouring labels

| Label and locus | Ring of figures | First loop | Star centre | Approximate span of label | Labels immediately before and after |
|---|---|---:|---:|---:|---|
| `otaraldy` f72r1.8 | Dark Taurus, outer | 121.5° | 122.4° | 121.5°–134.0° | `char.alif` / `otaiin.otain` |
| `otaraldy` f72r2.7 | Gemini, outer complete | 306.2° | 312.3° | 306.2°–319.2° | `otolam` / `okalar` |
| `okeey.ary` f72r1.16 | Dark Taurus, inner | 159.9° | 151.3° | 159.9°–182.8° | `otchdal` / `otainy` |
| `okeey.ary` f72r2.12 | Gemini, outer complete | 62.8° | 68.7° | 62.8°–77.4° | `okal` / `oteeary` |

ZL, both RF files and IT retain these two readings. GC has `ohC9.ay9` twice and `okayae89` versus `okay,ae89`. The latter requires joining an uncertain division. Neighbours use ZL and wrap within the same figure ring. Neither recurring label carries its neighbours along. The first loop of f72r2.7 falls close to the old 306° sector edge. Its counterpart on Taurus lies far away. The panels share a foldout.

All four labels lie inward of a raised star, clockwise of the associated face. This arrangement is common in the ring. Gemini's stars project near the centres of the selected inscriptions. On Taurus the star sits near the beginning of one and before the other. A common exact offset is poorly supported. The gold-toned star centres are also present elsewhere. These features do not independently identify the same particular figure across panels.

## What a sequential list loses

[![Whole circle in overlapping arcs](order.jpg)](order.jpg)

The Gemini band contains **16 figures and 15 ZL label records**. The ZL editor explicitly flags an unlabelled figure after f72r2.19. The scan shows a figure there with a star but no clear label below it. Earlier in the same band, near 124°, the figure by f72r2.14 has a label to its right but no clearly visible raised star. Discolouration limits negative claims. Counting stars as a substitute for figures could silently shift the intervening assignments.

Reading only the ordered labels gives no instruction to skip a figure here. Retaining the editor's comment does. The image supports the association by repeated placement beneath the raised star, with a visible arm leading back to the figure. No distinct stroke links each inscription to its intended subject. A reader must still decide whether the text concerns the person, the star, or some other element. Even the same label occurs twice nearby, at .9 and .11 (`okal`). Nothing here shows a change of linguistic value with position.

## An unexpected similarity within Gemini

[![All sixteen Gemini figures in local orientations with the comparison points marked](figures.jpg)](figures.jpg)

With the ring rotated locally upright, the two Gemini figures beside the shared labels reach out to the left. The tangential distance from mid-face to the hand on that side is about **134 and 124 scan pixels**, versus **13–81** for the other fourteen. Changing the panel centre by −40, 0 or +40 pixels in each coordinate retains the two highest ranks. The same contrast is visible on the continuous strip. These figures also lean and gesture into the preceding space. This distance measures pose and lean together. It does not estimate anatomical arm length.

Dark Taurus supplies a counterexample to carrying this association across panels. Beside `otaraldy` the hand returns to the hip. Beside `okeey.ary` the figure stands in a vessel with the arm directed down. On Gemini both shared labels are comparatively long, and spacing, available room and posture could interact. Only one band was checked for this particular contrast. Selection after inspection, manual landmarks, the uncertain label association and the many possible features prevent a probability claim. For a further test, assign figures and measure poses on new panels before revealing label repetitions.

## Replay

Run `python compare.py TIFF_DIRECTORY PACK` here with Python, Pillow, NumPy, SciPy and DejaVu Sans. The script verifies the original [Yale 1006203 TIFF](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203) named 1006203.tif and the v1 pack. [Readings](readings.csv) cover every Lz record on both panels. [Geometry](geometry.csv) uses the [prior centres](../../CONTINUATION_04/outer.py) and manual points in rotated views. Bearings run clockwise from scan top. Span endpoints use the first loop centre and estimated right extremity, with tenths for replay only. [Figure measurements](figures.csv) project the face-minus-hand displacement onto the clockwise tangent at the face. The two plates use separate picks with minor differences. The continuous strip changes horizontal scale with radius. Scripts reproduce the chosen points and transformations. No independent reader test or historical label assignment is claimed.
