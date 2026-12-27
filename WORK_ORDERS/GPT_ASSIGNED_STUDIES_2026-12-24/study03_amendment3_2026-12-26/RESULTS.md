# Study 3 · Amendment 3 · Repeat controls and source decision

**26 December 2026 · Synthetic gate passed · STOP_ROW_FRAME_UNVERIFIED before native localization**

[Amendment 3](STUDY03_AMENDMENT_03_2026-12-26.md) was [committed before execution](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-71309e6102). The fixed height check removed all compensating errors on the repeated synthetic scenes. I could match every candidate page identifier to a text unit, but could not verify a documentary column for its transcription lines. No Yale TIFF was opened. The two scientific questions remain unscored.

## 1 · Repeated known-answer test

The [locked manifest](INPUT.json) preserves the [Amendment 2 input definitions](../study03_amendment2_2026-12-26/INPUT.json) and hashes the new matcher. The generator, mapper, scorer, isolation, execution and runtime programs are byte-identical to the previous package. Both resolutions, all variants and the original pass limits were retained. Two isolated executions gave identical hashes. The actual rasters, supplied tracks, answer keys, ordered IDs and detector output also matched the [earlier stage hashes](../study03_amendment2_2026-12-26/receipt.json).

The pixel and supplied-track paths had the same dispositions in every cell. This table applies **separately** to each path. Each pair of values gives H = 32 and H = 128 respectively.

| Condition | Kept | Drop by count | Drop by height | Wrong usable identities |
|---|---:|---:|---:|---:|
| Clean | 200 + 200 | 0 | 0 | 0 |
| Split row 2 | 0 | 200 + 200 | 0 | 0 |
| Merge rows 3–4 | 0 | 200 + 200 | 0 | 0 |
| Split 2 and merge 3–4 | 0 | 0 | 200 + 200 | 0 |
| Split 2 and merge 7–8 | 0 | 0 | 200 + 200 | 0 |
| Per path | **400** | **800** | **800** | **0** |

**20 of 20 cells passed.** Per path the 400 clean columns returned all 4,000 lines with 100% precision and recall. All 800 compensated pixel variants that had admitted errors in Amendment 2 were rejected. The [old result](../study03_amendment2_2026-12-26/RESULTS.md) remains intact. The two paths share 400 base scenes, with five variants per scene. The replay does not increase the sample size.

The split left fragments 0.375H high in the rasters and 0.5H high in the supplied tracks. The merged box spanned 3.5H. The unaffected majority kept the median at H. Those values fall outside the fixed [0.6, 1.6] band. **This checks the designed faults.** It cannot establish that real errors always change height that much or measure how much ordinary handwriting would be dropped. The control suite was already known when the added rule was chosen.

## 2 · Why the source lock could not be issued

The [Amendment 2 procedure](../study03_amendment2_2026-12-26/STUDY03_AMENDMENT_02_2026-12-26.md) removes independent anchors and external physical slot ledgers. It still requires custody to supply the ordered documentary IDs for **that exact column**. It permits omission of an uncertain column or an undocumented shared panel. [Amendment 1 §§2, 4 and 6](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_amendments/STUDY03_AMENDMENT_01_NATIVE_ROW_EXTRACTION_2026-12-26.md#L31-L38) preserve the distinction between [an isolated omission and a missing frame-wide relation](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_amendments/STUDY03_AMENDMENT_01_NATIVE_ROW_EXTRACTION_2026-12-26.md#L71-L78). [MAP-0 §2.2](https://github.com/Svedkim/Voynich-research-2026/blob/main/WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_map0/STUDY03_MAP0_PREREGISTRATION_v1.0_2026-12-26.md#L43-L55) treats image-only column partitions without documentary count or order as provisional.

The source review and [static schema check](source_check.py) found the following.

- All 144 logical identifiers across 35 sheets and 138 historical PDF image units matched the frozen FMS1E text-unit table. The 3,236 source assertions concern page sides, image components or a system. The visual classification is page-level. Neither a complete image nor a single page-side unit establishes that the writing occupies only one column.
- Step 4A includes `page_id`, `locus_id`, `locus_type`, `line_index_on_page` and interruption metadata. Its running-text scope excludes other kinds of loci. It does not bind the page ordinal to a particular native column. The IVTFF key schema also supplies no such native column map. Merely taking a page index as a column index would assume the missing relationship.
- No alternative verified line-to-column register or affirmative single-column inventory was located in the checked source routes. Step 5B cannot supply geometry or counts under this design. The missing relationship affects the frame as a whole, including ordinary unsuffixed pages. No independent row anchors were required. Missing shared-panel bounds were not the reason for the stop.

The decision concerns these source editions. The code records the negative schema finding against pinned bytes and tabulates coverage. It does not establish that no other archive could contain relevant evidence. The static link specifications were rechecked successfully. No full execution manifest was issued. The remaining validation batches, native localization, screening, block draw, support assessment and scoring were not reached.

| Scope | Logical IDs matched before exclusions | Native columns kept | Native columns dropped |
|---|---:|---|---|
| All 35 sheets | 144 / 144 | Unmeasured | Unmeasured |
| E-1 | 4 / 4 | Unmeasured | Unmeasured |
| E-2 | 4 / 4 | Unmeasured | Unmeasured |
| M-2 | 4 / 4 | Unmeasured | Unmeasured |
| M-4 | 4 / 4 | Unmeasured | Unmeasured |

These Currier B figures describe source inventory coverage only. They include entries before the M-2 text-only exclusion. No inference about the turn floors follows. No screen, census or fallback occurred. All remaining holds and the overlap freeze stand.

## 3 · Evidence and audit trail

- [Cell results](result.json), [trace](trace.json), [examples](examples.json), [access log](access.jsonl) and [canonical stage hashes](receipt.json). Trace entries give status, number of slots, mask bits and wrong bits. The unchanged scorer labels non-count drops X. The [disposition counts](dispositions.json) come from the sealed matcher statuses. The examples file is empty because there was no fully supported wrong case.
- [Synthetic archive](synthetic.tar.xz) stores the generated inputs, truth, bands, predictions and both sets of stage digests. Identical replay payloads are stored once. [Output manifest](OUTPUT.json) and [SHA-256 checksums](SHA256SUMS) cover the release. Check the files with `sha256sum -c SHA256SUMS` in this directory.
- [Source check receipt](source_check.json). For audit, the four arguments to the static check in order are the [preflight folder](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#study-3-preflight), [v1.4 tree](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-9e2f595b69), the original FMS1E archive and the supplied Step 4A JSONL. Only the frozen payload and literal-specification checks are imported from the old preflight. The former PDF alignment gate is not used.
- FMS1E is in Dropbox under `/Voynich Manuscript/02_CORE_RESEARCH_LINEAGES/05_INFRASTRUCTURE_AND_REVALIDATION/FMS/FMS1/04_FROZEN_RELEASE/voynich_FMS1E_frozen_release_bundle_v1.0.zip`. The source is checked by SHA-256 and the embedded member checksums. Step 4A is `voynich_step4a_line_records_v0.6.jsonl` in the supplied project files. File hashes appear in the receipt. The source review included the [project inventory](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md) and the [Yale and FMS2 records](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#study-3-preflight). No underlying manuscript data or private access links are published here.
