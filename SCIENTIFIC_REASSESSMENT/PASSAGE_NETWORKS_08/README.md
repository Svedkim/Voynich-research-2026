# Passage networks 08 · Where the matches change

20 December 2026 · Structural findings for review. The active Senior corpus remains v9.1. Option A remains held.

[Illustrated report](Voynich_Overlapping_Passages_08.pdf) · [Offline explorer](Voynich_Overlap_Explorer_08.html) · [Evidence and code](Voynich_Overlap_Evidence_08.zip) · [Checksums](SHA256SUMS)

## What overlaps

On f111v.38–39 the first five of eight groups match f103r.50. The last six match f103v.17. Both comparisons use the same three middle groups. None of 22,055 other disjoint placements reaches the eight-group limit. See [07 · Quire 20](../PASSAGE_NETWORKS_07/README.md) for the initial observation.

Across 23 text pages, 211 cross-page matches at four or more groups reduce to 177 after removing shorter alignments contained at the same offset. Moving both ends forward and changing partner pages gives 197 two-match overlaps on 90 spans. At most 30 combinations can coexist without group reuse across roles. Allowing more steps gives 320 routes on 98 spans. Of the 57 spans at least six groups long, only f111v.5 groups 5–10 have an intact partner in the retained prose, at f82v.8 groups 3–8. Wording is preserved across all four readings for 139 routes on 53 spans.

At least five groups per match gives three examples in the wider archive reaching opposite sides of another leaf, at f77v.30–31, f80r.35 and f111v.38–39. These features were selected after seeing an example. Overlap and shared data limit independent comparisons. No production direction or function is inferred.

[06 · Passage networks](../PASSAGE_NETWORKS_06/README.md) and [the opposite returns on f80r.35 and f103r.19](../PASSAGE_NETWORKS_06/RETURN_WINDOWS/README.md) use the same catalogue. The author separately requested a manuscript-wide investigation of those returns after 08 was prepared. The queue status inside the ZIP describes the earlier stage.

## Reproduce

Download the three files and SHA256SUMS together. Open the HTML locally with JavaScript enabled. Automated interaction checks used a simulated browser. Live rendering was not verified. The ZIP contains the report, explorer, sources, methods, scripts and tables. Use Bash, Python 3.10+, Node 18+ and GNU coreutils.

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Overlap_Evidence_08.zip extracted
cd extracted/O08
bash replay.sh
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
