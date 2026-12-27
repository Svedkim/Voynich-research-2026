# Source photographs and replay

[Return to the report](README.md) · [30 original TIFFs with dimensions, hashes and direct links](tiffs.tsv) · [Beinecke MS 408, Yale University Library](https://collections.library.yale.edu/catalog/2002046)

The report starts from [the repository at 2039af9](../), including the earlier photo coordinates, negative results and choice of cases. The comparisons are exploratory. Different AI readers worked on the four topics, including a separate observer of the Aries landmarks. They had varying exposure to earlier results. The readings and analytical choices have not been independently validated by paleographers.

## Inputs

Use the [project's five-file transliteration pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) as bytes, SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. ZL, expanded RF, reduced RF, GC and IT are different renderings of the same manuscript. The two RF renderings are especially closely related. GC uses a different alphabet. A dot is a transcribed division, a comma marks uncertainty and `<->` signals an interruption. EVA characters and extended codes locate written material. They do not determine the historical units or their meaning.

The project TIFFs are in Dropbox under `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. The part column in the [source table](tiffs.tsv) fills NN in `MS408_Yale_HighRes_partNN.zip`. Extract the named members to a working copy with the numeric filenames, for example `1006109.tif`. Catalog and IIIF links provide direct viewing. The measurements use the archived TIFFs. Web derivatives may differ in scale, color and compression.

Image coordinates start at the upper left, x rightwards and y downwards. The details are crops of Yale scans. The zodiac strips sample the original photographs by radius and angle. JPEGs are for visual inspection. Plate annotations do not enter the numerical work. The estimates are local, without correction for curvature of the support, lens geometry or pigment loss. Many coordinates are manual inputs. Replaying the arithmetic cannot validate the chosen landmarks.

## Replay in a working copy

The scripts write their outputs in the indicated folders. Set PACK and TIFF to absolute paths. Versions used here were Python 3.12.16, Pillow 13.0.0, NumPy 2.3.5, SciPy 1.17.0 and DejaVu Sans. A clean replay here reproduced the tables and plates byte for byte. Font or codec differences can change the display files.

```sh
(cd terminals && python replay.py "$PACK" "$TIFF" && python upper.py "$TIFF")
(cd roots && python compare.py "$PACK" "$TIFF")
(cd third && python third.py "$PACK" "$TIFF" > measurements.txt)
(cd gaps && python scan.py "$PACK" > scan.txt && python ink.py "$TIFF" > gaps.csv)
(cd zodiac && python wheels.py "$PACK" "$TIFF" > measurements.txt)
(cd details && python plates.py "$TIFF" "$PACK" > measurements.txt)
```

The [terminal comparison](terminals/README.md) uses horizontal reach, the [third occurrence](third/README.md) and [spacing comparison](gaps/README.md) use local dark-pixel distances with different filters, and the [extra plates](details/README.md) include a clear-column check. Their numbers should be interpreted within the comparisons for which they were measured. The [zodiac comparison](zodiac/README.md) uses running circles and graphical landmarks only. No reserved figure-label replication or paused priority was undertaken.
