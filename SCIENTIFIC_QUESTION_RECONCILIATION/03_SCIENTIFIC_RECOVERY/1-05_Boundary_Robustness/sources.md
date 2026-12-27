# Source manifest and reproduction

## Authority and navigation

[Review snapshot on GitHub](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-5e1e9cccbd) · 13 December 2026 · [Senior navigation](../../../00_AI_NAVIGATION/README_FIRST.md) · [Start pointer](../../../00_AI_NAVIGATION/START_HERE.json) · [Authority v1.8](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v1.8_2026-12-13.json) · [Reconciliation](../../README.md) · [Recovery index](../README.md).

The [active v8.8.49 corpus](../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.49.json) has 42,203,286 bytes. The local release copy matches the GitHub blob `2016ded188795419f63982d5db06b6e0d5676b63` and SHA-256 `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. Read the current register with [dated updates](../../02_RELEASE_CANDIDATE/v8.8.49/Question_Recovery_Updates.json), [Batch I](../../02_RELEASE_CANDIDATE/v8.8.49/Recovery_Batch_I.json) and [current view](../../02_RELEASE_CANDIDATE/v8.8.49/Candidate_Scientific_View.json).

| Use | Corpus roots and fields |
|---|---|
| Priority, questions, downstream | `scientific_question_reconciliation_v1_1` → recovery route 1-05, records r120/r188/r341, dependency notes E01, L01, M02. `senior_postfreeze_current_scientific_view_v0_3` → CV-03, CV-09. `active_research_state_v1_76` → controlled findings and WT-03. `evidence_dependency_graph_v0_21` → nodes and edges. |
| Original transfer tests | `bnd1_pre_drawing_stop_regime_transfer_v0_1`, `bnd2_post_drawing_start_regime_transfer_v0_1`, `bnd3_post_drawing_line_open_regime_transfer_v0_1`, `bnd4o_later_interruption_line_open_recurrence_v0_1`, `bnd4s_later_interruption_stop_regime_recurrence_v0_1`, `post_BND4O_boundary_asymmetry_synthesis_v0_1`. See [file and field map](boundaries.md). |
| Pairing and mechanisms | `mech1_t1_capacity_vs_first_interruption_v0_1` → source_records, preregistration, results, closeout. `mech0_mech1_integration_synthesis_v0_1` → outcome_summary. [Paired result pointer](overlap.md). |
| Robustness | `phaseB_core_robustness_preregistration_v0_1`, `phaseB_core_robustness_results_v0_4_1`, `phaseB_core_robustness_closeout_v0_4_1`, `phaseB_core_robustness_integration_synthesis_v0_1`. Parent context in `notation_branch_N0_N7_full_synthesis_v0_1`, `notation_branch_evidence_vs_promotion_governance_v0_1`. |
| Interruption distributions | `senior_november_reconciliation_evidence_v0_1` → source_rows, NOV26-R111. `positional_step4a_v0_6` → drawing_boundaries and cross_source_robustness. [Native and audit pointers](r111.md). |

Related readings at the same revision include [1-01](../1-01_BND6_Joint_Regime_Recovery/BND6_1-01_report.pdf), [1-03](../1-03_Uncertain_Separators/README.md), [1-04](../1-04_Threshold_Misses/README.md) and [3-02](../3-02_Physical_Writing_Space/Report_3-02.pdf). These sources establish scope and reuse. Earlier corpora inside historical ZIPs have no current authority.

## Native sources

[archives.csv](archives.csv) lists original Dropbox paths, revisions, byte sizes, SHA-256 and Dropbox hashes for five BND bundles, Phase B, the November audit and a separately stored copy of the Step 4A dossier. The short names are local aliases. Sizes, content hashes and ZIP integrity checked. The [N1 note](n1.md) supplies separate parent file paths and SHA-256 values. All requested bundles were available.

The Phase B preregistration and closeout match their parsed corpus roots. Results match after representing four native NaN entries as null. These are the two unavailable N1 exclusion metrics repeated in the views and synthesis. None was imputed. The Step 4A dossier agrees with its parsed corpus root and is byte-identical to the audit copy. The November audit recovered the old pooling calculation numerically. The archived original script pointer alone cannot establish its implementation.

Use these three files from the November ZIP's `project_sources/` directory. They match the supplied project inputs and correspond to the historical Step4A v0.6, Step4B v0.7 and transliteration pack v1 copies.

| File prefix | SHA-256 |
|---|---|
| 01 · line records | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| 02 · token types | `d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a` |
| 04 · transcription pack | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |

## Retrospective checks

Run with Python 3.10+ standard library and assertions enabled. Use the aliases above for local copies, the [N1 roster](n1.md) under its archived filename and the following commands in a working copy of this folder. Outputs use fresh names.

```sh
unzip -q NOV.zip 'project_sources/01-*' 'project_sources/02-*' 'project_sources/04-*' -d inputs
python3 check_overlap.py BND1.zip BND3.zip BND4O.zip BND4S.zip inputs/project_sources/01-* inputs/project_sources/02-* --pairs > pairs_check.csv
python3 phase_b.py PB.zip > pb_check.csv
python3 check_n1.py PB.zip voynich_N1_RL_channel_separation_real_roster_v0.1_FROZEN.json inputs/project_sources/01-* inputs/project_sources/04-* > n1_check.csv
python3 r111.py NOV.zip > distances_check.csv
cmp pairs_check.csv same_line.csv
cmp pb_check.csv phase_b.csv
cmp n1_check.csv n1.csv
cmp distances_check.csv r111.csv
```

- [check_overlap.py](check_overlap.py) verifies the four original rosters, scores and overlaps. [same_line.csv](same_line.csv) has one row per paired later target. Aggregate later targets by line before averaging within bifolios. The saved full-25 OPEN difference is independently reproduced. The STOP comparison is descriptive arithmetic.
- [phase_b.py](phase_b.py) verifies the bundle release hashes and extracts [18 boundary cells](phase_b.csv) without executing historical model code. [check_n1.py](check_n1.py) recovers [six N1 rows](n1.csv) and checks sequential exclusions against saved case IDs. Blank unavailable metrics are intentional.
- [r111.py](r111.py) reads the fixed line records and recorded marker arrays. [r111.csv](r111.csv) gives the 12 checked aggregate values and 24 retrospective ordinal cells, including support sizes and counts absorbed into the other bin. No additional manuscript locations were sought.

The independent review checked the original MECH1-T1 estimand, overlap, missing uncertainty, Phase B eligibility and the scope of downstream statements. No new bootstrap, model, experiment or formal decision was introduced.
