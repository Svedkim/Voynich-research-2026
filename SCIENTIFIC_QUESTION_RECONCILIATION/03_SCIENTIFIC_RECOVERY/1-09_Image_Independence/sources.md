# Evidence manifest and reproducibility

**Authority.** [Svedkim/Voynich-Research at the input commit](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-e9a5b77253). [Repository manifest](repository.csv) lists source paths, commits, Git blobs and sizes, including the Senior entry points, supporting release records, VDI-1 snapshots, graphical closeouts and Recovery 1-03. Current authority v1.8 of 13 December points to the v8.8.49 compendium with SHA-256 `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. The v8.8.48 list supplies historical context. Current register and Batch I treatments take precedence.

## Locators within the active compendium

| Root | Records used |
|---|---|
| `scientific_question_reconciliation_v1_1` | records r8, r9, r388 and r391, recovery routes 1-09, dependency review notes D11, L02 and L05 |
| `senior_december_08_research_evidence_v0_1` | VDI-1, Variable Positions context |
| `senior_late_november_december_research_v0_1` | OCR-ATLAS, OKEODY-LABEL-PROSE, VOYNICH-DUCTUS, GALLOWS-EXACT-FRAME and GALLOWS-CLEARANCE |
| `senior_external_evidence_reconciliation_eer1_v0_1` | EER-S05 and EER-S08. External summaries retain original limits. |
| `senior_postfreeze_current_scientific_view_v0_3` | CV-08 and CV-11 with 13 December qualifications |
| `senior_scientific_recovery_batch1_evidence_v0_1` | 3-01 and 3-02, identical study lineages across archive locations |
| `active_research_state_v1_78` and `evidence_dependency_graph_v0_21` | WT-03 working theory, supported constraints and measurement limit. Star and physical measurement dependencies identified in [dispositions](dispositions.md). |
| `senior_postfreeze_october_evidence_v0_1` and `lc3_visual_prefix_extent_pilot_v0_1` | October evidence ledger and LC3 design, decision and descriptive results. Phase C via L05. |

## Original evidence and version boundaries

- [Native records](archives.csv) list the 12 Dropbox files retrieved, with local aliases, original paths, revision, byte count and provider content hash. The hash column is Dropbox metadata, separate from a plain SHA-256. The alias `ocr.md` in this index is an **input**, distinct from the report in this folder. Keep inputs in a separate directory.
- **D** · [Producer files](ductus_sources.csv) at `a80246d078ccda8f0b43b7655e952b6c7b47f304`. The [GitHub custody note](../../../06_EXTERNAL_LITERATURE/VOYNICHDUCTUS_2026-12-05/READ_FIRST.md), [schema](../../../06_EXTERNAL_LITERATURE/VOYNICHDUCTUS_2026-12-05/VDI-1_Integrity_and_Schema_Report_2026-12-08.md) and [coordinates](../../../06_EXTERNAL_LITERATURE/VOYNICHDUCTUS_2026-12-05/VDI-1_Coordinate_Provenance_2026-12-08.md) accompany the controlling native 8 December reports. The native manifest records member lists and hashes for all four archives. The original audit reused a previously verified part 04 and an earlier reading of the gesteme catalogue after custody checks. The part 04 file ID changed for an unknown reason, with the bytes matching the pin. The saved audit retains viewer arrays from mutable URLs and the Yale manifest snapshot. Its previous integrity findings were accepted without repeating archive or extraction verification.
- **T** · 4 December assessment and its evidence ZIP at `743d8a7b0e25d267e8b3cef4f76adc87f11f4e3e`. See the official notebook, selection JSON, original f57v XML, corpus record JSON and 69-position roster named in the script. The assessment supplies the reconstruction examples and packaging chronology. Training history was not recreated.
- **O** · [Atlas inputs](ocr_sources.csv) at `b90bd51af3ef5188932f7601a8f18b87f72b1e76`, plus the 3 December assessment and follow-up. The original assessment documents which files agree with the later inspected version. ZL revision and training split history are not independently established.
- **Graphical evidence** · [Study-by-study links](graphical.md) point to the imported records. VIGA_AI_RECAL_20261023_0001 and VMP-1 use the native October reports. Photographic judgments are prior observations. No reserved materials or new image readings entered this recovery.

## Reproduce the retrospective checks

Use Python 3.10 or later with the standard library and assertions enabled. Place the named native inputs under `inputs/` using the aliases above and preserve the atlas paths under `atlas/` from the pinned revision. Run from this folder.

```sh
python3 check_coordinates.py inputs/census.csv inputs/cross.csv inputs/replay.zip
python3 check_templates.py inputs/earlydata.zip inputs/replay.zip
python3 check_ocr.py atlas
```

1. [Coordinates](check_coordinates.py) joins existing page summaries, including the 176-side crosswalk intersection, and checks saved crop and assignment counts. No transform was estimated.
2. [Templates](check_templates.py) checks the declared configuration, compares existing XML and IT fields, and reconciles stored catalogue totals, page incidence and strip names. It reads only selected evidence members.
3. [Atlas](check_ocr.py) aggregates published flags, recomputes the one named f57v edit distance and checks the f102v1 records. It never runs the reader or assigns new passages.

These are retrospective bookkeeping and source-tracing checks. They do not generate independent observations. A separate scientific reviewer examined the interpretation and field limitations. No claim of a new replication, formal verdict change or corpus integration is made.
