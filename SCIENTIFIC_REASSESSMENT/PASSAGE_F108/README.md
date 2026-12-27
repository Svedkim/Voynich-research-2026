# f108 · One leaf, two faces

**21 December 2026 · Complete for review.** This separate investigation follows [Study 16](../PASSAGE_NETWORKS_16/README.md). [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md) and the transcriptions remain unchanged. **[The Missing Fourth](../PASSAGE_MISSING_FOURTH/README.md) is complete for review. [Local Placement](../PASSAGE_LOCAL_PLACEMENT/README.md) is complete for review. [The M-1–f108 connection](../PASSAGE_M1_F108/README.md) is complete for review. [IPR-1](../PASSAGE_IPR_1/README.md) is complete and inconclusive. Study 17 remains on hold for discussion.**

[Illustrated report](Voynich_f108_One_Leaf_Two_Faces.pdf) · [Offline atlas](Voynich_f108_Atlas.html) · [Decision record](Voynich_f108_Decision.md) · [Four file checksums](SHA256SUMS)

**Evidence ZIP** · [Part 001](Voynich_f108_Evidence.zip.001) · [Part 002](Voynich_f108_Evidence.zip.002) · [Part 003](Voynich_f108_Evidence.zip.003) · [Part 004](Voynich_f108_Evidence.zip.004) · [Part checksums](PARTS.sha256) · [Join and verify](join.py)

Start with pages 3, 5 and 7 of the report. Download the atlas and open it in a browser with JavaScript enabled. Select any of the 103 rows, inspect the gaps on six lines or vary the four-line test. The decision and its archived copy retain the original pre-publication wording. This page records the subsequent GitHub consolidation.

## What links the two faces to f84r?

On f84r.22, the sequence `qokedy qokeedy qokeedy chedy` shares its first three groups with f108r.48 and its last three with f108v.52. The two comparisons reuse the middle pair on f84r.22. This is the only such opposite-face split in main and the only one common to the four readings. The other readings allow additional examples.

Both f108r.48 and f108r.49 also match both f84r.15 and f84r.22. The table gives the character lengths in page order and edit cost for the leading within-line comparison in each cell.

| From | f84r.15 | f84r.22 |
| --- | --- | --- |
| f108r.48 | 32 / 31, five edits | 30 / 32, five edits |
| f108r.49 | 32 / 30, four edits | 31 / 31, five edits |

This is the only two-page example at minimum lengths 27 through 30 in each reading under the [Study 12](../PASSAGE_NETWORKS_12/README.md) rules. At 31 only the diagonal survives. Requiring whole endpoints at 30 leaves just one connection. The pattern was selected after inspection.

## How much evidence is shared?

- Of 92 main line pairs with at least 30 characters on each side, 39 involve f108. Nine stay on a single face, one crosses faces and 29 reach other leaves. At most 13 matches can coexist without reusing characters.
- Each of the 281 underlying interval pairs touches a recorded `qokeedy` somewhere on f108. Three reach only a fragment. The within-line contact result holds in all four readings. At 25 characters, 14 external pairs survive exclusion of the form. Allowing turns also introduces a qualification in RF at f108r.49–50.
- The seven middle gaps between consecutive copies span 20–38 native pixels. The 78 selected internal positions span 0–13. Two masked AI readers agreed on 93 of 97 grades. A wider band makes one outer flank ambiguous. The 16 margin stars per face and 14 versus seven recorded paragraph starts give different ways of grouping the lines.
- Preserving directed adjacent pairs reproduces much of the external count and Quire M share. Adjacent f108 lines reaching the same two external lines occur in zero of 99 fixed-length and one of 99 variable-length reconstructions. These small, retrospective comparisons do not establish intentional placement.

## Bonus Round

On f108v.52, two windows meet at group 4. Each keeps both neighbours of a different centre.

| Partner | Partner window | Window on f108v.52 |
| --- | --- | --- |
| f108v.13 | cheol **qokeey** qokeedy | cheol **qokeedy** qokeedy |
| f108v.35 | qokeedy **chey** qokeey | qokeedy **chedy** qokeey |

Both differences place an extra `d` on line 52. The two windows share ink. After the doubled form on v.38 and v.52, the continuations are `chey qokeedy` and `chedy qokeey`. Both contain eleven characters. The raised loop is visible in opposite groups. The order of production remains unknown.

With the double held fixed, two of eleven same-face comparisons change both flanks by one or two edits. Reassigning right neighbours within face reaches this count in 72 of 240 assignments. Support for a general coordination rule is weak.

## Recover and verify the evidence

Download all four parts, PARTS.sha256 and join.py into one directory. Run `py join.py` on Windows or `python3 join.py` on Linux. This verifies and restores the original 26,485,997-byte archive. For full verification, also download the PDF, atlas, decision and SHA256SUMS. Use Python 3.11+, NumPy, Pillow, DejaVu Sans and GNU g++ with C++17 and OpenMP.

```sh
python3 join.py
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_f108_Evidence.zip extracted
cd extracted
sha256sum -c SHA256SUMS
python3 -B F108/replay.py
python3 -B F108/review/run.py
```

The archive includes the numerical census, four readings, controls, fixed reader grades, the separate unseeded search and lossless excerpts from Yale University, Beinecke Library, MS 408, images 1006264 and 1006265. The original TIFFs remain in the project image archive. See F108/README.md for optional source checks. The saved and generated PDF files differ in bytes but render identically on all ten pages at 150 dpi.

[Quire M](../PASSAGE_QUIRE_M/README.md) · [Study 15](../PASSAGE_NETWORKS_15/README.md) · [Study 16](../PASSAGE_NETWORKS_16/README.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
