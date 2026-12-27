# r175 · Does accumulated length affect ending forms in the same way at both kinds of closure?

**INCONCLUSIVE_MECH1_T2.** The difference between slopes met the frozen practical-equivalence criterion. Neither slope was reliably positive. Similar slopes could arise if the ending form barely responds to prior length in either setting.

## What was measured

MECH1-T2 selected events where writing already reached an ordinary line ending or a first pictorial interruption. It asked whether a longer prefix predicted a stronger resemblance to a typical ending form at those events. The outcome was the frozen TC1 surface-form STOP score on a 0–1 scale. All selected events were closures. The design has no continuation comparison from which to estimate the probability of stopping.

- **233 ordinary true finals** came from eligible Currier A/B P0 lines without drawings, excluding paragraph-final lines. **103 obstacle targets** came from BND1 tokens immediately before the first qualifying pictorial interruption. Only strata containing both kinds entered. The parent pools held 2,488 lines and 316 obstacle targets respectively.
- The 336 events formed **49 exact strata across 23 physical bifolia**. Each stratum matched physical bifolio, Currier class, paragraph-start status and absolute token ordinal. The preflight recorded variation in prefix length at obstacles in 25 strata, at ordinary finals in 38 and in both classes in 21. These counts describe the design. All 49 strata remained in the analysis.
- Extent was the EVA character count from the line start up to the scored token. The count excluded the token itself because TC1 already uses its length. The study centered counts within strata and divided by a single frozen weighted standard deviation of **3.641371187 characters**. The alternative prefix token count always equals ordinal minus one. Exact ordinal matching left no variation for that secondary model.
- The original study used TC1 scores from a five-fold scheme holding out whole physical bifolia. It retrieved obstacle scores from BND1 and reproduced ordinary-final scores under TC1. Weighted least squares included stratum fixed effects, closure type, standardized prefix length and their interaction. Each stratum had equal total weight, split equally between classes and then equally among events in each class.

## Saved estimates

Slopes are changes in the STOP-form score per one standardized unit of earlier text. For example, +0.023195 corresponds to about 2.32 percentage points on the score scale. The archived intervals come from the original 10,000 physical-bifolio bootstrap refits. No resampling or fitting was repeated.

| Quantity | Estimate | 95% interval | 90% interval for equivalence |
|---|---:|---:|---:|
| Ordinary final | +0.023195 | −0.011599 to +0.059654 | — |
| First obstacle | +0.013152 | −0.066219 to +0.077918 | — |
| Obstacle minus final | −0.010044 | −0.108292 to +0.071059 | −0.091215 to +0.058125 |

The interaction has its own paired uncertainty. The 90% interval lies inside **−0.10 to +0.10**, the prespecified tolerance of ten score percentage points per standard deviation. The 95% interval extends below −0.10 and above zero. The frozen rule uses the 90% interval for equivalence and the 95% interval for the directional test. Exact equality, zero individual effects and a shared positive response all remain unproved.

## Every condition for preference

Both rules required successful execution checks. The original record reports matching source and roster hashes, scorer and fold fidelity (TC1 AUC 0.8232694634594486), complete finite outcomes, the frozen population and 10,000 valid replicates against 9,900 required. Integrity passed.

| Rival | Required condition | Outcome |
|---|---|---|
| S4 · common positive extent response | Both slope estimates positive | Met |
| S4 | Both individual 95% lower limits above zero | Failed for both |
| S4 | Entire 90% difference interval strictly inside ±0.10 | Met |
| S5 · materially weaker response at obstacles | Ordinary-final 95% lower limit above zero | Failed |
| S5 | Obstacle minus final at most −0.10 | Failed |
| S5 | Upper 95% limit of the difference below zero | Failed |

Each rival needed every condition in its own rule. **Neither earned preference.** S5 did not require a negative obstacle slope. Its prediction concerned attenuation relative to a credibly positive ordinary slope. S4 needed positive coupling in both groups in addition to practical equivalence. Neither test could identify the full historical mechanism even if its criteria had been met.

## Downstream scope

LC2 distinguished stops from continuations using preceding text. Length can help predict **whether** the next token ends a line while conveying little about **how strongly terminal** that token looks once a closure is selected. LC2 therefore survives. The TC1 scorer and BND1 targets were reused. This adds no independent confirmation of either parent or WT-03. Physical ink width remains unmeasured here.

Distinguishing the proposed positive responses would require more precise evidence of each slope and their contrast. Comparing actual stopping risks would additionally require eligible occasions when writing continued. The existing closure-only records cannot answer that question.

## Source trail

In `MECH1_T2_complete_execution_bundle_v0.1.zip`, member names begin with `MECH1_T2_`.

- `structural_preflight_v0.1.json`, `preregistration_v0.1_FROZEN.json` and `implementation_freeze_v0.1.json` define support, matching, standardization, weights and criteria. The strict bounds appear in `analysis_v0.1_FROZEN.py`, lines 334–353.
- `predictor_roster_v0.1_FROZEN.csv` and `event_scores_v0.1.csv` have the same 336 unique event identifiers. The numerical source is `results_v0.1.json`, fields `integrity`, `primary_model` and `decision_rules_triggered`. See also `execution_validation_v0.1.json` and `closeout_v0.1.json`.
- Retrospective readback verified the 11 entries in `output_manifest_v0.1.json`. The v8.8.49 root `mech1_t2_unified_extent_vs_separate_closure_hazards_v0_1` agrees on all five saved JSON snapshots except the closeout’s `next_research_effect`. The corpus adds the later Phase C restriction on future geometry work. All scientific fields agree.
- See `mech0_mech1_integration_synthesis_v0_1` under `outcome_summary.MECH1_T2`, graph edges 66–67 and dated L03. Recovery 3-02 measured plant-edge chords and did not measure the prefix endpoints needed here.
