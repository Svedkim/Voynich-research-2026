# Source manifest and bounded verification

## Authority

[GitHub snapshot at review](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-af77190d5d) · 13 December 2026 · [Senior navigation](../../../00_AI_NAVIGATION/README_FIRST.md) · [Start pointer](../../../00_AI_NAVIGATION/START_HERE.json) · [Authority v1.8](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v1.8_2026-12-13.json) · [Reconciliation](../../README.md) · [Recovery index](../README.md)

The [active v8.8.49 corpus](../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.49.json) is the scientific reference. The release copy used for field-level review matched the live Git blob `2016ded188795419f63982d5db06b6e0d5676b63` and SHA-256 `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. Historical compendia embedded in study archives retain their original dates and scope.

- `scientific_question_reconciliation_v1_1` → recovery route 1-06, records r73, r84, r346 and dependency notes E06, E07, E08, L06. `evidence_dependency_graph_v0_21` → locality and sequence nodes, edges 3–10, 108, 110, zero-based.
- `active_research_state_v1_76` → controlled findings, closed results, inactive extensions and working theory WT-03. `senior_postfreeze_current_scientific_view_v0_3` → CV-03. `project_metadata.current_scope` preserves the stage summaries.
- [Recovery 1-04](../1-04_Threshold_Misses/locality.md) supplies the OPEN03 estimates and limits. [Recovery 1-05](../1-05_Boundary_Robustness/n1.md) supplies N1 coverage and weighting. Both are cited as published, with subsequent corpus reconciliation pending.

## Native evidence

[archives.csv](archives.csv) records the Dropbox paths, revisions, lengths, SHA-256 and Dropbox content hashes of 31 files. The first column gives local aliases. All size, content-hash and ZIP integrity checks passed. Source bundles, prior recoveries and the active corpus remain unchanged. Standalone files, bundle copies and November readbacks can refer to the same observation.

| Archive aliases | Records used and matching corpus roots |
|---|---|
| Apre, Aadd, Adisc, Ahold, A | 7A child preregistration, compatibility addendum, discovery, H1/H2 outcomes and closeout. `stage7a_section_block_page_identity_v0_1`. |
| Bpre, Bdisc, B, Bcore, Bfinal | 7B controls, discovery, activation, numerical records, reporting correction and final synthesis. `stage7b_bifolio_signature_mechanism_localization_v0_1`. The 7B5 v0.1.1 JSON matches both bundled copies. For decisions consult the corrected reports and gate-precedence addendum before interpreting automatic carrier labels. [7A/B field notes](stage7ab.md). |
| Cpre, C1, C2, C | 7C preregistration, matched-pair manifest, generation record, scoring clarification, aggregation and sign-flip inference. `stage7c_length_balanced_adjacency_disambiguation_v0_1`. |
| Dpre, D2, D, Dclose | 7D preregistration, scoring, inference and 7D4 synthesis in the merge package. `stage7d_cross_leaf_repertoire_localization_v0_1`. [7C/D field notes](stage7cd.md). |
| Eproto, Elocal, Epara, Ecopy, Einher, Etrans | [Stage 8 E1–6](stage8.md) in sequence. The directional-copying prototype is synthetic E4. E5 is the exact inheritance census. E6 contains the transformed census, paired directional addendum and synthesis. `stage8_small_experiment_sequence_v0_1` → experiments, source_artifacts and governance_history. `stage8_status_v4_4` → scope. |
| Lpre, Eladder, Lreport | Separate 8A locality comparison. Frozen rules, 8A4 inference and report from Dropbox, [limited to historical context](scale.md). No corresponding active result root identified. |
| GM, MU | Frozen designs, preflight, saved scores, inference and [closeout records](mu_gm.md). `gm1_paragraph_local_state_reset_v0_1`, `mu1_matched_directional_single_character_micro_update_v0_2`. |
| Step4C, NOV | `local_generation_step4c_v0_8` and `senior_november_reconciliation_evidence_v0_1` → NOV26-R117–118. The Step 4C v0.8r1 ZIP matches the embedded November native ZIP byte for byte. The November package also contains the saved audit and its contemporary v8.8.44 reference. [Group 11 pointers and original limitations](november.md). |

## Reproducing the recovery

Use Python 3.10+ with the standard library and assertions enabled. Use local copies under the aliases in the manifest, with the scripts and CSVs in one directory. The commands below create separate check outputs. All intervals, significance values, shuffles and thresholds are archived results.

```sh
python3 extract_stage7.py A.zip B.zip C.zip D.zip > stage7_check.csv
cmp stage7_check.csv stage7.csv
python3 extract_stage8.py Einher.zip Etrans.zip > stage8_check.csv
cmp stage8_check.csv stage8.csv
python3 check_mu_gm.py MU.zip GM.zip
python3 check_november.py NOV.zip
```

- [extract_stage7.py](extract_stage7.py) reads existing results and gate fields, checks the RAW margin and outputs [20 comparison rows](stage7.csv). Empty RF or diagnostic cells indicate that the field is inapplicable or outside this extract. H0 controls formal interpretation.
- [extract_stage8.py](extract_stage8.py) verifies saved E5/E6 records and arithmetic, then outputs [20 comparison rows](stage8.csv). Separate columns distinguish ordinary bootstrap intervals, paired directional intervals and shuffle summaries. The E5 and E6 exports omit some private-opportunity totals. See [the denominator limits](stage8.md).
- [check_mu_gm.py](check_mu_gm.py) verifies native digests and internal manifests and checks pair-weighted MU1 summaries and GM1 event means. The GM1 internal density baseline comes from its saved summary.
- [check_november.py](check_november.py) counts archived directed comparisons, verifies the stored target summaries and paragraph contrasts, and reads the recorded cluster intervals. It does not reconstruct matches or compute fresh edit distances.

These are retrospective extractions and arithmetic checks. No model, held-out evaluation, source matching, permutation procedure or dormant arm was run. Independent scientific review checked comparator definitions, formal precedence, uncertainty, study reuse and downstream wording.
