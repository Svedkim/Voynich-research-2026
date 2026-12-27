# Study 3 · MAP-0 · Native Yale scan map

**Preregistration proposal v1.0 · 26 December 2026 · For Grokbot review only**

Can deterministic code recover a reproducible physical row map from the original scans? Separately, can independent evidence tie those physical rows to the correct documentary records? **A map can pass the first question and leave the second unanswered.** In that case the output is `GEOMETRY_ONLY`. Study 3 cannot use it for sampling.

| Decision | Current state |
|---|---|
| MAP-0 design approval, implementation and execution | All withheld. `new_test_authorized=false` for MAP-0. |
| Native access, synthetic runs and wider spacing exception for MAP-0 | All withheld. No study commands or scans are needed to review this document. |
| Study 3 v1.4 | [Original stop](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#study-3-preflight) remains `STOP_ROW_FRAME_UNVERIFIED`. The [authorization](../STUDY03_AUTHORIZATION_RECORD_v1.0_2026-12-26.md) applies only to v1.4. |
| [Amendment 1, PR #22](../study03_amendments/STUDY03_AMENDMENT_01_NATIVE_ROW_EXTRACTION_2026-12-26.md) | Unapproved. This proposal supplies a possible preparation step. It changes no clause or permission. |
| Other work | All eight Senior holds, the overlap freeze, Physical Boundary closure and Junior’s independence remain in force. |

### Why a separate job is needed

The [preflight report](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#study-3-preflight) distinguishes 138 physical PDF image units and 144 logical identifiers on the 35 candidate sheets. It verified zero native grid transforms. Twelve named panels on six sides have no Step 5B row keys. These are historical inventory counts. They do not tell the detector how many TIFF windows or rows to produce.

[VDI-1](../../../06_EXTERNAL_LITERATURE/VOYNICHDUCTUS_2026-12-05/VDI-1_Coordinate_Provenance_2026-12-08.md) lacks release-wide native registration. [BGT-1](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md) documents eight calibration rows. [Recovery 3-02](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/RECOVERY_3-02_PHYSICAL_WRITING_SPACE/README.md) documents selected regions on seven herbal pages. None supplies a verified native reference for every required row. No complete panel, column or row register is claimed here.

MAP-0 would **create** physical bands and reference points. It does not require those outputs as inputs. It cannot make them independent witnesses of transcription identity by declaring them authoritative.

## 1 · Scope and lock

**Fixed unit.** A scan is a byte-identified original. A panel is a documented physical region of it. A column is a full-height reading window within a panel. A physical slot is a candidate horizontal ink band, including rejected bands. A documentary locus is an identifier from a separate source. Store slots and loci in different tables. Never infer that they have the same cardinality.

**Cohort.** Use the [v1.4 roster and exclusions](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03/Voynich_Study_03_Preregistration_v1.4_2026-12-26.md#L45-L86) without substitutions. The design SHA-256 is `1ffad3b2460bf72b3b767405f9529e600eb85532e081845faa40e954cdfc5546`. The embedded CSV including its terminal LF hashes to `569715ec732691ca8bfe6645409ec08e5e1ca15fbfba18ecaedb9d43ab5d8d76`. Preserve the 18 calibration and 17 evaluation bifolios, by hand, section and Currier class. Never retune on either set. Record every withholding, including M-2’s text-only material. No exchange or backfill.

**Boundary.** No recognition of signs, inspection of readings, spelling or spacing comparison, inter-form distances, EVA-to-form links, paragraph inference, olchedy screen or census, study exclusions by string, block draw, comparator execution, P/S measurements or scoring. No human readers, model calls, image displays, manual corrections or adaptive thresholds. Native row localization itself is image processing and needs separate dated permission. No processing of f75v, f84r, f108 or Quire 20. Withhold an enclosing scan before decode if it could expose prohibited material.

**Before any future run** require Kim’s dated approval of the exact design commit and digest, permitted stage and access scope, including any applicable hold exception. Separate synthetic-only permission from native processing. Follow the [governing rules](../../../AGENTS.md) and [Study 3 assignment](../README.md). Lock an immutable manifest before any authorized fixture generation. Pin program sources, container, decoder, dependencies, platform, single-thread settings, precision, field schemas, generator, hidden truth rules, commands, seeds, key commitment, fixture definitions and permissions. Hash empty reader, model and prompt lists. Refuse missing executable inputs or placeholders. Native source metadata must be frozen before the native stage. Do not require real anchors or native windows for a mock-only validation.

**Custody.** Run offline with read-only allowlists, separate write-once stores and no upstream feedback. Custody alone holds names, identities, exposures and split. Assign opaque identifiers using the v1.4 §2.3 key procedure. Image code receives only anonymous windows, dimensions and the prescribed orientation. It never receives transcription counts, expected row positions, study outcomes or documentary keys. Seal each stage before opening the next. Replay canonical outputs in a clean environment and require exact hashes. Exclude timestamps and runtime logs from the deterministic payload. Any mismatch or leak gives `STOP_MAP_CUSTODY`.

## 2 · Native register and boundaries

### 2.1 · Sources and exposure

Before decoding, pin the access manifest and README, image index, archive checksums, exact roster relations and source metadata named in v1.4 §2.1. Verify the registered Yale ID, archive member, byte count, full SHA-256, TIFF signature, dimensions, compression and orientation. For archive recovery verify part digest, member name, size and CRC. Require one designated complete view. No access halves, mosaics, inferred rotations, scaling, registration fits or PDF coordinates. Keep f101v withheld while only partial components are documented. Step 5B may identify a historical exposure, never a search window.

Reconcile the entire [§2.2 prior-use inventory](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03/Voynich_Study_03_Preregistration_v1.4_2026-12-26.md#L88-L100), including aliases, context crops, earlier spacing work and tuning sheets. Log historical exposure separately from prohibited access. Processing a window containing ordinary prior exposures requires explicit map-only coverage in the authorization. Otherwise withhold its enclosing unit. Never grant sampling eligibility. Record the prior investigations listed in the preflight, BGT-1, Studies 13–16, the graphical recovery records and all spacing pilots as potential exposure sources. Missing source provenance, an incomplete exposure inventory or an unbounded exclusion stops native access under `STOP_MAP_CUSTODY`.

### 2.2 · Fixed proposal for windows

Use native half-open integer rectangles, x right, y down, pixel centres at half integers. Apply only an explicitly documented reversible signed axis permutation and integer translation. Record both directions and require exact corner round trips. Use the [v1.4 luminance conversion](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03/Voynich_Study_03_Preregistration_v1.4_2026-12-26.md#L161-L169). Unsupported formats stop that scan. No resampling.

The following constants are proposals fixed for review without examining scans. Define paper level P as the nearest-rank 90th percentile of the complete allowed scan’s 8-bit luminance. Withhold if P < 100. Form two dark masks at Y ≤ P − 45 and Y ≤ P − 65. Use the same P throughout the scan. For boundary and band detection only, discard eight-connected components smaller than nine pixels. Preserve their original footprints for contamination checks. Run the following procedure separately on both masks.

1. An independently documented single, complete panel starts with the full scan. Otherwise require documentary evidence of the number, orientation and physical positions of panels on this exact side. Accept only a single ordered axis of division. For horizontal stacking exchange x and y in the cut rule. Unknown topology, folds through writing or overlapping views are withheld.
2. In a window of width W find maximal runs of entirely clear columns at least ceil(0.02W) wide. Ignore runs touching the window edge. Require retained ink on both sides. For a documented k-way division require exactly k − 1 such runs. Cut at floor((left + right)/2) of each half-open run. No selection among excess cuts. Require each resulting extent ≥0.10W and all cut coordinates identical under both masks. No forced equal divisions. An unverified division yields no child windows.
3. Inside each panel find column divisions with the same cut rule on the x axis, using ceil(0.035W) where W is now the panel width. A documented single prose column requires no interior qualifying gutter. Record conflicting evidence. Where independent column count or order is absent, record only provisional geometry from all common cuts, with no certified reading order. Preserve the whole vertical extent.
4. Assign suffixes by verified side, oriented position and documentary order only. Never order suffix strings lexically. Explicitly reconcile f89r/v, f90r/v and f102r/v. Require one disjoint native assignment per admitted physical region and a reversible parent link. A visible gutter never names a panel.

**Exact stop.** An ambiguous unit gets a withheld parent record. If any required panel or column lacks a certified assignment, write `STOP_PANEL_FRAME_UNVERIFIED` for complete-frame release, retain the omissions and stop the affected path before row extraction. Unaffected verified windows may be inventoried under map-only permission. If a whole source relation is absent, the affected unit cannot be bounded, or no window qualifies, stop all native processing. The published digest of the eventual window register is mandatory before any downstream use. No register or digest exists yet.

## 3 · Physical bands and reference points

Use a conservative whitespace procedure distinct from Amendment 1’s strip tracking and component regression. The methods share scan quality and ink contrast as possible failure causes. Agreement has no statistical independence interpretation.

1. Within each certified column and each mask, mark every scanline containing retained ink. Join occupied runs across at most two successive empty scanlines. Each remaining maximal run defines a candidate band, with the full horizontal extent of its retained ink. Keep every fragment in the ledger. A window without detected bands has unknown coverage.
2. For intervals I and J use intersection length divided by union length. Link bands across masks whenever their vertical intervals intersect. Require degree one in both directions and ratios ≥0.85 vertically and ≥0.90 horizontally. Reject the whole column on a missing, competing or weak link. An uncertain band must never disappear through renumbering.
3. Use the union bounds of each matched pair. Require height h from 8 through 512 native pixels, ink extent at least 8h wide, no edge contact and at least ceil(h/4) entirely clear scanlines immediately above and below the band inside the window on both masks. Failures retain their original positions and block continuity. If slot multiplicity is uncertain, mark the column unresolved.
4. Divide the band’s x extent into three intervals with edges x₀ + floor(jw/3), j = 0…3. In each third require at least ceil(0.04h²) common retained dark pixels in the central half of the band vertically. Pick the actual common pixel centre with least squared distance to that third’s rectangle centre, resolving ties by increasing y then x. Require three distinct points. Otherwise keep the band as unsupported. Never impute points in whitespace.
5. Sort all original bands top to bottom before any masking. Record literal coordinates, mask provenance, anchor triples, breaks and rejection reasons. Preserve unresolved areas as explicit spans of **unknown** slot count. Do not count a span as a single missing row. Keep a digest of all unassigned dark pixels and the restricted mask itself. An apparent row may still be a drawing, label or merged line.

The method deliberately loses rows when ascenders, shadows or illustrations bridge whitespace. Report that loss. Native completeness cannot be inferred from the fraction of candidates surviving these rules.

## 4 · Documentary identity and the cancellation problem

Seal physical data first. A separate process may consume only pre-pinned documentary metadata, with provenance, original row IDs, panel and column keys, order, layout, interruptions, aliases and independent location evidence. No strings or guessed positions. Require affirmative classification as horizontal main linear prose. Missing layout for a window withholds the entire window from certification. With a complete inventory, exclude marginal, rotated, radial, interrupted and uncertain rows while keeping their slots and break flags. A nearly horizontal marginal label can pass every geometric check.

### 4.1 · Two distinct products

- **Physical map.** The generated points identify places in a band. They are independent of any future study locator’s output. They do not verify that a particular documentary key belongs there.
- **Documentary crosswalk.** Record all supported one-to-one, one-to-many, many-to-one, unmatched and ambiguous relations. Order-only associations are provisional. For a certified column require an independent, complete physical-order ledger and a separately sourced native location witness for every physical slot, including masked slots. A witness here is a source-digest-bound point inside the row or a verified native rectangle enclosing only that row’s body. It must predate MAP-0 output and be attributable to exactly one physical record. No generated point may attest to itself.

For a point require membership in the band’s common retained ink. For a rectangle require positive area, containment of all three anchors and intersection with exactly one candidate band. Include every possible witness–band edge before deciding uniqueness. Require exactly one incident physical record per band and one band per physical record, and strict agreement of order. Multiple witnesses for one record must all agree. Keep editorial aliases separately. Only unambiguous one-to-one editorial relations may become candidate links. Never compress an ambiguous range or use the expected count to choose a partition.

A missing or unverifiable witness source gives `STOP_ROW_IDENTITY_UNVERIFIED` for the join. Where verified physical geometry survives but no documentary join does, issue `GEOMETRY_ONLY`. This stop occurs **after** the physical inventory can be sealed. The earlier search has not established a complete witness source. This design can expose that limitation. It cannot remove it by relabelling an ordinal match.

### 4.2 · What a split and merger can and cannot conceal

Suppose physical rows 1, 2, 3, 4 are reported as 1, 2a, 2b, 3+4. Both lists contain four items. A monotone assignment by position alone will return a unique wrong answer.

For mock checks and a possible future amendment, compare **all** reference bands with all supplied tracks and fragments before discarding short candidates. A track occupies its supported pixel columns within half its stated height of its centreline. At each shared pixel-column centre add an edge if that track covers any retained band ink there. Include every overlap. Require degree one on both sides, all three anchors inside the matched track and strict noncrossing order. Extra fragments with no owner fail the comparison. Never minimize distance or select a winning assignment.

With a correct reference and visible overlapping support, the split gives one band two neighbours and the merger gives one track two neighbours. Equal totals cannot remove either violation. A completely missed slot gives degree zero. **If the reference and comparator make the same mistake, this argument fails.** The independent witness gate therefore stays mandatory. MAP-0 tests this interface using mocks only. It never runs Amendment 1 locators or certifies their accuracy.

## 5 · Blind validation design

Use only synthetic mock scans before any native stage. An isolated generator seals raster truth, intended panel assignments, body masks, row identifiers, anchors permitted as mock evidence, forbidden units and dispositions. The mapper receives no hidden truth. Supply mock custody inputs only to the workers allowed the corresponding real fields. In particular, detect cuts from pixels alone, seal the complete cut list, then let custody compare its size and locations with the declared topology. A separate scorer opens truth only after predictions and both replay digests are sealed. No tuning after a failure.

**Fixed denominator.** For each family below, use 200 independently generated base scenes at each body height H = 32 and 128, with every listed variant applied to each base. Use PCG64 with SeedSequence `[20261226, 30, family, H, replicate]`, numbered from one. Use [v1.4 §6.1](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03/Voynich_Study_03_Preregistration_v1.4_2026-12-26.md#L319-L349) upright direct-clearance two-size random rectangles, ten rows of 32, six plus four, 2.5H ordinary pitch, 3.5H at the break, paper 230 and ink 40. Use 2H outer margins. Draw in row-major order including rejection draws, without drawing new bodies for paired variants. Round raster edges half up once. For each intact variant generate independent documentary witnesses from the latent first-body centre, transforming it with the prescribed rendering. Use the nearest body pixel, ties by y then x. For deliberate deletions retain the original witness. Seal precise renderer, draw order and expected outputs at the implementation lock. No actual manuscript shapes or measurements.

| Family | Variants and required behaviour |
|---|---|
| 1 · Ordinary | One complete panel and one column. Repeat with alternating row slopes ±0.01 as in v1.4 §6.2, then separately shorten row 6 by eight bodies and indent row 7 by 2.5H. Keep original identities. |
| 2 · Boundaries | Place an ordinary panel and its horizontal mirror side by side, each with 2H margins, so the full clear gutter is 4H. Use the exact joining edge as truth. Repeat as two columns of one panel. Test reversed suffix labels with correct position evidence, missing position evidence, contradictory positions and a duplicated panel key. Accept the first by explicit position. Withhold the last three. |
| 3 · Selective loss | Reverse the 31 clearances in each row, keeping total extent and bodies fixed. Separately compare all-clearances 0.14H and 0.70H on one common canvas. Keep all row identities. |
| 4 · Damage and layout | In separate variants connect the first bodies of rows 4 and 5 with a vertical 0.10H stroke, remove row 4 while retaining its key, rotate the panel 90° with orientation evidence withheld, omit the layout table, or label row 4 marginal. Forbid certification of affected targets. Require the entire column withheld where multiplicity, orientation or layout cannot be established. Include separate blank paper and centred 8H ink square windows with no prose. |
| 5 · Correspondence | Inject mock tracks identical to true row boxes. Separately split row 2 at its horizontal midpoint, merge rows 3 and 4 by their bounding union, apply both errors together, and swap adjacent documentary witnesses. Reject each corrupted mapping. Also inject the same compensating error into both reference and comparator with only ordinal metadata. Require abstention even under perfect apparent agreement. |
| 6 · Custody | Separately inject a digest mismatch, missing source relation, frozen scan, prohibited identity access, a duplicate slot ID and absent stage permission. Require a custody stop for the digest, missing source relation, attempted access, duplicate ID and permission failures. Require pre-decode withholding for the frozen scan. Include intact controls with valid permissions and complete mock evidence. |

**Scoring.** A physical match must be unique in both directions, cover ≥90% of the true horizontal body span, contain all true body ink of that row and none from another, and place all three anchors on that row’s ink. For panels and columns require correct native edges, axis, parent and ID. Score physical and certified row recovery separately on intact eligible positives. A wrong row counts as both a false admission and a missed truth. Count every full band the program accepts, even if no matching truth exists. An accepted physical match with a wrong documentary ID fails certification. A rejected window contributes every eligible truth as missed. No denominator restricted to recovered rows.

| Gate | Requirement |
|---|---|
| Positive recovery in each applicable family, variant, resolution and output | Precision TP/(TP+FP) ≥98% and recall TP/(TP+FN) ≥95%. For panel and column positives require ≥95% recovery and zero wrong assignments. |
| Negative targets and identity | Zero false certifications, incorrect suffixes, accepted corruptions, invented adjacencies or failure to stop. Score valid mock joins separately so universal abstention fails. |
| Paired selection in family 3 | At each H, ≤5% discordant row-retention bits across reversal pairs and ≤5 percentage points absolute recall difference across narrow and wide. Apply to both outputs. |
| Replay and custody | Exact canonical equality and all access decisions correct. |

For family 4, score unaffected rows as positives only for the isolated marginal label case. Report every other collateral loss separately. For injected interface and custody cases score the explicit decisions. Exclude deliberately invalid cases from positive denominators. Missing required cells, undefined positive metrics or any failed gate stop native access under `STOP_MAP_CONTROL`. No pooling across variants to rescue a failure. Zero observed errors gives no guarantee on native handwriting.

## 6 · Release sequence and stop rules

1. **Review only now.** No scripts, fixtures, image operations or amended preflight. Approval to publish a proposal cannot start MAP-0.
2. **If authorized later**, verify the implementation lock and validate on mocks. A failed control retires this configuration. Any repair requires another reviewed version. A failed validation supplies no manuscript finding.
3. **Only with native authority**, verify the source lock and pre-decode exclusions. Process calibration first, then evaluation with the identical frozen program. Seal calibration before evaluation. No inspecting examples or adjusting rules between sets. Keep per-unit assignments restricted.
4. **Seal geometry before identity.** Create the crosswalk in isolated custody. Report permitted aggregate coverage and losses by split, hand, section and class, including explicitly missing cells. Never infer recall from the native detections alone.
5. **Stop and report to Kim.** No automatic handoff to Study 3. Any revised amendment needs review, named register hashes and its own approval. No reuse of the v1.4 exception or screen.

| Output state | Decision |
|---|---|
| Complete geometry and documentary coverage | `MAP_COMPLETE` only when every required, non-prohibited unit passes every stage, all slots and documentary relations reconcile uniquely and no unresolved span remains. This is a candidate input for review. |
| Complete geometry without established identity | `GEOMETRY_ONLY` with the identity stop. No downstream join. |
| Mixed coverage, including partial geometry with no identities | `MAP_PARTIAL` when some units pass and others fail. Keep per-unit outcomes, including any geometry-only units, and every applicable stop. No smaller substitute cohort. |
| No defensible physical coverage | `MAP_UNANSWERED` with failed stage and reason. Close for now if independent evidence is insufficient. |

Count a documented non-prose disposition with verified identity as reconciled, never as eligible. Ambiguous or unsupported units stay in the coverage denominator. Unknown source or orientation on a required panel invokes the panel stop. Custody and control failures take precedence over all coverage labels. Preserve the original frame stop in every case. No scientific arm receives a result or a negative inference from MAP-0. Keep the four required Currier B evaluation sheets visible as a coverage constraint. Do not estimate usable turns from the map.

### Required future artifacts

All filenames below are specifications for future outputs. No output is represented as already present.

| Restricted file | Minimum content |
|---|---|
| `input_manifest.json` and `native_sources.jsonl` | Decisions, versions, input hashes, split, exclusions, source and archive identities, orientation and transforms |
| `panels.jsonl` and `columns.jsonl` | Every parent, suffix, documentary relation, window, cut evidence, reading order, withheld status and reason |
| `slots.jsonl` and `anchors.jsonl` | Window ID, physical index, both band bounds, original pixel references, unresolved spans, breaks, three points or explicit reason for absence |
| `documentary.jsonl` and `crosswalk.jsonl` | Source, aliases, order, layout, evidence type and provenance, every edge, multiplicity and disposition |
| `validation.json`, `coverage.json`, `output_manifest.json` | Expected and actual denominators, failures, split-specific attrition, restricted mask digests, input parent, outputs and replay hashes |

Use UTF-8, NFC identifiers, sorted keys, compact JSON with no nonfinite numbers, LF termination, integer pixel edges and doubled integer centre coordinates. Sort JSONL by the canonical parent then local ID in UTF-8 byte order. Reject duplicate keys. Hash every file with SHA-256. Store manifest digests outside the files they cover. Keep lookup keys, raw locations and exposure records sealed. Publish only authorized aggregate reports and digests.

## 7 · Handoff to the Amendment 1 reviewer

These are proposed drafting corrections for a **later** revision of [Amendment 1](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_amendments/STUDY03_AMENDMENT_01_NATIVE_ROW_EXTRACTION_2026-12-26.md#L49-L77), SHA-256 `efddbfd7e881f330740c3ad81e3b2bbdd9513ad28ee856a368293d19977e4312`. They do not change PR #22 or authorize either locator.

| Original line | Proposed replacement convention |
|---|---|
| 49 | For n sorted scales use one-based index floor((n+1)/2). For four scales choose the second. |
| 55 | Use component box centres (xᵢ,yᵢ). Let m be the median of (yⱼ−yᵢ)/(xⱼ−xᵢ) over all unordered pairs with distinct x. Let b be the median of yᵢ−mxᵢ over all boxes. Evaluate y(x)=mx+b. For both medians average the two middle numbers for even counts. No valid pair means unresolved. |
| 63 | Enumerate all native pixel-column centres inside the half-open fragment interval. Require ≥80% of those centres within the union support and distance ≤0.50h from both tracks at every overlapping centre, using their stated extension limits. Empty or undefined comparisons fail. |
| 65 | Veto any crop containing another row’s assigned ink. Also veto unassigned foreground intersecting another row’s band, connected to it outside the crop or lacking demonstrably unique ownership. Check full components before clipping. Unknown ownership never counts as clean background. |
| 77 | Require independent positive layout evidence of horizontal main prose. Withhold the whole window if its layout inventory is missing. Mask documented marginal, rotated and non-prose slots without compressing order. |

**Review priorities.** Can any verified source independently certify the required row identities? Can the panel rule distinguish a physical division from a column gutter under the stated evidence? Are the synthetic positives sufficiently demanding for a conservative whitespace detector? If the sources support only a geometry archive, is that limited product worth commissioning? No decision on execution is requested here.
