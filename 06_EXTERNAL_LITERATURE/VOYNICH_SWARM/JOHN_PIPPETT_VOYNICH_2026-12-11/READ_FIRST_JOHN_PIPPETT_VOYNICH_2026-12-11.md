# READ FIRST — John Pippett / Voynich Research

Acquisition review: 2026-12-11. **External reference only — not merged, not independently replicated.** Senior v8.8.47 remains paused pending new evidence; Junior remains independent. Acquisition is not authorization to run experiments or change scientific authority.

## Frozen acquisition

- Repository: https://github.com/johnpippett/voynich
- Latest listed revision checked 2026-12-11: `b6e1d9100100d0d52b29819e7e1d3c7d769e84c6`, 2026-09-30 15:30:32 UTC, “Record Sherwood example and source limits”.
- Original ZIP: https://github.com/johnpippett/voynich/archive/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6.zip
- Destination: `/Voynich Manuscript/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/JOHN_PIPPETT_VOYNICH_2026-12-11/`.
- Preserve ZIP and this index. Extraction optional. Useful loose files: README.md, STATUS.md, and reports named below. Do not execute downloaded code without review. ZIP bytes, size, integrity, extraction and Dropbox installation not yet verified.
- The source README records a September 17 commit-attribution correction with a historical commit map. Preserve the map if historical hashes are needed. The source distributes aggregate results, code and metadata rather than raw transcriptions or complete parsed/reference text. Review applicable source rights before redistribution. AI source-review activity is documented; independent multi-agent architecture not established.

## Priority source navigation

All links below use frozen revision `b6e1d9100100d0d52b29819e7e1d3c7d769e84c6`. Five principal reports/status were read directly via GitHub; README read from current default branch. Other linked records are navigation leads, not audited contents. Blob hashes are Git identities, not SHA-256 archive checksums.

| File | Purpose / inspected status |
|---|---|
| [STATUS.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/STATUS.md) | Current status; reviewed selected current and stopped branches. Blob `52cd362b7e037633c6bb62813b42a72755d1ce41` |
| [LINE_PHASE_LATTICE.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/LINE_PHASE_LATTICE.md) | Exact integer constraints. Blob `191b570b12539456e2c3fe9424371ad697a3a951` |
| [BOUNDARY_PREDICTION.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/BOUNDARY_PREDICTION.md) | Held-out endpoint association; matched controls. Selected sections reviewed. Blob `586f0e55d38728ae90fc6bc461f1fbc9645cb756` |
| [CROSS_LINE_TRANSFER.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/CROSS_LINE_TRANSFER.md) | Fixed endpoint model across line breaks. Blob `d0a25847455e2bdcc646b344f05483262bbeb80d` |
| [LOCAL_MEMORY.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/LOCAL_MEMORY.md) | Negative scoped finite edit-kernel result. Blob `ee9cd747d080c25704631787efdf6509526ac773` |
| [README.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/README.md) | Overview, reproducibility commands, source scopes |
| [OPTIMAL_SET.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/OPTIMAL_SET.md) | Exact key-set control; lead from README |
| [IDENTIFIABILITY.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/IDENTIFIABILITY.md) | Assignment necessity; lead |
| [STAGE2.md](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/STAGE2.md) | Physical-group substitution controls; lead |
| [bifolio manifest](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/data/bifolio_manifest.json) | Provider metadata grouping v3; lead |
| [source manifest](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/data/source_manifest.json) | Pinned source hashes; lead |

## Scientific acquisition assessment

### 1. Very high priority — fixed expansion / common line phase

`LINE_PHASE_LATTICE.md`, 2026-09-29. For a fixed block-size q > 1, unit emission lengths plus a shared space and line-ending contribution obey A x = 0 mod q if selected lines return to the same code phase. An integer left inverse of a selected row submatrix gives B A_support = I and hence x = 0 mod q. The report states that exact certificates were obtained in five of eight tracks, with the remaining three hitting the declared 4,096-bit intermediate integer limit. Five successes: ZL A visual and raw, IT A visual and raw, IT B visual. Three inconclusive: ZL B visual and raw, IT B raw. Earlier modulo-three test reportedly covers all eight tracks. The result allows zero and any nonnegative multiple of q; it does not force zero lengths. It constrains the fixed common-phase family, not all numerical coding. Variable padding, independent phases, contextual expansion and different units remain outside scope. No new symbol values or plaintext. Source-free certificate checker is available according to report; we did not execute it. Potentially useful complement to manuscript structural studies if independently verified; compare with existing Senior constraints before claiming novelty.

### 2. Very high priority — adjacent token endpoint dependence

`BOUNDARY_PREDICTION.md`: fixed six-compound unitization, 34 train and 13 test physical groups, position-specific baseline, smoothing alpha .1 / tau 10. Previous final unit predicts next initial unit. Gains are +.202634 bits/target ZL and +.182321 IT. Three 99-draw nulls (tail, same-length, matched predecessor) all rank observed gain .01; matched predecessor excess +.081042 ZL and +.096722 IT. Variable predecessor strata cover only 30.3% and 37.4% of targets. Positive groups 10/13 and 8/13. Both-word-type unseen subset: visual gains negative (-.079614 ZL, -.045933 IT); unseen ordered pairs allowing known words retain positive gains. Important qualification: this is not a universal new-word rule. Later same-target-remainder control uses only 99 ZL/153 IT visual targets, positive excess .191049/.143018 bits per variable target, susceptible to selection/conditioning. Selected a/o cases have two units ending r/l; not evidence for longer words. Association across boundaries was already reported by Smith and Ponzi (2019); Pippett explicitly claims controlled predictive contribution rather than priority of observation. Different transliterations of the same text are robustness tracks, not independent physical evidence.

