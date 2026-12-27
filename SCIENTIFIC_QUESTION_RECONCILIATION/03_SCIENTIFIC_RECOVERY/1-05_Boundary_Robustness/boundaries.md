# r120 · Transfer of surface form at pictorial interruptions

**STOP-like forms recur before later interruptions. Ordinary opening-like forms are supported after the first qualifying interruption under the original strict ZL reading. [Phase B](phase_b.md) limits how far that finding travels. Later opening remains unresolved.** The two OPEN decisions address separate populations. See the [direct same-line comparison](overlap.md). All five primary comparisons use the ZL representation.

## Saved primary comparisons

A target outranks a control if its score for the specified role is higher. Each win counts 1, an exact tie ½ and a loss 0. Average over all matched controls per target, then targets per physical bifolio, then bifolios equally. The reference is 0.50. A link is one target–control comparison. Reused controls and repeated targets on a line make link counts unsuitable as independent sample sizes.

| Study and position | Targets (Currier A/B) | Links | Pages | Physical bifolios (+/−/tied) | Superiority [95% interval] | One-sided p (+ / −) |
|---|---:|---:|---:|---:|---:|---:|
| BND1 · before first, TC1 STOP | 316 (201/115) | 1,434 | 80 | 33 (30/2/1) | **0.743279** [0.687269, 0.795223] | 1.232×10⁻⁷ / 0.99999999 |
| BND4S · before later, TC1 STOP | 56 (32/24) | 194 | 20 | 16 (14/1/1) | **0.792823** [0.649602, 0.906214] | 0.000488 / 0.999969 |
| BND3 · after first, LO1 ordinary LINE-OPEN | 178 (88/90) | 855 | 53 | 26 (18/4/4) | **0.633833** [0.572924, 0.696821] | 0.002172 / 0.999572 |
| BND4O · after later, LO1 ordinary LINE-OPEN | 35 (14/21) | 124 | 12 | 11 (6/3/2) | **0.479917** [0.319419, 0.616234] | 0.253906 / 0.910156 |
| BND2 · after first, FAM2 paragraph START | 306 (193/113) | 1,346 | 79 | 33 (4/23/6) | **0.408023** [0.366933, 0.447602] | 0.999975 / 0.000155 |

The intervals are the original percentile bootstraps of physical-bifolio means, 10,000 draws each. Seeds were 202608083 for both STOP studies, 202608091 for BND3, 202608094 for BND4O and 202608092 for BND2. The exact one-sided sign tests omit tied bifolios. The two p values count evidence above and below 0.50, respectively.

**Frozen rule.** First require valid input hashes, parent scorer fidelity, folds, linkage and output checks, including the applicable token and scope checks. An integrity failure invalidates execution. For positive transfer require **all three** of superiority ≥0.60, lower interval bound >0.50 and positive sign p <0.05. For opposite transfer require superiority ≤0.40, upper bound <0.50 and negative sign p <0.05. Otherwise neither direction is promoted. All five passed integrity.

| Study | Formal decision | Reading |
|---|---|---|
| BND1 | `STOP_REGIME_TRANSFER_SUPPORTED` | Pre-interruption forms rank above matched controls for final-like construction. |
| BND4S | `LATER_STOP_REGIME_RECURRENCE_SUPPORTED` | That preference also clears all gates at later interruptions. |
| BND3 | `LINE_OPEN_REGIME_TRANSFER_SUPPORTED` | An ordinary opening preference survives restriction to physically interior token positions. |
| BND4O | `NO_PROMOTABLE_LATER_LINE_OPEN_RECURRENCE_UNDER_BND4O` | Neither direction clears the gates. The interval spans 0.40, 0.50 and 0.60. Absence, attenuation and ordinary interior behavior remain unproved. |
| BND2 | `NO_PROMOTABLE_START_REGIME_TRANSFER_UNDER_BND2` | The interval and sign test point downward. The estimate exceeds the opposite-direction cutoff of 0.40. A paragraph restart is unsupported. |

## Which cases entered

Each target comes from a continuing P0 logical line in Currier A or B, excluding paragraph-final lines. The event is the IVTFF `<->` pictorial marker. “First” means first qualifying interruption per line. Later studies allow multiple qualifying events within the same line. Write *n* for line token count and *k* for tokens before the specified interruption. The flanking forms are token *k* before and token *k* + 1 after, counting from one.

All studies retain every eligible no-drawing P0 control on a non-paragraph-final line of the same physical bifolio, with identical line token count, absolute position and paragraph-start status. No matching on spelling, token length or construction. All except BND1 explicitly require the same Currier class. BND1's frozen control list does not stipulate it.

