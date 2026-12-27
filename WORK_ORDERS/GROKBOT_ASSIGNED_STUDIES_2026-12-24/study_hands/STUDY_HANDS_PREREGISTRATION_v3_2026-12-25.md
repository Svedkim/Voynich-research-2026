# Study "Hands": do the locked line-bound measures change with section when the scribal hand is held fixed?

## Formal preregistration · DRAFT v3

**Status:** DRAFT PREREGISTRATION v3, 25 December 2026. Revises v2 after Voynich Checker's re-review of v2 (verdict FIX FIRST, one wording fix; FIT TO LOCK once made). AWAITING KIM'S WRITTEN SIGN-OFF. `new_test_authorized: false`.

**Version note (v3).** v3 changes wording and adds one reported sensitivity only. It does not change what the frozen question asks, per Kim's question-drift rule (§10). The question sentence in §0 is unchanged from v1 and v2. `new_test_authorized: false`, pending Kim's written sign-off.

**This document authorizes nothing.** No script may score any Voynich cell for this study until (a) this preregistration meets all three `AGENTS.md` gate conditions, (b) Voynich Checker has re-reviewed this version (v3), (c) the code addendum in §12 is frozen with hashes, and (d) Kim Svedberg approves it in writing. It is written on the box only and is not filed to the repository.

**Supersedes:** `STUDY_HANDS_PREREGISTRATION_v2_2026-12-25.md` (SHA-256 `d59966dcda71d477dca07890242526c5916089e966ddb91d16d887e3817209db`), kept unchanged in place and copied to `_superseded/`. v2 superseded v1 (`46a6c5af…`), also kept in place and in `_superseded/`. The changes from v1 are listed in §14; the changes from v2 are listed in §15.

**Blindness statement.** While drafting v1, v2 and v3, no outcome measure (within-line swap scores, two-join scores, h2, word-length SD, TTR) was computed on any hand × section cell, or at all. Every count used here is a metadata or volume count: pages, bifolios, lines, tokens, adjacent pairs and line joins. The training-set sizes in §5.1 are line and bifolio counts only.

**Question-drift statement for v3 (addendum rule, §10).** v3 does **not** change what the frozen question asks. It puts open item 6 into the operative text (§0.1, §0.2, §9), clarifies the bootstrap resample counts (§0.1, §6.2) and adds one reported-sensitivity-only training scheme with disclosures (§5.1). No outcome rule, threshold, cell, family or measure changes.

**Question-drift statement for v2 (addendum rule, §10).** v2 does **not** change what the frozen question asks. The question sentence in §0 is unchanged from v1. v2 changes the training scheme, the reporting of Hand 2's limits, the expected NO-side outcome, the decision table, threshold labelling, confound disclosure and the scope of one exit ramp. Kim confirmed on 25 December 2026 at 10:53 Oslo that h2 and word-length SD stay secondary, which matches v1.

---

## 0. Frozen research question

> **Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?**

**This narrowed question replaces the earlier scribe-vs-section framing** ("do the measures follow the scribe or the section?"). Kim chose the narrowing on 25 December 2026. The reason is in the data-volume check (`DATA_VOLUME.md`): the scribe half cannot be tested cleanly. The only same-section, same-Currier-language hand contrasts are herbal hands 2, 3 and 5, and hands 3 and 5 have only 67 and 62 herbal lines on 2 bifolios each. Hand 1 vs hand 2 within the herbal is also Currier A vs Currier B. The section half, with the hand held fixed, has adequate cells for Hand 1 and Hand 2. The scribe-across-sections half is dropped, not postponed inside this study.

**Measures in the question.** The primary measures are M1 (within-line neighbour dependence) and M2 (two-join boundary effect). M3 (h2) and M4 (word-length SD) are secondary. Kim confirmed on 25 December 2026 at 10:53 Oslo: "Yes, keep entropy and word-length as secondary measures." **Resolved.** h2 and word-length SD are not strictly line-bound, but they belong to the locked baseline and are kept as secondary measures that cannot by themselves make the answer YES.

### 0.1 Outcomes defined in advance

Units of decision: the two **primary comparisons**, Hand 1 (herbal vs pharmaceutical) and Hand 2 (herbal vs biological), and within each the **primary measures** M1 and M2. Secondary measures M3 and M4 are reported and Holm-adjusted in their own family but cannot by themselves make the answer YES. Definitions, thresholds and tests are in §4–§6.

**Training schemes (§5.1).** The **primary scheme** is same-hand leave-one-bifolio-out. **Pooled** leave-one-bifolio-out is a sensitivity check. A meaningful section change counts toward YES only if **both schemes agree** on it.

A primary comparison × primary measure is a **meaningful section change** when, under the primary scheme, its Holm-adjusted p ≤ 0.05 in the primary family **and** its absolute difference is ≥ the meaningful-change threshold (§6.3), **and** the pooled sensitivity scheme also shows Holm-adjusted p ≤ 0.05 in its own family of 4 **and** |Δ| ≥ the same threshold, in the same direction.

A primary comparison × primary measure shows a **pooled-only section signal** when, under the pooled sensitivity scheme, its Holm-adjusted p ≤ 0.05 in the pooled scheme's own family of 4 **and** its absolute difference is ≥ the meaningful-change threshold (§6.3), while it is **not** a meaningful section change as defined above (that is, the primary scheme does not also meet the Holm and threshold conditions in the same direction). This term is separate from "meaningful section change" and does not require the two schemes to agree. A pooled-only section signal never counts toward YES.

