# The M-1–f108 connection

**21 December 2026 · Complete for review.** This separate investigation follows [Study 16 · The M-1 Passage](../PASSAGE_NETWORKS_16/README.md), [f108 · One leaf, two faces](../PASSAGE_F108/README.md), [The Missing Fourth](../PASSAGE_MISSING_FOURTH/README.md) and [Local Placement](../PASSAGE_LOCAL_PLACEMENT/README.md). [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md) and all readings remain unchanged. Study 17 remains on hold. [IPR-1](../PASSAGE_IPR_1/README.md) is complete and inconclusive.

[Illustrated report](Voynich_M1_f108_Connection.pdf) · [Offline atlas](Voynich_M1_f108_Atlas.html) · [Decision](Voynich_M1_f108_Decision.md) · [SHA-256 checksums](SHA256SUMS)

**Evidence ZIP** · [Part 001](Voynich_M1_f108_Evidence.zip.001) · [Part 002](Voynich_M1_f108_Evidence.zip.002) · [Part 003](Voynich_M1_f108_Evidence.zip.003) · [Part 004](Voynich_M1_f108_Evidence.zip.004) · [Part checksums](PARTS.sha256) · [Join and verify](join.py)

Start with pages 1–5 for the alignment and 8–10 for the withheld passages and photographs. Download the atlas and open it in a browser with JavaScript enabled. All four original files are preserved byte for byte. This page records their GitHub publication after the decision was written.

## Four overlapping triples

The six groups on f84r.22 are `ol shedy qokedy qokeedy qokeedy chedy`. Each consecutive triple matches a different f108 line within one character edit. In all four readings this is the only such arrangement found on another numbered leaf. The order of the target lines is unconstrained. The readings share the same ink.

| Groups on f84r.22 | Main f108 match | Alternative after removing both exact target lines |
|---|---|---|
| 4–6 | f108r.22 group 6, one fewer d | Same match |
| 5–7 | f108r.31 group 2, one more o | Same match |
| 6–8 | f108r.48 group 9, exact | f108v.40 group 3, one more e |
| 7–9 | f108v.52 group 3, exact | f108v.38 group 2, one fewer d |

In the main reading, 454 of 999 reconstructions preserving adjacent pairs and fragment lengths produced a four-line arrangement somewhere. With lengths free the count was 131. Requiring two assignments at the same source and destination, one with at least two exact matches and one entirely one-edit, gives 18 and 13 respectively. The stricter question followed inspection. These are descriptive controls, with no adjustment for selecting the rule.

## What else survives?

- Three inventory-preserving comparisons link f107v.48, f108v.33, f108v.52 and f108v.38 through differences involving d, e and d. The two middle lines contribute overlapping starts. Any qualifying chain occurred in 451 of 2,999 fixed-length pair reconstructions and 195 variable-length ones.
- Removing eight focal lines leaves 14 four-group matches, five selectable without line reuse. Both ends of Study 16 pair 9633 still link to distinct lines of f108. Local pair controls reproduce at least five separate matches in 974 of 999 fixed-length and 975 variable-length draws.
- The 46 strips from 14 Yale TIFFs cover both ends of all 62 main regional comparisons. One exact triple differs in span by 79 pixels and the other by three. Guided measurements and overlapping ink limit interpretation.

## Bonus Round

The whole-sheet blind test recovered zero complete passages among 13,962 triples and 11,011 fours after excluding unspaced training copies. The analysts had seen the manuscript in prior surveys.

A separate, retrospective exercise withheld f108v.52 and f84r.22 and supplied the locations and order of two known comparison triples on f108v.33 and .38. Requiring each comparison to lose one character and gain the same character in another group gave 12 overlapping completions. Three used attested main groups. Requiring all internal pairs elsewhere left only `qokeedy qokeedy chedy qokeey` in each reading. Neither exterior join survived.

With the locations hidden, 47 candidates remained in main. In a separate line-withheld survey the observed text appeared among the candidates only for the motivating case out of 11,008 eligible blanks. All 731 lists with a single candidate missed. These results distinguish what the clues determine from what can be predicted independently.

## Verification

The single ZIP exceeded the upload limit. Download the four numbered parts, PARTS.sha256 and join.py into one folder. Run `py join.py` on Windows or `python3 join.py` on macOS or Linux. It checks each part before restoring the original 38,642,276-byte ZIP and verifies the result. It preserves any existing file. With the report, atlas, decision and SHA256SUMS in that folder, use a fresh writable extraction. The archive README gives prerequisites, code and table locations, optional original TIFF verification and instructions for rebuilding both readers.

```sh
sha256sum -c SHA256SUMS
unzip Voynich_M1_f108_Evidence.zip -d extracted
cd extracted
sha256sum -c SHA256SUMS
python3 -B Bridge/check.py
python3 -B Bridge/replay.py
python3 -B Bridge/check.py
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Repository home](../../README.md)
