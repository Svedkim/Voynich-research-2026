# The Missing Fourth · Complete and missing combinations

**21 December 2026 · Complete for review.** This separate investigation follows [f108 · One leaf, two faces](../PASSAGE_F108/README.md) and [Study 16 · The M-1 Passage](../PASSAGE_NETWORKS_16/README.md). [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md) and the transcriptions remain unchanged. [Local Placement](../PASSAGE_LOCAL_PLACEMENT/README.md) is complete for review. [The M-1–f108 connection](../PASSAGE_M1_F108/README.md) is complete for review. [IPR-1](../PASSAGE_IPR_1/README.md) is complete and inconclusive. Study 17 remains on hold for discussion.

[Illustrated report](Voynich_The_Missing_Fourth.pdf) · [Offline combination atlas](Voynich_Combination_Atlas.html) · [Decision](Voynich_Missing_Fourth_Decision.md) · [Evidence ZIP](Voynich_Missing_Fourth_Evidence.zip) · [SHA-256 checksums](SHA256SUMS)

Start with the photographs on pages 2–3 and the controls on pages 5–8. Download the atlas and open it in a browser with JavaScript enabled. The decision and its copy inside the ZIP preserve the original pre-publication wording. This page records the subsequent GitHub consolidation of all four files.

## Where does D occur?

The three-group arrangement D is absent in all four readings. The last two groups of D occur ten times in the main reading. All four endings occur on the other face of the same leaf.

| Case | Three consecutive groups | Full triple | Recto ending | Preceding form on recto |
| --- | --- | --- | --- | --- |
| A | `qokeedy chey qokeey` | f108v.35 | f108r.15 | `cheey` |
| B | `qokeedy chey qokeedy` | f108v.38 | f108r.20 | `dain` |
| C | `qokeedy chedy qokeey` | f108v.52 | f108r.42 | `chedal` |
| D | `qokeedy chedy qokeedy` | Absent | f108r.26 | `okal` |

No face contains both adjacent pairs needed for D. Keeping each face's pairs therefore forces D to remain absent. Across the main reading, 47 of 307 adjacent sets varying by one d at both positions are complete. Only 70 have adequate counts for completion. Holding one group fixed in three-group windows gives 39 qualifying sets and zero completions. Across all possible sets the fixed-length reconstruction retaining local pairs gives a 42.48% chance of zero completions. These observations give little evidence for a prohibition.

## Bonus Round

**f103r.53 extends the f108v comparison.** Allow the first group to vary as well. In the order below, the differing position moves from first to middle to last. All four readings give these same four of eight possibilities. The order is for comparison only. The original three f108v observations are reused.

| Line | First | Middle | Last |
| --- | --- | --- | --- |
| f103r.53 | `qokeey` | `chedy` | `qokeey` |
| f108v.52 | `qokeedy` | `chedy` | `qokeey` |
| f108v.35 | `qokeedy` | `chey` | `qokeey` |
| f108v.38 | `qokeedy` | `chey` | `qokeedy` |

**The M-1 connection depends on overlapping evidence.** Using `qokedy` or `qokeedy` at every position gives seven of eight arrangements. Only `qokeedy qokedy qokeedy` is missing. Both f84r.22 and f108r.48 contain `qokedy qokeedy qokeedy`. Removing f75r.38 removes three arrangements and all three complete main sets found when allowing any single-character insertion at each variable position. The fixed-length reconstruction gives a 42.19% chance of at least seven arrangements in this family.

See the report on page 7 and the evidence tables `Combo/contexts/patterns.csv`, `Combo/contexts/summary.csv` and `Combo/wide/removals.csv`.

## Modification placement

The main inventory has 307 adjacent sets with both variants observed at both positions. Exchanging intact forms on the same face and hand among positions that agree after deleting d gave a median of 363. None of 999 draws fell to 307 or below. Excluding f108 gives 290 observed against 342 median. Confining exchanges to fragments narrows the difference. The exchanges can disturb neighbours, and other letters show similar tendencies. Once counts permit completion, 47 observed completions compare with 48.63 expected under pooled marginal reassignment.

The comparison was selected retrospectively. The readings share ink. No inference about meaning, intent, writing order or special status for d follows. No placement study has been started.

## Reproduce the findings

The archive includes the [Study 12](../PASSAGE_NETWORKS_12/README.md) input tables, ten verified photographic excerpts, source hashes, scripts and simulation draws. Download the four deliverables and checksum file to one folder. With Python 3.12, GNU g++ with OpenMP, NumPy and Pillow available, run the following in a fresh directory containing those files.

```sh
sha256sum -c SHA256SUMS
unzip Voynich_Missing_Fourth_Evidence.zip -d extracted
cd extracted
sha256sum -c SHA256SUMS
python3 -B Combo/replay.py
```

See the extracted README for optional raw transcription and original TIFF checks, report and atlas generation, and compiler sensitivity. [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Repository home](../../README.md)
