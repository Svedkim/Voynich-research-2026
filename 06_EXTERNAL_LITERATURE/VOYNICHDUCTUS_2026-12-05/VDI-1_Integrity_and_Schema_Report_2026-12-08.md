# VoynichDuctus VDI-1 audit

8 December 2026 · External data acquisition · Senior v8.8.46

**Decision.** Archive and extraction integrity **PASS**. The release’s word, geometric glyph and neural placement totals **PASS**. Measurement validity is **PARTIAL**. The archived export supports reproducible counts, joins and the deterministic processing checks documented below. An independent test against Yale manuscript images requires page-specific registration and separately selected image regions. VDI-2 remains for author decision.

## Custody and scope

All four original ZIPs matched their byte lengths, Git blob SHA-1 at commit `a80246d078ccda8f0b43b7655e952b6c7b47f304`, and live Dropbox content hashes. Ordinary SHA-256 values appear below. All 229 members passed local-header, decompression and CRC checks. Each member’s exact part, path, size and SHA-256 matched the separately stored extraction, covering 2,146,942,047 uncompressed bytes. The path and file-type audit found zero unsafe names, collisions, symlinks or encrypted entries. [Pinned release directory](https://github.com/silveremartin-dev/VoynichDuctus/tree/a80246d078ccda8f0b43b7655e952b6c7b47f304/releases/dataset_zips)

| Part | ZIP bytes | Members | Ordinary SHA-256 |
|---|---:|---:|---|
| 01 | 93,101,569 | 32 | `f4749a191b2d72f817a248233d0e5f621b138a89144de3d5c670f781bba297fb` |
| 02 | 89,393,100 | 81 | `dd5e335daac6cf19dc55c4cbe06087e742e84291fbc8bd7d2e26e506d7b4d754` |
| 03 | 90,232,369 | 69 | `001406d82f4acf939759b65dcc572ec9c8a561209ac5ead92a7bbc1db0a985c8` |
| 04 | 80,722,763 | 47 | `b337728e038344ac91cdd27c758de115f1ecc1a3128d10a0b97678c23bbb004b` |

The operator streamed parts 01–03 once and reused the verified local part 04. Of the 229 extracted files, 228 were read in this execution. The earlier complete read of the gesteme catalogue was carried forward after reconfirming its path, file ID, size and server hash. The older part 04 ID ends in `BZVw` and the current ID in `BZbQ`. The cause remains unknown. The current bytes match the pinned archive.

## What the released records contain

| Quantity | Observed | Reconciliation |
|---|---:|---|
| Page JSONs | 225 | All page IDs match filenames. All pages declare the same engine, `forger_bezier_mm_v7_neural_ink_v4`. |
| Geometric line records | 5,769 | Includes defective rectangles. Training strips and inference crops use different units. |
| Word records | 37,601 | Difference from reported total **0**. |
| Geometric glyph records | 171,005 | Difference **0**. Every one of the 49 main geometric class frequencies also matches. |
| Neural sprite placements | 133,059 | Difference **0**. Both views of the same 55 sprite classes reproduce this total and each class frequency. |

All 225 pages’ four declared counts match their arrays. Page and geometric glyph IDs are globally unique. Word and line IDs are unique within each page and repeat across pages. All geometric page, word and line references resolve. **342 words have zero geometric glyph records.** These are inventory counts of algorithmic objects. [Upstream benchmark declarations](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/README.md#L353-L392)

## Resolution of the three preflight warnings

| Warning | Corpus census | Interpretation |
|---|---|---|
| Line-box height | **580 of 5,769** on 58 pages. 566 have reversed vertical endpoints and 14 have equal endpoints. | All endpoints are in the declared frame. On 219 standard pages, the Voynichese viewer’s source coordinates and the midpoint-clipping rule independently reproduce all 5,670 line boxes exactly. All 566 reversals and 13 flat boxes arise from positive-height source envelopes. On the six larger pages, fitted source-to-export transformations also reproduce all 99 line boxes, including the final flat box on f1r. These fits are not independent image registrations. |
| Glyph pixel dimensions | **15,115 of 171,005** disagree with final box extents. All are among the 15,179 `level_b_viterbi` glyphs. None of the 155,826 Level A glyphs disagrees. | The refiner changes the box and millimetre dimensions but retains earlier pixel dimensions. Using each page’s actual height divided by 225, all final box extents agree with the millimetre fields to export rounding. The nominal 225 mm is a source assumption. |
| Neural placements without a word | **4,717 of 133,059** have an explicit null word ID. All 128,342 non-null IDs resolve. | Replaying the padded-box assignment reproduces all 133,059 choices. There were 4,717 centres with no candidate, 111,988 with one and 16,354 with multiple candidates. In the last group the exporter takes the first eligible word in stored order. |

The scan also found four geometric glyph boxes and 36 neural centres beyond the right page edge. All four glyphs are Level B. Earlier pixel fields, polygons and assigned gesture sequences can accompany a later box. These channels require their own stage and frame. The exception ledger identifies each out-of-frame case. The source data were preserved. [Line construction](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/src/voynich_ductus/ingestion/glyph_segmenter.py#L1684-L1729) · [Level B updates](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/src/voynich_ductus/clustering/closed_loop_refiner.py#L550-L568)

### Neural line indices

Directly indexing the geometric line array with neural `line_idx` assigns a different parent line from the host word on **78,548 of 128,342** linked placements. The exporter enumerates a filtered and reordered crop list. Applying the selection rules yields 4,334 inference crops, 4,313 with at least one placement. All 133,059 placements have a valid crop index and reproduce the stored crop scale. The reconstructed crop parent agrees with the host word’s line for 115,844 linked placements. The remaining 12,498 have two different associations under the exporter’s own rules. The pinned training ZIP directory contains **3,950 strip PNG names from 216 distinct page prefixes**. Its contents listing identifies the packaged training strips. Actual model training history is outside this audit. [Inference selection and assignments](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/scripts/run_learnable_typewriter_stage3.py#L119-L205)

## Which labels can be used

**Class frequencies and page incidence have different answers.** The geometric catalogue’s 49 Quill frequencies match all 171,005 assignments. None of its 49 page lists exactly reproduces observed class incidence. They omit 5,464 observed class–page pairs and include 82 unobserved pairs. The separate 63-class geometric Euler view describes 9,867 induction-sample glyphs. The exported page glyphs contain no full-corpus Euler class assignment.

All 55 neural sprite frequencies match the placement arrays. Each sprite actually occurs on 102–224 pages. One catalogue view lists all 225 pages for every sprite and the parallel view lists none. Grouping the assigned placements by word and sorting by x reproduces all 37,601 word-level neural sequences. Compute incidence from the page arrays and keep geometric and neural `Gxx` identifiers separate. [Neural catalogue export](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/scripts/run_learnable_typewriter_stage3.py#L237-L302)

The standalone gesteme catalogue has 13 classes and 5,429 strokes. The exported geometric glyphs contain 239,828 stroke objects, including 140 `M14` labels on nine pages. Source code ranks gestures separately inside each page’s induction call. The five-page workbench word sequences total 5,429 elements, but none of their 13 class frequencies matches the standalone file. A shared `Mxx` spelling does not establish a common gesture across pages. Stroke and writing-order reconstructions are model outputs. [Full-codex call](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/scripts/run_full_codex_forger.py#L125-L145)

**EVA word labels have a traceable dependency.** All 225 pinned Voynichese annotation XMLs passed their Git blob checks. They contain 37,886 word occurrences. For every page and spelling, the XML contains at least as many occurrences as the export. This accounts for all 37,601 exported words. The complete word multisets are equal on 209 pages, and their sequences are identical on 181. This comparison cannot distinguish two occurrences of the same spelling on one page. The other 16 XML pages have 285 excess occurrences, including 65 on `f101r1` and 105 on `f101v2`. A separate replay using hashed snapshots of the unversioned Voynichese viewer coordinates and the pinned processing rules explains all 285 losses. Their source boxes are outside or at the edge of the 636 × 900 viewport. After scaling and clipping, they fail the four-pixel minimum. The replay recovers all 36,943 exported word IDs and EVA strings in order on the 219 standard pages. The six larger pages account for the other 658 words. All 171,005 glyph-level reference word strings equal their parent word. A pinned routine assigns glyph EVA labels by proportional left-to-right position within the transcribed word. An earlier crop routine also uses the token count. Agreement with EVA therefore supplies no independent validation of the inferred writing units. [Pinned word annotations](https://github.com/silveremartin-dev/VoynichDuctus/tree/a80246d078ccda8f0b43b7655e952b6c7b47f304/data/raw/annotations/voynichese) · [Glyph reassignment](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/src/voynich_ductus/embeddings/multimodel_pipeline.py#L77-L112) · [Word cropping](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/src/voynich_ductus/ingestion/glyph_segmenter.py#L1745-L1802)

The catalogue’s proposed geometric-class EVA equivalents also use votes from those glyph annotations. Their confidence scores therefore share the reference they are intended to describe. The audit establishes that dependency and does not reconstruct the training history or test the inferred glyph alphabet. [EVA voting in the corpus matcher](https://github.com/silveremartin-dev/VoynichDuctus/blob/a80246d078ccda8f0b43b7655e952b6c7b47f304/src/voynich_ductus/clustering/corpus_matcher.py#L567-L593)

## Coverage and registration

The 225 Ductus filenames and 227 ZL logical page headers have 223 literal matches. Text and manuscript sources support two further associations, `f101r1` with ZL `f101r` and `f101v2` with ZL `f101v`. The Rosettes’ `fRos` has 160 ZL loci and `f116v` has one mixed-script locus. Neither has a corresponding Ductus page or pinned word-annotation filename. The six neighbouring Ductus page names at f85–86 belong to the opposite face of the Rosettes sheet.

The documented routes connect the 225 represented logical units to 202 distinct Yale canvases across 52 physical sheets. The other 11 canvases comprise the Rosettes, f116v and nine binding, flyleaf or exterior views. The sheet count includes sheets represented on only part of their surface. The crosswalk retains conflicting labels, including Yale 1006236, captioned f90r in the manifest and linked to f90v2 by the quire guide. Yale has 213 canvases, including images that share folio panels or contain only part of a folio. The 219 standard Ductus pages are 1272 × 1800. Only f1r–f3v use the six larger frames. On the standard pages, doubling the annotation coordinates recovers the Ductus line frame before export clipping. For the six larger pages, the fitted transformations to the Ductus frame are nonunique. None of the 225 exported page records supplies an independently verified mapping from Ductus pixels into Yale pixels. The source-linked coordinates guide gives the formulas and what is still needed. [Yale IIIF manifest](https://collections.library.yale.edu/manifests/2002046)

## Audit records

The member manifest identifies both copies of every payload. The page census brings the counts, missing assignments, crop-index checks and warnings together by page. The crosswalk records the underlying sheet, ZL unit, proposed canvases, source disagreements and registration status. The evidence package also contains the complete field and class tables, dated source data, and replay scripts. [Archive and extraction manifest](https://www.dropbox.com/scl/fi/8p172ecpzwdhe0txdkb3z) · [Page census](https://www.dropbox.com/scl/fi/nda0fxvcfuqcu4weq3oio) · [Yale–ZL crosswalk](https://www.dropbox.com/scl/fi/gpkvy3at0hkjnpywua090)

## Author decision on VDI-2

**A bounded validation sample can be designed.** The crosswalk identifies 176 complete, singly depicted page sides on 50 physical sheets as a starting frame, including all six larger Ductus images. Select official Yale regions by physical sheet and layout before consulting the Ductus predictions. Use the simple frame for ordinary panels. Treat difficult foldouts, radial regions and areas with no detected object as separate sampling strata. Separate the 219 standard frames from the six larger frames. Record region identity and coordinate transforms, hold out independent landmarks for registration error, and only then score word boxes, segmentation and omissions against blinded annotation. Report deliberately selected failure cases separately from any probability sample. This design would test geometric accuracy and coverage without treating EVA agreement as a reference standard.

VDI-1 ends at author review. The navigation pointer, authority v1.4 and persisted activation receipt confirm the paused Senior v8.8.46 status. Junior’s image index was consulted read-only. No historical hypothesis test, VDI-2 image validation or corpus update was performed.

