# S06 · A line ending crossed with an overhang

**Two additional line endings separate the raised mark from the position of the writing.** The [earlier comparison](../../marks/marks.md) found six isolated herbal groups read broadly as `qod`. Only the two at the ends of lines carried an additional raised shape. Extending exactly that lookup beyond the herbal material adds two endings, both without a comparable visible shape. In one of them a stroke from above reaches the final sign, just as it does in the marked f50v example.

![Four qod endings at native scale. The right column has a descending stroke from above.](endings.jpg)

| At the end of a row | Clear area above the group | A stroke descends to the last sign |
|---|---|---|
| Additional raised shape visible | f22v.1 · arch above the oval · C3 | f50v.8 · dark comma to the left of the contact · G2 |
| No comparable shape visible | f104r.5 · following `opchdy` · T2 | f111r.29 · following `qoteedy`, below `alam` · T6 |

**Look at the two right-hand examples.** Both upper lines end in the same two transcribed characters, `am`, above the same three base characters `qod`. In ZL the upper endings are `dairam` at f50v.7 and `alam` at f111r.28. RF has a comma inside the latter group and IT gives `daisam` at the first site. The final two characters persist, with `ap` in GC. This shared local context emerged after inspecting the cases. At f111r the bottom of the preceding line's final `m` meets the upper loop of the `d` in the photograph. At f50v the dark comma occupies a separate location to the left of the meeting point. On both scans the descending and lower ink regions connect at green channel cutoffs 135, 145 and 155 and separate at 125. This is a check on visible proximity only. It cannot recover the sequence of strokes. On the left f22v is the first line and f104r follows a short paragraph close. Neither has writing immediately above the group.

## What can close

- **New constraint.** Being a final `qod` is insufficient to require an extra visible mark. Even restricting the claim to final examples with a stroke descending to the `d` leaves f111r.29 as a counterexample. The four examples also defeat a rule assigning the visible shape from overhang alone.
- **Inherited constraint.** The previous line cannot be necessary for both herbal marks. f22v has no such line. The old comparison at f24r.14 had already supplied an internal near contact without the extra shape.
- **Still open.** The two marked forms look different. The native ZL note `qo'd<!corr?>` at f50v.8 explicitly raises the possibility of correction. The broad lookup removes this annotation. A comparison of marks is conditional on the broad transcription. They could be different sign components, flourishes or corrections. The two new cases come from the starred section and share hand classification 3. The herbal examples belong to hands 1 and 2. There is no separation here of hand, text type or section. This four-case arrangement gives no estimate of a general tendency. In particular, a specifically herbal convention remains possible.

## Search and photographic audit

This is a retrospective scope extension. I knew the herbal contrast, checked the readings before opening the two additional photographs and used no concealed reader. Among 4,119 ZL paragraph-type records the lookup gives eight occurrences on eight sheets. The four nonfinal examples are f24r.14, f25r.2, f34r.9 and f51v.3. I checked their [archived Yale details](../../marks/marks.md) as well. Treating the stem at f34r as internal to a longer form removes one nonfinal example only.

The four endings persist with commas split or joined in ZL, both RF files and IT. Splitting RF adds two nonfinal examples. Expanded RF distinguishes `q'od` from `qo'd` on the two herbal pages. GC has `@186;8` and `4@196;8` respectively, then `4o8` in both later cases. GC was checked at those sites only. These editorial differences limit claims of sign identity. Reduced readings preserve the base sequence while discarding the contrast under examination.

[Full textual output](census.txt) · [Replay script](check.py) · [Yale MS 408](https://collections.library.yale.edu/catalog/2002046)

Run `python check.py PACK` on the native v1 text pack. The script checks the source hash, takes the first bracket reading, removes comments and braces, preserves drawing breaks as delimiters and ignores apostrophes for matching. With a directory of original project Yale ZIPs as second argument, run in a fresh folder with Pillow, NumPy and SciPy. It extracts the four details, prints TIFF hashes and rebuilds the plate. The ZIPs must contain the TIFFs ending in 1006117, 1006173, 1006256 and 1006266. For this run the f50v detail came from the [earlier unenhanced PNG](../../marks/details/f50v_8.png), saved as `1006173.png`. The other three were extracted directly from Yale TIFFs. The coordinator then reproduced the same plate byte for byte using all four original TIFFs and repeated the connectivity check. In the script, crop coordinates start at the top left, omit the upper bounds and retain native scale. The connection check uses eight-neighbour components intersecting both selected rectangles in each right-hand tile before JPEG encoding. The rectangles were chosen after looking at the writing.

## Related quire 3 checks

[S03 and S08](../../CONTINUATION_02/terminals/UPPER.md) concern a different operation. An extension need not stop at the previous endpoint. The inherited +12 and +10 pixel overruns directly exclude a strict rule at the measured endpoints. For [f18v.2 and f21r.9](../../CONTINUATION_02/terminals/README.md), the parchment and previous row point in different directions. The latter leaves less room on the side with the wider bare margin. The preceding row is written extent, and the two curls differ in dimensions. The cause of the ending choice remains open.

[S05](../../CONTINUATION_05/petal/README.md) constrains a third claim. The narrowest donor fails where two wider shapes clear the modeled petal. Retaining the disputed stroke blocks every donor. Width alone fails to order feasibility under the first reconstruction, while the attribution of the stroke decides whether any donor passes. Neither this result nor the apparent contacts above establishes ink chronology.
