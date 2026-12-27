# T-6 and physical bifolios

20 December 2026 · Structural study complete for review. Work paused at the author’s request. Senior v9.1 remains active and Option A remains on hold.

[Illustrated report](Voynich_T6_Bifolios.pdf) · [Offline explorer](Voynich_T6_Explorer.html) · [Evidence and replay](Voynich_T6_Evidence.zip) · [SHA-256 checksums](SHA256SUMS)

## Why both stretches led to T-6

The [midpoint study](../PASSAGE_MIDPOINTS/README.md) found two long stretches of consecutive repeated triples. Their only approximate whole matches are f103r.50 to f111v.38 and f84r.22 to f108r.48. Both destinations belong to T-6, the sheet assigned to f108 and f111. Hiding T-6 when selecting the stretches breaks both at their original lengths. The sheet supplied part of the evidence that selected these examples.

T-6 has the most retained prose of 50 sheets. In the [Study 08](../PASSAGE_NETWORKS_08/README.md) material, 34 overlaps on a third leaf reach both f108 and f111. These occupy 26 central intervals and at most ten can coexist without reusing a group. T-6 ranks first by count among 36 opposite-half leaf pairs in Quire 20 and eighth by share of the 464 available match pairs for T-6. The report distinguishes this analysis from the earlier [ASTRA comparison](../ASTRA_COMPARISON_01/README.md).

## Direct matches in Quire M

The five assigned M pairs account for 68 direct matches. Only 3 of 945 possible pairings reach that total. Requiring literal support across all readings leaves 35 matches, reached by 42 pairings. Requiring at least five groups instead leaves seven, reached by 150 pairings. The concentration depends heavily on four-group matches. These exploratory comparisons reuse observations and rely on sheet assignments in the transcription metadata. No new physical or photographic examination was performed. The dedicated Quire M follow-up remains unstarted.

## Inspect and reproduce

Download the three files and SHA256SUMS together. Open the HTML locally with JavaScript enabled. Select T or M and a matrix cell to inspect individual passages. The filters and counts passed Node.js tests with a simulated document. Live browser layout was unverified.

The ZIP contains the report, explorer, source extracts, scripts, control draws and analytical tables. Its README documents exclusions, software versions and reading conventions. Use Linux with Python 3.10+, Bash, GNU coreutils, GCC with OpenMP and Node.js.

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_T6_Evidence.zip extracted
cd extracted
sha256sum --quiet -c SHA256SUMS
bash replay.sh
python3 explorer.py
node test.cjs
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
