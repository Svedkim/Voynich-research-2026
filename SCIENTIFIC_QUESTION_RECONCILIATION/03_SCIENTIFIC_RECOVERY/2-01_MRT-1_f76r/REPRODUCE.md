# Evidence package · f76r

The [source manifest](source_manifest.json) records the exact original inputs and file digests. The archive of this study contains the report, annotated plate, two separate mark inventories, two separate prose inventories, an earlier roster, a bounded transcription extract, all derived tables and the analysis scripts. Retrieve the original TIFF from the named part 08 archive for image measurements. Its binary is not duplicated in this package.

## Replay with the original image

Use Python 3.10 or newer, NumPy and Pillow. The plate uses the DejaVu Sans and Serif font families. The recorded run used Python 3.12.16, NumPy 2.3.5 and Pillow 13.0.0. From the evidence directory, run the following commands with the extracted source TIFF path.

```sh
python make_masks.py MS408_f76r_Yale_1006210.tif masks
python replay.py MS408_f76r_Yale_1006210.tif replayed
python plate.py MS408_f76r_Yale_1006210.tif replayed
```

The masks are for auditing the views. Replaying the script uses the recorded readings. It cannot recreate independent visual judgments. The readers were separate model sessions given only a masked crop by instruction. File-level restrictions were unavailable. Each reader worked without the other records, the original commission, the expected count or the prior transcription labels. The coordinator saw the unmasked folio to define the gutter and checked it again after the readings. No image reader assigned a mark by matching its transcription.

The historical v3 manifest uses the archive alias ending in part08(2).zip. The live canonical file ends in part08.zip. Their SHA-256 values match. Select the TIFF by filename and Yale ID. Source order in a ZIP listing can differ from manifest sequence. CRC, byte counts, the separate extracted-image SHA-256 and native 2793 × 3769 grid agree.

## What is a measured value?

* In observations, mark and trace boxes use native x and y with the upper left as origin. Trace IDs are local to each reader. The crosswalk uses the union of boxes for the same clear mark and the mean anchor. Reader-pair votes are ordered M1/P1, M1/P2, M2/P1, M2/P2. The next row is the second-nearest candidate by distance, not necessarily a plausible alternative. M09 alone met the ambiguity rule. The alternate comparison moves that sign alone and preserves every line. Exact pairing, mask geometry and the original hypotheses are documented in [measurement rules](measurement_rules.md).
* Lines use physical prose order. In line inventory columns, photo descriptions come from prose reader one and remarks from reader two. The decorated opening and absence of obstacles were visually reconciled and explicitly encoded for this folio. Advance is blank on the opening. Values in the spacing image are diagnostics. Both dark-column counts and apparent gaps depend on local curvature, contrast and the chosen strip. No blank run is treated as an EVA boundary.
* The transcription extract uses Step4A paragraph index 0 and P0 loci on this one page. The raw ZL field retains alternatives, comments and separators. For example, row 24 has bracketed readings and a comma in its opening. The summary uses the inherited Step4A representation consistently. The IVTFF continuation tag is used only for retrospective checking, never as a group predictor. The prior group code has a separate column. For a source-level rebuild of the two bundled extracts use the companion script.

```sh
python extract_sources.py voynich_step4a_line_records_v0.6.jsonl voynich_transliteration_corpus_pack_v1.txt Voynich_Variable_Positions_Evidence_2026-12-08.zip extracted
```

* In comparison.csv, M and U are marked and unmarked. Proportions use 0 to 1. Positive differences indicate higher means on marked rows. Interior comparisons remove only opening and closing from group membership, keeping line features fixed. Largest and smallest shifts include zero. The absolute rank counts ties. An undefined preceding advance is skipped for that measure only. Integer translations are of the whole pattern and keep order and spacing. The two patterns contain nine marks each. Local differences are tabulated for each marked row and its available unmarked neighbors. A neighbor can contribute to multiple contrasts.
* [Prior work](prior.md) and [the commission](commission.md) distinguish recovered historical records from fresh readings. Preserve the external nulls in their own scope. A reviewer independently checked neighbor sharing, widths, assignments and offsets. No underlying hypothesis search, historical replication or corpus integration is part of this record.
