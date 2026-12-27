# Research coverage audit · 17 December 2026

**Finding.** The approved corpus was accessible. The main reading routes omitted later studies. A researcher could follow the advertised instructions, reach v9.0 and still miss analyses that changed the questions to ask. The [research index](RESEARCH_INDEX.md) now presents those studies first and gives readers a way back to the older evidence. The [publication procedure](PUBLICATION.md) covers both uploads and subsequent advice.

## What the audit covered

We inventoried the untruncated [main tree before repair](PUBLIC_ARCHIVE.md#revision-ea55df95d1), all 1,789 tracked files and the titles of 126 reachable commits, including imported history. We verified the Markdown input bytes against Git object IDs. We traced ordinary inline relative links in 381 Markdown documents from the repository home and Senior reader separately. Directory links lead to a README when present. Absolute URLs, HTML traversal, manual folder browsing, archive contents and fragment validity fall outside that test.

| Reachable from repository home | Before | After, restricted to the same original files |
| --- | ---: | ---: |
| README files, a subset of Markdown | 129 / 139 | 139 / 139 |
| All Markdown documents | 307 / 381 | 381 / 381 |
| PDF documents | 26 / 31 | 31 / 31 |
| HTML documents | 8 / 9 | 9 / 9 |

An absent route under this test does not establish that a file was lost or never cited elsewhere. All paths at the six snapshots below were still present in the pre-repair tree. This tests names, not byte identity over time, deleted intermediate files or research held outside main.

| Earlier reference | Tracked paths retained |
| --- | ---: |
| [v8.8.47](PUBLIC_ARCHIVE.md#revision-2dcf281e77) | 41 / 41 |
| [v8.8.48](PUBLIC_ARCHIVE.md#revision-9f5bd20175) | 47 / 47 |
| [v8.8.49](PUBLIC_ARCHIVE.md#revision-4b196a5465) | 149 / 149 |
| [Graphical consolidation](PUBLIC_ARCHIVE.md#revision-25d14cdea9) | 335 / 335 |
| [v8.8.50](PUBLIC_ARCHIVE.md#revision-3dcb69d20b) | 526 / 526 |
| [v9.0 activation](PUBLIC_ARCHIVE.md#revision-58457fb8bc) | 1,510 / 1,510 |

## What readers were missing

- **Ten commits after activation** changed seven research folders without changing the main reading routes. The ten include setup, amendments and closeouts. Counting them as ten independent discoveries would inflate the evidence.
- **The ten missing README routes** included the Senior Goblin plan and results, Combined Scientific Synthesis, Grey Mass, Boundary and Interior, Pattern Atlas, Physical Boundary and its capacity check, the independent assessment of Continuation 07, and the graphical copy of Recovery 3-01. The PDF-only Pattern Synthesis required a separate route.
- **Senior work and historical coverage.** The discovery register inside Reconnaissance stops at 07. Its later reviews and claims must be read through 10. Study 146 already had a route through the external register. Its Senior remeasurement now has a direct entry. Versions 8.8.47 through 8.8.50 remain historical even where stored under CURRENT.
- **Duplicate records.** Recovery 3-01 has six matching paths and blob IDs across its two homes, and 3-02 has 33. Review each body of evidence once. Retain the separate scope of the graphical archive.
- **Outside GitHub.** Underlying Identity is recorded with the author's Library filenames and evidence archive checksum. Its primary files were not part of the audited Git tree. The later four-study synthesis cannot replace its controls and worked ledger. No custody change was made.
- **Residual link limits.** The scan flagged 675 relative references to 297 unavailable paths, all inside a deliberately partial [Bystroushaak source snapshot](../06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/READ_FIRST.md). Its source guide gives pinned upstream routes. The imported text remains intact. This audit does not certify Dropbox holdings, remote links, completeness of upstream archives, or the scientific validity of results.

## Consequences for the next reassessment

The original reassessment order relied on the history check to catch additional work. Explicitly read the [Senior Goblin findings](../SCIENTIFIC_REASSESSMENT/SENIOR_GOBLIN_REVIEW_v9.0/Results_2026-12-16/README.md), [combined order analysis](../SCIENTIFIC_REASSESSMENT/COMBINED_SCIENTIFIC_SYNTHESIS_v9.0/Order.md) and [Study 146](../SCIENTIFIC_REASSESSMENT/BOUCHARD_146_PHOTOGRAPHIC_REPLICATION/README.md). Include the independent assessments and interim consolidations listed in the index. Check earlier proposals for duplication before recommending a new experiment. The records establish a retrieval failure. Its effect on individual scientific decisions still needs case-by-case review.

The active release, historical reports and scientific decisions are preserved. No follow-up is launched by this audit.
