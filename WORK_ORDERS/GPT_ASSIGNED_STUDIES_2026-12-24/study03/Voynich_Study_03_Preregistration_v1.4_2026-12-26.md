# Voynich Senior · Study 3
## Transcription-blind audit of physical spacing on whole lines

**Proposed preregistration v1.4 · 26 December 2026 · Review only**

| Decision | State |
|---|---|
| Authorization | **On hold** · `new_test_authorized: false` · `wider_spacing_exception: false` · `olchedy_screen_authorized: false` |
| Authority | Senior v9.3 · Authority v2.3 · [GitHub baseline b536e9b9](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-b536e9b98a) |
| Operating constraint | Deterministic code performs every study role. Zero human readers, curators, linkers or adjudicators. No model calls. |
| Work completed | Written design, review of sources and analytic calculations. No implementation, draw, image processing, screening, synthetic run, calibration or manuscript score. |

The author's new constraint replaces the human-audit provision of the original work order for this proposed design. It does not change the historical assignment. No human staffing gate remains. Two runs of one model would provide no independent evidence. This design uses two different deterministic algorithms, each tested against hidden truth. Neither constitutes independent replication on the manuscript.

**Execution still requires** Kim’s sign-off on the written design and a separate explicit exception to or lifting of the wider spacing hold. The exclusion screen requires its own narrow authority if needed. A review, filing, merge or agreement with the mathematics grants none of these permissions. There is no run-ready code or execution manifest yet. §8 defines the required lock.

### Changes from [v1.3](Voynich_Study_03_Preregistration_v1.3_2026-12-26.md)

- §2.1 identifies the candidate rectangle ledger, the required crosswalks and the exact stop if they cannot be verified. §5.1 separates the reference parser from the literal-sign tables required before lock.
- §2.4 adds expected turn counts for short paragraphs and labels the reviewer’s simulation estimates separately. The four-block cap and all floors are unchanged.
- §§3.1–3.2 specify ties, neighbouring baselines at panel edges, cavities, intrusions and ambiguous contacts. Missing evidence cannot be repaired by a person or model.

**Lock status.** The row crosswalks and complete literal inventories are unverified. Do not lock or execute this draft. Approval of the design, an execution manifest and the required author decisions are separate matters.

## 1 · What would settle the question?

If modern editors never supplied spaces, would the ink itself give us two distinguishable sizes of gap? If we place boundaries using a ruler alone, do the signs facing each other still help us recognize the order of groups inside a line more than across a line turn?

| Arm | Prediction on reserved sheets | What would count against it |
|---|---|---|
| A · Gap sizes | Two well-separated peaks in normalized positive gap widths recur within each Currier class and on individual sheets. | A validated procedure consistently fails to recover that degree of separation on the reserved roster. |
| B · Ordering | A physical rule frozen on calibration sheets recovers an above-chance ordinary score and a meaningful ordinary-minus-turn advantage. | The editorial comparison works on the same sample, but physical cuts give a precise near-zero advantage or a clear reversal. |

A and B receive separate decisions on shared evidence. B has its own fixed ruler even if A finds no valley. A boundary here is an operational division in the image. Neither outcome establishes historical words, writer intent or meaning.

### Why this design is needed

- [Boundaries.md](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md) reported **62.29%** at ordinary spaces and **51.07%** at line turns within paragraphs. Those are context, not acceptance targets. The 71.88% versus 54.94% comparison used a different task.
- [URT-0 U3](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md) measured crossing after erasing separators. Its **8.17×** ratio compares uncertain and certain editorial separators. It is not a ratio of pixel widths. This audit will compare their physical distributions after lock. It will not rerun the historical erasure algorithm.
- [Study 13](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_13/README.md), [Study 15](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_15/README.md) and [Study 16](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_16/README.md) located particular contrasts using transcriptions. Study 15 had 17 of 19 exact comparisons in the anticipated direction at its standard setting and 11 across all settings. Neither the old sites nor their pixel cutoffs enter this study.
- [BGT-1 v0.3](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md) stopped when the 95th percentile of reader disagreement was 0.279901 body heights against a limit of 0.250. Finding the same place and measuring it consistently are separate requirements. The closed [Physical Boundary investigation](../../../SCIENTIFIC_REASSESSMENT/PHYSICAL_BOUNDARY_INVESTIGATION_v9.0/README.md) concerned plant obstacles and remains closed.

## 2 · Candidate sheets, exclusions and custody

Adopt the [Study 2 whole-bifolio assignments](../../GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json) for the four [Hands study cells](../../GROKBOT_ASSIGNED_STUDIES_2026-12-24/study_hands/STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md), using the Currier A secondary and Currier B primary-with-nonfocal-M lists. This matches Study 1's proposed allocation. It prevents evaluation pages from silently becoming training data in the parallel design. Shared pages cannot count as independent replication.

**Upper bound only** · 18 calibration and 17 evaluation sheets before exclusions. The actual eligible sample is unknown. Keep each physical bifolio intact on its assigned side. Do not replace losses, exchange arms or backfill strata.

```csv
hand,section,currier,arm,bifolios
1,herbal,A,calibration,A-2 A-3 A-4 B-1 B-2 B-4 D-1 D-4 E-4 F-2 O-1 Q-1
1,herbal,A,evaluation,B-3 C-1 C-2 C-3 C-4 D-3 E-3 F-4 G-1 G-3 G-4
1,pharmaceutical,A,calibration,O-2
1,pharmaceutical,A,evaluation,S-1 S-2
2,herbal,B,calibration,D-2 F-3 G-2
2,herbal,B,evaluation,E-1 E-2
2,biological,B,calibration,M-3 M-5
2,biological,B,evaluation,M-2 M-4
```

Proposed split SHA-256 · `569715ec732691ca8bfe6645409ec08e5e1ca15fbfba18ecaedb9d43ab5d8d76`  
UTF-8 from the CSV header through its last LF, excluding fences. The upstream split's recorded SHA-256 is `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`.

**Exposure.** Prior whole-book transcription surveys, BGT-1, Studies 13–16, Study 2, Hands and the published baseline are known. This is a prospective measurement holdout. No claim of untouched historical material is made. Restrict lines to the named hand, section and Currier cell, excluding M-2's text-only material. No unlisted sheet, A-1, M-1, f75v, f84r, f108 or Quire 20 is eligible.

### 2.1 · Archive and automated custody

The v1.1 metadata check of 26 December 2026 used Dropbox listings and the September records. Under `/Voynich 2/30_SOURCE_MATERIAL/YALE_MS408_HIGHRES/`, the folder `01_ORIGINAL_ARCHIVES` lists parts 01–13. The active `02_EXTRACTED_IMAGES` listing contains 215 objects. All **212** originals designated as directly present in the access manifest have a matching filename and byte count. The other three objects are two access halves and a navigation file. The full rosettes TIFF remains in part 10. Do not substitute access derivatives.

Use `00_MANIFEST/YALE_MS408_EXTRACTED_IMAGE_ACCESS_MANIFEST_v1.1_2026-09-26.json`, its v1.1 README, `ARCHIVE_SHA256SUMS.txt` and `YALE_MS408_IMAGE_INDEX_v1.0_2026-09-26.tsv`. The manifest records 213 source-image SHA-256 values. These records establish provenance. No current image digest was recomputed. Preserve the independent authority of Junior.

**Required after authorization.** An isolated custody program must reconcile every face of all 35 candidate bifolios against physical sheet, panel, native filename, Yale numeric ID, archive part and member. Record the expected and actual full-file SHA-256 against `extracted_sha256`, byte count, TIFF signature, decoded dimensions, compression, provenance and any multi-face mapping. For archive recovery also verify the part SHA-256, member name, size and CRC. A filename or Dropbox block hash cannot replace a file digest. Missing evidence, unexplained aliases or mismatches stop custody. No thumbnails, access halves, renamed JPEGs or replacement scans.

**Machine-only inventory.** Join pinned manifest, physical-sheet roster, panel, hand, section, face, source-row coordinates and reading keys by exact identifiers using versioned crosswalks. Require one authoritative mapping per key, permitting many faces per TIFF only with disjoint registered panels. Never infer an identity from a similar image or filename. Validate page orientation, unscaled coordinate system, native dimensions and lossless crop transforms. Stop for missing mandatory sources, changed bytes, incompatible frames or unexplained many-to-many mappings. An isolated ambiguous row is ineligible. If its extent cannot be bounded, exclude the entire affected face, or the sheet if the face is unknown.

**Candidate rectangle ledger.** The only candidate in this version is `voynich_step5b_line_coordinates_v1.3.csv`, 306,626 bytes, SHA-256 `9e184f032edf25fad8d1c2d7e1a31cdf3c7bfb890e6cff5a9414857d1ebd7125` for the supplied project copy. The [source index](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md) lists the same name and size under `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/COORDINATES/`. Recheck bytes at custody. The hash identifies a file. It cannot establish a native TIFF coordinate transform.

Use the exact key (`physical_page_id`, `page_id`, `locus_id`) and `bbox_x_original_px`, `bbox_y_original_px`, `bbox_width_original_px`, `bbox_height_original_px`. Keep `pdf_page` for provenance only. No row ordinal from file order or numeric parsing of a locus ID. Never use gap candidates, segmentation counts, boundary flags, confidence fields or text-derived paragraph information. No rectangle may encode a chosen separator. Only native image pixels supply guides and widths.

