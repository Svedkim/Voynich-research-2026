# Supporting evidence for the independent Voynich assessment

15 December 2026 · Open Scientific Reconnaissance 02 and 03 · v8.8.50

Read the accompanying PDF for the interpretation. These files document selected new comparisons. A repeated transcription describes recorded writing. It cannot identify a word, date a stroke or show who consulted which page.

## Fastest way to inspect the new findings

Open the PNGs in native_crops. Each name starts with the report page and image order, then gives the Yale image number. They retain the source pixels. In particular, compare all four p16 crops, then the three p17 crops. The four candidates on p10 show the two low curves in reading order. The first two p13 crops are at identical scale. The p14 details show the other two ZL within-row dardar substrings after closing dots and commas. The p15 angular plate is the original Continuation 02 sector.jpg, with the published annotations and remapping.

All manuscript photographs courtesy of the Beinecke Rare Book and Manuscript Library, Yale University, MS 408. The Yale catalogue is at https://collections.library.yale.edu/catalog/2002046 . The source images used here came from the project's canonical Yale TIFF set. Original coordinates are unrotated pixels, origin at upper left, x rightward and y downward. The upper limits of crop boxes are excluded. The PDF uses resized and sometimes JPEG-encoded views. Measure on the source TIFFs.

- crop_index.tsv maps all native PNGs to their source and rectangle.
- overlaps.txt gives the selected original P0 rows in pack order, first ZL, then expanded RF, reduced RF, GC and IT. Each block has ten rows. Five renderings of f17v.19 follow.
- lowcurves.tsv identifies eight selected pairs with exact seeds and threshold results.
- inputs.tsv records input hashes, including TIFFs consulted for context or replay. It does not imply every source page received a complete visual survey.
- replay.tsv records both hashes for each script-generated file compared with the pinned repository. It excludes the investigators’ prose, hand-selected input points and reader judgments.
- checksums.sha256 covers this evidence package except itself.

## Sources and replay

The pinned source is https://github.com/Svedkim/Voynich-research-2026/tree/main/SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE . The source directories CONTINUATION_02 and CONTINUATION_03 give their own scripts and instructions. For the independent checks below, use the original v1 pack at GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt in the same revision. The original TIFFs are in the author's canonical 13-part set under /Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/. These large inputs are not duplicated. The cross-check of f42r.14 uses the supplied Step 4A line file, whose matching record is in this package.

Python 3.12.16, Pillow 13.0.0, NumPy 2.3.5 and SciPy 1.17.0 were used. Each program writes to standard output. Supply the pack path or a directory containing the listed native TIFF files, with names ending in the numeric Yale ID and .tif. The photographic scripts together require 1006093, 1006103, 1006107, 1006108, 1006109, 1006110, 1006118, 1006208, 1006209, 1006226, 1006227, 1006228, 1006251, 1006265, 1006270 and 1006271. The scan filenames printed in photographs.txt can vary by local naming.

```sh
python readings.py "$PACK"
python reduction.py "$PACK"
python opportunity.py "$PACK"
python lowcurves.py "$TIFF_DIRECTORY"
python photographs.py "$TIFF_DIRECTORY"
```

### readings.py

The output in readings.txt covers stricter interiors, four-group controls, the C2 pair comparison, the two rare eees spellings, the seven-position check and the three-sheet comparisons. Quire and sheet codes come from ZL headers. All prose rows are P0. A strict window uses whole alphanumeric groups and exact dots, removing paragraph tags and stopping at drawings. In lower-case analyses, comments are stripped, variants masked, and groups must match a–z, with GC alphanumeric. The sheet test excludes group strings containing uncertain commas. The seven daiin.dam cases use a dot inside the pair but allow external commas. The single split drawing case is additional.

For each strict four-group window with no exact repetition, the overlap search asks whether its first and last triples both occur elsewhere, with three distinct bifolia involved. The final intersection holds the addresses of all three rows fixed across files. It was checked against the actual groups at those addresses. Direction and ancestry remain open. The criterion was devised after inspecting f15v.12. The count is descriptive. The word “donors” in the code denotes candidate comparison rows, without attributing transmission.

### reduction.py

Each six-number output gives distinct keys, total windows, repeated keys, windows belonging to repeated keys, repeated keys with a multi-group middle, and repeated keys with a changed split. The strict and looser filters differ. The looser RF and GC comparisons allow extended codes but reject commas, question marks, bracket alternatives and angle tags. The selected mergers preserve the set of windows. B only means merging @152; with d and L only means merging {ch'} with sh. The final search for otardardar permits at most one turn between consecutively numbered P0 rows on one page. It keeps drawing marks. False denotes the original file and True denotes applying the selected extra merger.

### opportunity.py

Each of the six named pools gives total windows N, rare splits r, repeated keys m, and probability of zero mixed pairs. Each exposed key occurs twice. For a fixed middle, place r rare divisions among N records without replacement. For every possible number j of pairs receiving two rare divisions, count C(m,j) times C(N−2m,r−2j) assignments. Sum and divide by C(N,r). Multiplying across independently reassigned pools gives 0.4570106555. The underlying transcription and exclusions are fixed, and windows overlap. This is a sensitivity calculation with no inference about historical word boundaries.

### photographs.py and lowcurves.py

Pillow grayscale L is used. Darkness means strictly less than the stated integer cutoff. Nearest edges are Euclidean distances of pixel centers in opposing handwritten windows, discarding fragments smaller than seven 8-connected pixels per window. Horizontal extents use the minimum and maximum occupied x, inclusive. The gap between extents is a separate measure. At f17v.19 a window has no retained component at 115, printed as None. The test of the right return counts rows with dark pixels at x+3 through x+9 and y−4 through y+4 relative to the hand-chosen point. It is sensitive to positioning.

The low-curve script confirms that changing the seed threshold from 95 to 100 and expanding the windows by four pixels leaves the first connecting levels unchanged at these sites. The eight examples were selected with the transcription known. The lower curves and vertical contacts at the following sign are different measurements. For f102r2.20, the last block of contact pairs compares the y of the first ykeey with a mark at the top of 212 and another letter. Image connectivity cannot date the connection or establish that two strokes were made together.

No files were installed in the authoritative research repository. The script outputs are exploratory and retain unsuccessful and disputed comparisons.
