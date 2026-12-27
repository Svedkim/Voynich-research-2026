# r346 · What does proximity establish?

**Nearby lines share forms, and continuity drops at paragraph boundaries.** The matched comparisons leave copying direction and renewal unresolved. NOV26-R117 recovered an earlier proximity result. NOV26-R118 cited two existing mechanism tests.

| Question | Comparison and population | Estimate and original 95% interval |
|---|---|---|
| Proximity · Step 4C | Immediate predecessor versus older lines of similar length, 3,254 target lines on 203 logical pages | **+3.6775 percentage points** [+3.0695, +4.2891], clustered by page |
| Discontinuity · Step 4C | Within-paragraph versus across-boundary adjacent pairs, 3,279 versus 503 | 25.2479% versus 12.9297% mean target coverage. No Step 4C interval reported for the difference. |
| Discontinuity · GM1 | Incoming old-to-initial density versus ordinary within-paragraph adjacency, 411 versus 2,186 triples | −0.9641 points [−1.2760, −0.6378], joint page bootstrap |
| Direction · MU1 | Past proximity advantage minus future advantage, 4,738 and 4,227 matched token pairs around 1,096 targets | **−0.4509 points** [−2.1418, +1.2233], clustered by page |
| Renewal · GM1 | New initial line versus previous paragraph final as sources for the same second line, 411 triples on 118 pages | **−0.8639 points** [−1.9921, +0.2544], clustered by page |

The denominators differ. Step 4C measures target-token coverage. MU1 scores matched source types. GM1 distinguishes occurrence-pair density from coverage of locally novel target tokens.

## NOV26-R117 · Previous versus older lines

Step 4C v0.8r1 records **56,603** earlier-to-later same-page line pairs from 3,986 ordinary ZL strict records (P0/P1/Pc/Pr, 32,052 tokens on 204 logical pages). For each target token occurrence, take the minimum Levenshtein distance to any token on the source line. Greedy EVA units treat `cth`, `ckh`, `cph`, `cfh`, `ch` and `sh` as single units. Coverage is the share of target occurrences whose minimum is at most one. Exact matches count.

For each target, compare its previous eligible record with **all** still earlier records on that page within one token of the predecessor’s length. Average the controls for that target, subtract from the predecessor, then average eligible targets equally. Of 3,782 adjacent pairs, 3,254 have controls. The 25,129 control uses draw on 3,277 distinct source lines. One source contributes to as many as 37 targets. Record order supplies the comparison direction. Actual production order remains unknown.

| Saved metric | Matched targets | Previous | Mean older | Difference |
|---|---:|---:|---:|---:|
| Exact | 3,254 | 0.055914 | 0.046225 | +0.009690 |
| Minimum exactly one EVA edit | 3,254 | 0.188047 | 0.160962 | +0.027085 |
| Minimum at most one EVA edit | 3,254 | 0.243961 | 0.207187 | +0.036775 |
| Fuzzy ordered overlap | 3,254 | 0.182019 | 0.158798 | +0.023221 |
| Slot-family coverage | 3,170 | 0.180330 | 0.146528 | +0.033802 |

The first two rows partition the third. Ordered overlap uses the longest common subsequence allowing one EVA edit per match, divided by the shorter line length. It can rise with inventory overlap alone. Slot coverage requires a unique 12-slot parse, allows one differing slot and omits target lines without any uniquely parsed tokens. Component means and metric denominators are retrospective summaries of the archived target rows.

**Uncertainty and reading.** The v0.8r1 page interval above uses 5,000 block draws, retaining target weights. November’s saved intervals for the same contrast are [+3.1417, +4.2439] points over 50 bifolios and [+3.3183, +4.1692] over 16 quires. The same 3,986 input loci yielded +4.0285 points under ZL permissive (3,244 matched targets, 34,487 tokens) and +3.5275 under RF strict (3,248, 33,491). Retokenization changes length eligibility. The cluster intervals apply to strict ZL.

**Another proximity check.** Of 19,654 occurrences with an earlier same-page relative exactly one EVA edit away, the most recent such relative fell on the current or previous line in 8,789 cases (44.7186%). The corresponding v0.8r1 mean across 100 within-page shuffles preserving paragraph-opening, other initial, interior and final positions was 39.9967%. Exact repetition was tallied separately. This supports local concentration under those controls. The distance bins have different numbers of opportunities and cannot identify a unique spatial scale.

## NOV26-R118 · Direction and renewal

The unmatched Step 4C paragraph contrast uses all adjacent pairs, including those lacking length controls. Differences in line role, length, register or repertoire can contribute. A decrease in similarity on crossing a boundary does not specify what happens after it.

**Comparator correction.** NOV26-R118 abbreviates GM1 as “new-paragraph vs matched pseudo-boundary”. Its primary score actually compares two frequency- and budget-matched sources **within the same real boundary triple**. The target is the new paragraph’s second line, excluding occurrences present exactly in either source. The internal triples calibrate ordinary adjacency for a separate density diagnostic. Outgoing density remained 0.7681 points below that baseline, and the outgoing-minus-incoming interval included zero. Read the older Step 4C phrase “behave as structural resets” as a discontinuity only.

MU1 compares the lag-one advantage over farther sources on opposite sides of the same eligible targets. Both MU1 and GM1 use exactly one **character** edit, excluding identity from that relation. They differ from Step 4C in units, opportunities and controls. The [original controlled tests](mu_gm.md) retain `NO_CONTROLLED_ED1_MICRO_UPDATE_EVIDENCE` and `NO_PARAGRAPH_RENEWAL_EVIDENCE`. Neither supplies a second November replication. The [Stage 8 observations](stage8.md) remain exploratory.

## Source and arithmetic

- v8.8.49 roots `local_generation_step4c_v0_8` and `senior_november_reconciliation_evidence_v0_1.source_rows` (NOV26-R117–118). Preserve Step 4C complete and group 11 *Agrees within justified tolerance / Supported with qualification / Retain*. The corpus describes v0.8 as reconstructed from preserved material, with no claim of byte identity to the first export. Use the archived v0.8r1 reproduction for numerical precision. The v0.8 summary lists [0.0307, 0.0428] and a 0.3998 permutation mean. The original permutation stream was unavailable. The v0.8r1 interval and permutation mean above are the values reproduced in November.
- November 19 reproduction ZIP → `audit/package/grammar_local/` → README §11, `local-results.json`, `local.py`. November verified the edit-at-most-one measure on every pair and checked all metrics on a 192-pair sample. It read the later qualifications from the GM1 and MU1 roots in v8.8.44.
- Its `audit/native/voynich_step4c_reproduction_v0.8r1.zip` preserves the original Dropbox file under `/Voynich Manuscript/02_CORE_RESEARCH_LINEAGES/01_EARLY_SPINE/STEP4_TEXT_STRUCTURE/`, SHA-256 `30b0811abc83c282bb03fa281a90725130f20d245ef7f166c43fc265108a57be`. See the method lock in `docs/` and the summary, line-pair metrics and matched-target deltas in `outputs/`.
- Run [check_november.py](check_november.py) with `python3 check_november.py NOV.zip`. It checks stored counts and means and extracts saved intervals. No new matching, edit scoring, randomization or resampling.