**Required crosswalks.** These are required relations, not claims that verified files exist. Before lock, list for each one its actual source path, version, SHA-256, schema, keys, coordinate convention and provenance in the manifest.

1. Map each ledger page to exactly one roster sheet, face and panel, including hand, section, Currier class, Yale ID, TIFF digest, native size, orientation and panel bounds. Map every rectangle corner by a lossless, documented grid transform to native half-open pixel edges. Require integer round-trip identity, positive area and containment. Reject rescaling, inferred rotations and PDF-to-TIFF fitting.
2. Map ledger keys to a complete, independently documented sequence of physical row slots, with column, row type, interruptions, order, aliases and explicit masked slots. Require a unique canonical rectangle per included slot, one canonical slot per key, and full reconciliation of expected faces and slot counts. Aliases cannot create duplicate rows. A missing slot cannot be silently compressed.
3. Map canonical slots to native reading keys and exposure records, including crop geometry. Require a unique mapping or an explicit missing or ambiguous status for each key in the frozen domain. Apply §2.2 to known exclusions. Individual unresolved readings on a verified slot follow the missing-data rules.

**Exact stop · `STOP_ROW_FRAME_UNVERIFIED`.** The CSV header cannot certify these relations. No complete machine-verifiable set has been established for this draft. Absent or unverifiable required relations block the execution lock. If an authorized preflight later detects a digest, provenance, registration, uniqueness, order or completeness failure, stop both arms **before screening, block selection, cropping or scoring**. Record the failed check and source digest only. No smaller substitute roster, manual repair or fallback to a different coordinate file. Only after frame validation may isolated, explicitly located uncertainties be masked under §§2.2–2.3.

### 2.2 · Deterministic exclusions

1. Before allocating images, the custody program reconciles the [source inventory](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md), the full Study 13, 15 and 16 selection and context lists, all prior spacing pilots, BGT-1 and previously targeted sites. Remove the **entire source row** for each old site, including alternative line IDs and any line appearing in a context crop. Exclude any bifolio used to tune this protocol from evaluation. Omit unresolved aliases conservatively.
   - Start with the v9.3 [observation ledger](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/photoneg/Photographic_Observations.csv), [source-member index](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/photoneg/Sources.csv) and [checksums](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/SHA256SUMS). Reconcile Study 13's lines and local examples, Study 15's placements and scans, Study 16's witness and reference lists, and the [BGT-1 preflight and calibration archives](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/README.md). Include context crops and all known exposure to earlier spacing work.

2. Take the union of exact source keys, alias closures and all row rectangles intersecting an exposed crop with positive area in the same native frame. Mask full rows, including context. Missing crops or coordinates require masking the smallest documented enclosing unit. If a required exposure cannot be located even to sheet, stop. Apply the §2 exclusions and prior tuning ban before hashing blocks. Never silently treat an absent ledger as empty. Use the pinned roster field values for classifications, with no text inference. Where an inventory lacks a required column, withhold that unit.
3. **Separate decision, still withheld.** Use a complete, checksum-pinned exclusion record covering every candidate row and both readings if one exists. Otherwise fail closed unless a distinct authorization record naming this screen, cohort, input digests and rules is present. Only then may a separate offline process parse each row of ZL3b-n and IT2a-n with frozen encoding grammars. Remove structural markup by the parser and concatenate the sign stream across certain spaces and uncertain comma separators. Preserve case. Test for the exact contiguous substring `olchedy` inside that row only. Reject the entire row on a hit in either reading, an absent reading, uncertainty, alternatives, an invalid token or a nonunique row mapping. No approximation, substring across rows, image search or normalization to another alphabet.
4. Return only a combined eligibility bit keyed to the anonymous row, with no separate hit flags, counts, logs of strings or occurrence table. Seal source hashes, policy digest, aggregate exclusion mask digest and access record separately. A screen failure withholds the frame. No census is authorized. Do not silently narrow the exclusion to previously studied examples.

### 2.3 · Whole-row sampling and blinding

Use only ledger rows classified as main linear prose in the pinned layout inventory. Reject labels, circles, marginalia, rows crossing a documented drawing or column break, out-of-panel rectangles, clipped ends and nonunique order. Where the layout inventory cannot decide, mask the slot. Exclude any pair whose boxes overlap by more than half the smaller box area. Order on each face by documentary ordinal and require strictly increasing vertical midpoints. Keep original slots even for excluded rows. These rules do not select on gap count, character content, paragraph length or availability of partners.

Within each face number original prose rows from top to bottom in documentary order. Divide into consecutive nonoverlapping blocks 1–10, 11–20 and so on, retaining the final partial block. Reserve the original slots for excluded rows. For each sheet rank all blocks with at least one eligible row by ascending SHA-256 of the UTF-8 string `S03-v1.1|sheet|face|first_row`, replacing the last three fields with canonical IDs and the unpadded decimal row number. Break ties lexically by the same string. Take the first four blocks per sheet, or all if fewer. No extra draw after masking, low support or failed segmentation. Take every eligible whole row in each chosen block. No selecting by paragraph length, gap appearance, text or number of usable turns. Missing rows break continuity. Allow a turn across adjacent selected block edges only when the original rows are consecutive.

The original hash salt is intentional. Up to 40 rows per sheet give at most 720 calibration and 680 evaluation rows. Freeze inventory, exposure exclusions, mask, block order and roster hashes separately. The custody program assigns opaque identifiers by sorting SHA-256 digests of a precommitted fixed run-specific secret key concatenated with length-prefixed canonical IDs. Commit the key digest before allocation. Keep lookup tables outside all measurement workers. No filenames, metadata, text, study labels or exclusion reasons go with pixels. Send de-identified face-local geometry and native row crops in stable pseudonymous order. Preserve missing slots and break flags. Open calibration first. The program may see the entire inventory to enforce exclusion and custody. It cannot alter a measurement.

### 2.4 · Expected turn support before looking at data

**What counts.** Count a turn once if it has at least one partner in the same paragraph on the same face with four distinct original lines across the pair. The same turn may enter several comparisons. Four-line disjointness applies within a comparison. We never count the number of pairs, partner assignments or independent four-row packets toward the turn floors.

For one uninterrupted paragraph fragment of n rows, consecutive turns start at positions 1 through n − 1. Starts i and j can pair exactly when their difference is at least two in absolute value. For n ≥ 3, subtracting the n − 2 overlapping neighbours from the possible pairs gives (n − 2)(n − 3)/2 unordered pairs. With four rows, only the first and last turns have partners. With five or more, every turn has a partner.

| Rows in a single fragment | Eligible turns | Unordered pairs |
|---|---:|---:|
| 1–3 | 0 | 0 |
| 4 | 2 | 1 |
| 5 | 4 | 3 |
| 6 | 5 | 6 |
| 10 | 9 | 28 |

An excluded or geometrically missing row ends the §3.3 continuation chain. A late missing character link removes the affected turn without rewriting the sealed paragraph. Two surviving turns in that same chain can still be partners. For example, in six intact rows turns 1→2 and 3→4 satisfy the four-line rule. Each of the five turns has a partner.

**Expected counts, including stranded turns.** For a planning scenario let q be independent loss of each required row endpoint, with the beginning and end of a shared row treated as distinct. The chance a turn survives is p = (1 − q)². An outer turn in an n-row paragraph has n − 3 partners. Each of the other n − 3 turns has n − 4. A surviving turn counts only if at least one partner survives. Thus for n ≥ 4,

```text
F(n) = p [2(1 − (1 − p)^(n−3)) + (n−3)(1 − (1 − p)^(n−4))]
F(n) = 0 for n < 4
```

At q = 0.02 this gives F(4) ≈ 1.845, F(6) ≈ 4.797 and F(10) ≈ 8.644. Assume a fraction z of selected blocks yields no eligible turns because of tails, abstentions, exclusions or short paragraphs. Of productive blocks, assume one third contain a single ten-row paragraph and two thirds contain separate six- and four-row paragraphs. Ignore cross-block rescue. This gives μ = [F(10) + 2(F(6) + F(4))]/3 ≈ 7.31 per productive block. These are explicit stress assumptions. There is no empirical rate for the new automated pipeline.

| Available blocks taken per sheet | Zero-yield fraction z | Expected turns per sheet | Four B sheets | Six A sheets | All 13 A sheets |
|---|---:|---:|---:|---:|---:|
| 2 · former cap | 25% | 10.96 | 43.9 | 65.8 | 142.5 |
| 2 · former cap | 50% | 7.31 | 29.2 | 43.9 | 95.0 |
| 4 · proposed cap | 25% | 21.93 | 87.7 | 131.6 | 285.0 |
| 4 · proposed cap | 50% | 14.62 | 58.5 | 87.7 | 190.0 |

Use μ(1 − z) times the sum of min(4, available blocks) across sheets. With only two blocks available, the old two-block expectation still applies. Four B sheets require a mean of ten turns, with at least four on every sheet. With four blocks each and independent block failures, at z = 0.50 the probability that at least one B sheet has four empty blocks is 1 − (1 − 0.5⁴)⁴ ≈ 22.8%. This is only one way to fail. Correlated losses, fewer blocks, unavailable link paths and ordinary-join requirements can make the totals optimistic. Expected counts do not ensure a pass or power.

