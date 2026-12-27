# Methods, dependencies and replay

[Report](README.md) · [Plan](PLAN.md) · [File checksums](SHA256SUMS) · [External review](../../06_EXTERNAL_LITERATURE/VOYNICH_SWARM/ALXBOUCHARD_VOYNICH_2026-12-15/READ_FIRST.md)

## What was measured again

The coordinator had already read Study 146. The [plan](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-2dbbf49798) was committed after image preparation and reader work began, before the coordinator joined the readings or scored the photographic contrast. Separate AI contexts received task-specific instructions and no prior conversation. The readers were not shown the published answers. They shared a filesystem without technical isolation. Surrounding ink and partially visible preceding lines can convey position. The same model supplied all readings, so their errors can correlate. No human paleographer validated them.

1. **Sampling.** We kept Bouchard’s 21 sides, 186 upper endpoints, 184 target-bearing lines and 949 proposed tall glyphs. We inherited eligibility, the approximate upper-line y and start, the horizontal sign positions and lower box edge as a crop anchor. Our attached Step 4A v0.6 line records mark all 186 lower lines as paragraph starts and all 186 previous lines as paragraph ends. This checks editorial grouping only. We did not search for omitted glyphs. We compared dimensions of every TIFF with the study's image list.
2. **Endpoints.** One reader used shuffled upper-line strips with an approximate start marker, absolute horizontal ruler and larger context where needed. Reinspection used the reader’s own endpoints. [176 high, 9 low, one rejected](results/endpoints.csv). f112v.45 was excluded with four sites. Median absolute difference from the source was 2 pixels, 175/185 within 15 pixels. Of 945 targets with a read endpoint, 935 retain the source zone. Labels describe confidence and can be wrong. The main analysis keeps high and low.
3. **Form.** Two readers independently classified the same 949 shuffled, numbered, 70 × 84 pixel details displayed at twice native size. [A](results/reader_a.csv) additionally judged the loop pattern. [B](results/reader_b.csv) judged only stem count. D and S mean double and single. A question mark means uncertain. Each abstained three times with one shared abstention. All 944 mutually readable leg counts agreed, 943 with the source. Five abstentions and the four sites without an endpoint leave 940.
4. **Naming correction.** A was given reversed letter names for the one-stem loop patterns. A’s raw f denotes the form with a left loop, corresponding to EVA p, and raw p denotes the other one-stem pattern, corresponding to EVA f. Among these specific readings, 141 source p were called f and 23 source f were called p. The other raw f is the disputed source k at site 354. We keep the original codes throughout [joined.csv](results/joined.csv) and [pairs.csv](results/pairs.csv). A uniform relabeling only renames the strata. It cannot change the leg indicator or any conditioned score. The k and t codes follow the usual names. At site 786 the k/t distinction is disputed. Cross-checks used project corpus pack v1, ZL3b-n, RF1b-e, RF1b-er and IT2a-n at f105r.17 and f107v.32.
5. **Whole height.** Two other readers split the random order at ID 500. On 60 × 128 pixel views, with ticks every five pixels, they estimated the uppermost stroke including loops to the lowest main stem tip. Values are visual estimates in native pixels. −1 records missing or obscured ink. Of 798 numeric results, 769 had an agreed stem count and a specific subtype from A. Four more lack a usable endpoint. No height from the source replaces a missing measurement. The primary coverage is 765/949 (80.6%). The median absolute difference from the published boxes among 769 is 3 pixels. Box conventions and adjacent ink can matter.
6. **Crossbar.** A separate investigator built [a detector](height.py) using only x, bottom anchor, page ID and TIFF pixels. It searches slanted stem pairs and their lower ink transitions, scoring horizontal connections against adjacent rows. It penalizes very short configurations. The measured distance is from the connecting stroke’s estimated centre to the mean of both feet. Visual inspection informed development. The investigator inspected overlay examples and the coordinator checked a systematic sample including false fits on one-stem forms. Of 741 numeric returns, 716 are agreed double stems specifically identified as k or t, and 712 also have usable endpoints. Rejected fits retain diagnostic coordinates but a blank bridge. The final detector was developed without group results. We reran the analysis after its last refinement. Differences from the source include the baseline, automatic rejection and sign eligibility. These outputs are secondary.
7. **Post-plan crop check.** After noticing clipped signs, a fresh reader saw 126 × 158 pixel details of all 151 missing ruler readings mixed with 99 randomly selected numeric controls. The [index](work/wide_ids.csv) maps new numbers to the primary IDs. On 99 overlaps the median absolute difference was 1 pixel and the maximum 4. This is agreement on visible cases, not validation of absolute accuracy. Of 146 recovered numeric readings, 116 add eligible heights. The [extended analysis](sensitivity.py) fills missing heights only and leaves other exclusions intact. It also examines double stems alone and removes the two endpoint disagreements exceeding 40 pixels. These checks followed inspection and do not replace the planned scores.

