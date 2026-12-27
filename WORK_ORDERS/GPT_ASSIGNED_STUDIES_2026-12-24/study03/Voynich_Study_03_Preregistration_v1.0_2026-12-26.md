# Voynich Senior · Study 3
## Transcription-blind audit of physical spacing on whole lines

**Proposed preregistration v1.0 · 26 December 2026 · For Kim Svedberg and Grokbot**

| Decision | Present status |
|---|---|
| Scientific review | Requested. The protocol and all proposed thresholds remain open to critique before lock. |
| Execution | **On hold** · `new_test_authorized: false` · `wider_spacing_exception: false` |
| Authority | Senior v9.3 · Authority v2.3 · [GitHub baseline b536e9b9](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-b536e9b98a) |
| Preparation | Source review and written design only. No new image retrieval, line selection, gap measurements, simulation, scoring or manuscript analysis. |

**Two decisions are required before any study script, pilot, reader exercise or measurement.** Kim must sign off on the written preregistration and explicitly lift or scope an exception to the wider spacing design hold. Filing or merging this proposal does neither. No exception is requested for the separate `olchedy` census, the successive-line investigation or any other hold.

## 1 · What would settle the question?

If modern editors never supplied spaces, would the ink itself give us two distinguishable sizes of gap? If we place boundaries using a ruler alone, do the signs facing each other still help us recognize the order of groups inside a line more than across a line turn?

| Arm | Prediction on reserved sheets | What would count against it |
|---|---|---|
| A · Gap sizes | Two well-separated peaks in normalized positive gap widths recur within each Currier class and on individual sheets. | A sensitive measurement procedure rules out that degree of separation. |
| B · Ordering | A fixed physical rule recovers an above-chance ordinary score and a meaningful ordinary-minus-turn advantage. | The editorial comparison works on the same sample, but physical cuts give a precise near-zero advantage or a clear reversal. |

A and B receive separate decisions on shared evidence. B has its own fixed ruler even if A finds no valley. A boundary here is an operational division in the image. Neither outcome establishes historical words, writer intent or meaning.

### Why this design is needed

- [Boundaries.md](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md) reported **62.29%** at ordinary spaces and **51.07%** at line turns within paragraphs. Those are context, not acceptance targets. The 71.88% versus 54.94% comparison used a different task.
- [URT-0 U3](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md) measured crossing after erasing separators. Its **8.17×** ratio compares uncertain and certain editorial separators. It is not a ratio of pixel widths. This audit will compare their physical distributions after lock. It will not rerun the historical erasure algorithm.
- [Study 13](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_13/README.md), [Study 15](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_15/README.md) and [Study 16](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_16/README.md) located particular contrasts using transcriptions. Study 15 had 17 of 19 exact comparisons in the anticipated direction at its standard setting and 11 across all settings. Neither the old sites nor their pixel cutoffs enter this study.
- [BGT-1 v0.3](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md) stopped when the 95th percentile of reader disagreement was 0.279901 body heights against a limit of 0.250. Finding the same place and measuring it consistently are separate requirements. The closed [Physical Boundary investigation](../../../SCIENTIFIC_REASSESSMENT/PHYSICAL_BOUNDARY_INVESTIGATION_v9.0/README.md) concerned plant obstacles and remains closed.

## 2 · Candidate sheets, exclusions and custody

Adopt the [Study 2 whole-bifolio assignments](../../GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json) for the four [Hands study cells](../../GROKBOT_ASSIGNED_STUDIES_2026-12-24/study_hands/STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md), using the Currier A secondary and Currier B primary-with-nonfocal-M lists. This matches Study 1's proposed allocation. It prevents evaluation pages from silently becoming training data in the parallel design. Shared pages cannot count as independent replication.

**Upper bound only** · 18 calibration and 17 evaluation sheets before exclusions. The actual eligible sample is unknown. Keep each physical bifolio intact on its assigned side. Do not replace losses, exchange arms or backfill strata.