**Short-paragraph sensitivity.** Retain four Currier B sheets, four selected blocks per sheet, independent endpoint loss q = 0.02 and no cross-block rescue. A plus sign separates distinct paragraphs in a ten-row block. A paragraph of three or fewer rows contributes zero. F(5) = 3.7625. For a stated mix of potentially productive blocks, the expected class total is 16(1 − z) times the mean sum of F over its paragraphs. Here z is the fraction already lost before endpoint attrition. Do not count a stranded turn twice as a lost block.

| Paragraph lengths in remaining blocks | Mean eligible turns per such block | Expected B turns at z = 25% | Expected B turns at z = 50% |
|---|---:|---:|---:|
| Original mix, one third 10 and two thirds 6 + 4 | 7.309 | 87.7 | 58.5 |
| 5 + 5 | 7.525 | 90.3 | 60.2 |
| 5 + 3 + 2 | 3.763 | 45.2 | 30.1 |
| 4 + 4 + 2 | 3.689 | 44.3 | 29.5 |
| Equal shares of the three short layouts above | 4.992 | 59.9 | 39.9 |

Two five-row paragraphs can outperform the original mix. In a four-row paragraph only the two outer turns can pair, so the loss of either removes both. In the equal short mix, 50% zero yield puts the expected total just below 40. A class total of 40 still fails if any B sheet has fewer than four eligible turns. No change to sampling, support or stopping rules follows from these scenarios.

**Reviewer-supplied simulation estimates.** The reviewer reports about 98% and 74% probability of meeting the B turn floors for the original mix at z = 25% and 50%, respectively, falling to about 81% and 29% for shorter paragraphs. The exact short-paragraph distribution and simulation settings were not supplied here. These percentages are contextual, not estimates for the equal-share example above. No simulation was run for v1.4. Meeting the turn floors alone cannot establish power or clear the other gates.

**Blind support check, only after authorization.** Use the frozen §2.3 roster. For each evaluation sheet list consecutive-row turns as vertices and connect compatible pairs as above. Count vertices with positive degree. Report counts by sheet and class after layout mapping, after physical exclusions and after deleting unlinked turns and recomputing partners. Count the last stage toward §5 floors, including the ordinary-join and common-sheet requirements there. Record each loss, including a linked turn stranded by a missing partner. Do not remove any weight from the §5 missing-link calculation. If even the maximum remaining support at a stage cannot meet the full-roster floors, mark Arm B **UNANSWERED** and stop that arm before scoring. Preserve Arm A if otherwise valid. Never redraw or lower a floor.

For each method additionally report the geometry-conditional expectation Σᵢ p[1 − (1 − p)^dᵢ] for q = 0.02 and 0.10, using actual pre-link partner degree dᵢ. This is a diagnostic after authorization. Actual retained vertices govern the floors. No reserve draw or change in q alters a decision.

## 3 · Two locked measurement methods

**Shared contract.** P is primary. S is a separately specified sensitivity analysis. Both start from the same native rectangles. Neither receives the other’s mask, baseline, centres, paragraph labels, linking path, cutoff or outcome. No averaging, adjudication or choosing the more favorable method. A replay checks reproducibility only. A method difference tests dependence on assumptions.

Use native orientation, no resizing or manual deskew. Pixel centres are half-integers, y increases downward, boxes are half-open, distances use native pixels, and an interval of k columns has width k. Round positive pixel windows half up, at least one pixel. For medians average the two middle values. Use nearest-rank quantiles for pixel coordinates and linear interpolation for reported statistics unless specified. Unknown transformations, nonfinite values, ties between materially different segmentations, unsupported encodings and unlisted cases yield a reason-coded missing value at the unit specified below, or the whole row if unspecified. Never convert missing to zero. A failed row keeps its place.

**Ties.** Apply each method’s stated tie rules first, including Otsu’s lowest maximizing threshold and rejection of tied guide strips. Where a tie remains, compare tied outputs in native coordinates. Label each 8-connected foreground component by its first ink pixel in (y, x) order. For each segmentation serialize the ordered list of form spans, sorted component memberships, exact centres, resolved or composite flags, and the ordered interface endpoints, widths and missing flags. Materially different means any difference in that tuple, including one column, one component, a different split or an omitted slot. Ignore temporary IDs and traversal order. Identical tuples collapse to one. Different form counts, order or ownership make the row segmentation missing. With identical forms and different interface records, mask only the differing interfaces. Never resolve a tie from the transcription or outcome.

### 3.1 · Background, baseline and body height

Convert opaque 8-bit RGB to Y = floor((299R + 587G + 114B + 500)/1000). Replicate a grey channel. For unsigned 16-bit channels first round linearly to 0–255 over the full code range. Other color models or nonopaque pixels require a new approved conversion. Let h and w be crop height and width.

**P · Projection.** Threshold Y by Otsu over the entire row rectangle, choosing the lowest maximizing threshold. Dark pixels satisfy Y ≤ threshold. A single intensity gives missing. Divide columns into five contiguous equal-width strips using floor(jw/5) edges. In each strip count ink per horizontal scanline. Find maximal runs at or above 35% of that strip’s maximum, requiring maximum support of at least 5% of strip width. Use the unique run with greatest integrated ink. Its lower exclusive edge is baseline and its length is body height. Reject strips with ties, edge contact or height below 10. Require at least three valid strips spanning both outer fifths. Interpolate those two quantities linearly between strip midpoints, extending the outer values constantly. H is median valid height. Reject the row if any valid height differs from H by more than 35% or any successive baseline positions differ by more than 0.5H.

**S · Components.** Threshold independently using local mean m and population SD s in a centred square of radius round(h/2), clipped to the crop. Ink satisfies Y < m[1 + 0.20(s/128 − 1)]. Find 8-connected components. For guide fitting take components off the frame, height from max(5, 0.15h) to 0.95h and area ≥0.003h². Require at least five with distinct horizontal bounding-box midpoints spanning half the row. Fit baseline by the median of all pairwise slopes of bottom exclusive edges with distinct x, then median residual intercept. Set H to median component height. Reject H < 10, absolute slope >0.20 or median absolute residual >0.20H. Use this line and constant H throughout. No P fitting step is reused.

**Neighbouring baselines and panel edges.** For each method fit preliminary guides independently before applying any neighbour rejection. Use the original slot order in the same face, panel and column. Check only the immediately preceding and following slots. Never skip a slot, wrap to another panel or extrapolate from another column. Freeze preliminary guides for this check so a later rejection cannot cascade.

- The body track contains pixel centres from the local baseline up to one local height above it, inclusive. Reject a row with no track ink, with the baseline or body top outside the closed crop-edge range, or with any track-intersecting ink component touching the outermost pixel row or column of the crop. Always apply these rules at the panel edges.
- At a verified first or last slot omit only the outward neighbour test. For a single-slot column omit both. For an existing neighbour compare only native x columns shared by the two rectangles, with both guides defined there. The midpoint rule uses no guide extension beyond either crop. If there is no shared column, omit that comparison. No fabricated baseline at the panel margin.
- At each shared column centre x let M(x) be the mean of the two preliminary baseline ordinates in panel coordinates. If the upper baseline is at or below the lower one, reject both rows. Otherwise reject the upper row if any pixel centre of one of its retained track components has y ≥ M(x), and reject the lower row if any such centre has y ≤ M(x). Include pixels of the component outside its own track. Equality fails. Test both sides against the same preliminary guides.
- If the immediate slot exists but is unselected, excluded or lacks a valid guide, do not fetch additional pixels. Where the two half-open rectangles have positive area of intersection, mark the current row missing for possible overlap. Otherwise omit just that midpoint test. An explicitly masked slot with no usable rectangle makes the adjoining row missing. Unknown panel order or extent is a §2.1 frame failure.

For a valid guide use 0.15–0.85 of local height above baseline, inclusive, as the measurement band. Divide each measured width by the row’s H. Keep both original masks and all exclusion flags. The extension for the §3.3 layout statistic is confined to that statistic.

### 3.2 · Forms, contacts and internal holes

A form here is an operational image unit. It can contain several pen strokes or raw EVA characters. There is no attempt to identify a historical alphabet. In each mask preserve foreground components with body ink and area ≥0.005H². A discarded component intersecting the measurement band contaminates any candidate interface whose centre-to-centre span it intersects. Flag that interface missing. Record other detached marks without assigning them a form. A top or bottom connector belonging to a retained component stays attached.

**P.** Fill enclosed holes for finding form spans only, using four-connected background flood from the crop perimeter. Project each retained full component onto x over its complete height. Union strictly overlapping intervals transitively. Touching half-open intervals without common columns remain distinct if their ink is disconnected. Each union is a single provisional composite. Never cut through a joined roof, loop or counter. Use the midpoint of the outer x edges as centre. A span outside 0.08–1.15H or with no band ink is unresolved. Keep its slot. The upper limit deliberately withholds wide joined bodies that may hide multiple forms, at the risk of losing genuine long composites. Flag any span containing multiple disjoint band runs separated by ≥0.08H as a possible composite. If the full component gives no connecting ink path between those runs, mark it unresolved. No width inside a span is a gap.

**S.** Use the original adaptive mask. In the body band form maximal runs of columns containing any ink. Merge runs if the same retained eight-connected ink component reaches both, taking transitive closure over intervening runs. This independently protects enclosed counters and roof-connected composites. If the first and last run indices of two components interleave in the order A, B, A, B or its reverse, mark that region missing. Centre each resulting span at its median band-ink x position. Apply the same 0.08–1.15H size and unresolved-slot rules as P to the band extent. Components without a band trace inside the body are unresolved. S does not split a connected body using the raw text.