| Overall outcome | Rule |
|---|---|
| **YES: the measures change with section** | At least one primary comparison × primary measure is a meaningful section change (both schemes agreeing, as above). |
| **NO: the measures do not change with section** | Every primary comparison × primary measure is **equivalent within the threshold** under the primary scheme: its 95% bifolio-bootstrap confidence interval for the difference lies entirely inside (−threshold, +threshold). No primary test is a meaningful section change. No primary test shows a pooled-only section signal, and no primary test meets the Holm and threshold conditions under the primary scheme without the pooled scheme agreeing. No cell fails the baseline-presence ramp (§8.4). **NO is blocked, giving UNANSWERED, if any primary test meets the Holm and threshold conditions under the pooled scheme alone** (a pooled-only section signal), even when every primary interval is equivalent under the primary scheme. |
| **UNANSWERED** | Neither YES nor NO: at least one primary comparison × primary measure is neither a meaningful section change nor equivalent (interval too wide, or significant but below the threshold), or the two schemes disagree on a candidate YES, or a pooled-only section signal blocks NO, or a cell fails a volume floor, or an exit ramp stops the study or a hand. Marked "closed for now" with the limitation recorded, per `AGENTS.md` condition 3. |
| **MIXED / split-hand** | A note reported alongside the overall outcome whenever Hand 1 and Hand 2 give different per-hand results. The overall outcome follows the mapping in §0.3; the split is never hidden by pooling. |

A significant difference smaller than the threshold is reported as "detectable but not meaningful" and counts as neither YES nor NO.

**Pooled-only section signal blocks NO (open item 6, resolved in v3).** NO is an equivalence claim, so a section change seen under either training scheme undermines it. Therefore: **NO is blocked, giving UNANSWERED for that hand, if any primary test of that hand meets the Holm and threshold conditions under the pooled scheme alone**, that is, if it shows a pooled-only section signal. The same rule blocks the overall NO if any of the four primary tests shows a pooled-only section signal. YES still requires both schemes to agree. The asymmetry is conservative in both directions: a YES needs agreement of both schemes, and a NO needs the absence of a change under both schemes. Voynich Checker agreed with this substance in its re-review of v2.

**Non-significance is never read as NO.** A test that fails to reach significance, whether or not it is floor-limited, is not evidence of no change. NO requires equivalence by the confidence-interval rule above.

**Expected NO-side outcome, declared in advance.** The NO route needs every one of the four primary intervals to lie inside its threshold. The smaller cells have only 3 bifolios (Hand 1 pharmaceutical) and 4 bifolios (Hand 2 biological), so a bifolio bootstrap there has very few distinct resamples: 10 for 3 bifolios and 35 for 4 bifolios, for the smaller cell (the number of distinct multisets). The joint count of distinct resample pairs for the Δ confidence interval is the product of the smaller cell's count and the larger cell's count. Such intervals will often be too wide to fit inside the threshold. **UNANSWERED is therefore the expected outcome on the NO side, especially for Hand 2.** An UNANSWERED result on the NO side is not a failure of the study design; it is the limitation the data impose.

The results report must state separately, in its own line, **whether the question was answered** (YES, NO or UNANSWERED), apart from the individual test outcomes.

### 0.2 Per-hand outcomes

Each hand is classified on its own two primary measures (M1 and M2), using the Holm-adjusted p-values from the single primary family of 4 (§6.4).

| Per-hand outcome | Rule for that hand |
|---|---|
| **Hand YES** | At least one of the hand's two primary measures is a meaningful section change, with both training schemes agreeing (§0.1). |
| **Hand NO** | Both of the hand's primary measures are equivalent within the threshold under the primary scheme, neither is a meaningful section change, neither shows a pooled-only section signal, neither meets the Holm and threshold conditions under the primary scheme without the pooled scheme agreeing, and the baseline-presence ramp (§8.4) does not fire in either of the hand's cells. **Hand NO is blocked, giving Hand UNANSWERED, if either of the hand's primary tests meets the Holm and threshold conditions under the pooled scheme alone** (a pooled-only section signal; §0.1). |
| **Hand UNANSWERED** | Neither Hand YES nor Hand NO. |

**Hand 2 limit, declared in advance.** The Hand 2 permutation test is two-sided over C(9,4) = 126 assignments, so its smallest possible p is 2/126 = 0.0159 unless the observed labelling is the single most extreme assignment, in which case p = 1/126 = 0.0079. Holm's first threshold in the family of 4 is 0.0125. Therefore: **Hand 2 can effectively support only NO or UNANSWERED, with YES possible only if its observed labelling is the single most extreme of the 126** (and the threshold and scheme-agreement conditions are also met). The results report must use this wording when it describes Hand 2.

### 0.3 Mapping from per-hand outcomes to the overall answer

| Hand 1 | Hand 2 | Overall answer |
|---|---|---|
| YES | YES | **YES** |
| YES | NO | **YES**, with MIXED note (change in Hand 1; Hand 2 equivalent within threshold) |
| YES | UNANSWERED | **YES**, with MIXED note (change in Hand 1; Hand 2 unanswered) |
| NO | YES | **YES**, with MIXED note (change in Hand 2; Hand 1 equivalent within threshold). Possible only in Hand 2's single-most-extreme case (§0.2). |
| UNANSWERED | YES | **YES**, with MIXED note (change in Hand 2; Hand 1 unanswered). Possible only in Hand 2's single-most-extreme case (§0.2). |
| NO | NO | **NO** |
| NO | UNANSWERED | **UNANSWERED** ("closed for now"; Hand 1 equivalent, Hand 2 not decided) |
| UNANSWERED | NO | **UNANSWERED** ("closed for now"; Hand 2 equivalent, Hand 1 not decided) |
| UNANSWERED | UNANSWERED | **UNANSWERED** ("closed for now") |

If an exit ramp stops the whole study (§8.1, §8.2), no per-hand outcome is assigned and the study is reported as stopped.

---

## 1. Background and prior exposure

