# Recovery 3-02 · Writing between drawings

**For author review · 13 December 2026 · unresolved.** The wider interval contained a longer first resumed spelling in both disjoint pairs, by two characters on f33v and three on f34r. Only two of the required eight pairs and two of four required bifolios contributed. Both are in quire E, hand 2, Currier B. The observations leave room for planned layout, context, positional preferences, sampling and actual physical constraint. No change to v8.8.48 or any historical verdict.

Read the [three-page report](Report_3-02.pdf), inspect [all 62 photographic sites](Atlas_3-02.pdf) and follow the IDs in [measurements.csv](measurements.csv), [agreement.csv](agreement.csv), [matched.csv](matched.csv) and [estimates.csv](estimates.csv). The [evidence archive](Recovery_3-02_Evidence.zip) contains the report, atlas, source notes, observer records, frozen design, tables and scripts. The 24 original observer sheets are stored separately in [packets](packets/) and covered by the repository checksum list. Photographs courtesy of the Beinecke Rare Book and Manuscript Library, Yale University, MS 408.

## Scope and timing

We chose B, resumed writing. Visible plant edges on both sides can bound an internal corridor. A would require defensible field limits and future-blind prefix endpoints. The historic gallows comparisons for C lacked a jointly confirmed close match across positions. We leave stopping, final form, shortening, gallows selection, overhead and upper-left clearance untested. The two gallows archives share their discovery roster. The archive notes in senior.md and historical.md map all ten question entries and distinguish the sources reviewed from the evidence newly collected here.

1. Two calibration readers measured DM1 separately before viewing DV1. The standard in out/cal_standard.md required at least four of six developmental cases in each measurement task. All six f2r cases met the numerical tolerances. On D06 both included a detached mark with uncertain affiliation. Agreement does not settle its attribution.
2. From Step4A metadata we fixed seven herbal pages on seven sheets, one page per sheet. We kept every P0 internal interval between successive drawing markers on those pages. No inferred page margins or open-ended corridors. The 62 occupied intervals give no denominator for empty spaces or the choice to resume. Historical exposure to the same manuscript is possible. This is fresh annotation, with no claim of a pristine holdout.
3. The protocol, roster and calibration were fixed before viewing evaluation photographs or individual opening scores. Historical target identifiers indicated limited model coverage. Registration followed the freeze. The coordinator could see the originals and identifying text flanks while placing the panels. A separate registration review checked ordered runs and neighboring readings. All 62 were located without moving a site. Faint contours remained subject to veto. The interruptions include native misalignment markers, retained explicitly in the table.
4. Separate model contexts read the shuffled packets. The two masked readers reported using RM1–RM11 only, accepting 39 and 44 sites respectively. Two other readers assigned RV1–RV11 accepted 42 and 39 edge pairs and 28 and 24 ink boxes. The independent transcription extraction used the fixed loci and archived scores without geometry. The geometry script took only the form eligibility flag and keys from that extraction. It fixed pair IDs before the outcome join. A separate review reconstructed the matches and identified cross-panel visibility. Reviewed evidence includes the investigators’ activity reports, record coverage, file digests and packet geometry. This is instruction-based separation within a shared environment. The investigators share a model family. Access controls and exhaustive read logs were unavailable.
5. Each target band was hidden in its own masked panel. Other panels showed the central 21 px across all 23 accepted widths and the full 49 px band across 16, including all four primary sites. See out/exposure.csv for the specific IDs. The audit checks geometric coverage in other main panels. It cannot determine recognition or use. Visible readers could veto uncertain sites, so selection could depend on the written forms. No replacements or post hoc corrections were made.
6. The sequential records in out/cal.sha256, freeze.sha256, registration.sha256 and pairing.sha256 document the frozen inputs at each step. They are integrity checks without external timestamps. The two publication copies are identical. No experiment was extended.

## Reading the evidence archive

- out/plan.md gives the complete comparison and decision rule. The raw observer records are calA/B, visA/B, maskA/B and visibleA/B in out/ as CSVs. Developmental IDs start with D. Evaluation IDs start with R. Registration notes are in registration.csv. In agreement.csv, agreement includes joint uncertainty. Numerical discrepancies use only jointly confident calls. The tolerance count is joint across fields.
- Coordinates start at the upper left of each native TIFF. Add x0 or y0 to local main-panel coordinates. The body midline is y = 90 in a 1,000 × 180 px evaluation field. The adjacent body-height strip starts at sx, sy0. L and R are inward drawing edges estimated at that midline. H is the typical height of ordinary bodies in pixels. WA and WB, means and native projections retain provisional readings, including rejected estimates. Use geometry_ok for opportunity and box_ok for ink. Read site_reason and ink_reason alongside each reader’s notes. Blank measurements are unavailable. No lower bound is used as an exact width.
- W is the accepted difference of mean edges divided by mean H. It measures one horizontal chord. The full-run ink rectangle includes tails and tall strokes. Right residual is mean R minus the rightmost ink x, which may occur at a different height. Neither realized ink nor remaining space defines W. Only 12 cases have both measures. Only R27 has both among the four primary sites.
- forms.csv and form_evidence.jsonl preserve the Step4A and native ZL3b-n evidence. Opening length counts literal Step4A characters. This depends on transcription conventions. No equivalence to pen strokes or historical units is assumed. LO1 matched superiority is secondary, with source and control count retained. Its model already uses length. A missing score has no assigned value.
- all_contrasts.csv retains 183 cross-line comparisons with a clear width difference, including 55 ties and 13 opposite cases. Five pass the matching rules and reuse six lines. The primary matched.csv uses each line at most once. Differences are wider minus tighter. The two sheet values receive equal weight. The nominal percentile range interpolates between just four resampled means. It cannot bound uncertainty across new sheets. The two similar-width pairs in role_contrasts.csv use later minus first and each includes an uncertain reading. Neither has two archived scores. They cannot resolve interruption role.

## Replay

Extract the ZIP and run these commands from the extracted root using Python 3.12.16 on Linux. The analysis needs NumPy and pandas. Image reconstruction also uses Pillow, ReportLab and DejaVu fonts.

```sh
python -m pip install -r requirements.txt
python replay.py
```

The replay verifies SHA-256 digests, removes derived tables in a temporary copy, rebuilds 14 tables and compares them byte for byte. To verify the separate observer sheets as well, use `python replay.py --packets /path/to/packets`. The observer judgments are fixed inputs. A replay cannot independently recreate those judgments.

For optional reconstruction in a working copy, place the original MS408_Yale_HighRes_partNN.zip files for 01, 03, 04, 06 and 11 in src/ beside the two bundled manifests. Source folder in Dropbox is `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. The v3 manifest comes from IMAGE_MANIFESTS under 03_MANUSCRIPT_SOURCE_DATA. The extracted image manifest comes from `/Voynich 2/30_SOURCE_MATERIAL/YALE_MS408_HIGHRES/00_MANIFEST/`. See out/photos.csv for file, archive, CRC and TIFF identities. Original TIFFs and archive parts remain at source.

```sh
mkdir -p packets
python -m out.sources
python -m out.prepare cal
python -m out.prepare sites
python -m out.plates
python -m out.report
```

The archived atlas uses native crops. Rendering with the RV packets alone retains grid overlays. To reconstruct the transcription extract from the two full original project files, use the names and SHA-256 values in out/forms.py under ../project_sources/ and run `python -m out.select` followed by `python -m out.forms --extract ../project_sources`. Run modules from the archive root. The source extracts, historical coverage and the two archived target tables needed for the standard replay are included.