**Interface definitions.** Apply these rules within each method’s original binary mask. Keep original component IDs through grouping. A form owns all retained components assigned to it. A repeated component across prospective owners, an unresolved intervening span or failure to give a boundary pixel a unique owner makes the interface missing.

- **Internal cavity.** Flood original background from the crop perimeter by four-connectivity. A background pixel outside the flood is enclosed. Also flag a band column as internal to a form when the same retained component has band ink strictly to its left and right and the column has no band ink from that component. This includes open counters under a connected roof. A proposed white run is internal if any column contains enclosed background in the measurement band or is internal by this flanking test. Reject that run. A candidate wholly inside a provisional span never creates a new interface. Filling for P span finding cannot supply a width.
- **Third-component intrusion.** In the closed horizontal interval between the two form centres, any original band-ink pixel whose component belongs to neither adjacent form invalidates the interface. Include discarded specks, detached marks and components grouped with other forms. One pixel suffices, even when P would treat its column as empty. Count it once per affected interface.
- **Ambiguous split or contact.** Mark missing if a material tie survives, a span or ownership is unresolved, component runs interleave under S, the proposed split divides a retained 8-connected component, or the two owners’ band projections overlap or reverse order. A proposed internal split inside a grouped component supplies no measured boundary. For logging, consider exactly the separations between successive disjoint band runs of one provisional form, recording each intervening interval once by its two facing edges. If separating those runs would divide connected ink, keep the composite and log that interval as a suppressed split. An unbroken band run generates no internal candidate. If two resolved forms have no blank column, require distinct component sets, strict left-to-right ordering and no 8-neighbour ink connection between them. Failure is missing. Neither touching ink alone nor absence of an admissible run implies a measured zero.

**Clearance.** For consecutive resolved spans let a be the greatest integer column index of left-owner band ink and b the least index of right-owner band ink. Require a < b. The intervening strip comprises columns a+1 through b−1. Reject any intrusion or cavity above. If b = a+1 return zero only under the distinct-owner contact rule and only if the method produced two separate spans. No extra split is sought. Otherwise apply the method below.

- **P.** Among columns with centres strictly between the form centres, find all maximal contiguous runs with fewer than two original band-ink pixels per column. Require a unique longest run. It must include the entire intervening strip and pass the cavity and intrusion checks. No qualifying run, a tie or a failed check gives missing, with no substitution of a shorter run. Width is the number of columns of the accepted run.
- **S.** Require every intervening column to contain zero original band-ink pixels and pass the cavity and intrusion checks. Width is b − a − 1. No widening through sparsely inked columns.

Never bridge an unresolved slot. Preserve endpoints, raw width, g, owner IDs, missing flags and every applicable reason code. For a zero record coincident endpoints at the common column edge. Masking a width alone leaves the form order unchanged.

**Selection risk.** Unrecognized mergers can remove short gaps before linking. Link bounds cannot recover them. Report detected forms per native row length in H units, unresolved spans, contacts, counter masks, clear interfaces, missing rows and attrition per sheet for both methods. Match spans for diagnostics by unique reciprocal greatest horizontal overlap with intersection/union ≥0.50, requiring consecutive matches to compare interfaces. Report unmatched rates and differences in g. Shared systematic errors remain possible.

### 3.3 · Paragraphs from layout alone

Use original consecutive rows on one face, in one documented column. Compute layout from all eligible selected slots on that face, using only consecutive original slots for separation statistics. Never jump a missing, excluded or unmeasurable slot. Compute for each method the median baseline separation J of positive consecutive-row differences at the panel midpoint (extend endpoint guides constantly outside P’s x domain), requiring at least three differences. Use the median H of usable rows on that face, denoted Hf. Let a and b be the first and last body-ink x edges in panel coordinates. Unsupported statistics make affected edges missing for B. Restrict thresholds below to a shared column. Contradictory or unknown column assignments break continuity.

- **P** uses the face medians A₀ and B₀ of a and b. For adjacent rows i and j let d be their baseline separation divided by J. A new paragraph starts at j if d ≥1.50, aⱼ − A₀ ≥2Hf, or B₀ − bᵢ ≥4Hf. Otherwise continue only when 0.65 ≤ d ≤1.25, |aⱼ − A₀| ≤Hf and B₀ − bᵢ ≤2Hf. All intermediate cases are unknown.
- **S** uses bounding boxes of retained body components. Let v be the vertical clearance between successive boxes divided by Hf and V₀ its face median over at least three valid adjacencies. Let R be horizontal overlap divided by the larger row width. Break at v − V₀ ≥0.75 or R ≤0.50. Otherwise continue only at |v − V₀| ≤0.35 and R ≥0.75. All other cases are unknown.

Paragraphs are maximal chains of continuation edges. A missing edge censors both a turn there and any partnership across it. Preserve both endpoint rows for A. This estimand concerns layout-defined continuity. A short line or a picture can mimic a paragraph boundary. No editorial paragraph flags enter either method.

**Calibration-only ruler**

After the standard synthetic gates, compute one cutoff t per method using only clear calibration gaps, including contacts, in units of H. Give each Currier class half the weight, then equal weight to sheets within class, then equal weight to gaps on the sheet. Set t to the smallest observed g whose weighted cumulative share reaches 0.80. Use g ≥ t for wide. Freeze t, weights, input IDs and hashes before evaluation measurement or character mapping. No tie splitting. If t is zero or either class has fewer than 10% or more than 35% wide calibration interfaces by the same within-class weighting, Arm B stops.

The upper fifth is a design choice for testing conspicuously open intervals with enough support to compare joins. It imposes no claim that a fifth of gaps are word boundaries. Report the exact realized fraction and compare fixed 75th and 85th weighted percentiles as sensitivities. The published 18–27 versus 4–9 pixels were selected examples without a transferable body-height conversion. They do not justify 0.45H. Retain 0.45 only as a historical diagnostic.

### 3.4 · Recovery gates in place of reader agreement

Synthetic truth is available only to the scorer after both outputs are sealed. Use the fixtures and controls of §6. Score each method on its own predictions. Evaluate each applicable class, split and declared challenge family separately. For resolved references require at least 100 applicable events per metric across the validation replicates, or 30 for paragraph breaks and row extremes. Missing estimates count against recovery. A missing denominator for a required test fails the gate. A genuinely absent feature is tested in its designated challenge family.

| Target | Required against known truth |
|---|---|
| Baseline and H | ≥95% of rows recovered. Median absolute error ≤0.05H and 95th percentile ≤0.15H for both, using true H and per-row maximum baseline error at five strip centres. |
| Form and interface detection | Precision and recall each ≥90% for each. Use unique reciprocal span overlap as above against true body spans. An interface needs both consecutive forms matched. |
| Clearances | ≥90% of true measurable interfaces recovered. Median absolute error in g ≤0.03 and 95th percentile ≤0.10. Wide and narrow recall each ≥90% using the method’s locked cut on true and recovered g. |
| Holes and composites | At most 1% false internal divisions per known unsplit composite or counter. At least 95% abstention on explicitly unresolvable interfaces. A hidden interface left inside an unsplit body counts as unrecovered if the truth declares it resolvable. |
| Layout | Precision and recall each ≥90% separately for breaks and continuations. No asserted turn over a masked or nonconsecutive row. |
| Links | ≥98% exact-span precision and ≥85% recovery separately for wide, narrow, opening and closing positions. At least 95% abstention on genuinely indeterminate links. |

For the challenge faces use the corresponding method’s frozen batch-1 two-size random calibration ruler from phase 2, replicate 1. Do not derive a new cut from challenges. Use an error of one for any claimed match at a wrong raw offset when counting incorrect links. A wrong location is both a false positive and a missed reference. Distinct pipeline outputs are never counted as independent readers. Apply the width classification, layout and link gates to B only. Failed form, counter, baseline or continuous-width gates stop both arms. Gate failure in either required method gives **UNANSWERED** for the affected arm. No adjusting thresholds on failure.

On manuscript data truth is unavailable. Require each method to retain ≥3 sheets, ≥20 usable rows and ≥300 clear interfaces in each Currier class and split. Require ≥75% of selected eligible rows to yield a guide and at least two resolved forms, and ≥80% of adjacent provisional span slots to yield clear widths, with unresolved slots in the denominator. Report all rejected rows even when a ratio passes. Apply the stricter §5 and §7 floors as well. No method agreement statistic substitutes for synthetic validation.

## 4 · Arm A — are there two visible sizes of gap?

Include all clear interfaces from §3, irrespective of later transcription alignment. Report zero mass separately. Estimate the density of **positive** g with a reflected Gaussian kernel at zero, bandwidth 0.06H in raw units (0.06 in g), on 0–2 in steps of 0.005. Retain observations beyond 2 in the kernel and report them. Weight sheets equally within class and positive observations equally within sheet. An empty positive distribution is unassessable.

Define a qualifying valley using two successive interior local maxima and their intervening minimum. Represent a flat extremum by its midpoint. Require the smaller gap peak ≥0.05, separation ≥0.25, at least 10% weighted mass on each side of the minimum, and a minimum density ≤80% of the lower peak. For multiple candidates choose the deepest proportional valley, then the leftmost. Report all additional peaks. Two fitted mixture components alone cannot pass.

**Statistic.** V equals one minus valley density divided by lower peak density. Set V to zero if no pair meets the location, separation and mass criteria. Record V below 0.20 without calling it a qualifying valley. Calculate V for each sheet with ≥100 positive observations and for the equal-sheet density of each class. Let F be the share of contributing sheets whose own V reaches 0.20. Require ≥10 sheets in total and the representation in §7. Use the stability rule there instead of extreme bootstrap intervals.

