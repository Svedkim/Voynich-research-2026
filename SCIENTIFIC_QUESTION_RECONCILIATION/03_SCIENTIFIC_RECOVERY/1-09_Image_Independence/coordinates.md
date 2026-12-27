# r9 · What the Ductus coordinates can measure

**VDI-1 integrity passed. Measurement validity remains partial.** A correct implementation can reproduce a defective rectangle exactly. No image pixels entered the original coordinate replay. No Ductus page has an independently verified pixel transform to an official Yale master in these records.

| Question | What the evidence establishes |
|---|---|
| Can the export be reproduced? | The saved annotation arrays and producer rules reproduce all 5,670 standard-frame line boxes. Fits to the released rectangles reproduce 99 additional boxes. |
| Are the coordinates internally consistent? | Many fields obey their own transformation rules. Some fields come from different stages. In particular, 580 line rectangles have nonpositive height. |
| Are these the right photographic regions? | Page names and canvas routes narrow the search. Independent landmarks, orientation, crop and residuals remain missing. |
| Do the fields measure physical ink or available space? | Physical scale, mask fidelity, omissions and the proposed physical quantity require separate evidence. No VDI-2 assessment ran. |

## From words to lines

The Voynichese viewer supplies a dictionary index and left, top, width and height per word in a 636 × 900 frame. Its unversioned arrays were preserved by VDI-1. The pinned XMLs have their own frames. Use the recorded frame for each source.

A new group starts if the next left coordinate decreases by more than 35 viewer pixels or the top increases by more than 25. Grouping precedes scaling. The exporter uses left-edge order within a group and computes a rectangular envelope. If the preceding bottom exceeds the next top, it moves both edges to their rounded midpoint. This assumes downward progression even for spatially separate or circular text. On f67v2 the bottom of L01 was 1,356 and L02 began at 66. The midpoint of 711 falls **above** L01's top of 1,290. On f1r two cuts coincide at 436.

| Source to release frame | Pages | Lines reproduced | Reversed / flat | Unchanged from pre-clipping envelope | Word records, input → retained |
|---|---:|---:|---:|---:|---:|
| Fixed twofold scaling with rounded, clamped edges to 1272 × 1800 | 219 | 5,670 | 566 / 13 | 574 | 37,228 → 36,943 |
| Similarities fitted separately on f1r–f3v | 6 | 99 | 0 / 1 | 0 | 658 → 658 |

All 5,769 pre-clipping envelopes had positive extents. The 580 defective outputs span 58 pages. **Swapping endpoints fabricates a different area.** Positive height alone also misses truncation. Use the original endpoints for audit, or reconstruct the pre-clipping envelope for a question about annotation geometry.

The word filter requires both clamped extents to reach four pixels. Of 285 rejected boxes, 276 failed width alone, seven height alone and two both. All lie at or beyond a viewport edge. The ordering and filtering account for all 37,601 retained word IDs and labels. A missing export record cannot by itself demonstrate missing manuscript text.

The large-frame fits use `x′ = ax − by + tx` and `y′ = bx + ay + ty`. Transform four corners, round outward, clamp and clip. Integer outputs admit multiple solutions. The word comparison used the line fit and replayed word overlap arbitration. It yielded **561/658 exact rectangles**, all 2,632 endpoints within one release pixel. The held-out word fields share the annotations used to fit the lines. This checks internal geometry only.

## Coordinate and field-validity table

| Object | Direct use within the pinned export | Reconstruction or exclusion |
|---|---|---|
| Identity | Page ID and geometric glyph ID are globally unique here. Qualify word and line IDs by page. Identify a placement by page and array ordinal. | Preserve version and object namespace. Ordinals and repeated class labels do not identify the same historical sign. |
| Boxes | Read `bbox` as [top, left, bottom, right] in release pixels, normally with exclusive end edges. Word boxes are positive and in frame. | Check bounds and extents first. Four Level B glyph boxes exceed the right edge. Line boxes are unsafe as direct ink heights, line gaps or remaining space. |
| Glyph `word_bbox` | Processing crop. The original audit reproduced all 171,005. | Start with the word box padded up to 3 px on each side, clipped to the image. Limit edges against neighboring words in stored order. Every glyph crop differs from the parent word rectangle. Neighbors change 34,040 of 37,259 occupied word crops. |
| Glyph dimensions | Level A pixel sizes agree on 155,826/155,826 glyphs. Final box extents support release-frame measurements. | Level B Viterbi resegmentation copies earlier records and replaces boxes and millimetre sizes. Earlier pixel and decimillimetre fields disagree on 15,115 of 15,179. Recompute width and height from final edges for all Level B, including the 64 coincidental matches. |
| Polygons and holes | [x, y] contour estimates after mask processing, dilation and simplification. | Level B can inherit earlier outlines. Of 15,179, 14,513 extend outside the final box, up to 109 px. Avoid pairing earlier contours with later boxes as exact ink. |
| Strokes | Use page, glyph, representation and `order_index`. For primary [y, x, width] samples, add final top and left to obtain page centres. Agreement within 0.011 px on 239,828 strokes. | Primary stroke IDs repeat inside 2,043 glyphs. Euler arrays are alternative models. Array order, widths and paths do not establish historical writing order, pressure or movement. |
| Metric fields | Nominal scale `P = release height / 225` pixels/mm. The millimetre fields agree with box extents divided by P within rounding. | Only standard frames give P = 8. The assumed 225 mm height lacks physical calibration for these crops. Neural strip scale uses a different assumption. |
| Neural placement | `line_idx` identifies an inference crop. A non-null `word_id` identifies a page-local host under the ordered rule below. | Keep crop and host associations separately. Check 36 centres beyond the right edge before indexing. The model permits offsets outside a strip and has no final page clamp. Fifteen of these centres have a resolved host. |

