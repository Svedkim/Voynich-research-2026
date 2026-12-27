# A pair of written groups at three kinds of stopping place

**Turn from f22v to the facing f23r.** At f22v.8 the writer reaches `daiin.dam` and stops. At f23r.2 the same pair is followed by `okchol.dain,g` with no intervening drawing. A third case on f11v.2 stops at a stalk and has more writing on the far side. The loop above the body and the long curved descent of the last sign are recognizable in all three positions. Its use inside an uninterrupted stretch limits a purely physical explanation for this shape.

![Three occurrences of daiin.dam followed by two instances of dam on one line](crossing.jpg)

The first and third strips belong to **different sheets** of quire 3, C3 and C2. All five supplied renderings retain the pair at these three sites in their own alphabets, including GC `8am.8ap`. The match stops at its edges. The preceding groups differ, and the recorded divisions say little about what a historical reader understood. The photographs show the same general contour with differences in loop aperture and slant. They do not identify a reading, a copying direction or a single pen.

There are seven ZL prose rows containing the exact pair with a dot inside and a dot, comma, drawing or row boundary on each outer side. Five terminate there (f22v.8, f32r.8, f34r.12, f89r1.17, f105r.24), one meets the stalk and one continues in open space. This particular pair was chosen after inspecting quire 3. The other four line ends are transcription checks only. Expanded RF distinguishes signs in the f34r and f89r1 examples.

**On f23v.8 both sides of the same flower end in `dam` in ZL.** The first shows a dark wedge with a nearly horizontal connection into a descending stroke at the blue petal. The open upper loop seen on the right is hard to distinguish at the petal. RF records uncertainty about the separation before the second `dam` and GC runs it together with the preceding material. The two photographic outlines differ despite agreement on the reduced letters. A collision, a deliberate adjustment, occlusion by pigment or ordinary variation could contribute. Overlap does not date the strokes.

## How far does this habit extend into the row?

Among the first seven quires, **the contrast on f2/f7 versus f3/f6 survives even if we look away from line ends**. On f3r alone, compare `cham` at the end of row 2 with the same group before `cho` on row 4 and before `cthol` on row 5. All three have a small raised head and a descent. On f2v.5 the single candidate on sheet A2 lies against a broad leaf. The upper stroke is difficult to separate from the green edge. ZL and RF give final `m` before the drawing, IT gives `y`.

![Disputed sign on f2v and repeated cham on f3r](adjacent.jpg)

| Sheet | Folios | ZL P0 rows | End in m | End in g | Contain m followed immediately by a dot | Contain m or g before a further dot within a run |
|---|---|---:|---:|---:|---:|---:|
| A2 | 2, 7 | 40 | 0 | 0 | 0 | 0 |
| A3 | 3, 6 | 69 | 16 | 2 | 24 | 24 |
| C1 | 17, 24 | 70 | 12 | 1 | 15 | 16 |
| C2 | 18, 23 | 46 | 6 | 11 | 5 | 7 |
| C3 | 19, 22 | 54 | 7 | 0 | 0 | 0 |
| C4 | 20, 21 | 44 | 0 | 0 | 0 | 0 |

Columns overlap. A run stops at a drawing interruption or row end. Dots mark transcribed divisions. A3 has final `m` on every page, with counts 6, 3, 4 and 3. RF and IT also record sixteen in total, with some differences in placement. All six sheets here share the broad Hand 1 / Currier A metadata. The A2/A3 example was selected from the [full comparison](sheets.tsv), so it cannot provide a prospective estimate of how often such contrasts arise.

On C3 **all seven** rows with an unambiguous literal `m` or `g` end in `m`, with none before a further dot in the same uninterrupted run. On A3, twenty-four rows contain `m.` inside continuing writing. The distribution of these forms within a line deserves separate attention from their frequency at its end. A practice confined to filling the last few pixels would struggle to explain the interior examples. A preference for particular written groups, differences in subject matter, repeated source material, and local ways of forming or classifying signs all remain possible. The sheets differ in row length and number of opportunities. No distinct scribe or working sequence follows from this comparison.

## Replay

Run `python survey.py PACK` with the original v1 transliteration pack. The first seven quires cover ordinary folios through f56, including the surviving part of B4. Sheet codes concatenate ZL Q and B. [Readings](readings.tsv) retain alternatives and drawing marks with other angle tags removed. Counts mask bracket alternatives, so rows containing either code anywhere on C1 and C2 are one lower each than in a literal search inside brackets (f17v.10 and f23v.4). End counts are unaffected. GC uses a different alphabet and is shown only in the readings. The RF versions are related.

Run `python plate.py ZIP_DIRECTORY > tiffs.txt` with Python, Pillow, DejaVu Sans and the original Yale ZIP parts 01–03. [Hashes and Yale image IDs](tiffs.txt) identify the six source photographs from [Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046). Crop coordinates use the original upper left. The plates are re-encoded display crops. No changes in ink color are inferred from the exposures.

## How much room was there to see the contrast?

A [stricter check](interiors.tsv) requires a literal `m` or `g` immediately before a dot followed by a wholly lowercase group ending at another dot, drawing or line end. It still finds **22 A3 rows and zero A2 rows**, and 15, 7, 0 and 0 rows on C1 through C4. A2 contains 201 dots and 39 drawing interruptions, A3 contains 298 dots and 13 interruptions. C2 and C4 have 264 and 268 dots but 19 and 2 interruptions. Even sheets with similar counts of divisions can present quite different layouts. The alternatives also differ. On C4, 36 of 44 rows end in `y` or `n` against 14 of 46 on C2. These figures do not establish a substitution. Run [interiors.py](interiors.py) with the pack path and redirect stdout to interiors.tsv. The dot and interruption columns count events. The sign columns count rows.