Report individual hand × section results and repeat on herbal-only sheets for context. A feature that appears only after pooling different handwriting or section styles is never a pass. Do not pick a threshold for B from any of these curves.

## 5 · Arm B — does the ordering advantage survive a physical ruler?

**Primary cut.** A clear interface with g ≥ t is a physical division. One with g < t is internal. Record uncertain interfaces as missing. Keep independently measurable local joins on the same row. Never fill in uncertain terminal groups or skip across a lost row.

### 5.1 · Deterministic late linking

Only after sealing both methods’ complete image, layout, partner and ruler files may the coupling program release an opaque row key and its separator-free raw string to the matching process. Pass only ordered resolved form indices and a flag for any unresolved slot. No ink widths, inter-form positions, gaps, cutoff labels, editorial flags, images, linguistic models or other reading. Use the locked native parser. Preserve case and raw sign offsets. Remove markup and declared certain and uncertain separators only. No interpolated letters, spelling repair, automatic case folding or silent deletion of wildcards. Invalid parse, uncertain character, multiple row assignments, missing row end or an unresolved form slot makes the row unlinked.

**Required before lock · `STOP_LINK_SPEC_UNPINNED`.** The IVTFF 2.0 structural reference is [parse_ivtff.py](../../../03_MANUSCRIPT_SOURCE_DATA/TRANSLITERATIONS/parse_ivtff.py) at Git blob `2d07d153f323a0268b4cddaf328840464f2528a5`, SHA-256 `d9817f155a850c52d7af84e70f6146d456136afa2e06d74891084cec56c65441`. Pin the repository bytes. The supplied `parse_ivtff(1).py` differs by a trailing newline. Neither the structural parser nor a list of observed characters defines the permitted literal signs.

Before **any execution lock**, freeze separate machine-readable specifications for ZL3b-n, IT2a-n and the reduced RF1b reading. Each must identify the exact input member and digest, IVTFF header and encoding, parser and adapter versions with source digests, full case-sensitive list of literal code-point sequences and token IDs, permitted multi-character spans, reduction tables, markup and separator treatment, invalid or ambiguous token rules and offset convention. Hash the canonical tables and the synthetic fixture grammar too. Test cases must be specified for unknowns, ligatures, case, alternate readings, continuations and offsets. P and S consume the same frozen literal inventory with their own parsing rules below.

These tables have **not** been verified for this review. If any required specification or digest is absent or inconsistent, refuse the lock before any study run. No learning an inventory from the rows, falling back to ASCII, choosing a parser after seeing counts or silently dropping a reading to obtain a lock. Once specifications are locked, genuinely unavailable alternate data follow §6.4. A change to any grammar or table requires a new reviewed version.

**P · All exact alignments.** For ZL3b-n use single ASCII letters recognized as literal signs by that reading’s pinned grammar and the additional exact spans `ch`, `sh`, `ckh`, `cth`, `cph` and `cfh`. These are proposed operational spans. They assert no historical sign equivalence. Reserve the raw substrings. Use no cross-reading inference. For IT2a-n use the same six spans only where its pinned native grammar declares each constituent a literal EVA sign. For reduced RF1b use exactly one native literal sign token per form and no EVA aliases. A raw token outside the locked inventory invalidates the row. No additions after lock.

For m resolved forms and N raw characters build a directed acyclic graph from (0,0) to (m,N). From (i,j) consume exactly one form and any one allowed span starting at j. Compute forward and backward reachability. Permit only edges on complete paths. With no path, all links are missing. For each form keep a span only if every complete path assigns that exact half-open interval to the form. Accept an ordinary join only when both adjacent spans are invariant. A turn requires the invariant last span ending at N and the next row’s invariant first span starting at zero. Use the last raw character on the left and first on the right. Do not use the form count to invent extra spans or move a physical cut.

**S · Text-first parsing.** Before seeing even the S form count, tokenize the native string from the left with maximal literal match in the same declared inventory. If a longest tie has distinct token identities, stop that row. Independently repeat from the right. If the two span lists differ, if code points remain, or if the resulting count differs from S, withhold the entire row. Otherwise pair by rank. This is a separate convention for a sensitivity check. It never fills a P gap. Publish counts of conflicts and invariant matches across methods after both locks.

These procedures test **positional correspondence**. A mistaken split and merger on the same row can cancel in the total count. The challenge suite must test that failure explicitly. Even passing synthetic tests cannot establish the true glyph identity of a Voynich form.

### 5.2 · Missing evidence and bounds

**Linking losses.** Before character linking, enumerate the possible ordinary and turn joins and their partners from the physical and layout records. After linking, publish a flow table for each class × split × reading × width class and separately for turn endpoints. Show eligible, submitted, aligned, ambiguous, unavailable, usable and retained counts and proportions, including loss of sheets and of disjoint-line partners. Require ≥80% accepted alignment for each of wide, narrow and turn endpoints within each class and split. Recompute A within linkable positions descriptively. Preserve its image-only primary sample.

**Missing links can force UNANSWERED.** An alignment rate of 80% is a minimum for continuing. It gives no guarantee that the remaining uncertainty permits a decision. A wide–narrow loss difference above 10 percentage points in either calibration class stops B because the training table may be biased. On evaluation, calculate the following bounds for **every** loss rate, including equal loss across widths. The bounds concern evaluation links conditional on the frozen training table. They do not repair training bias.

Freeze the pre-link evaluation roster of sheets meeting the physical and layout floors, the eligible joins, all partner lists and all §5 weights. Apply the support floors again using actually linked joins with surviving partners. If the remaining roster fails, stop as in §2.4. Otherwise, report the linked estimate and retain the full original weights for the bounds, including comparisons lost with a sheet or a last partner. Never redistribute missing weight to surviving comparisons.

For X equal to O or T, normalize the pre-link weights to sum to one within the roster being checked. Let s_X be the sum of known scores times their **original** weights and u_X the total weight of comparisons missing any required character. Count a comparison with multiple missing characters only once per assigned weight. Giving each unresolved score the full range [0,1] yields the following conservative limits.

```text
X in [s_X, s_X + u_X]                                  (fraction)
D in [100(s_O − s_T − u_T), 100(s_O + u_O − s_T)]      (percentage points)
Full width W = 100(u_O + u_T)                           (percentage points)
```

This width is exact for the stated worst-case rule. The endpoints need not be jointly attainable when comparisons share signs. Recompute weights and limits for each §7 roster using its original membership. Apply the same principle to the matched comparison with its own weights. Report u_O, u_T, the limits, W and which decision threshold is crossed. Require the linked result and the entire bounds to support the same verdict on each required roster. For a pass, even the lower limits must clear O = 50%, D = L and matched D = 0. For equivalence the whole D interval must lie strictly inside (−3, +3). For reversal the upper limit must be below −3. Keep the editorial and validation gates. If missing links leave more than one interpretation, record **UNANSWERED**, even with excellent synthetic recovery.

**Planning estimates.** No measured late-link loss rate exists for this sample. As a scale reference, the [BGT-1 calibration](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md) excluded 5 of 217 matched interfaces because of unresolved locator identity (2.3%). That earlier stage had different readers, units and eligibility. Its rate cannot predict this study’s late-link losses.

For planning, suppose the probability of losing an entire ordinary join is q and the probability of losing each individual turn endpoint is also q. Assume independent losses across required units and equal risk at every weight. An ordinary comparison needs two joins and a turn comparison needs four endpoints. The expected width in points is 100 × [2 − (1 − q)² − (1 − q)⁴]. If q instead describes loss of a complete join for **both** O and T, the expected width is 200 × [1 − (1 − q)²]. These are alternative units for interpreting a loss report.

| Assumed q | Full width with loss per ordinary join and per turn endpoint | Full width with loss per complete join for both |
|---|---:|---:|
| 0.5% | 2.98 pp | 2.00 pp |
| 1% | 5.93 pp | 3.98 pp |
| 2% | 11.72 pp | 7.92 pp |
| 5% | 28.30 pp | 19.50 pp |
| 10% | 52.49 pp | 38.00 pp |
| 20% | 95.04 pp | 72.00 pp |

At 1–2% loss, budget roughly **6–12 points** of total width under the endpoint convention. This is a scenario estimate before any support failure. Clustering and unequal partner counts can change it substantially. A realized width of **6 points or more rules out equivalence** regardless of the point estimate. Even 5.93 points leaves only about 0.035 points either side of zero for the interval midpoint. A wide interval can still permit a clear positive or reversal if it lies wholly beyond the applicable threshold.

**Why one lost turn matters.** Take a B sheet with two separate six-row paragraphs as in §2.4. In either paragraph, turns 1–5 have partner counts 3, 2, 2, 2, 3. If turn 3 loses a character, its own weight and its shares as partner of turns 1 and 5 total (1 + ⅓ + ⅓)/10 = ⅙ of that sheet’s turn score. In a two-sheet stability check this alone adds 8.33 points of width. Even if the other sheets supply enough turns to keep the class above 40, equivalence is impossible on that check. A missing-link bound can therefore decide the outcome before any question about statistical precision.

### 5.3 · Scoring and historical comparison