| Study | Additional eligibility | Calibration bifolios excluded from primary evidence |
|---|---|---|
| BND1 | *k* ≥ 2 and *n* − *k* ≥ 2. Paragraph-start lines allowed (39 targets). | A-4, G-4, M-4, M-5, N-1 |
| BND4S | Same flanking counts at each second or later marker. 45 second and 11 third, including 3 targets on paragraph-start lines overall. | C-3, E-4, F-4, G-3, Q-2 |
| BND2 | BND1 flanking counts. Step4B `three_layer_valid` required for post-target and control. Paragraph-start lines allowed (36 targets). | Same as BND1 |
| BND3 | Exclude paragraph starts. *n* ≥ 6. Post-target zero-based index *k* in 2 through *n* − 3 inclusive, leaving ≥2 tokens after the target. Step4B valid for both post-target and control. | BND1 set plus B-4, C-1, C-3, E-4, H-1 |
| BND4O | BND3 rules at second or later markers. No extra minimum gap between markers. | Union of BND3 and BND4S sets plus E-2 |

The BND4O structural record counts 39 initially eligible targets, 36 after all previous calibration exclusions, and 35 on 26 logical lines after final reservation. The 36-case feasibility population already shared its interruptions with BND4S. The two sides ask different questions about overlapping events. The STOP and OPEN denominators also differ because LO1 requires stricter line role, position and valid parses. All Step4B restrictions use the eligibility flags recorded at the time, including the historical single-peak implementation discussed in dependency note E01.

## What the scores measure

- **TC1 STOP** compares actual finals against one-based positions 2 through *n* − 3 on uninterrupted non-paragraph-final lines of ≥5 tokens. Its balanced logistic model uses literal prefixes and suffixes of lengths 1–3, length, Step4B construction categories, three-layer and soft/hard patterns and occupied slot–glyph features. Five physical-bifolio folds hold target and controls out together. A high score describes a form at an observed boundary. It does not estimate the probability that writing will stop there.
- **LO1 LINE-OPEN** distinguishes ordinary line openings from deep interiors in 1,677 matched pairs. **FAM2 START** distinguishes paragraph openings from ordinary line openings in 559 matched pairs. Both logistic models use Currier, Step4B prefix, midfix, suffix, unifix, three-layer and soft/hard patterns, binned length and first/last literal characters. Each token is scored with both its token-type fold and bifolio fold excluded from parent training (5 × 5 cells). None of the three scorers uses exact identity as a feature. LO1 transfer can coexist with a low FAM2 score.

## BND4O · Preserved descriptive results

| Original split | Targets | Physical bifolios | Equal-bifolio superiority |
|---|---:|---:|---:|
| Second interruption | 26 | 11 | 0.434307 |
| Third interruption | 9 | 4 | 0.797619 |
| Currier A | 14 | 7 | 0.464286 |
| Currier B | 21 | 4 | 0.507270 |

These are two partitions of the same 35 targets. All four bifolios with third events also contribute second events. The saved results give no stratum intervals or tests of differences. Nine third events cannot override the primary decision. The near-null average alongside six positive and three negative non-tied bifolios is possible because the average includes the size of each deviation and the sign test counts only directions.

## Native locators

Use the five BND execution bundles listed in the source manifest. Each contains its `*preregistration_v0.1_FROZEN.json` and frozen roster. The v8.8.49 study roots preserve these preregistrations as `frozen_preregistration` and the results as `execution_results`, except BND4O, which preserves `frozen_preregistration_exact` and `execution_closeout_exact`. These pairs agree with their native JSON records.

| Study | Result file within bundle | Relevant fields or companion records |
|---|---|---|
| BND1 | `voynich_BND1_results_v0.1.json` | `roster`, `primary_metric`, analysis function `build_tc1_rows` |
| BND2 | `voynich_BND2_results_v0.1.json` | `scope`, `primary_metric`, calibration exclusions in analysis constant `CAL` |
| BND3 | `voynich_BND3_LO1_transfer_results_v0.1.json` | `scope`, `primary`, serialization-only implementation amendment v0.1.1 |
| BND4S | `BND4S_v0.1/primary_execution/voynich_BND4S_results_v0.1.json` | `roster`, `primary_metric`, structural preflight `calibration_selection` |
| BND4O | `primary_execution/voynich_BND4O_results_v0.1.3.json` | `scope`, `primary`, `descriptive_non_decision`, frozen structural preflight and v0.1 execution closeout. Serialization repairs used sealed scores from a single scoring pass. |

For the 39 and 36 counts see `bnd4o_later_interruption_line_open_recurrence_v0_1.structural_feasibility.universes`. For the joint interpretation see `post_BND4O_boundary_asymmetry_synthesis_v0_1`. Its asymmetry concerns what passed the separate tests. A repeated closure without a full reset is one compatible explanation. No historical boundary or literal restart follows.
