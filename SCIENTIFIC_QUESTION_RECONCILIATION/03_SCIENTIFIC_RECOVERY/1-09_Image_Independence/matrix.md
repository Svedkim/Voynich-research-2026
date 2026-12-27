# Measurement provenance by task

A user of these data needs to know who picked the region, who decided its boundaries and where the reference entered. The source keys below resolve to exact versions in the [manifest](sources.md). Where the underlying raster lacks an immutable identifier, the date identifies the archived study only.

## Reuse of existing software products

**D** is VoynichDuctus `a80246d` as audited by VDI-1. Its coordinate archives name relative JPGs. Two separate reference archive directories list 225 JPGs and 225 processed ink PNGs. The earlier audit checked directory records only for these companion images. The actual cached image, transformation and processing route per page are unresolved. **T** is the earlier `743d8a7` assessment. **O** is the OCR atlas `b90bd51`. These sources do not share a verified pixel frame.

| Product and input | Selection or inherited information | Added observation and validation | Use and limit |
|---|---|---|---|
| D · Viewer words, lines and crosswalk | Voynichese dictionary and coordinates. Grouping, scaling, clipping and lookup by name. | The replay used no image pixels. It accounts for ordered words and all line boxes, including fitted pages. | Trace sources and nominate regions. Reconstruct envelopes before geometry work. No pixel registration, sign accuracy or calibrated mm. |
| D · Geometric glyphs on processed scans | Word masks. EVA count can affect cropping and initial segmentation. Rebuild starts over inside word regions. Positional labels inform names. | Shape, topology, curvature, apparent contact and density can vary within fixed spellings. Saved class frequencies reconcile. | Compare candidate shapes within version and stage. Rebuild incidence. Stale fields and copied labels preclude automatic physical or sign interpretation. |
| D · Stroke and gesture arrays | Fitted glyphs, quill and curve assumptions, page-level ranks. | Local-to-page point arithmetic checks out. Alternative stroke paths and class populations differ. | Inspect proposed paths. No unique motion, pressure, lift, common M-number identity or function. |
| D · Neural placements | Line crops from annotated words. Host chosen by padded box order. Checkpoint exposure unresolved. | Sprite selection and offset have visual input. Replayed host rule includes 4,717 nulls. | Describe placement or host separately. Cannot equate sprites to geometric IDs or use host agreement as an independent word test. |
| T · 32 masks on processed JPEG strips | XML rectangles, row filtering and fixed inventory, blank target text. Line split permits page overlap. | Examples show shape reuse and lost detail. No held-out character denominator. | Compare reconstructions. No 32-sign inventory inference, f57v test or transfer of training claims to D. |
| T · f57v XML and IT2a-n | Existing word boxes and transcription fields. | Removing 15 unknown fields aligns 54 labels. This comparison adds no new ink observation. | Locate competing readings. Cannot infer absence of ink, missing characters or historical position count. |
| O · Paths on archive.org Yale JPEGs | Initial tracing, ink fitting, reviewer and other map input, later ZL corrections. | Scan coordinates and paths identify candidate rows and objects. Local discrepancies can be inspected. | Navigate within that scan. A correct link need not give correct letters, physical gap or a transform to another scan. |
| O · Reader and row score | Image predictions plus reference-assisted direction and passage assignment. Spaces removed. | Published status counters reconciled. One saved arc score reproduced. | Prioritize disagreement review. Cannot estimate independent sign, spacing or unseen-sheet accuracy. |

Detailed [producer trace](pipeline.md), [field table](coordinates.md), [catalogue comparison](templates.md) and [OCR examples](ocr.md).

## Project and comparison records

All dates below are in 2026. Exact files and corpus entries are indexed in [sources](sources.md). The [photographic study notes](graphical.md) give denominators, decisions and masking qualifications.

| Source and image input | How selection or alignment entered | Recorded observation and check | Justified use and ceiling |
|---|---|---|---|
| A–L archive · 12 Dec | Study register supplies Yale identities. | Exact repository files and headers verified, including three mislabeled JPEGs. | Reuse these study rasters. No independent match to every master or guarantee of fine detail. |
| 00 source archive and Stage 5A · 12 Dec, A–B and G–L | Earlier visual categories and sample fixed before reading comparison. Locations supplied. Native and converted strings aligned later. | 74/84 high-confidence coarse matches plus one tentative. Five GC changes in other intervals. | Audit representation and local coverage. No blind localization or universal loss rate. |
| BGT-1 v0.3 · 12 Dec, native Yale rows | ZL sampling and locator context. Separate instructed readers. | Calibration gaps measured. Precision gate failed. | Use failure to bound measurement capability. No candidate or sham result and no separation threshold. |
| 3-01 · 13 Dec, Yale colour crops | Preselected contour family. Photo calls before ZL/RF join. | Local contacts and groupings. Both criteria unmet. | Describe selected connections. Contact cannot determine a character cut, pen lift or equivalence. |
| 3-02 · 13 Dec, Yale MS 408 | Drawing markers select occupied corridors. Text flanks, imperfect masking and eligibility affect linkage. | Visible horizontal chords normalized by body height. Two usable pairs. | Describe observed geometry and first resumptions. No general capacity, timing, ending or gallows result. |
| 1-03 · saved box and photographic comparisons | Already split junctures or box-located sites. Gap readers masked to class. | Ink gaps measured independently of the label at retained sites. Row mismatch identified separately. | Compare spacing conditional on selection. No independent discovery of every gap. |
| VIGA · 23 Oct, f2v/f3r native tiles | Guide based on earlier annotations. Fresh visual detection precedes matching. | Detection F1 failed despite high conditional eligibility agreement. | Diagnose observer reliability. No general shape detector or width estimate. |
| VMP-1 · 22 Oct, institutional MS 49 and MS 408 images | Visible obstacles and same-line comparison windows. No transcribed boundary needed for crossings. | Wrapping observed. No eligible primary drawing pair. | Document layout. No compression effect estimated. |
| LC3 v0.1 · 5 Aug, Yale high resolution | Text cells and scaled earlier line boxes select crops. | Visual prefix candidates, insufficient usable groups. | Diagnose mapping feasibility. LC2 measures transcribed mass. |
| Gallows clearance · 5 Dec, selected manuscript photographs | Reused form sites, clearances and position entangled. | Occupied extents measured, no jointly confirmed close controls. | Compare finished silhouettes. No proof of selection by available space. |

## Checks that would be circular

- Use EVA to allocate reference symbols by position, then count agreement with those symbols as proof of the cuts. Derived Currier and v101 displays add no independent vote.
- Fit a transform to exported boxes and call the same box agreement a landmark test. A related word check still shares the annotation frame.
- Use ZL to help partition or orient a line and score it against that passage as if the assignment were unknown. Removing spaces also makes a pure boundary error invisible.
- Compare two software outputs conditioned on related text regions as if each independently found the manuscript unit. Even genuinely separate recognition methods can share the same ambiguous ink. Neither shared software nor shared imagery supplies historical ground truth.
