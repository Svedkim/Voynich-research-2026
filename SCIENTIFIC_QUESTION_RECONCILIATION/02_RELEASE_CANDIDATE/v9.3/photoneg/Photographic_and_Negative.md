# Photographs and limiting results

The two registers use the same study identifiers. Each source is an original CSV or TSV member of the reassembled evidence ZIP named in Sources.csv. Row numbers start at one after the header and count parsed records. The Negative_Results.csv source_rows field uses comma-separated numbers and inclusive ranges. Related sources use space-separated member#record references. Sources.zip preserves byte-identical copies of these input tables for offline checks.

## Reading the photographic observations

The register indexes 1,572 records on 246 named lines from 57 Yale scans. It links guided placements, masked grades, interval measurements, band checks, character envelopes, row geometry and contextual crops. The counts are heterogeneous. Only width_px records a measured opening. A blank width is missing or inapplicable. Zero means no clear interval under that procedure. Ranges describe sensitivity to settings rather than statistical uncertainty. The source studies supply scales, cutoffs and placement rules.

The eight studies contributing observations are Quire M, Studies 13, 15 and 16, f108, Missing Fourth, Local Placement and M-1–f108. Studies 12 and 14 supplied selection or transcription data. IPR-1 tested retrieval. These three contribute limiting results without new photographic measurements here. The index covers the principal photographic series and selected supplemental checks. Repeated settings, secondary annotations and individual pixels stay in the parent archives.

The line_key joins by manuscript line. The coordinate_key records exact Yale image and native pixel anchor for interval probes. Crop bounds use the upper left corner. Layout points follow the source tables. The Study 13 olchedy offset is the start plus two. Where a vertical band was recorded we report its midpoint. Exact anchors can recur under different bands and measurements. Conversely, different readers can choose slightly different anchors for the same ink. Shared coordinates are a conservative warning about reuse.

Of 940 coordinate keys, 97 occur across studies. The corresponding counts of recurring line identifiers and TIFF identities are 45 and 23. For example, studies revisiting f108v.52 use the same MS 408 photograph. Neither remeasurement nor a change of reader creates new manuscript material. Raw widths on different leaves lack a common physical calibration. This crosswalk checks table provenance and inherited TIFF identifiers. It does not remeasure the original scans or authorize transcription changes.

## Reading the negative register

The 17 selected findings span all eleven investigations. Each identifies a question, result, inferential limit and exact evidence rows. A missing matched control, a logically forced absence, sensitivity to measurement, a failed prediction and an underpowered comparison have distinct meanings. No row adds an independent vote against the underlying observation.

## Reproduction

Use Python 3.10 or later with assertions enabled. From this folder run the following command to regenerate both tables in a new directory.

```sh
python3 build.py --output replay
```

For independent restaging use the following command with the eleven joined archives in one directory under the names in Sources.csv.

```sh
python3 build.py --archives /path/to/archives --output replay
```

The script checks archive and member digests, reads source rows, joins scans by study, and rebuilds observation IDs and limiting-result citations. The interpretive labels are curated. The hashes refer to the upstream study packages, while the candidate manifest binds this register.