```csv
hand,section,currier,arm,bifolios
1,herbal,A,calibration,A-2 A-3 A-4 B-1 B-2 B-4 D-1 D-4 E-4 F-2 O-1 Q-1
1,herbal,A,evaluation,B-3 C-1 C-2 C-3 C-4 D-3 E-3 F-4 G-1 G-3 G-4
1,pharmaceutical,A,calibration,O-2
1,pharmaceutical,A,evaluation,S-1 S-2
2,herbal,B,calibration,D-2 F-3 G-2
2,herbal,B,evaluation,E-1 E-2
2,biological,B,calibration,M-3 M-5
2,biological,B,evaluation,M-2 M-4
```

Proposed split SHA-256 · `569715ec732691ca8bfe6645409ec08e5e1ca15fbfba18ecaedb9d43ab5d8d76`  
UTF-8 from the CSV header through its last LF, excluding fences. The upstream split's recorded SHA-256 is `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`.

**Exposure.** Prior whole-book transcription surveys, BGT-1, Studies 13–16, Study 2, Hands and the published baseline are known. This is a prospective measurement holdout. No claim of untouched historical material is made. Restrict lines to the named hand, section and Currier cell, excluding M-2's text-only material. No unlisted sheet, A-1, M-1, f75v, f84r, f108 or Quire 20 is eligible.

### Custodian's signed exclusion ledger

1. Before allocating images, a records custodian independent of the readers reconciles the [source inventory](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md), the full Study 13, 15 and 16 selection and context lists, all prior spacing pilots, BGT-1 and previously targeted sites. Remove the **entire source row** for each old site, including alternative line IDs and any line appearing in a context crop. Exclude any bifolio used to tune this protocol from evaluation. Omit unresolved aliases conservatively.
2. Require existing evidence sufficient to exclude every prohibited `olchedy` site, including divided versions. A list covering only the twelve previously measured examples cannot certify unexamined lines. **No new string search or census under this proposal.** If the existing records cannot certify the exclusions, stop at custody and report the gap to Kim. No exposure of the blacklist to readers.
3. For every candidate face, record hand, section, Currier class, physical sheet, source ID, native dimensions, SHA-256, prior exposure, row order, decision and reason. Use the original Yale Beinecke MS 408 TIFFs at the [documented archive location](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md). No thumbnails, coordinates derived from editorial spaces, interpolated views or substitute scans.
4. Inventory every complete main-text row in the surviving frame from layout alone. Include **all** qualifying rows. No ranking by gap appearance, familiarity, transcription quality, number of words or presence of an expected effect. Exclude labels, circular or marginal writing, rows split by drawings or columns, clipped ends, damaged rows whose track is indeterminate, and uncertain reading order. Record exclusions before measuring. Keep contacts, crowding, narrow gaps and faint but measurable ink.
5. Independently map face-local paragraphs and row sequence with spelling concealed, using only visible layout cues. Require concordant paragraph assignment by two layout readers for B. Disagreements stay eligible for A. A turn must connect consecutive original rows in one agreed paragraph on one face. No joining across an omitted row. A full paragraph need not survive.

Freeze and hash the inventory, exposure ledger, exclusions, candidate split and final line roster separately before release. Report attrition by stratum and arm. The resulting population is previously untargeted eligible writing, with known selection limits.

## 3 · Blind measurement and reliability

**Information flow.** The custodian alone holds the lookup key. Two independent human readers receive the same full native-scale rows with plain margins in separately shuffled order. Conceal IDs, manuscript location, arm, prior marks, transcriptions, spacing labels, other ratings and hypotheses about individual sites. Readers must have no prior access to these selected sites or recognition-based selection duties. Log recognition immediately and exclude the affected row for both. No AI-only substitute for the human check. Analysts who know the text do not adjudicate the measurements.

### Per-reader record

