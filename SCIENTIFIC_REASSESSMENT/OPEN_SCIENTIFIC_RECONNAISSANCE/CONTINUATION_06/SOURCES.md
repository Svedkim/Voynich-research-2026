# Scope, sources and replay

[Report](README.md) · [Starting revision](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-479166fc3f) · [Previous review questions](../CONSOLIDATION_THROUGH_05/REVIEW.md)

The author approved Continuation 06 after review of the consolidation. The four questions set out before execution were to follow an object when it changes position, compare writing across contrasting sheets, seek a specific return after divergence, and identify what a plain copy loses. These were exploratory aims. No numerical cutoff was preregistered. The work does not claim historical priority.

Three investigators worked separately on [sheet comparisons](sheets/README.md), [returns](return/README.md) and [reading](reader/README.md). Two further AI readers examined masked colour images for the [plant comparison](objects/README.md). They were separate sessions with a shared model background. Only that comparison had a [pre-reveal record of candidate destinations](objects/BEFORE.md). The coordinator examined the candidate drawings, checked the label inventory, compared the `olkor` occurrences, varied the opening comparison and enumerated what happens when one stream can be missed. The choice of f75v uses an already familiar drawing and recorded label arrangement. The other branches also revisit previously inspected pages. The targeted return search extends an earlier question about the restoration of flanks. No result is a blind replication of a previous experiment.

## Inputs

The five sources in the [transliteration pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) have one combined SHA-256 digest, `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. They describe one manuscript. Expanded RF and reduced RF are related, and RF draws on earlier material. Agreement helps check a transcription choice without multiplying historical evidence. P0 means running prose, Lf a plant-label record and Ln a figure-label record. Dots are editorial divisions, commas uncertain divisions, and `<->` an illustration break. The prose searches use ZL quire and bifolium metadata for physical sheets. The cross-sheet comparisons depend on these assignments. No change of writing hand has been diagnosed from these images.

Use [Beinecke Library, Yale MS 408](https://collections.library.yale.edu/catalog/2002046) original TIFFs from the canonical Dropbox set at `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. [All 19 digests](hashes.txt) are supplied. Numbers identify Yale children, for example [f75v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006209). Copy each input to a directory under its numeric filename with the .tif suffix. No alteration to source scans is needed.

| Part | Child IDs |
|---|---|
| 02 | 1006109 |
| 03 | 1006115, 1006118 |
| 04 | 1006138 |
| 05 | 1006151 |
| 08 | 1006209 |
| 10 | 1037112, 1006233, 1006234 |
| 11 | 1006235, 1006241, 1006246–1006249 |
| 12 | 1006250–1006253 |

## Regeneration

Run from a working copy of this directory using Python 3.10 or later, Pillow, NumPy, SciPy and DejaVu Sans with Bold. Set PACK and TIFF to absolute paths first. The scripts write to their evidence directories.

```sh
set -eu
HASHES="$PWD/hashes.txt"
(cd "$TIFF" && sha256sum -c "$HASHES")
(cd objects && python -B compare.py "$PACK" "$TIFF")
(cd reader && python -B reader.py "$PACK" "$TIFF")
(cd sheets && python -B compare.py "$PACK" "$TIFF" && python -B sensitivity.py "$PACK")
(cd return && python -B compare.py "$PACK" "$TIFF" && python -B label.py "$PACK" "$TIFF")
```

All 27 generated outputs matched byte for byte on replay from a clean directory in this environment. [The original masked montage](objects/initial.jpg) is an archived input to the two visual readings. The objects script produces a numbered counterpart with the same images and ordering. The archived montage, narrative reports, prediction record and top-level input hash list are outside the 27. Font and image-library versions may affect rendering. Replaying the coordinates and selections cannot validate those judgments or establish intended reading order.

Read the local methods for inclusion criteria. The page-opening sensitivity counts contiguous alphanumeric characters after removing dots, with any other mark stopping the available prefix. This can truncate a detailed coding earlier than a reduced one. Distinct encodings have different lengths. Only compare ranks and alternatives within the same encoding. A narrow gap in a projected image need not represent pen contact. Neither a zero count of strict matches nor a unique match under a post-selected treatment has a calibrated probability here.
