# The 88 recovered passage pairs · Structural study v0.1

**20 December 2026 · Completed for review.** When one group differs in a four-group pair, 23 of 28 differences fall at an end. When two groups differ, 46 of 88 differing positions fall at an end. These counts exclude the ten fours already contained in longer matches. The comparison describes the selected passages. Its statistical rarity has not been tested.

| Resource | Contents |
|---|---|
| [Six-page report](Voynich_88_Patterns_v0.1.pdf) | Position counts, unchanged strings, character differences, all five longer pairs, the original five-site set and physical distribution |
| [Offline explorer](Voynich_88_Explorer_v0.1.html) | All 88 paired passages with source addresses, differences, overlapping rows and reading checks. Download the raw file and open it locally to use the filters. |
| [Evidence and replay](Voynich_88_Evidence_v0.1.zip) | Source extracts, analysis scripts, tables, separate audits, report and explorer |
| [SHA-256 checksums](SHA256SUMS) | Integrity checks for the three downloads |

## Scope and checks

The input is the [published within-line catalogue](../SEQUENCE_RECOVERY_v0.2/Within_line_pairs.csv) from [sequence recovery v0.2](../SEQUENCE_RECOVERY_v0.2/README.md), [pinned to the source revision](../SEQUENCE_RECOVERY_v0.2/Within_line_pairs.csv). It includes all sheet relationships. Each pair permits up to two character edits in total at fixed group boundaries. The original study and this follow-up use the same observations.

An independent reconstruction recovered 83 four-group pairs and five five-group pairs. Removing contained fours leaves 73 fours, including one exact match, and five fives. Of these 78 maximal pairs, 46 reuse at least one group position in another maximal pair. Each of the 7,680 largest selections without shared positions contains 54 pairs. The difference in end shares persists in every selection. These selections overlap one another and do not represent independent replications.

Eleven exact two-group strings recur across disjoint pairs. No exact three-group string does so within this inventory. Both passages retain their recorded forms under all four reading checks in 47 of 88 original pairs and 44 of 78 maximal pairs. The checks cover IT, RF, splitting uncertain spaces and excluding bracketed alternatives. The study makes no claim about meaning, direction or production. The approved corpus remains unchanged.

## Verify and replay

Save the three downloads and SHA256SUMS together. From that directory on Linux with Python 3.11 or later, extract into a fresh folder and run the checks below. Node.js enables the optional explorer logic tests.

```sh
sha256sum -c SHA256SUMS
unzip Voynich_88_Evidence_v0.1.zip -d study88
cd study88
sha256sum -c SHA256SUMS
bash E88/replay.sh
```

The clean replay reproduced all analysis CSVs, the validation summary and the explorer byte for byte. Filters and links were checked programmatically. Live browser layout was not verified. See E88/README.md inside the archive for the table guide and individual analyses.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