### 3. Very high priority — failure of unchanged cross-line transfer

`CROSS_LINE_TRANSFER.md`: fixed within-line table evaluated against uniform arrangement of predecessor final units within matched cells (folio, paragraph-first flag, endpoint lengths). Conditional log2 likelihood ratios all negative: ZL visual -7.262 / raw -4.671, IT visual -39.475 / raw -22.064. Eligible pairs 185 ZL and 752 IT; informative visual pairs only 24 and 233 respectively. Leave-one-physical-group-out signs persist. Independent computation agreement reported, not rerun here. No cross-line parameter fitted; output is likelihood ratio, not p-value. Rejects unchanged transfer of this table, not all cross-line dependence or proof of complete line reset. Source lines and paragraphs partly transcription-defined; selected image review not blind. Compare with Epilectrik, Seeton and our own line-level findings.

### 4. High priority — local edit memory negative

`LOCAL_MEMORY.md`: exact-copy lambda=0 selected in both tracks; finite edit mixture lambda=.1, windows ZL 4 and IT 16. Held-out full mapped-word gain -0.004167 bits/target ZL, +0.001264 IT. Neither source beats both order nulls. 21.4% targets mapped to UNK. Previously inspected splits, no public precommit or independent replay; reported as exploratory. Failure is specific to this finite kernel, not all copying. Distinguish this full mapped-word endpoint from initial-unit prediction above.

### 5. High priority — cryptanalytic control failures and identifiability

README reports Latin homophonic controls missed four of 111,052 test characters despite certified dictionary optimum. Exactly four optimal maps, 45 of 46 observed assignments forced and matching planted map. Secondary character ranking recovers all 111,052 characters and 19,931 words after inspecting failure. This is development repair, not blind validation. Italian controls recover 43.35%/66.48%, unknown optima. Stage 2 simple-substitution controls recover all test characters for 32 Latin and 32 Old Italian keys, but each language uses fixed partitions; not independent texts. Manuscript reference-vocabulary matches 8.6–11.3%, no reading. Fixed Naibbe tables accept 78.3–78.9% of split-spaced tokens, multiple candidate readings, and Voynich features informed table construction. Later Naibbe relabel control fails all four planted keys (STATUS); no manuscript run, not evidence against cipher family. Compare with Carvalho's failed Naibbe-class controls.

### 6. High priority — source and historical claim audits

STATUS lists many small bounded checks: Child, Ardic, Newbold, Sherwood, Kiltau, CMM, Simonin, Ulyanenkov/Jama and others. These are reported source-method limits, not universal refutations. Potential useful leads:

- [Fontana published alphabet](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/docs/research/fontana-published-alphabet-2026-09-30.md): STATUS reports 23 sign/letter pairs in Omont 1897 with abbreviation rule; independent AI reading of original excerpt not stable. Do not use as confirmed Voynich key.
- [Zodiac panel control](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/ZODIAC_PANEL_CONTROL.md): STATUS reports exact conditional p=.42044, 52/78 matches; panel counts preserved; raw answer-to-image join unavailable.
- [Anchor audit](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/docs/research/anchor-audit.md): two identical complete radial labels f69v in both transcriptions obstruct mapping to different names via fixed context-independent mapping, conditional on label role/readings. No exclusion of lunar content generally.
- [Physical grouping audit](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/docs/research/physical-map-audit.md): README reports 52 bifolio groups and agreement on 225 shared page assignments; independent conservation verification remains outstanding.
- [Medical source candidates](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/docs/research/medical-corpus-candidates.md), Celsus and Hildegard source audits: useful historical comparator leads, not inspected beyond overview.

## Suggested future use (not authorized execution)

1. Check certificate arithmetic independently and map assumptions against Senior's segmentation and physical line constraints.
2. Cross-reference endpoint association and cross-line transfer using common physical-sheet grouping, exact unitization and controlled scoring. Do not count overlapping source data as independent replication.
3. Reuse the negative-control discipline for future cipher families: failure to recover known keys is a technical/identifiability limitation, not evidence against the manuscript hypothesis.
4. Use historical claim ledger and fixed-source examples as a source discovery aid rather than inherit its conclusions.

## Limits and disposition

External research archive recommended. No new Senior evidential vote, no scientific claim promoted, no claim of novelty relative to all of v8.8.47, no merge, no code execution. Reports and selected excerpts were inspected, not every file or referenced source. Public-source status/reported replays are not our independent verification. Some local cross-line records are explicitly unpublished. Source inputs must be acquired separately and their rights respected. No ZIP size or integrity established at this stage. Acquisition pending user's manual upload and subsequent Dropbox readback.

The Voynich Project (Burak Genç) remains a distinct incomplete acquisition because direct downloads could not be established. Do not conflate it with this repository.