## Two distinct neural associations

1. **Strip index.** VDI-1 retained geometric lines of height from floor(1.5P) through floor(9.5P) and width at least floor(4P). Pad vertically by 4 px and horizontally by 6 px, bounded by the image. Of 5,769 lines, 4,343 passed the first filter. Process in decreasing padded width. Suppress a candidate if a previously kept crop covers at least 70% of the candidate's area. Nine were removed. Sort survivors by top then left. No page required the word-group fallback.
2. **Placement.** Index the resulting page-local list from zero. There are 4,334 strips, 4,313 occupied. Keep the 21 empty strips in the index. A strip of width W, height H and origin (x₀, y₀) is resized to height 64 and padded to a multiple of 16 in width. Use **unpadded** resized width R to map model centres to (x₀ + uW/R, y₀ + vH/64), rounded to 0.1 px. All 133,059 indices fit and the archived scale check reproduced `round(H/4.6, 3)`. The 3,950 packaged training strip names belong to a different population.
3. **Host word.** In stored word order, take the first rectangle satisfying left − 6 ≤ x ≤ right + 6 and top − 6 ≤ y ≤ bottom + 6. The audit reproduced all assignments. Exactly 111,988 centres had one candidate, 16,354 had several and 4,717 had none, yielding explicit nulls. All 128,342 non-null IDs resolve. Sort assigned centres by x for a word's neural sequence.
4. **Comparison.** Directly indexing the geometric line array disagrees with the host's line on 78,548/128,342 linked placements. Reconstructing crop parents gives 115,844 agreements and **12,498 disagreements**. These two channels can legitimately select different lines even with exact software replay. Neither disagreement count estimates photographic error.

## Page identity and selection

The 225 logical units resolve to 202 guide-linked canvases across 52 sheets in a 213-canvas Yale manifest. There are 223 literal ZL matches and two supported aliases, f101r1 and f101v2 with f101r and f101v. The latter route spans two canvases. fRos and f116v have no corresponding Ductus page name. Preserve panel and caption disagreements, including Yale 1006236. The quire guide and ZL share editorial provenance.

**Retrospective table join.** The 176 simple page sides on 50 sheets have literal ZL matches, one complete single-component view, one ZL page on it and consistent side-level records. They include all six large frames. They coincide exactly with the 176 successful pinned caption lookups by page and canvas. Even this prospective frame contains **133 nonpositive boxes among 3,996 line records on 29 sides**. This is a count of coordinate defects, not a photographic error estimate.

Two examples connect this limitation to the other products. The simple f57v side includes 17 reversed lines out of 51 and eight null hosts among 43 placements. The logical panel f102v1 has two side candidates, 1006252 and 1006253. Its narrower guide attribution cannot co-register a Ductus word and an atlas object.

The other 49 names miss that lookup. The code allows cache reuse, fallback to image 1006076, feature-based registration and scale/offset alternatives. The path taken per page is unknown. The export lacks source hash, panel crop, orientation, matrix and registration residuals. Candidate mapping by aspect ratio cannot settle identity. Even f2r and f3r have identical dimensions at both resolutions. Physical comparison would need an independently identified raster and panel, a transform estimated from independent landmarks with separate residual checks, and a reference for the specific physical quantity.

## Evidence and bounded reproduction

Use the two VDI-1 reports of 8 December 2026 and their saved census, crosswalk and evidence ZIP. In `vdi1_audit/work/`, see `coordinate_source_pages.csv`, `neural_line_pages.csv`, `schema_geometry_replay_by_page.csv`, `schema_diagnostics.csv`, `schema_field_guide.md`, `coverage_notes.md` and `neural_line_audit.py`. The original rule trace also uses `vdi1_audit/scripts/audit_coordinate_sources.py` and `check_schema_geometry.py`.

[check_coordinates.py](check_coordinates.py) only sums and joins saved results. Run `python3 check_coordinates.py census.csv cross.csv replay.zip`. No original dataset archive, registration fit, image inspection or inference run is required.
