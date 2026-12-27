# Scope and reproduction

**16 December 2026 · Senior programme · Exploratory supplement.** Source revision [3cf81bf](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-3cf81bfb16). [Live v9.0 index](../../01_CANONICAL_CORPUS/CURRENT/v9.0-parts/INDEX.json) at that revision points to the approved 675-root corpus. The uncompressed JSON used here has SHA-256 `8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979`. Senior was active. Historical candidate and pause flags describe earlier states.

Six reviewers worked on historical constraints, the 56 discoveries and 16 relationships, the renderer, rival explanations, boundaries, and visual evidence. The synthesis adds the row-order comparison and cross-checks. Reviewers have overlapping sources and a shared model background. Their judgments are not independent observations.

The [question register](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.0/Question_Register.json) and [current scientific view](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.0.md) identify the relevant scopes. The [previous review](../SENIOR_GOBLIN_REVIEW_v9.0/Results_2026-12-16/Audit.md) screened the register and corpus roots. This synthesis draws selectively on those 398 questions, with current recovery fields taking precedence. It covers all 56 reconnaissance claims, all 16 independent-review relationships and all six Continuation 10 dispositions. It does not rerun every historical study or independently read new photographs. Illustrations link to the earlier Yale crops and their [manifest](../SENIOR_GOBLIN_REVIEW_v9.0/Results_2026-12-16/plates/Manifest.csv).

## Reproduce the quantitative checks

Run from this directory using Python 3.12. Only `order.py` requires NumPy (2.3.5 used). Supply `project_sources` with the following two byte-identical inputs and point `approved.json` to the uncompressed v9.0 file. Write the new tables into an empty directory. The scripts check source hashes.

| File in project_sources | SHA-256 |
|---|---|
| 01-voynich_step4a_line_records_v0.6.jsonl | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| 04-voynich_transliteration_corpus_pack_v1.txt | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |

```sh
mkdir replay
python checks/models.py approved.json replay
python checks/neighbors.py project_sources replay
python checks/order.py project_sources replay
python checks/returns.py project_sources replay
python checks/trails.py project_sources replay
python checks/audit.py project_sources replay
python checks/Replay.py
```

- [models.py](checks/models.py) reads the 88 model classifications, checks their thresholds and lists [all 28 target pairs](checks/Pairs.csv) and [12 repeat audits](checks/Repeats.csv). The three highlighted targets were selected retrospectively for interpretation. Eight of the 28 pairs have no survivor. No generator was refitted.
- [neighbors.py](checks/neighbors.py) extends the [prior edge script](../SENIOR_GOBLIN_REVIEW_v9.0/Results_2026-12-16/edges/edges.py). It verifies the prior disjoint exact counts. It then calculates exact means over legal ordered assignments. The same occurrence cannot be assigned twice. The minimum and maximum leave-one-sheet-out columns are differences in counts, not rates. The blank cell for unrestricted one-edit variability avoids double counting sites where either edit class can occur.
- [order.py](checks/order.py) independently calculates one-edit status and the pair expectations. It permutes occurrence indices without replacement within bins on each row, independently across rows. The observed order occupies column zero and is excluded from the 4,999 draws. The same draw determines both distances. `1-2` is the difference in counts, not rates. Simulation seed 12162026. The additional rule fixing both outer characters was appended last. There is no correction for exploratory selection. [audit.py](checks/audit.py) checks the means against the first implementation and reports the sensitivity subsets.
- [returns.py](checks/returns.py) independently computes first and last match expectations under fixed lengths. Rows labelled `split` are measured inside stretches between markers, never across them. Character contributions partition matching pairs and share the full comparison denominator. [trails.py](checks/trails.py) counts all distinct compatible letter strings by dynamic programming. It treats repeated identical transitions as indistinguishable, sums first and second moments of distance-two matches and checks the attainable ranges.
- [Replay.py](checks/Replay.py) uses [Edges.csv](checks/Edges.csv) or the five original paths in [Sources.csv](checks/Sources.csv). The extract was checked against the original bundles. The photographic and archival comparisons in the essays are documented by witness, register and source names.

Repeated sites, different readings, nested rosters and shuffles of the same occurrence are dependent. A missed decision threshold, a missing comparison and a contradictory observation have distinct meanings throughout. No new vote, corpus amendment or successor study follows from this report.
