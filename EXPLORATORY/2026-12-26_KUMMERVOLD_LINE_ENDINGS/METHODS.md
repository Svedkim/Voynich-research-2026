# How to check and reproduce the line-ending comparison

[Result and decisions](README.md) · [Original review](../../06_EXTERNAL_LITERATURE/KUMMERVOLD_REVIEW_2026-12-26/README.md)

## Sources and scope

Kim commissioned this exploration on 26 December 2026 after the review. The question concerns only groups already at the end of continuing lines. Study 3 asked about spacing between signs using a different instrument. No old study was reopened. These are exposed project data. Kummervold’s protected page list is unavailable, and nothing here can establish independent blind confirmation.

- [Project line extract](lines.csv) produced by [make_input.py](make_input.py) from the supplied voynich_step4a_line_records_v0.6.jsonl, SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b`. The script takes that path as its only argument if regenerating the extract. It omits f75v, f84r, both faces of f108 and Quire 20 (T). No passage search was performed.
- [Unchanged public XML archive](voynichese_data.zip) from [The Voynichese Project](https://www.voynichese.com/1/data/folio/voynichese_data.zip), copyright 2014 The Voynichese Project. [Data description](https://github.com/voynichese/voynichese/blob/3d974a67035ed57b8c5d05d737e68f0afe565ea0/DataSets.md) · [Apache 2.0 license](LICENSE-2.0.txt). The original collection is complete. Extraction opens only XML for eligible pages. The CSVs contain derived coordinates, alignments and statistics. Both sources describe the same writing. Their agreement is a consistency check.
- The paper’s scripts, private logs, original box alignment and selection manifest were unavailable. Pixel values refer to the XML coordinate system. We did not use the whole-line Step 5b edge as the previous group’s position.

## Selection ledger

[extract.py](extract.py) retains every decision in [audit.csv](audit.csv). Of 2,834 remaining project records, 76 are outside P0, 382 are paragraph ends or have trailing titles, 25 lack clear continuation and 12 are too short. A continuing line must have at least three groups followed by the next P0 line in the same paragraph and on the same page. Among 2,339 candidates the XML is unavailable for 13, two have ambiguous matches, one has no match and 20 fail geometry or reading checks.

The XML reading sequence starts a new segment when the left coordinate moves back. Require a unique candidate with at least 0.80 SequenceMatcher similarity on the complete concatenated character streams, ignoring spacing. Reject reused segments, unclear last pairs, overlap, excessive vertical separation or a return under 100 px. [Eligible rows](eligible.csv) retain the final XML indices and both readings. Where the following project row also matched, 986/986 main rows have contiguous XML indices. Two exceptions in the wider set occur on f76v.26 and f86v6.34. [Continuity ledger](next_line.csv).

Of 2,303 linked lines, 1,601 agree on both final groups. Removing marked drawing lines leaves 1,219 on 144 pages. The initial inspection used all 1,183 rows on 121 pages with three or more eligible lines. Two three-line pages have ties that leave a bin empty. The matched comparison drops both, leaving 1,177 rows. [Preliminary tie and edge checks](edge_screens.csv) retain the earlier tabulation. Unmarked lines may still face drawings or uneven boundaries.

## Measurement and exploratory choices

Room equals the 95th percentile of all word right edges on that page minus the penultimate right edge. The estimated wall is a constant within each page. Ranking therefore compares positions of penultimate edges without using the final width. Twenty-two main observations have negative room because writing can extend beyond that estimate. Preserve them. This proxy cannot see an intended margin or local blank parchment.

Use (average rank − 0.5) / page-hand count and divide at one and two thirds, assigning boundary ties to the lower bin. Recompute ranks in each sensitivity sample. Aggregate page contrasts using the harmonic mean of outer bin counts. Also report equal-page estimates. Resample whole contributing physical bifolios 10,000 times with replacement, seed 26122026. Report percentile intervals and leave-one-sheet ranges. The raw rates pool lines. The paired estimates weight pages. Small hand strata give unreliable intervals.

The middle contrast, control outcomes and robustness checks followed initial inspection. All are exploratory. No multiplicity adjustment, held-out confirmation or search for an optimal cutoff. [Analysis](analyse.py) retains the full set of filters. Edge spread, gap and right-edge regularity filters condition on realised geometry and are descriptive only. The matched threshold check compares the paper’s ≤90 and >160 px bins on pages that offer both. Same-stem means identical EVA text before the last character. No lexical identity is assumed.

[Interior boxes](interiors.csv) supply additive nonnegative widths per EVA unit estimated outside each target sheet. [Coefficients](width_model.csv) treat ch, sh and benched gallows as units. We rerank by room after estimated stem width and separately replace the penultimate width by a prediction. The adjusted linear probability models remove page-hand means and use sheet-clustered sandwich intervals. They include EVA length indicators capped at eight, estimated stem width, opening-line and drawing flags, median width before the final group, group count and preceding terminal character. Some controls may reflect choices caused by the space available.

[Position controls](position_check.csv) use [penultimate room](offsets.csv) measured from the third-last edge. Pair distinct lines on the same page in the same hand at equal EVA lengths. Greedily take closest room first per 5, 10 and 20 px tolerance, with no line reused per tolerance. Selection into last and next-to-last positions differs. These checks cannot isolate a causal effect.

## Replay

Run in a clean copy of this folder with Python 3.12.16. Check the archived files first. The plot is optional and uses Matplotlib 3.10.8. Font rendering may vary.

```sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python extract.py voynichese_data.zip
python analyse.py
sha256sum -c SHA256SUMS
```

[Dependencies](requirements.txt) · [Chart source](plot.py) · [All contrasts](contrasts.csv) · [Matched examples](matched.csv). A second extraction and scoring run reproduced the CSVs byte for byte. A separate AI check independently verified the preceding edges, ending flags and preliminary ranks from the same records.