**Two-join procedure.** Preserve the score and partner weighting of [the original comparison](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md). Train only on the physically wide ordinary joins of calibration sheets pooled across the four cells. This deliberately reserves full evaluation sheets. The historical method trained on all other sheets. Keep the new single training table for both ordinary and turn scores. Freeze the table. Use no turn to train it.

1. Compare two ordinary joins on disjoint lines of the same page and paragraph. Separately compare two same-paragraph turns on four distinct lines. A turn uses the final sign of one line and the first of the next. It has no measured horizontal gap. No drawing interruptions.
2. For observed pairs ab and cd, use P = (n_ab + 1)(n_cd + 1) and Q = (n_ad + 1)(n_cb + 1), with n the frozen ordinary counts. Score 1 for P > Q, 0 for P < Q and 0.5 for ties. Count repeated forms by occurrence.
3. Average over all eligible partners of each join, then equally over eligible joins of that kind within sheet. Compute ordinary O and turn T on the same contributing sheets. Average sheets equally within Currier class. Report score percentages and D = O − T in percentage points, with ties, disjoint row counts, paragraph counts, joins and partner counts. Also report the original join-weighted aggregate as a descriptive bridge.
4. Count each linked turn with at least one surviving partner once, as defined in §2.4. Apply the same partner requirement to ordinary evaluation joins. Require ≥10 contributing evaluation sheets in total, the class coverage of §7, ≥20 eligible ordinary joins and ≥4 eligible turns per contributing sheet, and ≥40 eligible turns per class. Each class must have ≥200 calibration ordinary joins. Report cells with too little material. These floors do not establish power.
5. **Same-row check.** For each eligible pair of turns, compare ordinary joins on the two closing rows against each other and similarly on the two opening rows. Exclude ordinary joins touching a turn's end or start group. Average all comparisons per side and then available sides. Recompute turn-partner weights over supported choices. Require support for ≥50% of otherwise eligible turns per class and positive matched D for a positive primary interpretation.

**Editorial comparison.** After both locks, restore Step 4A's original spaces with uncertain commas joined. Repeat on exactly the same eligible row and paragraph frame and common sheets, training the corresponding editorial table only on calibration material. Report the intersection and differences of physical and editorial cuts, including physical cuts that editors left unmarked. Compute the editorial contrast separately. Construct the editorial join list with the frozen native parser on the same row keys. Do not force an editorial separator to coincide with an image interface. Unresolved native positions remain missing. If its smallest D across the §7 roster checks does not exceed zero, a physical null cannot be called evidence that the editorial choice explains the original result.

**U3 connection.** For each resolved physical interface classifiable in the historical conservative ZL representation, tabulate recorded certain, uncertain and absent separators against the physical rule. Show all denominators, unalignable positions, median g, wide fraction and the paired sheet difference in wide fractions between certain and uncertain separators. Report missing classes without imputation. This diagnostic cannot rescue either primary arm or establish what caused the historical erasure ratio.

## 6 · Non-Voynich controls, precision and sensitivity

**Why a negative image control matters.** Imagine two identical pen movements separated by the same advance distance. A sloping stroke can leave more white columns than an upright stroke. A threshold can then favor particular neighbouring signs even when the sequence is random. A line turn has no comparable horizontal selection. This alone could create an apparent ordering advantage.

Use the following named synthetic controls, each a separate non-Voynich book of 18 calibration and 17 evaluation sheets apportioned as in §2. For the standard book use four faces per sheet with exactly ten rows per face, a six-row paragraph followed by a four-row paragraph, and 32 signs per row (§2.4). Apply §2.3 to this book using face IDs 1 through 4 within each sheet. The second batch instead uses the retained frame below. Symbol IDs 0–7 are equiprobable. Except where specified, every sign is independent. Each row is a new draw. No Voynich shapes, words or gap measurements enter these books.

| Control | Construction and expected decision |
|---|---|
| **Single-spacing** | Interior clearances follow a single normal distribution with mean 0.27 and SD 0.11, truncated at zero by rejection. Both arms should withhold a positive decision. |
| **Shape only** | Independent sign IDs. Run all six geometries below separately. Measure how the ruler selects sign pairs even with independent IDs. |
| **Two sizes, random signs** | Draw a wide state independently with probability 0.20. Narrow gaps have mean 0.14, wide gaps 0.70, both SD 0.06, positive truncated normal. A should pass and B should withhold. |
| **Two sizes, planted pairing** | Same sizes. Across each wide state, with probability 0.60 set the following ID to (previous ID + 1) modulo 8, otherwise draw independently. Narrow positions and row starts use independent IDs. A and B should pass. |

### 6.1 · Geometry controls


All distances here are in H units. For G0–G4 use body cells of width 0.60 and an advance of 0.75 plus independent Gaussian jitter of SD 0.08. Trim ink at the left and right of ID i by lᵢ and rᵢ. For adjoining IDs i,j the mean clearance before jitter is m = 0.15 + rᵢ + lⱼ. Redraw only the jitter on negative clearance, leaving the IDs unchanged. Retain zero. No adjustment to the observed manuscript effect.

| Model | Right trim | Left trim |
|---|---|---|
| G0 · original two levels | 0.20 for odd i, else 0 | 0.20 for i ≥ 4, else 0 |
| G1 · eight levels, original range | 0.20 i / 7 | 0.20 (7 − i) / 7 |
| G2 · eight levels, wider range | 0.30 i / 7 | 0.30 (7 − i) / 7 |
| G3 · eight levels, permuted | 0.25 i / 7 | 0.25 ((3i + 1) mod 8) / 7 |
| G4 · continuous | independent uniform [0,0.25] for each of eight IDs | independent uniform [0,0.25] for each of eight IDs |
| G5 · supplied +11.77 example | 0.05 i | 0.05 (7 − i) |

Draw G4's 16 values once per book, right then left in ascending ID, sharing the same outline between calibration and evaluation. The 0.30 range is an explicit stress condition. G1 isolates number of levels from their range. No trimming applies to the three direct-clearance controls. For G5 use 0.60H cells with advance 0.70H plus the same jitter and redraw rule. This gives m = 0.10 + rᵢ + lⱼ. Reversing the left order keeps each ink body 0.25H wide. Both sides still have uniform 0.00–0.35 marginals for independent IDs.

**Standard raster.** Render upright filled rectangles, no ID tabs or visible guide marks. For the three direct-clearance controls use width 0.60H and advance equal to width plus sampled clearance. For G0–G5 use trimmed edges above. Accumulate unrounded advances and round final edges half up with half-open intervals. Use H = 128 pixels for the standard books, ink 40, paper 230 and full native scale. Leave horizontal margins of at least H, vertical crop margins 0.50H above and below the body, pitch 2.50H within a paragraph and 3.50H at a new paragraph. Align cell origins at the left. Preserve panel positions when cutting crops. Encode synthetic IDs 0–7 as the literal singleton sequence `a d e i k l o y` respectively. Give only the concatenated strings to the late linkers. A separate low-resolution suite includes H = 32. High resolution reduces accidental raster mergers in the control books. It cannot replace the low-resolution checks.

### 6.2 · Blind truth challenges

An isolated generator writes clean body outlines, latent signs, exact spans and intended paragraph and contact labels. It also retains rendered edges, pixel-level true guides, true measurable gaps from the raster and a truth mask distinguishing resolvable from genuinely ambiguous items. Use the actual raster edges for error scoring and report latent versus rendered differences separately. Freeze truth before exposing any inputs. Only a scoring process may open truth after both outputs are hashed. Do not supply true centres, H, guides, signs, assignments or paragraph labels as measurement inputs. No true link is used to repair or train an analysis.

In addition to the standard books, prepare the following fixed challenge families for **each** split and class. Use 200 faces per family at each H of 32 and 128, ten rows and the §2.4 six-plus-four arrangement. Start from the independent two-size book. Cycle target slots 4, 12, 20 and 28 by row, numbered from one. Apply variants in listed cyclic order by face. Use the same hidden inputs for both methods.

1. **Bodies and holes.** At target slots cut a centred enclosed rectangular hole of width 0.24H and height 0.50H, or open the hole through the top, or form a roof of thickness 0.10H joining two 0.15H stems at the outer edges. Each remains one form. For roof cases cycle the six multi-character spans in §5 in place of that sign, keeping the true raw offset map. Include each span at the opening or closing position on alternating rows as well.
2. **Edge cases.** Alternate exact touching, a single white column, a fused ink bridge of height 0.10H at mid-body and a detached speck of side 0.04H in a gap. Touches without a recoverable boundary are marked indeterminate. A one-column gap is measurable. Repeat with a clipped terminal form and an omitted middle row on alternating faces to check censoring. Separate truth for the remaining observable interfaces.
3. **Guides and layout.** Translate every ink column by round(±0.01 times horizontal distance from the row midpoint) pixels, expanding padding to retain all ink. Alternate slope sign. On alternate faces shorten row 6 by the last eight forms and indent row 7 by 2.5H, or insert a masked slot at row 3. Use the shifted guide for scoring. No turn may cross the masked slot.
4. **Alignment traps.** Alternate a deleted raw sign, a wildcard, ambiguous `chch` across three forms, and a compensating error. In the latter, split one body into two visible components separated by 0.10H and fuse the next two bodies into one with a central bridge. Preserve the original string, true raw spans and form count before corruption. A wrong confident link counts against precision even if counts agree. Score recoverable offsets separately from inherently ambiguous ones. Do not label ambiguous positions by an arbitrary winning parse.
5. **Custody checks.** Use mock records only, with duplicate aliases, wrong file digests, missing panels, a crop spanning two rows, a multireading disagreement, absent authority and anonymous exclusion flags. Expect exact accept, reject or stop decisions from §§2 and 8. No real screening. Test any separately held screen only within its authorization. A leak, incorrect custody decision or discrepancy in exact replay stops both arms.

