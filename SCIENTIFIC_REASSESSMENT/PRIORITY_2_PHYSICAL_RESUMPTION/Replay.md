# Reproduce the feasibility result

The analysis uses Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Pillow 13.0.0 and ReportLab 4.4.10. The photographic scripts also use DejaVu Sans. Run from this directory in a working copy. No network or photograph is needed for the numerical result.

```sh
python results.py
python masking.py
```

The first command makes projection_check.csv, admission.csv, entrances.csv, calibration.csv, opportunities.csv, sheets.csv and comparisons.csv. The second reconstructs masking.csv from crop locations. They retain the fixed reader inputs. The code stops at the observed feasibility decision and contains no model fit. The calibration onset crops are the only entries in entrances.csv.

## Fixed observations

* [Original screen and comparison](Design.md) and [reference examples](controls.csv). All x and y positions are zero-origin pixels from the upper left. Controls use full-view estimates of near edge, far edge, next structural limit and H. K5 has a known placement error preserved in the input.
* [All nominated heights](bands.csv) come from plates.py. A 48 px vertical Gaussian background estimate sets local darkness, with a 35-level contrast threshold. Smooth the row fraction with sigma 8 px, require peak height 0.033, minimum peak separation 55 px, and greedily retain peaks at least 200 px apart inside the scan limits. The 195 retained stripes include false positives.
* [Visual shortlist](prospects.csv) stores the provisional search point x0, any detailed curtain x and early exclusion reason. x0 centres the guide, not the final measurement. The coordinator and an independent scout inspected only protected B and C pages. Nominations, projection judgments and control labels are human-readable visual records produced by model contexts. They cannot be regenerated deterministically from the TIFFs. [Panel keys](key.csv) map the mixed geometry packet to these records.
* Raw [A](geometry_A.csv) and [B](geometry_B.csv) measurements use signed horizontal offsets relative to the curtain and vertical offsets from the sampled stripe. Add the curtain to N, F, R and T for native x. Empty fields indicate unavailable readings. Provisional estimates on rejected panels cannot be used as accepted widths. Classification proceeds in order of definitive rejection, clipping, unresolved measurements, numerical checks and admission. The roster retains flags even when an earlier reason determined the disposition.
* [Onset A](onset_A.csv) and [onset B](onset_B.csv) preserve the readers' separate responses to the entrance sheet. [Later starts](later.csv) are a coordinator check after those readings, with no change to the primary answer. These development observations never enter the opportunity counts.
* The mask check counts whether the y extent of one crop intersects another registered protected stripe. It measures the overlap with the only pixels reopened by that crop. It does not inspect ink or validate the location of a stem.

## Photographic provenance and optional reconstruction

Photographs courtesy of the Beinecke Rare Book and Manuscript Library, Yale University, MS 408. The [TIFF manifest](sources.csv) records member name, native dimensions, physical bifolio and SHA-256 for all 36 source photographs. The original ZIPs remain in Dropbox under `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`.

| File | Bytes | SHA-256 |
|---|---:|---|
| MS408_Yale_HighRes_part01.zip | 466691011 | `1c8d6f238031c655cfc62f30d46372887b60b1db8f2a00fae727dc10a926cd95` |
| MS408_Yale_HighRes_part02.zip | 497019130 | `84e761ae757988faaa46a0e703cc65f335bc2929f392f972c6e351aee810edb3` |
| MS408_Yale_HighRes_part03.zip | 479704523 | `71c52a7aac177df2a61443ab843621c4e994fc0cdda0cf953a29e5f96a7503ff` |

Physical-sheet keys are transcribed from the page_id and physical_bifolio fields in voynich_step4a_line_records_v0.6.jsonl, SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b`. No transcript selection or reading is required. The outline chronology follows the v8.8.50 production-order evidence root and its [production reconstruction source](https://www.voynich.nu/extra/sp_origin.html).

Place the three untouched ZIPs in src/ to rebuild the protected screens, observer views and photographic atlas. Use one copy per archive. Compare regenerated sources.csv with the published manifest before interpreting any views.

```sh
python plates.py prep
python prelim.py
python panels.py
python results.py
python masking.py
python detection.py fixed
python detection.py wide
python atlas.py
```

The original scout and coordinator used the masked screens, including smaller contact sheets and enlarged strip views. The 51 sampled guides are regenerated from the frozen nominations. Geometry packet G1–G9 collects the U panels, four per plate. Onset packet entrance/views.png shows five local heights horizontally. The three central heights from cyan to orange are scored. For controls the full reference H and F set those guides. The optional wider views extend to the registered right limit. Atlas.pdf resizes source panels and labels them for review. It does not reveal pilot outcomes.
