# Sources and reproducible extraction

The [repository manifest](repository.csv) records 28 input paths and Git blob identities at [the source revision](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-6d02a9df04). The [archive manifest](archives.csv) records 18 Dropbox files with paths, revisions, sizes, Dropbox content hashes and SHA-256 digests. Names in the first column are local paths for reproduction. The original archives stay in place.

Senior navigation v1.8 of 13 December points to [v8.8.49](../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.49.json), SHA-256 `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. The earlier release-candidate files document the question history. The active compendium controls current interpretation.

## Evidence map

| Topic | Compendium keys and original artifacts |
|---|---|
| Scope | `scientific_question_reconciliation_v1_1` → records r41, r167 and r350, recovery 1-11 and dependency review notes E03, M05, D03, E05 and E08. See also `evidence_dependency_graph_v0_21`. |
| Locality and recurrence | `local_generation_step4c_v0_8` and the corrected Step 4C v0.8r1 summary and reproduction notes. The July reconstruction supplies the corrected window counts. No byte identity with the earlier run is assumed. |
| Implementations | `generative_tournament_step4d_v0_9`. In the step directory, the v0.9 dossier and producer define inputs, procedures and scores. Use the published model summary, metric results, signature matrix and original simulation vectors for numerical results. |
| Historical interpretation | `post_stage4_synthesis_step4f_v1_1` and `stage4_completion_v1_1`. The native Step 4F JSON and ten-row hypothesis ledger preserve the July interpretation. The completion summary repeats it. |
| November correction | `senior_november_reconciliation_evidence_v0_1.source_rows`, especially NOV26-R110, R113–119, R121–124 and R129. The 19 November scientific audit and reproduction ZIP under `audit/package/` include `INFERENCE_REVIEW.md`, `grammar_local/local-results.json` and the tournament README, input exclusions, independent family table and checks. These supply the reproduction limits and correction. No second replay was attempted. |
| Selected outcomes | `global_failure_topology_audit_v0_1`, `closed_nonpromotable_recalibration_registry_v1_0`, `governance_outcome_registry_v1_0` and `governance_outcome_registry_v1_1`. The 17 illustrations, 41 selected outcomes and two versions of the roster overlap. |
| Follow-up mechanisms | `stage6_final_synthesis_v0_1`, both Stage 6 bundles, Stage 6Z closeout and clarification, MGML1 development ZIP, `mgml1_phase1_development_tuning_closeout_v0_1` and `mgml1_phase1_branch_review_v0_1`. See [mechanisms](mechanisms.md) for the roles of GM1, MU1 and inactive successors. |
| Constraints and interpretation | `senior_postfreeze_current_scientific_view_v0_3` including CV-01, CV-02, CV-04 and CV-09, `active_research_state_v1_78.working_theory_layer` for WT-03, `senior_scientific_recovery_batch1_evidence_v0_1` and the published recoveries 1-03 through 1-10. See [constraints](constraints.md) for the measurement-specific links. Reused observations and later summaries carry no independent replication weight. |

## Reproduce the bounded calculations

From this directory use standard-library Python 3 with the manifest files under `inputs/` and the pinned compendium at the path shown below.

```sh
python3 check_tournament.py inputs/step
python3 check_phrases.py inputs/step
python3 check_phrases.py inputs/step --svg > reproduced.svg
python3 check_topology.py inputs/voynich_project_compendium_v8.8.49.json
```

The [tournament script](check_tournament.py) joins the published rows and checks [comparisons.csv](comparisons.csv). The [phrase script](check_phrases.py) reads the existing inventory and counts outcomes in the saved draws. Its optional SVG output reproduces [the figure](matrix.svg). The [topology script](check_topology.py) verifies the original selections and checks [outcome_index.csv](outcome_index.csv). Both CSV checks also accept `--csv` to emit their tables. Other arithmetic, including the two denominators for joins across lines, appears beside the relevant numbers. None of these commands executes archived producers, generates observations or changes a decision.
