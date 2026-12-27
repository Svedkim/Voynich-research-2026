# Sources and retrospective verification

## Live authority

[GitHub main at review](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-f51d2a5b0f) · 13 December 2026 · [Senior navigation](../../../00_AI_NAVIGATION/README_FIRST.md) · [Start pointer](../../../00_AI_NAVIGATION/START_HERE.json) · [Authority v1.8](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v1.8_2026-12-13.json) · [Reconciliation index](../../README.md) · [Batch I](../README.md).

The [v8.8.49 corpus](../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.49.json) has 42,203,286 bytes. The local release copy matched both the live blob ID `2016ded188795419f63982d5db06b6e0d5676b63` and SHA-256 `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. The active register supplies the decisions. Earlier proposed patches and the copies of older corpora in the original archives are historical.

## Native files

[Archive manifest](archives.csv) lists the five Dropbox paths, revisions, sizes and SHA-256 values. All four designated originals were available. The labels in this table also give the argument order for the verification script.

| Label | Archive | Integrity and corpus comparison |
|---|---|---|
| LC1 | voynich_LC1_complete_bundle_v0.1.zip | 20/20 listed hashes. Parsed closeout synthesis identical to the active LC1 root. Designated source for the estimates. |
| Variant | voynich_LC1_complete_bundle_v0.1 (1).zip | 20/20 listed hashes. After stripping the enclosing directory, all **21/21 files** including the manifest match the original by name and content. The ZIP files differ in bytes. No substitution or additional evidence. |
| LC2 | voynich_LC2_complete_bundle_v0.1.zip | 38/38 listed hashes. Parsed synthesis identical to the LC2 root. LC2B’s post-freeze addendum concerns integer serialization only. |
| OPEN03 | voynich_OPEN03_P1_complete_bundle_v0.1.zip | 15/15 listed hashes. Closeout, execution and preregistration match the corpus integration hashes. Scientific fields agree. The integrated root adds metadata and v6.3 provenance. Use the saved corrected v0.1.1 inference. |
| T2 | MECH1_T2_complete_execution_bundle_v0.1.zip | 11/11 listed hashes. The five parsed snapshots agree apart from the later restriction on future work in the closeout's next_research_effect. All numerical and decision fields agree. |

The supplied Step 4A v0.6 line records used for the opportunity check match the original LC1 line-record hash `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b`. Step 4B token types and Step 5B line coordinates matched the other two original input hashes. No training, new matching rule, subgroup, shuffle, resampling, photograph or hypothesis search entered the recovery.

## Corpus locators

| Topic | Original roots and pointers |
|---|---|
| Selection and decisions | `scientific_question_reconciliation_v1_1` → recovery.routes 1-04, records r140/r141/r146/r175, dependency_review.notes E07/L03/L06 including dated L03. `evidence_dependency_graph_v0_21` edges listed in [dispositions](dispositions.md). |
| [LC1 and LC2](lc1.md) | `lc1_line_completion_vs_accumulating_state_v0_1`, `lc2_line_stop_trigger_discriminator_v0_1`, `tc1_terminal_token_decomposition_v0_1`, `lc3_visual_prefix_extent_pilot_v0_1`. Use the original LC1 synthesis and separate RF addendum for the two decisions. |
| [Repetition](repetition.md) | LC1 line_length_clue_resolution, `positional_step4a_v0_6` → line_position.repeat_boundary_test and November R110. |
| [Locality](locality.md) | `open03_p1_paragraph_vs_page_repertoire_concentration_v0_1`, `open03_dp2_branch_reconciliation_v6_3`, `stage7c_length_balanced_adjacency_disambiguation_v0_1`, `stage7d_cross_leaf_repertoire_localization_v0_1`, `stage7c_status_v4_0`, `stage7d_status_v4_1`. |
| [Mechanism comparison](mechanisms.md) | `mech1_t2_unified_extent_vs_separate_closure_hazards_v0_1` → source_records and `mech0_mech1_integration_synthesis_v0_1` → outcome_summary.MECH1_T2 and working_model_update. |
| Current findings | `active_research_state_v1_76` → established_observations, controlled_findings, negative_and_closed_results, working_theory_layer. `senior_postfreeze_current_scientific_view_v0_3` CV-03 and `senior_scientific_recovery_batch1_evidence_v0_1` 1-01 and 3-02. |
| Scope checks | `phaseB_core_robustness_results_v0_4_1` → endpoint_synthesis.LC1, LC2 and LC2_dual_readout. `phaseB_core_robustness_integration_synthesis_v0_1`, `phaseC_capability_integration_synthesis_v0_1`, `senior_november_reconciliation_evidence_v0_1` → source_rows NOV26-R110, R117–118, R224 and R403–405. |
| Historical wording | `notation_adaptation_collision_matrix_v0_1` rows[10] P11, `notation_adaptation_frozen_inventory_v0_1` frozen_payload_verbatim.predictions[10], `cross_domain_medieval_notation_adaptation_audit_v0_1` report_markdown_verbatim P11 and `closed_nonpromotable_recalibration_registry_v1_0` inventory[13] CLOSEOUT-LC1-LENGTH-CLUE. |

## Reproduce the checks

Use Python 3.9+ without optimization. The scripts need only the standard library. From this directory, substitute local paths for the input labels below, quoting names with spaces. The scripts print to standard output and leave sources unchanged.

```sh
python check_sources.py corpus.json LC1.zip variant.zip LC2.zip OPEN03.zip T2.zip
python check_lc1.py LC1.zip voynich_step4a_line_records_v0.6.jsonl
python check_locality.py OPEN03.zip
python draw_profile.py LC1.zip
```

- [check_sources.py](check_sources.py) verifies archive identities, internal manifests, corpus agreement and T2 roster membership. It prints [estimates.csv](estimates.csv). The confidence column is a percentage. Empty cells indicate no archived interval for that row. Criteria summarize individual components. The linked study notes give the complete decisions.
- [check_lc1.py](check_lc1.py) aggregates existing line and cell scores. It verifies the original H4 observations and expected overlaps, then tabulates the requested final-to-first endpoint against those same opening pools. This extra count is retrospective. It has no new interval. The original H4 slope and clustered interval are read from the saved result.
- [check_locality.py](check_locality.py) recovers wins, ties, losses, equally weighted stratum estimates and coverage from saved records. It reads the corrected uncertainty without repeating inference.
- [draw_profile.py](draw_profile.py) prints the [SVG figure](profile.svg) directly from the original contrasts and confidence limits. All study-specific member locators are in the four linked evidence notes.
