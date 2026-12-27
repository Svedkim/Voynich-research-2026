# Exact midpoints and coordinated changes

20 December 2026 · Structural study for review. Senior v9.1 remains active. Option A stays on hold.

[Illustrated report](Voynich_Exact_Midpoints.pdf) · [Offline explorer](Voynich_Midpoint_Explorer.html) · [Evidence and replay](Voynich_Midpoint_Evidence.zip) · [SHA-256](SHA256SUMS)

## Two routes between the same passages

The triples on f111v.38 and f79v.24 are each two character edits from both f103 endpoints. Their position-by-position costs agree. The first repeats a d insertion in two groups and then a k to t change in two groups. The second mixes one of each per step. Only the first extends to both partners. These orders describe aligned comparisons. All four reading treatments preserve the five sites including the repeated endpoint on f116r.17.

Of 95 exact triple pairs on different pages, 70 cannot extend to four groups at their original alignment. In 61 of those pairs, both flanks are present and fail. Among 3,931 longer overlaps in [Study 08](../PASSAGE_NETWORKS_08/README.md), the paired modifications on both steps occur at f111v.38 and f84r.22. The latter reuses the [ASTRA comparison](../ASTRA_COMPARISON_01/README.md). Both examples touch long runs of exact triple matches.

## Limits and reuse

The 28,630 starts represent 204 prose pages. The 36,699 midpoint combinations reuse sites. Rearrangements that preserve adjacent pairs reproduce the broad two-edit counts. Narrow comparisons were chosen after inspection and depend on how broadly the operations are defined. The two longest stretches of consecutive exact starts each have a single approximate full-span partner on sheet T-6. A separate bifolio comparison was requested. This work shares the passage archive with 08 and is separate from [09 on opposite returns](../PASSAGE_NETWORKS_09/README.md).

## Replay

Download all three files and SHA256SUMS together. Open the HTML locally with JavaScript enabled. Its filters passed the simulated document checks. Live layout was not verified. The ZIP includes the original Study 08 archive and data extracts. Use Linux, Bash, GNU coreutils, Python 3.10+, Node.js and GCC with OpenMP. The included README explains the controls, file columns and software dependencies.

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Midpoint_Evidence.zip extracted
cd extracted/Midpoints
sha256sum -c SHA256SUMS
bash replay.sh
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