- Trace the baseline and top of ordinary letter bodies with piecewise-linear guides at the ends and each quarter of the row. Ignore ascenders and descenders. Use the median of the five vertical separations as body height H. Keep the original coordinates. Reject a row if either guide is indeterminate, H < 10 native pixels, or a guide crosses the other.
- Mark centres of visually separable written forms in order, including touching ones. Treat a continuous composite as one form when there is no defensible internal division. Flag unresolved alternatives. No word marks. Do not equate a connected component with a glyph or require a white column before admitting a candidate.
- Within the band 0.15H–0.85H above the local baseline, project ink vertically at native horizontal coordinates. Use 8-bit luminance (0.299R + 0.587G + 0.114B, rounded to nearest integer) and a row-wide Otsu threshold calculated inside the band, choosing the lowest maximizing threshold. A column is occupied if at least two band pixels are at or below the threshold. Record any intrusion, uncertain ownership, merged body or unmeasurable location. No manual correction of a width.
- For each adjacent centre pair, measure the longest continuous run of unoccupied columns strictly between centres. Resolve equal runs leftmost. A fully occupied bridge gives zero. Require both readers to locate the same opening to within 0.20H horizontally at its midpoint. Otherwise count the interface as located but the measurement as unclear. Record both endpoints, native pixel count and g = width/H. An intervening stroke from another row, an unresolved internal counter or ambiguous identity yields missing, never zero. This is projected clearance. A long internal hole can imitate clearance, so readers must identify and flag such cases before scoring.
- Pair reader centre lists monotonically, maximizing matched centres within 0.20 of the mean H horizontally, then minimizing total absolute separation, then taking the earliest pairing. A matched interface requires adjacent paired centres in both lists. Never align by nearest gap width. Retain the full row as context, with missing intervals explicitly masked. Use the mean of the two normalized clear measurements as the primary g. Preserve both raw values and all missingness.

### Gate before releasing any evaluation results

Apply the following on calibration first, then on the sealed evaluation annotations before their distribution or character relationships are shown. No mid-study feedback or tolerance changes. Each Currier class in each arm must contribute ≥3 bifolios, ≥20 paired rows and ≥300 paired clear interfaces. Both hands must be present. If independent coverage falls below a floor, stop. The thresholds below are design choices, not observed performance.

| Agreement check, separately in A and B Currier classes | Required |
|---|---|
| Jointly located interfaces divided by union, including ambiguous locations | ≥0.75 |
| Clear paired measurements divided by jointly located interfaces | ≥0.80 |
| Median and 95th percentile of absolute reader difference in g | ≤0.10 and ≤0.250 body heights |
| Agreement at the fixed 0.45 cut among clear pairs | ≥90% overall and ≥80% positive agreement, 2 × both-wide divided by total wide calls |
| Body-height disagreement divided by mean H, median across rows | ≤0.10 |

Undefined ratios fail. Use linearly interpolated quantiles. Keep zeros, contacts, rejected rows and ambiguous interfaces in the audit totals. If any reader gate fails, both arms are **UNANSWERED**. Seal both sets of guides, per-interface records, row map and the physical cut list before revealing any characters or spaces.

## 4 · Arm A — are there two visible sizes of gap?

Include all clear interfaces from §3, irrespective of later transcription alignment. Report zero mass separately. Estimate the density of **positive** g with a reflected Gaussian kernel at zero, bandwidth 0.06H in raw units (0.06 in g), on 0–2 in steps of 0.005. Retain observations beyond 2 in the kernel and report them. Weight sheets equally within class and positive observations equally within sheet. An empty positive distribution is unassessable.

Define a qualifying valley using two successive interior local maxima and their intervening minimum. Represent a flat extremum by its midpoint. Require the smaller gap peak ≥0.05, separation ≥0.25, at least 10% weighted mass on each side of the minimum, and a minimum density ≤80% of the lower peak. For multiple candidates choose the deepest proportional valley, then the leftmost. Report all additional peaks. Two fitted mixture components alone cannot pass.

**Statistic.** For each class compute valley depth V = 1 − minimum/lower peak, setting V to zero when no pair meets the location, separation and mass requirements. Compute it separately on every sheet with ≥100 positive observations. Let F be the share of qualifying sheets with V ≥0.20. Require ≥3 such sheets per class and ≥10 in total. Compute class V using only sheets meeting the same 100-positive floor. The class test passes when the lower uncertainty bound for V is ≥0.20 and F ≥0.50. A class gives a bounded negative if its upper bound is <0.20 and F <0.50. Otherwise it is inconclusive. Combine the two classes by §7.

Report individual hand × section results and repeat on herbal-only sheets for context. A feature that appears only after pooling different handwriting or section styles is never a pass. Do not pick a threshold for B from any of these curves.

## 5 · Arm B — does the ordering advantage survive a physical ruler?

