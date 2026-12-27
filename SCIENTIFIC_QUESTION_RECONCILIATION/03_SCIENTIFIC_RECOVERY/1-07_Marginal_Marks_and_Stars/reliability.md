# r131 · What can reviewers identify independently?

**The reviewers usually agreed on visible entry placement. They disagreed on many centre labels even when both gave definite answers.** The subsequent calibration isolated one reproducible core feature, a pale central region. Neither study established an ordered sequence.

## DP1 · Two separate gates

The v0.1.3 review covered 322 recentered crops from 23 page sides. The original reviewer A saw reference excerpts before making any annotations and was excluded. Only the final isolated B3 and C3 reviews count. Earlier packets and preliminary returns contribute no additional votes. The broader design remained a draft. The closeout records two predeclared agreement requirements for annotation feasibility.

The reviewers received different random orders. The saved comparison linked 322 unique pairs by the hash of each image region, excluding the neutral label strip. No crop was dropped. The denominator includes ambiguous, unreadable and low-confidence answers. It also includes crops from the same page. The archived Wilson intervals describe agreement across crops without adjusting for page or bifolio dependence.

| DP1 field | Exact matches | Fraction [95% Wilson interval] | Cohen’s κ | Decision |
|---|---:|---:|---:|---|
| Entry alignment | 310/322 | 0.9627 [0.9360, 0.9786] | 0.2353 | Pass ≥0.90 |
| Centre state | 230/322 | 0.7143 [0.6626, 0.7609] | 0.5476 | Fail ≥0.95 |
| Point count | 201/322 | 0.6242 [0.5702, 0.6754] | 0.3166 | Separate attribute |
| Tail | 275/322 | 0.8540 [0.8113, 0.8884] | 0.6219 | Separate attribute |
| Damage | 297/322 | 0.9224 [0.8879, 0.9469] | 0.2285 | Separate attribute |
| Dot and outline visually from the same pass | 80/322 | 0.2484 [0.2044, 0.2984] | 0.0075 | Separate attribute |

### Centre disagreements

Rows are B3, columns C3. “Dotted” requires a discrete dot. “Filled” includes dark nondiscrete centres.

| B3 ↓ / C3 → | Plain open | Dotted | Filled | Ambiguous | Unreadable | Total |
|---|---:|---:|---:|---:|---:|---:|
| Plain open | 70 | **73** | 10 | 0 | 0 | 153 |
| Dotted | 0 | 3 | 1 | 0 | 0 | 4 |
| Filled | 0 | 2 | 156 | 2 | 0 | 160 |
| Ambiguous | 1 | 0 | 0 | 0 | 0 | 1 |
| Unreadable | 2 | 0 | 0 | 1 | 1 | 4 |
| Total | 73 | 78 | 167 | 3 | 1 | 322 |

Of 92 disagreements, 73 involved B3 plain versus C3 dotted. In **86/92**, both reviewers selected a definite morphology (retrospective sum of off-diagonal cells among the first three labels). B3 marked four discrete dots, C3 marked 78 and they agreed on three. The conflict cannot be explained by unreadable centres alone.

B3 had five unresolved responses, C3 four. The 2% limit applied **after adjudication**. The centre gate had already failed, so adjudication and that check never occurred. No states were combined or assigned by consensus.

### Entry placement

| B3 ↓ / C3 → | Clear start | Possible start | Unaligned | Total |
|---|---:|---:|---:|---:|
| Clear start | 308 | 2 | 1 | 311 |
| Possible start | 9 | 2 | 0 | 11 |
| Unaligned | 0 | 0 | 0 | 0 |
| Total | 317 | 4 | 1 | 322 |

Of the 310 agreements, 308 were clear starts. Both reviewers overwhelmingly used that label, so the expected agreement from the margins was also high. That explains why chance-corrected κ is modest despite passing the exact-agreement gate. This sample gives little information on reliability for unaligned marks. Visible placement cannot supply a specific transcription locus.

