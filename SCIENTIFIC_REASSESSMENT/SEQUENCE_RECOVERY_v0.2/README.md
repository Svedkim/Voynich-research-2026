# Recurring sequences across the manuscript · v0.2

**20 December 2026 · Completed descriptive catalogue for review.** The search compared every eligible stretch in the supplied ZL3b-n transcription. It has no list of favoured words. The primary display covers four groups within prose lines on different physical sheets. Allowing up to two total character edits recovers 59 pairs covering 384 of 29,610 eligible positions. No exact pair of that length crosses sheets in this view.

## Read the results

| File | Contents |
| --- | --- |
| [Illustrated report](Voynich_Recurrence_Report_v0.2.pdf) | Findings and all 88 four- and five-group pairs within prose lines on pages 6–13 |
| [Searchable atlas](Voynich_Recurrence_Atlas_v0.2.html) | Download the raw HTML file and open locally. The reader starts with the three directly matched sites on three sheets. |
| [Report text](Voynich_Recurrence_Report_v0.2.md) | Summary, methods, scope and interpretation limits |
| [Within-line pairs](Within_line_pairs.csv) | The 88 pairs in report order. The map gives per-group edit costs. Preserve leading zeros. |
| [Cross-sheet coverage](Cross_sheet_coverage.csv) | All six primary measurements for each of the main, strict and split readings |
| [Evidence archive](Voynich_Recurrence_Evidence_v0.2.zip) | All locations, exclusions, direct pairs, maximal passages, reading checks, earlier control summaries, code, audits and replay instructions |
| [Scope check](Scope_check.py) | Reproduce the vocabulary and example counts below with Python 3 beside the intact ZIP. |
| [Checksums](SHA256SUMS) | SHA-256 of the files in this folder, excluding the checksum list |

## Which spellings were searched?

The input contained 35,933 usable positions with 9,095 distinct strings across all locations. The prose subset contained 31,830 positions with 7,851 distinct strings. A group is a transcription unit. Neither the search nor these counts assume a unit of meaning. Very short stretches may have no opportunity to match.

The following counts use all within-line prose pairs regardless of sheet, with at most two edits across each passage. They include exact and nested matches. The last column excludes a pair if either passage contains any of `qokeedy`, `qokeey`, `qokey` or `qokedy`. This is a literal filter applied after the search.

| Groups | All pairs | Without qokeedy | Without all four example forms |
| --- | ---: | ---: | ---: |
| 3 | 4,952 | 3,967 | 3,060 |
| 4 | 83 | 53 | 31 |
| 5 | 5 | 4 | 2 |

Across these three lengths, 1,976 distinct unordered pairs of differing strings appear in aligned positions. They are structural comparisons, with no assumption of shared identity. For example, row 2232 aligns **ycheor** chol **odaiin** chol s on f3r.20 with **ycheol** chol **daiin** chol s on f24r.18. RF preserves this pair. IT changes it.

## Reading and limitations

The initial pair from [Small Changes](../SMALL_CHANGES_v0.1/README.md) is row 79738. Rows 73849 and 79754 connect f111v.5 to both f103r.53 and f112v.16. These three passages occupy groups 5–8 on sheets T-6, T-1 and T-5. They all carry hand 3 in Step 4A. Both IT and RF preserve their spellings, though the number of such sets elsewhere varies across readings.

Two implementations agreed on all 347,695 rows across three readings of the same material. They share the prepared runs. They do not independently verify the ink. The catalogue includes checks on recorded line turns and other locations, with no matches reaching six groups under the main rules. The separate statistical calibration for unusual frequency was deferred. No inference of meaning, source, direction or copying is made. This release leaves the [active corpus](../../01_CANONICAL_CORPUS/CURRENT/README.md) and the [separate one-edit proposal](../ONE_EDIT_STUDY_v0.1/Voynich_One_Edit_Design_v0.1.md) unchanged.

## Verify and replay

Download the archive and extract it into a new directory. Read the included README and LOCK.md. From the extraction root, run the following on Linux with Python 3.12, GNU make, g++, GNU sort and bash.

```sh
sha256sum -c CONTENTS.sha256
bash replay.sh
```

The recorded clean replay agreed on 53 reconstructed data files. The reader logic was tested with Node using a simulated document. Browser layout was not independently verified. The evidence includes the source register, the historical design and pilot rules, the earlier blind length reference and the descriptive manuscript outputs.