**Primary cut.** Every clear g ≥0.45 is a division. Smaller values, including zero, are internal. This is a proposed operational cutoff in body-height units, fixed here in advance. It is unrelated to the 0.250 reader-disagreement limit. Label unresolved gaps missing, never silently joined. A row with an unresolved interface may contribute other unambiguous local joins. It cannot provide a line end or beginning whose identity is uncertain.

**Late linking.** Only after the physical files are hashed, a separate team receives the row images, frozen form centres and raw ZL3b-n character strings with all spaces, comma signals, separator metadata and boundary flags stripped. Keep sign order and case. Two linkers independently assign contiguous character spans to visual forms. Require identical assignments immediately on both sides of a cut. Use the last raw EVA character on the left and the first on the right. Reject every ambiguous, overlapping or unmappable boundary. No snapping to a nearby separator, splitting a sign, inserting a missing character, using edit distance or redrawing a guide. Freeze mappings before revealing editorial spacing.

Require ≥80% unique, agreed alignment separately for wide and narrow interfaces and ≥80% of eligible turn endpoints in each Currier class. Report wide versus narrow loss. If the loss rates differ by >10 percentage points, B is unanswered. Recompute A on the linkable subset as a descriptive selection check. A's primary analysis retains the original image sample.

**Two-join procedure.** Preserve the score and partner weighting of [the original comparison](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md). Train only on the physically wide ordinary joins of calibration sheets pooled across the four cells. This deliberately reserves full evaluation sheets. The historical method trained on all other sheets. Keep the new single training table for both ordinary and turn scores. Freeze the table. Use no turn to train it.

1. Compare two ordinary joins on disjoint lines of the same page and paragraph. Separately compare two same-paragraph turns on four distinct lines. A turn uses the final sign of one line and the first of the next. It has no measured horizontal gap. No drawing interruptions.
2. For observed pairs ab and cd, use P = (n_ab + 1)(n_cd + 1) and Q = (n_ad + 1)(n_cb + 1), with n the frozen ordinary counts. Score 1 for P > Q, 0 for P < Q and 0.5 for ties. Count repeated forms by occurrence.
3. Average over all eligible partners of each join, then equally over eligible joins of that kind within sheet. Compute ordinary O and turn T on the same contributing sheets. Average sheets equally within Currier class. Report score percentages and D = O − T in percentage points, with ties, disjoint row counts, paragraph counts, joins and partner counts. Also report the original join-weighted aggregate as a descriptive bridge.
4. Require ≥10 contributing evaluation sheets in total, ≥3 per Currier class, ≥20 eligible ordinary joins and ≥4 eligible turns per contributing sheet, and ≥40 eligible turns per class. Each class must have ≥200 calibration ordinary joins. Report cells with too little material. These floors do not establish power.
5. **Same-row check.** For each eligible pair of turns, compare ordinary joins on the two closing rows against each other and similarly on the two opening rows. Exclude ordinary joins touching a turn's end or start group. Average all comparisons per side and then available sides. Recompute turn-partner weights over supported choices. Require support for ≥50% of otherwise eligible turns per class and positive matched D for a positive primary interpretation.

**Editorial comparison.** After both locks, restore Step 4A's original spaces with uncertain commas joined. Repeat on exactly the same eligible row and paragraph frame and common sheets, training the corresponding editorial table only on calibration material. Report the intersection and differences of physical and editorial cuts, including physical cuts that editors left unmarked. Compute the editorial contrast separately. If its lower bound for D does not exceed zero, a physical null cannot be called evidence that the editorial choice explains the original result.

**U3 connection.** For each agreed physical interface classifiable in the historical conservative ZL representation, tabulate recorded certain, uncertain and absent separators against the physical rule. Show all denominators, unalignable positions, median g, wide fraction and the paired sheet difference in wide fractions between certain and uncertain separators. Report missing classes without imputation. This diagnostic cannot rescue either primary arm or establish what caused the historical erasure ratio.

## 6 · Non-Voynich controls and sensitivity

**Why a negative image control matters.** Imagine two identical pen movements separated by the same advance distance. A sloping stroke can leave more white columns than an upright stroke. A threshold can then favor particular neighbouring signs even when the sequence is random. A line turn has no comparable horizontal selection. This alone could create an apparent ordering advantage.

