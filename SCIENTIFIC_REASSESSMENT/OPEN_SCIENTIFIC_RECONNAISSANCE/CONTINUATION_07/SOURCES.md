# Provenance and reproduction

[Report](README.md) · [Prior state](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-d0281540b2) · [Continuation 06](../CONTINUATION_06/README.md) · [Independent assessment evidence](../INDEPENDENT_ASSESSMENT_04_06/Voynich_Evidence_04_06.zip)

The author approved the three investigative questions and publication as a separate continuation. The [order](ORDER.md) was stored before analysis as Git blob `4fab0a2e63f9ba5ecb51fa3656e9f9f2c3722c7f`. All discoveries are exploratory. No prior result was revised in the corpus. The order fixed questions and broad comparisons. The particular sequences, masks, thresholds, windows and additional checks emerged during examination.

Two investigators examined herbal and zodiac texts separately. Two fresh readers assessed the plants and two others the anonymous blocks. One fresh reader attempted the continuation forecast. Another investigator challenged selection, anchors and denominators. The coordinator made the masks, recorded the responses, assessed photographs and geometry, added an alternate zodiac calculation and assembled the report. These eight sessions share model background. Limited inputs to fresh readers do not remove prior selection by the project.

The [image choices](objects/BEFORE.md) and [forecast](forecast/BEFORE.md) were stored before comparing responses against the exposed material, as Git objects `d3a09660df9d5a8af36e90889da91dda03fcd19d` and `d173b8f74b60554d8938a81e52bfff0c44ce7376`. The coordinator already knew the reversal and some continuation details. Object IDs verify content, with no independent certification of timing. The review rejected treating the secondary visual choices as positive evidence, identified the influence of f72 on the zodiac result and stressed the single-letter dependence of the herbal extension. The extra literal-code calculation tests the concern that the main alphabet filter drops some legitimate signs.

## Inputs

Use the original [five-reading corpus pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) with SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. ZL, the two RF renderings, GC and IT describe the same ink. Dots denote editorial divisions and commas uncertain divisions. P0 denotes regular prose, Cc circular running text, Lf plant inscriptions and Lc container entries. ZL metadata supplies sheet assignments. Neither clean alphanumeric groups nor equal character counts automatically identify historical units.

The photographs are [Yale, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046). Use numeric filenames with the .tif suffix from the canonical original set in Dropbox at `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. The [image digests](images.sha256) identify the exact inputs.

| Part | Native image IDs |
|---|---|
| 02 | 1006109 |
| 03 | 1006113, 1006115, 1006118, 1006119 |
| 08 | 1006201, 1006202, 1006203, 1006205 |
| 10 | 1037112 |
| 11 | 1006247 |

## Regeneration

Run from a Linux working copy of this directory, with the original files as inputs. The tested environment used Python 3.12, Pillow 13, NumPy 2.3.5, ImageMagick 7.1.1-43 with the convert compatibility command, DejaVu Sans, Bash and GNU coreutils.

```sh
bash replay.sh "$PACK" "$TIFF_DIRECTORY"
```

[Replay](replay.sh) checks the source photographs and [package files](files.sha256), then regenerates [41 outputs](generated.sha256) in an empty temporary directory. All 41 matched byte for byte in this environment. Other fonts, libraries or JPEG implementations can change rendered bytes. The two corpus analyses validate the pack digest. Readers' judgments, coordinates chosen by eye and written reports are recorded inputs or interpretations. Replaying the calculations cannot independently validate them.