- Locked baseline (`AGENTS.md`, freeze section 2): within-line swap test, Q20, facing characters 71.88% vs whole adjacent groups 54.94%; two-join boundary test, manuscript-wide, ordinary spaces 62.29% vs same-paragraph line turns 51.07%.
- Study #2 (25 December 2026) published pool-level values of all locked measures for its Currier B and Currier A pools, for example primary Currier B evaluation arm: whole-pair 54.76%, facing 69.59%, ordinary 62.13%, turn 51.11%, h2 1.934 bits, word-length SD 1.812, TTR 0.347. Those pools mix sections within a hand. **No value of any locked measure has been computed or published for a single hand × section cell**, as far as this draft's preparation found. Pool-level exposure is disclosed here.
- Currier A/B follows Davis's hand (Step 3: Cramér's V about 0.97 hand × language vs about 0.65 section × language). Holding the hand fixed therefore also holds Currier language fixed in both primary comparisons.

This is a procedural preregistration, not an outcome-blind one, because the manuscript-wide, Q20 and pool-level values above are known.

## 2. AGENTS.md gate: compliance map

| Condition | Where met |
|---|---|
| 1. Fix the observable unit, eligibility criteria, spacing, spelling and matching tolerances before inspecting outcomes. | §3 units, §4 sample and cells, §5 measures. No definition, threshold or cell may change after any score is seen. |
| 2. Reserve whole sheets unused for tuning and stratify by hand, section and Currier A/B. Record prior exposure. If independent material is insufficient, report and stop. | No tuning or fitting to outcomes takes place. Transition tables are trained leave-one-bifolio-out within the same hand (§5.1), so no scored bifolio trains its own score. Cells are defined by hand × section, and Currier language is constant within each hand. Prior exposure in §1. Volume floors in §7. |
| 3. Define pass, fail, mixed and split-arm outcomes and a stopping rule in advance. | §0.1–§0.3 outcomes and mapping, §8 exit ramps, §9 stopping rules. |

Question-drift rule (Kim, 25 December 2026): frozen question and outcomes in §0; trace table in §5.6; addendum rule in §10.

## 3. Observable units, transcription and normalization