Use the following named synthetic controls, each a separate non-Voynich book of 18 calibration and 17 evaluation sheets apportioned as in §2. Use four faces per sheet, two paragraphs of six rows per face, 32 signs per row. Symbol IDs 0–7 are equiprobable. Except where specified, every sign is independent. Each row is a new draw. No Voynich shapes, words or gap measurements enter these books.

| Control | Construction and expected decision |
|---|---|
| **Single-spacing** | Interior clearances follow a single normal distribution with mean 0.27 and SD 0.11, truncated at zero by rejection. Both arms should withhold a positive decision. |
| **Shape-only** | Same independent IDs. Constant pitch with independent normal jitter SD 0.08. Blank clearance before jitter equals 0.15 plus a right bearing of 0.20 for odd left IDs and a left bearing of 0.20 for right IDs 4–7. Redraw negative results. No learned pairing. Any raw B advantage estimates an artifact. Its size sets a conservative floor for B. |
| **Two sizes, random signs** | Draw a wide state independently with probability 0.20. Narrow gaps have mean 0.14, wide gaps 0.70, both SD 0.06, positive truncated normal. A should pass and B should withhold. |
| **Two sizes, planted pairing** | Same sizes. Across each wide state, with probability 0.60 set the following ID to (previous ID + 1) modulo 8, otherwise draw independently. Narrow positions and row starts use independent IDs. A and B should pass. |

For each sign use a solid rectangular body of width 0.60H with a top tab identifying the ID outside the projection band. Put a one-pixel tab at the corresponding eighth-bin midpoint above the body. Keep the tab outside every projection band. For the three direct-clearance controls advance by body width plus the sampled gap. In the shape-only book, trim the specified side bearings from a constant 0.60H advance body, keeping pitch 0.75H before jitter. Use H = 32 pixels, dark ink 40 on paper 230, nearest-pixel rounding half up, no rescaling. Archive the true centres, edges and states. Run the extractor on rendered pixels with known guides and centres. Require ≥95% of projected clearances within 0.05H of rendered truth. A separate blinded human check on the first two rows of each control's first calibration sheet must also pass the §3 measurement tolerances where defined. These simple controls check implementation. They cannot reproduce all manuscript difficulty.

**Pre-score validation.** After authorization, freeze code and environment before any control runs. Use PCG64 with SeedSequence [20261226, control number in table order, replicate], indices starting at 1. Run 200 books per control for the standard layout and a second batch using the anonymous retained row counts, paragraph lengths and observed form counts, with no character labels or widths. Append batch number 1 or 2 to each seed. Keep missing rows as breaks. Apply the same support floors. Use known synthetic symbol IDs, true paragraphs and the primary criteria of §7, without the editorial requirement or sensitivity vetoes.

- **Artifact limit.** Shape-only is a stress test. Compute the 97.5th percentile of raw D in each Currier class and batch. Set L to the maximum of those four percentiles and 3 percentage points, then freeze it before any Voynich score. Require ≥190 usable Shape-only books per batch. If unavailable, B is unanswered. L tests the specified artificial nuisance only. It does not eliminate every shape effect.
- **Detection.** Per batch require ≤10 positive decisions out of 200 for A on Single-spacing and for B on both Single-spacing and Two sizes, random signs. Require ≥160 positive decisions out of 200 for A on both two-size controls and for B on planted pairing with L applied. A failure stops the affected arm as **UNANSWERED**.
- **Ability to establish a negative.** Separately require ≥160 bounded negatives out of 200 for A in Single-spacing and for B in Two sizes, random signs before allowing a negative verdict in that arm. Failure blocks only a negative. Report **UNANSWERED** instead of a failed hypothesis when that precision is lacking. No post-hoc relaxations. An unavailable control run never counts as a successful decision.

**Robustness checks, specified now.** Rerun A with kernel widths 0.05 and 0.08. Rerun B with cuts 0.35 and 0.55. Recompute both using each reader separately and with projection bands 0.10–0.90H and 0.20–0.80H, changing one item at a time. Repeat B with IT2a-n and reduced RF1b separately on common rows, preserving each encoding and recalculating its own training table. Never mix EVA and STA1. Show alternate-reading attrition. No best setting, arm substitution or additional confirmatory test.

