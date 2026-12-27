# Materials, timing and replay

**Senior v9.0 · 16 December 2026** · [Parent research revision](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-a00482a711) · [Authorized proposal](PROPOSED_DESIGN.md) · [Planning record and custody ceiling](./)

## Sequence and access

1. The coordinator verified the exact design blob `9b25ecea1e0ebcedc39a1dc11de914213c475eba` and reserved all four quire A bifolios. The custodian collapsed the alternative on input and reported only capacity. The independent reviewer first read the design and supplied planning advice without seeing any evaluation data. The support ceiling became known before the coordinator adopted the numerical screen. No target-specific contextual predictions or widths were computed.
2. The coordinator examined quire A overviews and left strips, chose calibration origins and heights by eye, and generated packets from the originals. This process was exposed to calibration layouts. Ordered source rows in [nomination.csv](calibration/nomination.csv) are fixed selections by the coordinating model. The script shuffles these with seed 41426. It does not automate row selection. The 24 projections come from f1v, f2r, f2v, f3r, f3v, f4v, f6r, f7r, f8r and f8v. The key records a fixed left origin by field, not an individually measured width of handwriting. Check f2v in particular, where different blocks use different origins.
3. Cedar and Pine worked in separate fresh contexts, each instructed to use only [the reader instructions](calibration/Instructions.md) and seven masked files. The third context used only those instructions and seven visible files. Their CSVs are preserved as judgments. The processor did not have access to a human gold standard. Isolation was by instructions in a shared workspace, not file permissions. All investigators share model lineage. Agreement can reflect shared errors.
4. The packet key and planning rules were recorded before the coordinator inspected the readers' CSVs. The first record includes the protocol, custody code and ceilings. The subsequent calibration record adds the three judgments, reconciliation and independent review. These Git records were assembled through the repository service and submitted together at closeout. No claim of external preregistration. The auditor had the key when checking the indicators and independently verified the four controls and disjoint matching ceiling.
5. The coordinator checked branch descriptions and distances. No otherwise passing reader/reference pair differed in object. The mask extends from x = 120 in field coordinates to the crop edge. The 67-pixel strip covers ±33 pixels inclusively. The body band uses red markers at ±11. Actual writing can leave these strips. Twelve departure flags in [Assessment.csv](calibration/Assessment.csv) are retrospective readings of the reference notes. C12 is borderline and omitted from those twelve. A flag is not itself a calibration rejection. For a control, a zero in `both_pass` is a placeholder. The individual control decisions determine rejection.
6. The global calibration gate failed. No spacing variability or minimum roster based on such variability was estimated. No new photographs were read for evaluation and no evaluation targets were unmasked to score either hypothesis.

## Inputs and identity

Photographs courtesy of the Beinecke Rare Book and Manuscript Library, Yale University, MS 408. [Native TIFF identities](calibration/TIFF.csv) include the ten filenames, ZIP CRCs and SHA-256 values. Reader crops use source pixels. Display panels juxtapose and resize them, with rulers and headings. Regenerate the original reader packets when checking individual coordinates.

| Input | SHA-256 |
|---|---|
| `01-voynich_step4a_line_records_v0.6.jsonl` | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| `MS408_Yale_HighRes_part01.zip` | `1c8d6f238031c655cfc62f30d46372887b60b1db8f2a00fae727dc10a926cd95` |
| `MS408_Yale_HighRes_manifest_v3.csv` | `4ad93b8e4aaef42ebd01202c1ee8ff94a2bac8e5ecb207ed8afcf674a587262b` |

The ZIP is in Dropbox `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. Its 466,691,011 bytes also passed the Dropbox block-content check, `a925af4d7f2e9978044b48accbd499f6f8f7148178e75d18cb177b5f896cd237`. The manifest is under `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/IMAGE_MANIFESTS/`. The code reads the manifest and verifies archive SHA-256, image bytes and CRCs. Keep source archives at their original location.

## Reproduce the evidence

Use a working copy of this report directory. Tested on Linux with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Pillow 13.0.0 and DejaVu Sans. Copy the archive and manifest to an empty writable scratch folder as `01.zip` and `manifest.csv`. Set absolute paths below. Use a fresh packet output directory outside the report. Calculations preserve the original judgment files. The conditional figures and decision tables can be reconstructed without reopening photographs by running only the first two Python commands.

```bash
set -e
lines=/absolute/path/to/01-voynich_step4a_line_records_v0.6.jsonl
src=/absolute/path/to/scratch_inputs
out=/absolute/path/to/fresh_packets
python custody/bounds.py "$lines"
python calibration/assess.py
python calibration/panels.py "$src" "$out"
cmp "$out/key.csv" calibration/key.csv
cmp "$out/TIFF.csv" calibration/TIFF.csv
checks="$PWD/calibration/PacketHashes.sha256"
(cd "$out" && sha256sum -c "$checks")
python calibration/plates.py "$out"
sha256sum -c SHA256SUMS
```

A second run in separate output directories reproduced the two capacity tables, both calibration score tables, registration key, TIFF identities, all 14 original packet JPEGs and eight display images byte for byte. This validates the calculations and images given the selected coordinates and the reader judgments. It cannot regenerate those decisions independently. JPEG libraries and fonts can change image bytes on another system.
