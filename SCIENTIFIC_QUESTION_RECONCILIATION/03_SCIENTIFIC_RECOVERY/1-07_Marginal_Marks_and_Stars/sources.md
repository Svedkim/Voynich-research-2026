# Source manifest and retrospective checks

[Repository paths and Git blob IDs](repository.csv) · [Dropbox paths, input aliases, revisions, sizes and hashes](archives.csv)

The base is [Svedkim/Voynich-Research at 952cb28](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-952cb2846c). Senior navigation, authority v1.8 and the recovery list identify the active compendium v8.8.49. Its SHA-256 is `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. The candidate records supply history only. Prior recoveries 2-01 and 1-03 supply their published conclusions. Every Dropbox file in the manifest was checked against the returned byte size and Dropbox content hash. SHA-256 values cover original file bytes. A package hash does not imply inspection of every member.

## Evidence locations

| Subject | Primary records |
|---|---|
| Scope and decisions | `scientific_question_reconciliation_v1_1` → records r5, r14, r131 and r148, recovery route 1-07, dependency notes D10, L02, L04, M03. `active_research_state_v1_78` → OBS-04, CLOSED-11/14/15 and WT-03 ENTRY_ROLE. `senior_postfreeze_current_scientific_view_v0_3` → CV-07 and CV-12. |
| f49v | `senior_december_08_research_evidence_v0_1` → MRT-1 and Variable Positions. MRTreport, MRT, VPreport and VP. See the [table](f49v.md) for precise member names, reader differences and RF attribution. |
| Survey | `sidequests.general_observation_first_highres_visual_audit_v0_1`, `historical_candidate_registry_duplicate_erratum_v0_1`, and Survey.json → embedded Part 7, 12 and 13 records, synthesis and final ledger. [Survey references](survey.md). |
| Reliability | `dp1_recipe_stars_annotation_reliability_v0_1_3` and `dp2_m1_compound_centre_morphology_calibration_v0_1`. DP1, drift, B3, B3note, C3, DP2trigger, DP2pre, DP2roster, D4, E4, DP2, DP2report. The separate paired DP2 CSV was unavailable. The [analysis](reliability.md) explains how the saved matrices were checked. |
| Mapping | `open04_programme_a_crosswalk_feasibility_closeout_v0_2_1`, `open04_b0_scope_control_closeout_v0_1`. A0 clearance, A1pre protocol definitions, R1/R2 completed returns, A1 calibration stop and addendum, B0 closeout, CR1 loss register. [Access and limits](linkage.md). No reserved targets, pages or response packets examined for mapping. |
| Unexecuted studies | `abandoned_dormant_ideas_registry_v1_1.items` → DP1-DOWNSTREAM, GA-STAR-RQ1–6, OPEN-02-HISTORICAL, OPEN-04-HISTORICAL, OPEN04-A1-FULL-A2 and INACTIVE-06-OPEN04-B0-CR1. |
| Downstream | `evidence_dependency_graph_v0_21` edges 33–39. `rs0_recipe_stars_visible_entry_paragraph_crosswalk_v0_1`, `rs1_star_entry_fam2_start_transfer_v0_1`, `rs2_star_entry_vs_ordinary_line_open_lo1_axis_v0_1`, `rs3_star_open_third_regime_reused_data_v0_1`. `f116r_register_to_running_text_forensic_synthesis_v0_1`, `post_RS_f116r_document_role_repertoire_synthesis_v0_1`, `senior_november_reconciliation_evidence_v0_1.source_rows` → NOV26-R008. |

The supplied `voynich_transliteration_corpus_pack_v1.txt` matches the historical survey input SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. The ZL page headers identify the physical groups. The two RF files verify the f49v variable positions. The f111v paragraph flags distinguish editions. Editorial star descriptions were never used to fill gaps in the survey.

## Original survey identity

The archived 13-part synthesis matches the pre-normalization hash recorded in the compendium. Its `source_part_audits` contain the original JSON records. The separate Part 12, Part 13 and freeze files were not located. Re-serializing the two embedded records in original key order with two-space indentation, UTF-8 and a final newline only for Part 13 reproduces both declared digests. The normalized corpus updates provenance references, including the compendium version in Part 13's methods. The findings and inventories agree.

| Original filename | SHA-256 | Evidence |
|---|---|---|
| MS408_part12_observation_first_visual_audit_v0.1.json | `e181cc82692890eb2e97354d9dafc4edf5a145583ca7ff33426ccce34dc8f3f2` | Recovered from synthesis |
| MS408_part13_observation_first_visual_audit_v0.1.json | `86d61378df704419df9b2ab53711b00173dfd09c1c07fae3b672eadfbcebf49c` | Recovered from synthesis |
| MS408_visual_audit_candidate_freeze_after_part12_v0.1.json | `b8c96105130f6d6ac4cc4abd7db9320a587d4e153baaf9e389c8525717abd091` | Reported in Part 13 only. P12-01 rule and outcome preserved on both sides of the handoff. Timing rests on the saved provenance. |

## Reproduce the bounded calculations

Use Python 3.10 or later with assertions enabled. From this directory set `S` to a read-only source directory with the input aliases listed in archives.csv. The commands below run on a Unix shell. They read no photographs or reserved A1 material.

```sh
python3 check_f49v.py "$S/MRT.zip" "$S/VP.zip"
python3 check_order.py "$S/Survey.json" | cmp - order.csv
python3 draw_order.py | cmp - order.svg
python3 check_reliability.py "$S/DP1.zip" "$S/DP2.json" "$S/D4.csv" "$S/E4.csv" | cmp - reliability.csv
python3 check_linkage.py "$S/A1.zip"
```

The scripts verify fixed row differences, alternative ordinals and saved role windows, count alternating segments, draw the schematic, check agreement matrices and total completed calibration flags. No new thresholds, classifications, tests of function or fitted models enter the results. Independent review covered the source interpretations and the limits of inference. It provided no additional manuscript annotations.