## Calculation

Each side contributes a pool of endpoints including those with no usable lower outcome. Code each site −1 if at least 60 px before its assigned end, +1 if at least 60 px beyond, and zero otherwise. Subtract its mean code across that side’s endpoint pool. For form use a single-stem indicator. For height subtract the mean log height for that sign type on that page side from each log height. Centre either response within each lower line. Sum the products of centred responses and adjusted codes. A line with a constant response makes no contribution.

[analysis.py](analysis.py) permutes endpoints without replacement, jointly for the whole lower line and separately within each side. Each run starts NumPy’s default generator at 146261215. The one-sided probability is (1 + draws at least as high within 1e−9) / 20,000. The two primary tests use the planned .005 threshold, at least five positive bifolios and all leave-one-out totals positive. [Sheets](results/sheets.csv) and [sides](results/sides.csv) are contributions, not independent datasets. Shifts rotate the endpoints to the adjacent eligible opening on that side, wrapping at the ends. The exploratory trend check removes a separate least-squares linear slope in horizontal position within each line, which exhausts the contrast on two-target lines.

In [tests.csv](results/tests.csv), stat columns are single-leg counts for binary outcomes and raw medians in pixels for height. The first two rows reproduce the published-input statistics and return 3 and 0 exceedances with the new random stream. The new rows are the photographic tests. [audit.py](audit.py) independently recomputes the 28 rows using target-by-target calculations, verifies the original residuals, side contributions, leave-outs and paired ratios. [Extra checks](results/extra_checks.csv) are separate and were rerun in a clean copy. The photographic sampling, reader judgments and conditional exchangeability assumption remain outside the arithmetic verification.

## Sources and replay

- [Yale Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046), [TIFF identifiers and SHA-256](results/images.csv). Canonical Dropbox directory `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`, archives `MS408_Yale_HighRes_part12.zip` and `MS408_Yale_HighRes_part13.zip`. Full TIFFs remain there. The JPEG hashes in [pages.csv](input/pages.csv) refer to Bouchard’s input images. They do not identify the local TIFF bytes.
- Alex Bouchard, [Study 146 methods](https://github.com/alxbouchard/voynich-research/blob/60f94b7a95dd80cea1a5ba2f0c4f37c50a3feabe/research/2026-12-15-blanc-au-dessus/METHODS.md) and [results directory](https://github.com/alxbouchard/voynich-research/tree/60f94b7a95dd80cea1a5ba2f0c4f37c50a3feabe/research/2026-12-15-blanc-au-dessus/resultats). The local input files retain selected columns from lines, sites and observations (renamed obs), plus the page index. The original height, side, glyph and residual columns serve the reference calculation and discrepancy checks. The plotted details are from our TIFFs.
- Derived localization data credit [Ryan Allen’s Voynich Glyph Map](https://ryanallen.com/voynich/glyph-map.html) and [contributors](https://github.com/alxbouchard/voynich-research/blob/60f94b7a95dd80cea1a5ba2f0c4f37c50a3feabe/research/2026-12-12-unites-de-lecture/references/allen-2026-11-22/README.md), 22 November snapshot, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include column selection, shuffled IDs, cropping anchors, new visual readings and derived statistics.
- Python 3.12.16, pandas 2.2.3, NumPy 2.3.5, SciPy 1.17.0, Pillow 13.0.0, DejaVu Sans. Run in a disposable copy of this directory. The scripts regenerate outputs in place. The numeric replay requires no network or TIFFs.

```sh
sha256sum -c SHA256SUMS
python analysis.py
python sensitivity.py
python audit.py
```

For the photographic replay place the named TIFFs under `images/` in that copy. The scripts rebuild the plates, detector and illustration. The visual decisions remain frozen in the CSVs. To obtain fresh independent decisions, keep readers separate from those CSVs and from the location key.

```sh
python prepare.py
python endpoints.py
python wide.py
python height.py
python figure.py
python analysis.py
python sensitivity.py
python audit.py
sha256sum -c SHA256SUMS
```

A clean replay regenerated the numerical files, the TIFF manifest, the wide-view key and the published example plate byte for byte. The diagnostic overlay generated by height.py is excluded from the tracked files. Different fonts or JPEG libraries can change illustration bytes.