## 7 · Decision table and stopping rules

**Uncertainty.** Resample entire evaluation bifolios within the four preassigned cells, preserving nonempty cell sizes and all rows of a sampled bifolio. Use 9,999 joint bootstrap draws, PCG64 seed 2026122603. Keep calibration fits fixed. Compute V, O and D in each Currier class. Use the 0.4167th and 99.5833rd percentiles with linear interpolation for each of these six estimates, a conservative Bonferroni allocation of 5% across six two-sided intervals. Interpret as conditional sensitivity to sheet composition. Sparse cells, shared hands and fixed training limit generalization. A one-sheet cell adds no within-cell uncertainty. Show each leave-one-bifolio-out result.

**B by class.** Positive requires the lower bound for O >50%, the lower bound for D >L and the positive same-row check. A bounded negative requires the entire D interval inside [−3,+3] points, or the upper endpoint below zero, with a positive editorial comparison. Any other result is unanswered. Three points is the proposed minimum effect. L can increase the positive threshold when the control produces a larger artifact. A positive advantage that cannot clear L remains unresolved. It is not inferred from the current sample.

**Combine within each arm.** Both classes positive gives PASS. Both bounded negative gives FAIL for that specified prediction. Opposite decisive class results give MIXED. An unresolved class gives UNANSWERED, with the other class retained in the report. For otherwise decisive A results, crossing the 0.20 depth threshold under an adequately supported sensitivity gives MIXED. For a B pass or clear reversal, reversing the sign of D under such a check gives MIXED. For a B equivalence decision, require sensitivity point estimates to remain within ±3 points or report MIXED. A missing required reader check or inadequate primary coverage gives UNANSWERED. A missing alternate transcription is a stated limitation, never positive evidence. No sensitivity may upgrade a primary result.

| A | B | Joint interpretation |
|---|---|---|
| Pass | Pass | Two repeatable gap scales coexist with an ordering advantage recovered using image-defined cuts. Historical word status stays open. |
| Pass | Fail | Physical spacing classes survive. The predicted ordering advantage fails at the specified resolution. |
| Fail | Pass | A physical cutoff retains information even without two distinct peaks. Consider a continuous spacing convention or residual shape effects. |
| Fail | Fail | Retire both operational predictions at this resolution. A transcriber contribution remains possible. |
| Mixed or unanswered | Any, or vice versa | Preserve each verdict. Name the failed gate or disagreement. No combined claim. |

Stop on failed custody, leakage, unexplained hash changes, unavailable independent readers or broken reliability before either primary score. A later arm-specific failure need not cancel an independently valid arm. For an adequately measured null retire the tested prediction. For inadequate sensitivity mark it closed for now. No retries, relaxed exclusions or retuning on evaluation material.

## 8 · Handoff for review

**Questions for Grokbot and an independent checker**

1. Can the existing ledgers certify every excluded site without a new `olchedy` search? Which records would establish this?
2. Can independent readers distinguish touching forms from internal holes reliably enough for the stated gate? Would a stricter loss rule alter the eligible population?
3. Can the physical ruler manufacture the two-join result through side bearings? Challenge the shape-only control and the proposed 0.45H ruler before lock.
4. Does the attainable number of disjoint turns support a three-point resolution after stratification? Treat failure of the control sensitivity check as a stop.

**Before any run.** Preserve this draft. Resolve the above in a versioned review. Record both written authorizations. Freeze the approved scope, software, renderer and seed manifest, source digests, provenance, reader isolation and exclusion procedure before use. Lock the masked roster before measurement and the image output before alignment. Archive checksums, losses, disagreements, arm verdicts and deviations even on a stop. No new authority follows from this document.

**Governing records** · [Study 3 assignment](../README.md) · [Adopted rules](../../../AGENTS.md) · [Authority v2.3](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v2.3_2026-12-21.json) · [Baseline erratum](../../../SCIENTIFIC_REASSESSMENT/EXTERNAL_REVIEWS/VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_STATUS_AND_ERRATUM_2026-12-25.md) · [Boundary input checksums](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/Replay.md).

Senior v9.3 remains active. The eight holds, the overlap freeze and the closure of Physical Boundary remain in force. Study 1 and Junior remain separate.