Apply §3.4 to every applicable positive and negative stratum. For deliberately corrupted alignment rows the negative target is rejection of the affected raw mapping. A deletion, wildcard or compensating corruption makes the full positional mapping uncertifiable. Score these rows for false confident links in the affected region and abstention, outside the positive link-recovery denominator. Report the loss of every otherwise readable position on those rows. On intact rows and on unaffected geometric targets the recovery gates still apply. Score challenge-specific positions separately so easy cases cannot bury a failure. For genuinely unidentifiable fusions score abstention at the true hidden boundary. For compensating errors report exact raw-offset recovery at displaced still-visible positions separately, including the number of whole rows withheld. If the positional linker cannot detect such errors, it can fail B before any manuscript score. There is no waiver. Record the complete procedural fixture specification and its hashes at implementation lock, including native dictionaries, forward raster rules and exact truth labels. No manuscript-trained templates.

### 6.3 · Staged validation and precision

No batch may run under this draft. If authorized, use PCG64 and SeedSequence [20261226, batch, model, phase, replicate]. Batches 1 and 2 are the standard and masked-layout books. Models 1–9 are Single-spacing, G0–G5, Two sizes random and Two sizes planted, in that order. Phases 1 and 2 use disjoint streams. Replicates start at 1. Challenge suite batch 3 uses family number, phase 2 and face number in the last three fields, appending H, split code (1 calibration or 2 evaluation) and class code (1 A or 2 B). Freeze generation order including all rejection draws. Neither method has access to generation seeds or labels during measurement.

First run the standard truth recovery checks and then challenge validation. For batch 2 supply only anonymous sheet and class codes, selected row slots, lengths in forms, layout structure and missing-position masks. Generate separate masked books for each method’s retained layout. Preserve all breaks and masks. Transfer no actual gap widths, signs, locations or scores. Render new pixels with the specified synthetic pitch for breaks and apply the same blind workflow. Recreate each calibration quantile within each synthetic book. Also report the fixed 0.45 rule separately. For generated readings omit only editorial corroboration and alternate-transcription vetoes. Retain algorithmic link loss, masked losses and the missing-link bounds. In batch 2 report recovery against observable truth before applying imported masks, then apply masks before decisions. Do not count deliberately masked positions as extractor errors. No actual target scores are released until validation is complete.

1. **Build the nuisance limit.** For both methods and every geometry, batch and class run 200 phase-1 books. Use the same 200 books for both classes within a batch and geometry. A replicate supplies the full-roster D and the maximum roster-check D for its class. Require ≥190 usable per cell. Set L to the maximum of 3 pp and the linearly interpolated 97.5th percentiles of maximum D over all these cells including both methods. Lock one common L for the primary analysis. Give each alternate ruler its own identical procedure. Do not estimate L from the manuscript result. This guards only against the modeled geometries. Even a B pass cannot exclude other effects of sign shape.
2. **Validate independently.** Run 200 phase-2 books per model and batch. For each method, each class and the combined decision, require ≤10 positive A decisions on Single-spacing and ≤10 positive B decisions **per negative model**, including each of G0–G5, Single-spacing and Two sizes random. Require ≥160 A passes on each two-size model and ≥160 B passes on planted pairing with L applied. Require ≥190 usable per model per relevant arm. Lack of adequate detection or specificity stops the affected arm as UNANSWERED before primary scoring.
3. **Report precision before claiming a negative.** For each batch-2 model and class publish the retained sheets and turns, median D, 2.5th and 97.5th percentiles of D, 95th percentile of absolute D under the independent two-size model, median and 95th percentile of the roster sensitivity span, and counts cleared, unresolved and reversed under §7. Include the percentage of full sensitivity ranges strictly within ±3 pp and the fraction of planted ranges clearing L. Report empty cells. These are design operating characteristics under known generators.
4. **Enable a negative only if demonstrably attainable.** Three points is a proposed practical resolution, not an estimated precision. Require ≥160 of 200 bounded negatives in **each** batch, class and joint decision for A under Single-spacing and B under Two sizes random. For a B equivalence claim also require the batch-2 95th percentile of absolute null D <3 points per class. Failure disables that negative verdict. Never widen the band to obtain an answer. Unusable books count toward the denominator but never as successful detections or exclusions. For simulation validation apply the numerical §7 rules without the validation gates themselves.

For validation, evaluate each method’s own §7 numerical decision first, with no recursive validation requirements. Also report the joint method decision on the paired standard books. A masked frame derived by one method cannot stand in for the other. For the primary decision both methods must pass their own validation. Keep each failed gate visible.

### 6.4 · Sensitivities

Run S end to end, including its own guides, layout, segmentation, cutoff, linkage, training counts and bounds. Preserve the initial roster. Report each method on its own available support and on common rows and sheets, with all losses. Recompute common-row partner sets and apply the floors. No re-estimation of thresholds from evaluation. Repeat A at bandwidths 0.05 and 0.08 and B at calibration percentiles 75 and 85. Repeat both bands at 0.10–0.90H and 0.20–0.80H, varying one setting at a time with a fresh calibration-only ruler. Do not choose the most favorable variant.

Repeat B in IT2a-n and reduced RF1b separately, retaining native encoding, a fresh calibration table per reading and the same image decisions. No unreported complete-case restriction. Missing loci stay missing. For each alternate, recompute ZL on their common rows. Apply primary mapping and coverage floors to each common roster. A supported reversal relative to common ZL gives MIXED. For partial coverage below a floor, or a wholly absent reading, retain a labelled ZL-only decision and report cross-reading transfer UNANSWERED. Do not fill an absent alternate from ZL. An alternate reading can never rescue the primary decision.

## 7 · Fixed-roster decisions

**Scope.** Four Currier B evaluation sheets occupy just two two-sheet cells. Drawing twice with replacement from two sheets gives three possible multiplicity patterns per cell, hence nine joint patterns. Increasing the number of draws adds no distinct configurations. Use no extreme-percentile bootstrap. Make a finite-roster decision conditional on the frozen training material. There is no population confidence interval, p-value, claim of independent replications or across-scribe generalization.

**Representation.** Apply all support requirements to the full eligible roster for each arm separately. Require ≥10 contributing evaluation sheets overall, including ≥6 Currier A sheets spanning both eligible sections and ≥3 quires, and all four Currier B sheets, E-1, E-2, M-2 and M-4. A missing B sheet gives UNANSWERED for that class. Publish whatever estimates survive, including all sheet and quire estimates. A sheet's rows cannot increase the independent sheet count.

**Stability sets.** For Currier A inspect the full roster and every leave-one-quire-out subset. For Currier B use the full four, each two-sheet quire, and each of the four one-E plus one-M pairs. These are overlapping checks. Do not rerun sample-size floors on intentionally reduced sets. Keep full-sample eligibility and calibration fixed. Recompute the equal-sheet density and F for A, and equal-sheet O, T, D and the same-row check for B on each subset. Show all values and minima/maxima. Undefined reduced metrics give UNANSWERED.

| Arm | Positive on a roster | Bounded negative on a roster |
|---|---|---|
| A | V ≥0.20 and F ≥0.50 | V <0.20 and F <0.50 |
| B | O >50%, D > L and same-row matched D >0 | Strictly −3 < D < 3 pp, or clear reversal D < −3 pp. Either requires positive editorial D. |

Apply the §5 missing-link limits to Arm B before declaring a category. An interval that straddles decision regions forces UNANSWERED. Require the same positive or negative category throughout each class's stability sets. Do not pool a reversal with equivalence. For B, **3 ≤ D < L is UNANSWERED**, as are D = L and D = −3. This applies even if a historical benchmark is met. A roster outside both decision regions is unresolved. A combination of opposing decisive results is MIXED. When there is an unresolved roster, missing required evidence or failed validation, UNANSWERED takes precedence, with any split outcomes separately logged.

**Combine within each arm.** Both classes positive gives PASS. Both supporting the same bounded negative gives FAIL for that specified prediction. Opposite decisive class results or equivalence in one and reversal in the other give MIXED. An unresolved class gives UNANSWERED, with the other class retained in the report. For otherwise decisive A results, crossing the 0.20 depth threshold under an adequately supported sensitivity gives MIXED. For a B pass or clear reversal, a change of sign or loss of the primary decision region under such a check gives MIXED. For a B equivalence decision, require sensitivity point estimates to remain within ±3 points or report MIXED. A missing required method check or inadequate primary coverage gives UNANSWERED. A missing alternate transcription is a stated limitation, never positive evidence. No sensitivity may upgrade a primary result.

**Across methods.** Apply the rules separately. Require the same decisive category from P and S on their own and common support. A missing required method, a failed relevant truth gate, insufficient common support or an unresolved required interval gives UNANSWERED for that arm. Conflicting supported decisions or a supported switch between reversal and equivalence give MIXED. Agreement preserves the decision. Report P and S estimates, disagreement counts and overlap even when no joint verdict survives. Never average the methods, take the more significant result or count them as independent replications.

