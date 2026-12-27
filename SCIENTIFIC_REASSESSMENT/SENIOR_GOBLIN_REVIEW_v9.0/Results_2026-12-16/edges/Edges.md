# How much exact repetition should we expect at a break?

**Six exact repeats across 3,240 consecutive same-paragraph line breaks compare with about eight expected** when each page supplies its own closing and opening vocabulary. At ordinary spaces we see 245 against about 193. This exploratory check suggests that both the available spellings at each type of edge and unusually frequent nearby repetition inside lines contribute to the raw contrast. Six observations offer little basis for claiming deliberate avoidance.

| Strict ZL edge | All observed | Expected by free shuffle | Eligible pairs without shared tokens | Observed on them | Expected without shared tokens |
|---|---:|---:|---:|---:|---:|
| Ordinary within line | 245 / 27,314 | 352.92 | 27,314 | 245 | 192.70 |
| Marked drawing within line | 4 / 752 | 11.16 | 729 | 4 | 3.38 |
| Line break, historical | 6 / 3,279 | 7.93 | 3,279 | 6 | 8.32 |
| Line break, consecutive raw loci | 6 / 3,240 | 7.86 | 3,240 | 6 | 8.24 |

Step 4A provides 3,986 nonempty rows on 204 pages. All aligned to the ZL pack. The first two rows sum to r27's 249 / 28,066. Line breaks join consecutive retained records on the same page with the same paragraph index. The last row implements r340 by removing 38 joins skipping one raw locus and one skipping two. These are alternative denominators. Following recovery 1-04, a pair at a seam measures neither overlap anywhere on the two lines nor when a scribe stops.

## Why a free shuffle misleads

For each left token count what fraction of eligible right tokens on that page in the same edge class equal it. Sum those fractions over focal pairs with donors. With all right tokens eligible this gives the exact mean over permutations. Each restricted comparison instead uses the available pool for that focal pair. No common permutation is assumed.

In a run A B C, the left B of B C can be compared with **the very same B** on the right of A B. Even dropping the original B C pair leaves that error. At 89 drawing breaks this is possible. It contributes 8.05 of the free shuffle's 11.16 expected matches. Excluding only the original pair gives 12.96 expected over 731 pairs on 90 pages after dropping 21 singleton pages. Dropping any donor sharing either token occurrence leaves 729 on 89 pages. Requiring entirely different lines gives 3.52 expected on those 729. Only 36 disjoint-pool drawing cases have both matching and mismatching options. Spelling equals spelling throughout, including normalized uncertain forms. This comparison cannot separate local drift, paragraph composition, transcription effects or a production rule.

## Four marked repeats

One-based strict positions, with raw line numbers in the supplied corpus pack. Markers are transcription evidence. No pixel adjudication was made.

| Locus | Pair | ZL pack line | Check |
|---|---|---:|---|
| f26r.9 +P0 | 6–7 dy | 1108 | Second of three breaks. RF extended distinguishes dy and @152;y at 9199. RF reduced restores equality. |
| f45v.6 +P0 | 6–7 dy | 1965 | Second of two breaks. RF extended preserves the pair at 9729 despite a different line opening. |
| f75r.13 +P0 | 3–4 qokedy | 4005 | Begins four consecutive qokedy tokens. The next two joins also count among ordinary repeats. RF extended changes the last member at 11071. |
| f93v.4 +P0 | 6–7 chol | 6074 | First of three breaks. RF extended preserves the pair at 12638. |

Run `python edges.py /path/to/project_sources /path/to/output` with the original numbered 01 and 04 files. The script verifies both SHA-256 digests. EdgeCounts.csv gives every sensitivity and EdgeRepeats.csv the ten rare sites. Source references are Question_Register.json records r27 and r340, Recovery_Register.json entry 1-04 and positional_step4a_v0_6. This is a retrospective diagnostic without significance tests or a change to prior verdicts.