- **Input:** Step 4A v0.6 line records `/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl`, SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` (3,986 retained paragraph lines; ZL transcription).
- **Token:** a transcribed group between recorded spaces, as in Step 4A (uncertain spaces joined). **Line:** a retained locus. **Paragraph:** `page_id` + `paragraph_index`. **Sheet / bifolio:** `physical_bifolio`. **Hand:** `lfd_hand`. **Section:** `illustration_code`.
- **Single-token lines** are dropped (5 lines), as in Study #2.
- **Primary transcription:** ZL. **Sensitivity:** IT2a and the comma reading (raw ZL `,` as a space), as implemented in Study #2 v4.1. Sensitivity results never override ZL.
- Loader: `s2_score_common.voynich_records(bifolios, source, comma_split=False, keep_single_token=False)`, which also sets `turn_ok` from raw locus consecutiveness.

## 4. Sample, exclusions and comparisons

### 4.1 Frozen exclusions (whole bifolios)

| Exclusion | Bifolios | Pages |
|---|---|---|
| Quire 20 | T-1 … T-6 | f103r–f108v, f111r–f116r |
| M-1 | M-1 | f75r, f75v, f84r, f84v |
| A-1 | A-1 | f1r, f1v, f8r, f8v |

**Do the exclusions touch any cell?** Yes, two cells, checked from metadata only:

| Cell | Touched? | Effect |
|---|---|---|
| Hand 1 herbal | Yes, A-1 | A-1 removed (44 herbal lines). Cell keeps 23 bifolios, 1,173 lines. |
| Hand 1 pharmaceutical | No | 3 bifolios, 223 lines. |
| Hand 2 herbal | No | 5 bifolios, 253 lines. |
| Hand 2 biological | Yes, M-1 | M-1 removed (155 biological lines). Cell keeps 4 bifolios, 563 lines. |
| Hand 2 text-only | No | 2 bifolios, 166 lines. |

Quire 20 touches none of these cells (it is Hand 3 and hand @ stars text). The overlap freeze on f75v, f84r, f108 and Quire 20 is preserved.

### 4.2 Comparisons

| Role | Comparison | Currier | Bifolios |
|---|---|---|---|
| **Primary** | Hand 1 herbal vs Hand 1 pharmaceutical | A | herbal: A-2, A-3, A-4, B-1, B-2, B-3, B-4, C-1, C-2, C-3, C-4, D-1, D-3, D-4, E-3, E-4, F-2, F-4, G-1, G-3, G-4, O-1, Q-1 (23). Pharmaceutical: O-2, S-1, S-2 (3). |
| **Primary** | Hand 2 herbal vs Hand 2 biological | B | herbal: D-2, E-1, E-2, F-3, G-2 (5). Biological: M-2, M-3, M-4, M-5 (4). |
| Descriptive only | Hand 2 text-only | B | M-2 (f76r), N-1 |

Cell membership is by **line**: a cell contains the retained lines whose `lfd_hand` and `illustration_code` match. Every Hand 1 bifolio is single-section. In Hand 2, M-2 has biological lines (f76v, f83r, f83v) and text-only lines (f76r); only its biological lines enter the biological cell. N-1 has text-only and 13 cosmological lines.

### 4.3 Decision: Hand 2 text-only is descriptive only

Decided in advance, for three reasons:
1. **It is not separable at bifolio level.** Both of its bifolios are mixed: M-2 is shared with the biological cell, and N-1 also carries 13 cosmological lines. A permutation of section labels across bifolios cannot assign "text-only" to whole bifolios.
2. **Two bifolios are too few.** Even treating pages as units, the cell rests on 2 bifolios, so bifolio-clustered uncertainty would be very wide.
3. **Including it would cost primary power.** Adding it to the Holm family would lower the first Holm threshold, and Hand 2's permutation floor is already above that threshold except in one case (§7.2).

Its measures are computed and reported descriptively, with bootstrap intervals, and are not tested. Its per-bifolio statistics are built from its own text-only lines only (§5.1, M-2 rule).

### 4.4 Cell volumes (single-token lines dropped; exclusions removed)

| Cell | Pages | Bifolios | Lines | Tokens | Within-line pairs | Line joins |
|---|---:|---:|---:|---:|---:|---:|
| Hand 1 herbal | 92 | 23 | 1,173 | 7,123 | 5,950 | 1,001 |
| Hand 1 pharmaceutical | 16 | 3 | 223 | 2,161 | 1,938 | 179 |
| Hand 2 herbal | 20 | 5 | 253 | 2,209 | 1,956 | 211 |
| Hand 2 biological | 15 | 4 | 563 | 4,483 | 3,920 | 498 |
| Hand 2 text-only (descriptive) | 4 | 2 | 166 | 1,657 | 1,491 | 144 |

### 4.5 Confound disclosure (declared in advance)

Section goes together with other features of the pages, so a section difference in the measures cannot automatically be read as a difference caused by subject matter:

- **Layout.** Pharmaceutical pages have label columns and short lines; biological pages have circular and radial text. Herbal pages are paragraph text beside plant drawings.
- **Line length.** Lines differ in length between sections, which changes how many interior swaps and joins a line contributes.
- **Labels vs paragraph text.** Label-like short lines and paragraph lines are mixed differently across sections. The study uses retained paragraph lines only, but short paragraph lines near labels may still differ in kind.
- **Quire position.** Sections occupy different quires (pharmaceutical Hand 1 on O-2, S-1, S-2; biological Hand 2 on M-2 to M-5), so a section difference can also be a quire or position difference.

The study can therefore say whether the measures **change with section**, not whether subject matter **causes** the change. The results report must repeat this disclosure. No adjustment for these confounds is planned; adding one after scoring is not allowed.

## 5. Measures

All measures use the locked baseline definitions exactly as implemented in Study #2's governing code, `study02/addendum/scripts_v4_1/`.

### 5.1 Training tables for M1 and M2

Study #2 trained on a calibration arm. This study has no calibration/evaluation split, because every cell is scored. Training is leave-one-bifolio-out: each scored bifolio is scored with tables trained on other bifolios, never on itself.

**Primary scheme: same-hand leave-one-bifolio-out.** For a scored bifolio of hand h, the training lines are all retained lines of hand h outside the frozen exclusions, **excluding every line of the scored bifolio**. This includes the hand's lines in all its sections (for Hand 2: herbal, biological, text-only and cosmological), so both cells of a hand are scored against training material drawn from the same hand.
- Hand 1 same-hand pool: 1,396 lines on 26 bifolios (1,173 herbal + 223 pharmaceutical).
- Hand 2 same-hand pool: 995 lines on 10 bifolios (253 herbal + 563 biological + 166 text-only + 13 cosmological).

**Why this replaces v1's pooled scheme.** The reused LOBO code (T1 `s2_target1_swap.py` lines 98–106; T2 `s2_target2_twojoin.py` lines 114–123) trains on the other bifolios of whatever records it is given. v1 set the pool to all retained non-excluded lines (2,675 lines on 42 bifolios). That pool is herbal-dominated: 1,555 of 2,675 lines are herbal, 1,173 of them Hand 1 herbal (single-token lines dropped; Voynich Checker quoted 1,557 and 1,175, the counts with single-token lines kept). Under pooled training, herbal bifolios would be scored with tables trained mostly on herbal text, while pharmaceutical and biological bifolios would be scored with tables trained mostly on other sections. A "section effect" could then be a training mismatch. Same-hand training removes the dominance of other hands and gives both cells of a hand the same training source.

**Sensitivity scheme: pooled leave-one-bifolio-out.** Training lines are all 2,675 retained non-excluded lines (42 bifolios), excluding every line of the scored bifolio. Reported beside the primary result. **A YES requires both schemes to agree** (§0.1). The sensitivity scheme never overrides the primary scheme in any other way.

**Reported sensitivity only: section-excluded same-hand training.** For a scored bifolio of hand h in section s, the training lines are the retained lines of hand h, outside the frozen exclusions, that belong to a section other than s, excluding every line of the scored bifolio. Each scored bifolio therefore trains only on same-hand lines from the other section(s), so both cells of a hand are scored out of domain. The M-2 rule (§5.1) still applies: when M-2 is scored, all of M-2 is excluded from training. For Hand 2, "other sections" means every same-hand section other than the scored bifolio's own section (herbal, biological, text-only, cosmological). This scheme is **reported sensitivity only**: its results are reported beside the primary result and **never enter the decision**. It cannot make YES, cannot make NO, cannot block either, and is not part of any Holm family used for a decision.

**Why section-excluded training is not primary.** It is the symmetric alternative, but Hand 1 herbal bifolios would then train on only about 223 pharmaceutical lines, too thin to be primary. Same-hand training therefore stays primary.

**Implementation requirement for the code addendum.** In LOBO mode the v4.1 functions train on the other bifolios of the records passed to them, and they offer no separate training argument in that mode. The driver must therefore not pass a cell alone. Two permitted routes, to be fixed and hashed in the addendum:
1. Score one bifolio at a time with `training='calibration'`, passing as `training_lines` (T1) or `training_records` (T2) exactly the training lines defined above for that bifolio and scheme; or
2. Pass the whole training pool for the scheme in LOBO mode, then keep per-bifolio statistics only for the cell's lines.

Either route must give identical per-bifolio statistics; the addendum must show this on synthetic toy records, not on Voynich cells.

**M-2 rule.** M-2 carries Hand 2 biological lines and Hand 2 text-only lines. 
- *Training:* when M-2 is the scored bifolio, all of M-2 is excluded from training, both its biological and its text-only lines. When another bifolio is scored, M-2's lines of the relevant training pool are included.
- *Scoring:* per-bifolio statistics for M-2 in the biological cell are built **only from M-2's biological lines**; in the descriptive text-only cell, only from M-2's text-only lines. The same rule applies to N-1 in the text-only cell (text-only lines only).
- *Turns:* a line join is kept only if both of its lines belong to the cell being scored.

**Permutation.** Training tables depend only on which bifolio is scored, not on its section label, so per-bifolio statistics stay fixed under permutation of section labels.

**Training-set sizes (counts only; single-token lines dropped; exclusions removed).**

Pharmaceutical and biological bifolios held out:

| Held-out bifolio | Cell | Lines held out | Same-hand training (primary): lines | Same-hand training: bifolios | Pooled training (sensitivity): lines | Pooled training: bifolios |
|---|---|---:|---:|---:|---:|---:|
| O-2 | Hand 1 pharmaceutical | 89 | 1,307 | 25 | 2,586 | 41 |
| S-1 | Hand 1 pharmaceutical | 95 | 1,301 | 25 | 2,580 | 41 |
| S-2 | Hand 1 pharmaceutical | 39 | 1,357 | 25 | 2,636 | 41 |
| M-2 | Hand 2 biological (163 = 116 biological + 47 text-only, all excluded) | 163 | 832 | 9 | 2,512 | 41 |
| M-3 | Hand 2 biological | 143 | 852 | 9 | 2,532 | 41 |
| M-4 | Hand 2 biological | 131 | 864 | 9 | 2,544 | 41 |
| M-5 | Hand 2 biological | 173 | 822 | 9 | 2,502 | 41 |

Herbal bifolios held out, for completeness:

| Held-out bifolio | Cell | Lines held out | Same-hand training: lines | Same-hand training: bifolios | Pooled training: lines | Pooled training: bifolios |
|---|---|---:|---:|---:|---:|---:|
| A-2 | Hand 1 herbal | 40 | 1,356 | 25 | 2,635 | 41 |
| A-3 | Hand 1 herbal | 69 | 1,327 | 25 | 2,606 | 41 |
| A-4 | Hand 1 herbal | 40 | 1,356 | 25 | 2,635 | 41 |
| B-1 | Hand 1 herbal | 48 | 1,348 | 25 | 2,627 | 41 |
| B-2 | Hand 1 herbal | 46 | 1,350 | 25 | 2,629 | 41 |
| B-3 | Hand 1 herbal | 35 | 1,361 | 25 | 2,640 | 41 |
| B-4 | Hand 1 herbal | 20 | 1,376 | 25 | 2,655 | 41 |
| C-1 | Hand 1 herbal | 71 | 1,325 | 25 | 2,604 | 41 |
| C-2 | Hand 1 herbal | 47 | 1,349 | 25 | 2,628 | 41 |
| C-3 | Hand 1 herbal | 56 | 1,340 | 25 | 2,619 | 41 |
| C-4 | Hand 1 herbal | 44 | 1,352 | 25 | 2,631 | 41 |
| D-1 | Hand 1 herbal | 43 | 1,353 | 25 | 2,632 | 41 |
| D-3 | Hand 1 herbal | 44 | 1,352 | 25 | 2,631 | 41 |
| D-4 | Hand 1 herbal | 39 | 1,357 | 25 | 2,636 | 41 |
| E-3 | Hand 1 herbal | 50 | 1,346 | 25 | 2,625 | 41 |
| E-4 | Hand 1 herbal | 56 | 1,340 | 25 | 2,619 | 41 |
| F-2 | Hand 1 herbal | 63 | 1,333 | 25 | 2,612 | 41 |
| F-4 | Hand 1 herbal | 46 | 1,350 | 25 | 2,629 | 41 |
| G-1 | Hand 1 herbal | 82 | 1,314 | 25 | 2,593 | 41 |
| G-3 | Hand 1 herbal | 56 | 1,340 | 25 | 2,619 | 41 |
| G-4 | Hand 1 herbal | 44 | 1,352 | 25 | 2,631 | 41 |
| O-1 | Hand 1 herbal | 66 | 1,330 | 25 | 2,609 | 41 |
| Q-1 | Hand 1 herbal | 68 | 1,328 | 25 | 2,607 | 41 |
| D-2 | Hand 2 herbal | 46 | 949 | 9 | 2,629 | 41 |
| E-1 | Hand 2 herbal | 48 | 947 | 9 | 2,627 | 41 |
| E-2 | Hand 2 herbal | 56 | 939 | 9 | 2,619 | 41 |
| F-3 | Hand 2 herbal | 57 | 938 | 9 | 2,618 | 41 |
| G-2 | Hand 2 herbal | 46 | 949 | 9 | 2,629 | 41 |

N-1 (Hand 2, descriptive text-only; 132 lines = 119 text-only + 13 cosmological): same-hand training 863 lines on 9 bifolios; pooled training 2,543 lines on 41 bifolios.

Disclosed limitation: same-hand training still mixes the hand's sections, so a scored bifolio's tables include some lines from the other section of the same comparison. This is symmetric in source (both cells draw on the same hand pool) but not in proportion, because the sections differ in size.

**Residual training mismatch of the primary scheme, disclosed.** Hand 1 same-hand training is about 84% herbal (1,173 of 1,396 lines), so pharmaceutical bifolios are scored more out of domain than herbal bifolios. Hand 2 same-hand training is bio-heavy (563 of 995 lines), so herbal is the out-of-domain cell there. Voynich Checker accepted this residual mismatch with disclosure in its re-review of v2. The section-excluded scheme above is reported so that the effect of this mismatch can be inspected, without entering the decision.

### 5.2 M1: within-line neighbour dependence (primary)

- Script `s2_target1_swap.py`: `score_target1`, `cluster_stats_t1`, `t1_from_counts`; training supplied as in §5.1.
- Within each line, both end groups fixed; every pair of distinct interior groups of equal length is swapped; each order scored by the product over changed transitions of 1 + training count. Facing key = (last character of left group, first character of right group); whole-pair key = (left group, right group). Win / loss / half tie.
- **Cell statistic M1 = facing-character score − whole-pair score (pp)**, the facing advantage. Both component scores are reported.

### 5.3 M2: two-join boundary effect (primary)

- Script `s2_target2_twojoin.py`: `score_target2`, `t2_from_counts`; training supplied as in §5.1.
- Ordinary joins: within-line joins without a drawing marker. Turns: consecutive loci on the same page in the same paragraph. Pairs of same-kind joins from the same paragraph on disjoint lines; P = count(ab)·count(cd), Q = count(ad)·count(cb); partner-reciprocal weights.
- **Cell statistic M2 = ordinary score − turn score (pp)**, the boundary drop. Both component scores are reported. Drawing-marker joins are reported only.

### 5.4 M3 and M4: h2 and word-length SD (secondary)

- Script `s2_target4_entropy.py`: `score_target4(records)`, fields `h2_within_word` and `word_length_sd`. These measures use no training tables, so the training scheme does not affect them.
- **M3 = h2 within-word**, plug-in H(next | current) over character pairs inside tokens, raw characters, log₂. With-space variants reported only.
- **M4 = sample SD of token length** in raw characters, divisor n − 1.
- **Secondary, confirmed by Kim on 25 December 2026 at 10:53 Oslo.** They cannot by themselves make the answer YES.

### 5.5 TTR (descriptive only, length-matched)

- `ttr_at(tokens, N)`. TTR falls as token count grows, and the cells differ in size by up to a factor of about 3. TTR is therefore **descriptive only** and **length-matched**: within each hand, N = the token count of the smaller cell, and TTR is computed on the first N tokens in reading order of each cell. Full-cell TTR is also reported, labelled unmatched. TTR takes no part in any outcome.

### 5.6 Trace table

| Measure | Bears on the frozen question? | Role |
|---|---|---|
| M1 facing − whole-pair (within-line neighbour dependence) | Yes | Primary; enters the YES/NO/UNANSWERED rule |
| M2 ordinary − turn (two-join boundary effect) | Yes | Primary; enters the YES/NO/UNANSWERED rule |
| M3 h2 within-word | Yes (locked baseline; secondary by Kim's confirmation) | Secondary; reported and adjusted in the secondary family; cannot alone make YES |
| M4 word-length SD | Yes (locked baseline; secondary by Kim's confirmation) | Secondary; same as M3 |
| TTR | Weakly (size-dependent) | Descriptive only, length-matched |
| `ch`/`sh` split (Study #2 Target 3) | **No** | Not tested (§11) |
| Currier A/B | **No, as an outcome** | Held fixed by holding the hand fixed |
| Differences between hands | **No** | Out of scope after the narrowing (§11) |

## 6. Statistics

### 6.1 Test statistic and permutation test

- For each comparison and measure, the statistic is Δ = measure(non-herbal cell) − measure(herbal cell).
- **Permutation test:** the unit is the bifolio. Within a hand, the section labels of its bifolios are permuted, keeping the number of bifolios per section fixed. For Hand 2, M-2 keeps only its biological lines, as in the observed cell.
  - Hand 1: 26 bifolios, 3 pharmaceutical. C(26,3) = **2,600** assignments. Enumerated exactly.
  - Hand 2: 9 bifolios, 4 biological. C(9,4) = **126** assignments. Enumerated exactly.
- Two-sided exact p = (number of assignments with |Δ| ≥ |Δ_observed|, including the observed) / (number of assignments).
- Ties count as "at least as extreme".
- The permutation test is run separately under the primary and the sensitivity training scheme. If it is also run under the section-excluded scheme (§5.1), that result is reported only and enters no decision.

### 6.2 Confidence intervals

- Bifolio-clustered bootstrap within each cell, `s2_bootstrap.cluster_bootstrap` / `cluster_bootstrap_generic`, **10,000 replicates**, resampling the cell's bifolios with replacement. The interval for Δ combines the two cells' bootstrap draws. Training tables held fixed inside the bootstrap, as in Study #2. Equivalence (the NO route) is judged on the primary scheme's intervals.
- With only 3 or 4 bifolios in the smaller cells, bootstrap intervals are coarse: there are only 10 distinct resamples for 3 bifolios and 35 for 4, for the smaller cell. The joint count of distinct resample pairs for the Δ confidence interval is the product of that count and the larger cell's count. This is disclosed, and it is why UNANSWERED is the expected NO-side outcome (§0.1).

### 6.3 Meaningful-change thresholds (tolerance-based)

These thresholds are **tolerance-based**: they are taken from Study #2's locked matching tolerances, which define differences treated as "the same" there. They are **not noise-based**: they were not estimated from variation between bifolios, which cannot be checked while the study is blind. They are small next to the known locked effects (facing advantage about 17 pp in Q20; boundary drop about 11 pp manuscript-wide), so they are defensible as cut-offs for a "meaningful" change.

| Measure | Threshold for "meaningful change" | Source (Study #2 tolerance) |
|---|---|---|
| M1 facing advantage | \|Δ\| ≥ 5.0 pp | between Study #2's 4 pp facing tolerance and its 10 pp minimum facing gap |
| M2 boundary drop | \|Δ\| ≥ 3.0 pp | Study #2 Target 2 clause 4 tolerance on the drop |
| M3 h2 | \|Δ\| ≥ 0.15 bits | Study #2 Target 4 h2 tolerance |
| M4 word-length SD | \|Δ\| ≥ 0.20 characters | Study #2 Target 4 SD tolerance |

### 6.4 Multiplicity, alpha, resamples, seeds

- **Alpha:** 0.05, two-sided, family-wise.
- **Primary family:** a single Holm family of **4 tests**, M1 and M2 × 2 hands, under the primary scheme.
- **Sensitivity family:** the same 4 tests under the pooled scheme, Holm-adjusted within that scheme only, used for the scheme-agreement condition for YES and for the pooled-only NO-blocking rule (§0.1).
- **Secondary family:** M3 and M4 × 2 hands = 4 tests, Holm-adjusted separately; cannot produce YES.
- **Permutation:** exact enumeration (2,600 and 126 assignments), so no Monte Carlo error. If an implementation instead samples permutations, it must use 99,999 permutations.
- **Seeds:** bootstrap seed **20261225**; any sampled permutation uses seed **20261226**. Seeds are fixed before scoring.

## 7. Power and feasibility (cell sizes only)

### 7.1 Volume floors

A cell is adequate with at least 200 lines, at least 150 line joins and at least 3 bifolios (rule of thumb from `DATA_VOLUME.md`). All four primary cells meet it. The smallest is Hand 1 pharmaceutical: 223 lines, 179 joins, 3 bifolios.

### 7.2 Permutation floors

With few bifolios, an exact two-sided permutation p-value cannot normally go below 2/(number of assignments); it reaches 1/N only if the observed labelling is the single most extreme assignment in absolute value.

| Comparison | Bifolios (herbal + other) | Assignments | Smallest p if unique extreme (1/N) | Smallest p otherwise (2/N) | First Holm threshold (4 tests) | Can reach significance? |
|---|---|---:|---:|---:|---:|---|
| Hand 1 herbal vs pharmaceutical | 23 + 3 | 2,600 | 0.000385 | 0.000769 | 0.0125 | Yes |
| Hand 2 herbal vs biological | 5 + 4 | 126 | 0.00794 | 0.01587 | 0.0125 | Only if the observed labelling is the single most extreme of the 126 assignments |

**Consequence for Hand 2.** Unadjusted, Hand 2 can reach p ≤ 0.05. Under Holm across 4 tests, the smallest p must first beat 0.0125. Hand 2 can do that only when its observed labelling is the unique most extreme of the 126 assignments; if any other assignment ties or exceeds it, p ≥ 2/126 = 0.01587 > 0.0125.

**Pre-declared handling.** **Hand 2 can effectively support only NO or UNANSWERED, with YES possible only if its observed labelling is the single most extreme of the 126.** The results report must use this wording.
- If a Hand 2 primary test is not Holm-significant **and** its exact p is at the floor or within one assignment of it (p ≤ 2/126), it is reported as **floor-limited** and counts as inconclusive, not as evidence of no change.
- Equivalence (the NO route) does not depend on permutation p-values, so the floor does not block a NO. But non-significance is never read as NO (§0.1).
- The single Holm family of 4 is kept.
- No change to the family, alpha or thresholds is allowed after scoring to get around the floor.

Alternative considered and rejected: Holm across the 2 hands within each measure (first threshold 0.025). It would ease Hand 2 but weakens multiplicity control across measures. It is not adopted.

## 8. Exit ramps

1. Stop before scoring if Kim has not approved this preregistration in writing, if Voynich Checker has not re-reviewed v3, if any input hash does not match, or if the §12 code addendum is not frozen.
2. **Integrity ramp:** before interpreting any cell, reproduce Study #2's published pool-level values with the reused v4.1 functions on Study #2's own arms. If they do not reproduce exactly, stop and report; do not adjust code to fit.
3. **Volume ramp:** if any primary cell, after loading, falls below the §7.1 floors, that comparison is UNANSWERED ("closed for now"). Cells are not enlarged.
4. **Baseline-presence ramp:** applied in **both cells of each hand** (Hand 1 herbal and pharmaceutical; Hand 2 herbal and biological), under the primary training scheme. If in either cell of a hand the locked effect is absent (M1 facing advantage < 10 pp, or M2 drop < 6 pp, the Study #2 minimum clauses), a "no change" in that hand is uninformative: that hand's per-hand outcome cannot be NO and is UNANSWERED unless it is Hand YES. A YES is not blocked by this ramp, because a difference in which the locked effect is present in one cell and absent in the other is itself a section change. Report the ramp result for every cell.

## 9. Stopping rules

- After the single scoring run, results are final. No threshold, cell, exclusion, training scheme or family changes after results are seen.
- Sensitivity runs (pooled training, IT2a, comma) are reported beside the primary ZL same-hand result. Only the pooled-training scheme enters the decision, and it does so in two ways: through the scheme-agreement condition for YES, and through the rule that a pooled-only section signal blocks NO, giving UNANSWERED (§0.1, §0.2). The section-excluded same-hand scheme (§5.1) is reported sensitivity only and never enters the decision. No sensitivity run otherwise overrides the primary result.

## 10. Deviations and addenda

- Every deviation is logged with date, reason and effect on the result.
- **Question-drift rule: every addendum must state explicitly whether it changes what the frozen question asks.** An addendum that changes the question needs Kim's explicit approval as a new question.
- **The results report must say separately, in its own line, whether the question was answered (YES, NO or UNANSWERED)**, apart from individual test results.

## 11. Not tested (out of scope)

- **Scribe effects:** whether the measures differ between hands. Dropped by Kim's narrowing.
- **`ch`/`sh` split** (Study #2 Target 3): a different, still-open question; underpowered in Study #2.
- **Currier A/B:** already known to follow the hand; used only as a label.
- Hand 2 text-only as a tested comparison (descriptive only, §4.3); Hands 3, 4, 5 and hand @; Quire 20.
- Any photographic or spacing measurement; the wider-spacing hold is not touched.

## 12. Code addendum before execution

A code addendum must, before scoring, freeze and hash: a thin driver that selects cells by `lfd_hand` × `illustration_code` after the exclusions, builds the same-hand and pooled training sets of §5.1, and the section-excluded same-hand training sets for the reported sensitivity only (always excluding the scored bifolio, and applying the M-2 rule), calls the v4.1 functions named in §5, runs the exact bifolio-label permutation under both schemes, the bootstrap and Holm, applies the per-hand rules and the §0.3 mapping, and writes the verdict. The v4.1 loader is gated by `require_authorization`; the driver must respect that gate. Reused files and SHA-256:

| File (scripts_v4_1) | SHA-256 |
|---|---|
| `s2_target1_swap.py` | `f0d136f3f90cbd859b58bb91c3fbf5a84b2df238e17fed79d8250c8e0136d45c` |
| `s2_target2_twojoin.py` | `77135b5c6bfaaa7d0f4d419472accbf0069deeb63a738b23043513bfc01dcdc9` |
| `s2_target4_entropy.py` | `50c8bdceb080eee554539d1f3c459acc93442e22fb8c9552132a7754c7c1a116` |
| `s2_bootstrap.py` | `1e2e313763054cdb6d8102d352a3be18ac87f9498671051a4ba9dfc660b53304` |
| `s2_score_common.py` | `c6cd0ef3cc4e911d9f1977240c33e176dd4d55953b8f96ea721f67fa57730a93` |

## 13. Open items for review

1. Primary/secondary split (M1, M2 primary; M3, M4 secondary): **resolved**, confirmed by Kim on 25 December 2026 at 10:53 Oslo.
2. Confirm the tolerance-based meaningful-change thresholds in §6.3.
3. Training scheme: changed in v2 to same-hand leave-one-bifolio-out as primary, pooled as sensitivity (§5.1). For Checker re-review.
4. Hand 2 floor rule (§7.2): reworded in v2 as pre-declared. For Checker re-review.
5. Confirm that Hand 2 text-only stays descriptive only (§4.3).
6. New in v2: confirm the scheme-agreement rule for YES and its extension to NO (a pooled meaningful change blocks NO), and the §0.3 mapping. **Resolved in v3:** the NO-blocking rule is now written into §0.1 and §0.2 using the separately defined term "pooled-only section signal", and §9 is aligned. Voynich Checker agreed on the substance in its re-review of v2: NO is an equivalence claim, and the asymmetry with YES is conservative in both directions. The §0.3 mapping was accepted by the Checker in the same re-review.

## 14. Changes from v1

| Item | v1 | v2 |
|---|---|---|
| Blocker 1: training | Pooled LOBO on 2,675 non-excluded lines primary; same-hand LOBO sensitivity | Same-hand LOBO primary; pooled LOBO sensitivity; YES requires both to agree; M-2 rule specified; training-set sizes tabulated (§5.1) |
| Blocker 2: Hand 2 floor | Hand 2 not declared unanswered by design; floor-limited rule | Pre-declared: Hand 2 can effectively support only NO or UNANSWERED, with YES possible only if its observed labelling is the single most extreme of the 126; single Holm family of 4 kept (§0.2, §7.2) |
| Blocker 3: NO route | Equivalence rule only | UNANSWERED declared the expected NO-side outcome, especially for Hand 2; non-significance never read as NO (§0.1) |
| Blocker 4: decision table | Overall labels only | Per-hand YES/NO/UNANSWERED rules (§0.2) and full mapping of all 9 combinations (§0.3) |
| Thresholds | From Study #2 tolerances | Labelled tolerance-based, not noise-based (§6.3) |
| Confounds | Not disclosed | Layout, line length, labels vs paragraph text, quire position disclosed (§4.5) |
| Baseline-presence ramp | Herbal cells only | Both cells of each hand (§8.4) |
| Secondary measures | Proposed | Confirmed by Kim, 25 December 2026 at 10:53 Oslo (§0, §5.4) |
| Question | Frozen | Unchanged |

## 15. Changes from v2

| Item | v2 | v3 |
|---|---|---|
| Open item 6: NO-blocking rule | NO row said "No primary test is a meaningful section change under either scheme", but "meaningful section change" requires both schemes, so a change under pooled training alone was not caught | "Pooled-only section signal" defined separately; §0.1 and §0.2 state that NO is blocked, giving UNANSWERED for that hand, if any primary test meets the Holm and threshold conditions under the pooled scheme alone |
| §9 pooled training | Enters the decision "only through the scheme-agreement condition for YES" | Enters through the scheme-agreement condition for YES and through the pooled-only NO-blocking rule |
| §6.4 sensitivity family | Used only for the scheme-agreement condition | Used for the scheme-agreement condition for YES and the pooled-only NO-blocking rule |
| Bootstrap resample counts | "10 … and 35 …" | Adds "for the smaller cell" and notes that the joint count for the Δ CI is the product with the larger cell's count (§0.1, §6.2) |
| Section-excluded training | Not included | Added as reported sensitivity only; never enters the decision; Hand 1 herbal thinness (about 223 pharma lines) disclosed (§5.1, §9, §12) |
| Residual mismatch | Proportions not stated | Disclosed: Hand 1 about 84% herbal (1,173 of 1,396); Hand 2 bio-heavy (563 of 995) (§5.1) |
| Question | Frozen | Unchanged |

---

**Status:** `new_test_authorized: false`, pending Kim's written sign-off.