**Preserve CLOSED-11 and `ANNOTATION_UNRELIABLE_STOP`.** DP1 left page keys and ordinals unopened. Its M0–M3 comparisons, alternation and exception analysis, f105r/f108v/f115r investigations, striping test and text association did not run. The original survey remains descriptive. A failure to reproduce its categories is insufficient to decide whether marks alternate.

## DP2-M1 · Can features coexist?

The human follow-up stopped after ten calibration rows when the observer described a pale area with an apparent dark feature. This was an incomplete human pass. DP2-M1 then asked two isolated reviewers, D4 and E4, about separate visible features on multiscale panels. The sample included ten human-calibration targets, ten strong B3/C3 disagreements and ten B3/C3 agreement controls (five plain and five filled, neither reviewer at low confidence). This enriched selection cannot estimate prevalence or support a direct before/after comparison with DP1.

Each reviewer had to find at least 27/30 panels readable or partially readable. Both retained **30/30**, with D4 reporting 27 readable and three partial, E4 reporting 25 readable and five partial. Their exact readability labels matched on 28/30. No panel was excluded.

| Feature | D4 / E4 YES | Both YES | All matching labels | Fraction [95% Wilson interval] | κ | Role |
|---|---:|---:|---:|---:|---:|---|
| Pale central region | 24 / 22 | 21 | 26/30 | 0.8667 [0.7032, 0.9469] | 0.6512 | Core pass |
| Dark central feature | 18 / 10 | 10 | 16/30 | 0.5333 [0.3614, 0.6977] | 0.3000 | Core fail |
| Both pale and dark | 14 / 4 | 4 | 14/30 | 0.4667 [0.3023, 0.6386] | 0.1946 | Core fail |
| Bounded pale region | 23 / 19 | 19 | 26/30 | 0.8667 [0.7032, 0.9469] | 0.7170 | Supporting |
| Dark feature separate from rays | 7 / 3 | 3 | 15/30 | 0.5000 [0.3315, 0.6685] | 0.3440 | Supporting |
| Possible layering | 14 / 3 | 3 | 11/30 | 0.3667 [0.2187, 0.5449] | 0.0909 | Supporting |

Agreement counts retain matching NO, UNCERTAIN and, where applicable, NOT_APPLICABLE. The 26 pale-region agreements comprise 21 YES, four NO and one UNCERTAIN. Only four panels received two affirmative compound readings and only three received two affirmative possible-layering readings. These visual descriptions cannot establish pigment, erasure, correction, application order or underlying material.

Expansion required all three core features to reach 0.85 exact agreement and no systematic defect in the classification scheme. Only pale-region visibility passed. Boundedness reached the same numerical level as a supporting feature. It could not replace a failed core feature. The 322-marker expansion and page-order analysis stopped.

`PALE_CENTRAL_REGION_REPRODUCIBLE_DARK_RESIDUAL_AND_COMPOUND_LAYERING_NOT_REPRODUCIBLE_STOP_NO_FULL_MARKER_EXPANSION`

## Sources and checks

The DP1 deviation record, final B3/C3 returns, agreement JSON, mapped comparison and closeout are the sources for DP1. DP2-M1 uses the human calibration trigger, frozen protocol and roster, D4/E4 returns, feature reliability JSON and closeout report. The v8.8.49 roots are `dp1_recipe_stars_annotation_reliability_v0_1_3` and `dp2_m1_compound_centre_morphology_calibration_v0_1`.

[All fields](reliability.csv) · [Verification script](check_reliability.py). The script checks the archived DP1 pairing and both raw returns. For DP2 it checks each reviewer’s marginal totals against the original confusion tables. A separate D4/E4 paired CSV was cited in the corpus but absent from the retrieved DP2 folder. The randomized returns cannot be paired by row number. Exact agreement is the diagonal fraction. Cohen’s κ subtracts the agreement expected from the two label distributions and divides by one minus that expected agreement. The script verifies the saved values and Wilson intervals without reading images or page keys.

```sh
python3 check_reliability.py DP1.zip DP2.json D4.csv E4.csv > comparison.csv
cmp comparison.csv reliability.csv
```