| A | B | Joint interpretation |
|---|---|---|
| Pass | Pass | Two repeatable gap scales coexist with an ordering advantage recovered using image-defined cuts. Historical word status stays open. |
| Pass | Fail | Physical spacing classes survive. The predicted ordering advantage fails at the specified resolution. |
| Fail | Pass | A physical cutoff retains information even without two distinct peaks. Consider a continuous spacing convention or residual shape effects. |
| Fail | Fail | Retire both operational predictions at this resolution. A transcriber contribution remains possible. |
| Mixed or unanswered | Any, or vice versa | Preserve each verdict. Name the failed gate or disagreement. No combined claim. |

Stop on failed custody, leakage, unexplained hash changes, a custody fault or broken measurement gates before either primary score. A later arm-specific failure need not cancel an independently valid arm. For an adequately measured null retire the tested prediction. For inadequate sensitivity mark it closed for now. No retries, relaxed exclusions or retuning on evaluation material.

## 8 · Pre-run lock and release order

**Current state.** This is a review request. It defines a proposed procedure. No study code has been run, and no execution lock is being asserted. A hash of this Markdown authenticates only the proposal. A future implementation requires separate authorization under the governing records. No study script, pilot, fixture generation, synthetic validation, scan processing, sampling or scoring now.

**Machine-enforced preflight.** Require the §2.1 source relations and §5.1 inventories before lock. Before the first authorized execution, including any synthetic run, create an immutable UTF-8, key-sorted canonical JSON manifest and SHA-256 digest outside the working tree it covers. Pin this design’s source commit and exact bytes. List complete source trees by commit and file digest, container image digest, interpreter, native dependencies, deterministic math settings, platform, thread count, unit conventions, parser grammars, literal inventories, renderer and truth specifications, tie rules, test fixtures, access policy, source and alias manifests, roster, split, salts, random streams and exact command sequence. Pin master seeds, derivation order, deterministic worker ordering, sealed key commitments and all permissions. Hash the canonical representation of each of the following lists even when empty.

| Field | Required v1.4 value |
|---|---|
| Study model IDs, weights and inference settings | Empty lists |
| Study prompts, system messages and tool templates for model calls | Empty lists |
| Stochastic reader seeds | Empty list |
| Randomized generator inputs | Complete §6.3 streams, draw order and pinned generator implementation |
| Sampling and blinded identity inputs | §2.3 salt, ordering and sealed identity-key digest |

No inference endpoint, external model, human labeling or ad hoc AI review enters the pipeline. A nonempty model or prompt list requires a new preregistration. Hash deterministic custody, exclusion, screening, parser, image, scoring and reporting code separately. Reject untracked executable inputs, unresolved placeholders, mismatched hashes and unapproved authority scopes. A hash alone cannot confer authority. Verify the explicit decision records against the pinned cohort and permitted operations. The separate screen defaults to disabled. Its absence forbids that operation even when the remainder is approved.

**Blinding and sequence after authorization**

1. Verify the lock in a clean environment before any study command. Use isolated offline workers with read-only allowlisted inputs and distinct write-once outputs. Deny network, shared caches, writable source files, lookup-key access outside custody, feedback to earlier stages and case-by-case intervention. Seal per-stage file digests, input/output schemas, environment and an append-only access log. Deterministic replay must match canonical outputs exactly. A discrepancy stops release.
2. Run authorized standard book truth checks followed by challenge checks with fresh anonymous keys. The scorer alone compares frozen predictions to hidden truth. No tuning. Stop failed arms. Complete the sealed native archive and exclusion checks before any manuscript measurement. Freeze the roster and transfer anonymous calibration inputs only.
3. Run P and S in isolation. Lock calibration geometry, layouts, gates, thresholds and sensitivity settings for both. Then and only then process evaluation geometry. Seal all inventories, missing positions, paragraph edges, pre-link partner graphs and weights before exposing any strings to the late linkers. Neither link worker can send data back.
4. Lock calibration and evaluation mappings separately. Freeze training tables using only calibration. Recheck support, missing weight and masked layouts. Complete batch 2 and the full nuisance and precision gates before target scoring. Apply the editorial comparison only after sealing physical scores, using a separate final program. No editorial decision can alter an image file, mapping or physical score.
5. Publish manifest and output digests, nonidentifying coverage and losses, thresholds, controls, both methods’ decisions and each stop. Keep embargoed identity keys and screening information sealed. No fresh run with changed settings or post-score repair. Any substantive change needs a new reviewed version.

**Review priorities.** Check the exact missing-value rules in §3 and the two pre-lock stops in §§2.1 and 5.1. The short-paragraph scenarios in §2.4 are planning calculations. The reviewer’s probabilities have not been independently reproduced. No exception or execution decision is requested by this review.

**Governing records** · [Study 3 assignment](../README.md) · [Adopted rules](../../../AGENTS.md) · [Authority v2.3](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v2.3_2026-12-21.json) · [Baseline erratum](../../../SCIENTIFIC_REASSESSMENT/EXTERNAL_REVIEWS/VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_STATUS_AND_ERRATUM_2026-12-25.md) · [Boundary input checksums](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/Replay.md).

Senior v9.3 remains active. The eight holds, the overlap freeze and the closure of Physical Boundary remain in force. Study 1 and Junior remain separate.

## Appendix A · Independent mathematical check of the shape objection

**Paper derivation, no simulated or manuscript result.** A sloping or recessed edge changes the white interval selected by a ruler. With independent signs, that selection can still make the observed neighbours more likely than the exchanged ones. This possibility bears directly on the proposed ruler. The old 62.29% score used editorial spaces, so an effect in this model cannot by itself explain that observation.

Use the continuous approximation to v1.0 with pitch clearance 0.15, Gaussian jitter σ = 0.08, a fixed cut c = 0.45 and negative clearances redrawn with IDs held fixed. In body-height units let mᵢⱼ = 0.15 + rᵢ + lⱼ. Write Φ for the standard normal cumulative distribution function. Conditional on an accepted nonnegative clearance, the probability of a wide gap is

```text
wᵢⱼ = Φ((mᵢⱼ − c)/σ) / Φ(mᵢⱼ/σ)
pᵢⱼ = πᵢ πⱼ wᵢⱼ / Σₖₗ πₖ πₗ wₖₗ
```

Here π is the independently drawn sign distribution and p is the distribution among selected ordinary joins. In the infinite-training limit, two independent joins whose endings are i,k and beginnings j,l give competing products pᵢⱼ pₖₗ and pᵢₗ pₖⱼ. For distinct rows and columns of this probability table, each assignment occurs in two orders. Giving half credit to ties, the gain over ½ for that rectangle is the absolute difference of these products. Equal endings or beginnings contribute no gain. Summing gives

```text
O = ½ + sum over i < k and j < l of |pᵢⱼ pₖₗ − pᵢₗ pₖⱼ|
T = ½   for independent unselected turns by exchange symmetry
D = 100 (O − T)   percentage points
```

Strict gain requires a nonzero determinant somewhere. Selection weights that factor into a pure left term times a pure right term give zero. Additivity of the unthresholded widths alone is insufficient to guarantee a positive effect. The normal CDF argument also needs to account for the redraw denominator.

**Two equally frequent levels per side.** The four selection probabilities are approximately 0.000091, 0.10565, 0.10565 and 0.89435. The single normalized determinant gives

```text
100 × |0.000091 × 0.89435 − 0.10565²| / (0.000091 + 2 × 0.10565 + 0.89435)²
≈ 0.91 percentage points
```

**Eight equally frequent levels on each side.** Taking 0, 0.20/7, …, 0.20 on both sides, reorder columns by increasing trim. The unnormalized matrix entries depend on i+j, with indices 0–7. A rounded hand check gives the following successive weights for sums 0–14.

```text
0.00009  0.00035  0.0012  0.0037  0.0101  0.0248  0.0540  0.1057
0.1860   0.2960   0.429   0.571   0.704   0.814   0.894
```

The weighted cell total is about 13.6. Summing absolute unnormalized minors gives roughly 13, hence an advantage of about 100 × 13 / 13.6², or **roughly seven percentage points**. This is an approximate hand calculation for one specified range.

### Supplied eight-bearing example

The supplied parameters now specify the previously unresolved example. Use equally frequent independent signs, eight equally spaced trims 0, 0.05, …, 0.35 on each side, base clearance 0.10H, SD 0.08H, cut 0.45H and redraw of the jitter only until clearance is nonnegative. Sort each side by increasing trim. For indices i,j from 0 to 7 put s = i + j. In the continuous limit,

```text
w_s = Φ(0.625(s − 7)) / Φ(1.25 + 0.625s)
Z = Σ from s=0 to 14 of (8 − |s − 7|) w_s ≈ 32.00
pᵢⱼ = w_(i+j) / Z
```

Grouping the absolute minors of the unnormalized weights by larger row index k = 1 through 7 gives approximate subtotals 0.20, 1.21, 4.12, 10.17, 20.27, 34.31 and 50.27. Their sum is about 120.55. Thus **100 × 120.55 / 32² ≈ +11.77 percentage points**. The discrepancy with the preceding seven-point estimate comes from changing both the range and the base clearance. The reversed ordering on one side in G5 leaves this calculation invariant under column permutation.

This is an analytic check with infinite training, independent unselected turns and a fixed physical threshold. At H = 32 pixels the 0.45H cut needs at least 15 empty columns. Finite training, rasterization, segmentation, linking and a calibration percentile all change the operational comparison. **No manuscript effect has been explained by this calculation.** The historical +11.22 points were measured at editorial separators. Neither figure is a target or a substitute for blinded controls.
