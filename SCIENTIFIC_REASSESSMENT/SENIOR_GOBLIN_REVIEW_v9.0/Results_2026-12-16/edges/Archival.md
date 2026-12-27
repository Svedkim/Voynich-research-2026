# What survives a change of boundary?

I searched the 665 root names in the v8.8.50 compendium and inspected selected July–August records on local edits, line position, paragraph renewal, interrupted writing and abandoned designs. The figures below are archival. I compared the embedded examples without rerunning the studies, inspecting pixels or using recent results. All paths start at the compendium root. Array indices start at zero.

## Six repeats, seven locations

Step 4A counted exact repetitions at successive token positions within lines and at same-paragraph line breaks.

| ZL token rule | Within lines | Across line breaks | Unique to this rule at a break |
|---|---:|---:|---|
| Strict | 249 / 28,066 | 6 / 3,279 | f35v.16–17 +P0, `daiin` |
| Comma also splits | 282 / 30,501 | 6 / 3,279 | f84r.22–23 +P0, `dar` |

Five sites survive both rules, including f82r.3–4 +P0 `qokaiin`. The two totals conceal a substitution. Compare the disputed gaps with those five stable cases before interpreting individual repeats. A separate ZL/RF check found strong agreement in first-prefix and last-suffix log odds (Spearman .988 and .993), yet only 1,842 of 3,986 shared lines had identical complete token sequences.

The strict cross/within odds ratio of .205 is descriptive. Different vocabularies at line ends and starts could depress matches without active avoidance. Compare actual seams with re-paired ends and starts preserving page, paragraph role and edge vocabulary. Separate drawing interruptions from other within-line pairs.

Source — `positional_step4a_v0_6` → `inventory.primary` and `inventory.permissive`, especially `cross_line_repeat_examples`, plus `line_position.repeat_boundary_test`, `corpus_policy` and `cross_source_robustness`.

## A tempting chain on f1v

Step 4C’s examples allow the following chain of **forms** across lines 5–9. The numbers are the inventory’s line labels.

`shol → chol → cheol → chol → shol`

The same lines 6–7 also yield `cthy → cthey`. Its relative displacement is .556 against .097 for `chol → cheol`. Lines 7–8 provide two `dol → chol` matches at .167 and .208. The examples omit token ordinals. Joining on line and spelling alone can fabricate a continuous path through different occurrences. Verify each occurrence and the line crosswalk before assigning a physical route.

Source — `local_generation_step4c_v0_8.transformation_inventory.top_transformations[i].examples[j]`. Chain index pairs are (5,0), (0,0), (1,2), (6,0). Alternatives are (0,1), (34,0), (34,1). See also `recovery_note` and `reproduction_note`. The inventory is a preserved selection. EVA edit units such as `ch` do not measure visual similarity.

Across 3,986 lines and 32,052 tokens, previous-line one-edit carryover exceeded length-matched older same-page lines by 3.68 percentage points (95% interval 3.07–4.28), including 2.71 points from nonidentical forms. Mean relative displacement was .334 for adjacent and .337 for nonadjacent same-paragraph pairs. Ordinal displacement leaves physical alignment unresolved. In the separate matched directional test, past advantage was .01773 (4,738 pairs) and future advantage .02224 (4,227). Their difference was −.00451 [−.02142, .01223]. Slow local changes in vocabulary remain plausible.

Sources — Step 4C `corpus` and `primary_results`, `mu1_matched_directional_single_character_micro_update_v0_2.primary_result` and `bounded_conclusion`, `stage8_small_experiment_sequence_v0_1.experiments[0]` (synthetic counterexample only).

## An opening form need not restart the sequence

The first token after a drawing scored as more opening-like than matched interior controls, with matched superiority .634 [.573, .697] over 178 targets on 26 bifolios. A different test scored the first two tokens after a drawing on 63 lines. Whole-line progress predicted them better than treating them as positions 1 and 2, but improved just 0.71% over positions 2 and 3 [−6.44%, 6.67%], below the 5% gate. These studies used different scores and rosters. Neither determines how much information carries across the gap.

A useful future contrast would select lines where a curving stem shifts the writing edge across rows. For each target, compare the physically aligned neighbour above, the neighbour at equal distance from the stem and the nearest in reading order **where those differ**. Freeze geometry without reading token forms. Retain ties and duplicate occurrences. Compare against the line below and match edge role, frequency and available neighbours. This could separate alignment to the page from alignment to a moving edge. The original same-obstacle study measured closure on only seven Currier A plant obstacles across six bifolios.

Sources — `bnd3_post_drawing_line_open_regime_transfer_v0_1.formal_synthesis`, `mech0_t03_nested_cadence_continuation_vs_reset_v0_1` → `preregistration.hypotheses` and `results`, `sob1_same_obstacle_yale_geometry_stop_recurrence_v0_1.design`. The proposed contrast is untested here. The abandoned large visual design and dormant first-versus-later comparison supply no results (`abandoned_dormant_ideas_registry_v1_0.items`, IDs INACTIVE-01 and BND5).
