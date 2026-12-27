# Sources and replay

[Report](README.md) · [Starting questions](QUESTIONS.md) · [Repository baseline](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-cd808b2419) · [Independent assessment, especially pp. 16–17 and 20](../INDEPENDENT_ASSESSMENT_02_03/Assessment_02_03_reading_copy.pdf)

## Inputs

Use the twenty [listed original scans and SHA-256 digests](hashes.txt) of [Beinecke Library, Yale, MS 408](https://collections.library.yale.edu/catalog/2002046) from the project's canonical ZIP collection in Dropbox at `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. The numeric file stem is the Yale child identifier, for example [1006203](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203). Keep the original orientation and resolution. The [project transcription pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) has SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. ZL, expanded and reduced RF, GC and IT are five related representations of a single manuscript. The two RF outputs in particular share source material. Their agreement measures sensitivity to editorial choices.

The six companion investigations used the same underlying material. Selections and hand picks were exploratory, with no independent paleographic ruling or blindness claimed. The comparisons address the recommendations about passage context, petal clearance and zodiac landmarks. They do not attempt the separately lit plant-joint examination or a fresh blinded study of stroke junctions. The label follow-up and nearest-star comparison were added as the inquiry developed.

## Re-run

In a working copy of this directory, supply absolute paths for PACK and TIFF. Install Python 3.10 or later, Pillow, NumPy, SciPy and DejaVu Sans including Bold. The following commands remake the evidence files in place.

```sh
HASHES="$PWD/hashes.txt"
(cd "$TIFF" && sha256sum -c "$HASHES")
python -B audit.py "$PACK" "$TIFF"
python -B roles.py "$PACK" "$TIFF"
python -B alignment.py "$TIFF"
python -B stars.py "$TIFF"
(cd bridges && python -B bridges.py "$TIFF")
(cd contexts && python -B plates.py "$TIFF" "$PACK")
(cd petal && python -B fit.py "$TIFF")
(cd reader && python -B reader.py "$TIFF" "$PACK")
(cd dividers && python -B compare.py "$TIFF")
(cd zodiac && python -B compare.py "$TIFF" "$PACK")
```

All 44 generated files, including the 18 photographic plates, reproduced byte for byte in a separate directory here. This checks the implementation given the coordinates and input files. Rendering can differ with fonts and library versions. A replay cannot independently validate a manual identification.

## Definitions

* **Roles.** [roles.py](roles.py) takes the twelve named zodiac panels. Lz marks figure labels and Cc circular text. Remove inline comments and braces, take the first bracketed alternative, join commas and split on dots. Compare complete alphabetic groups in a label with groups on the same panel, retaining each positional pairing. [labels.csv](labels.csv) separately lists the 26 whole labels repeated anywhere, including repeats within a panel. [variants.csv](variants.csv) retains selected raw readings. Indices begin at 1. The labels themselves are editorial classifications.
* **Bearings.** Coordinates in native scans increase rightward and downward from the top left. Angles use atan2(x − cx, cy − y) modulo 360°. [separation.csv](separation.csv) gives shorter distances. [alignment.csv](alignment.csv) uses signed differences for the three Dark Taurus picks, incorporating the earlier [inner loop](../CONTINUATION_04/positions.csv). Each pair uses a shared centre displaced over a 17 × 17 grid, −40 to +40 pixels on both axes in steps of 5. These are sensitivity ranges, not statistical intervals. Decimal digits permit checking the arithmetic. The innermost loops are particularly sensitive to the centre.
* **Stars.** [stars.py](stars.py) reuses the [previous outer centres and approximate angles](../CONTINUATION_04/outer.csv) and the [second Libra bearing](../rings/SECTOR.md). In the 1200-column unwrapped strips, column 600 is the opening and 20 columns equal one degree. With radius r from the table, the sampled radius at row y is r + 95 − y. Angular stretching varies with radius. Visible star centres were picked by eye in the adjacent band, using the closest in angle and retaining both similar alternatives for the second Libra opening. The Light Aries label was measured again on this scale, giving +1.85° compared with +1.83° in [the full label comparison](dividers/stars.csv). Differences of this size have no interpretive weight. Proximity does not establish which star belongs to a running group.
* **Passages.** [read.py](read.py) and [audit.py](audit.py) take P0 prose separately for each file. Dots are transcribed divisions, commas uncertain divisions and `<->` drawing breaks. Strip paragraph tags. Retain only windows of plain ASCII alphanumeric groups in one row. In the reconstruction, stop at drawing breaks. For an observed quartet A X C D, collect candidates Y with both A Y C and Y C D on two other sheets, requiring all three sheet identifiers to differ. Identifiers combine the ZL quire and bifolium metadata. Score only windows with one distinct candidate. The ordinal in [predictions.csv](predictions.csv) counts eligible windows in source order. [Selected nearby prose rows](rows.csv) supplement the photographic evidence. A separate search in [contexts](contexts/README.md) admits right-aligned Pr rows.
* **Moving breaks.** Keep the breaks in a second pass. A changing type has at least two observed patterns of internal dots or drawing breaks in [moving.csv](moving.csv). Occurrences can overlap and need not be on different sheets. GC has no variation of this kind here. For [neighbors.csv](neighbors.csv) require consecutive ZL P0 rows on the same page with exactly one interruption each. Try one group before and two after, then two before and one after. Retain a split only if all four combinations of left and right material are clean. Compare the two recorded joins and both exchanged joins against uninterrupted triples on other sheets. Nearby rows can occur more than once. This control was devised after seeing the two triples.

For local crop coordinates, alternative obstacles, pose definitions and other limitations, see [bridges](bridges/README.md), [contexts](contexts/README.md), [petal](petal/README.md), [dividers](dividers/README.md), [zodiac](zodiac/README.md) and [reader](reader/README.md).
