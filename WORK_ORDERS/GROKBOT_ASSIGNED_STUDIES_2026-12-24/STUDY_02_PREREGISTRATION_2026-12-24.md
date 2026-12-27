# Study #2 — 4-Target Joint Benchmark on Non-Q20 Quires

## Formal preregistration · DRAFT v2

**Status:** DRAFT PREREGISTRATION v2 — AWAITING VOYNICH CHECKER VERIFICATION AND KIM'S SIGN-OFF (\`new_test_authorized: false\`)

**Revision:** v2, 24 December 2026. Implements Kim's decision to lock the 13-bifolio Currier B pool as primary, and all of Voynich Checker's technical fixes. v1 is preserved unchanged at \`/workspace/voynich-study2-prep/_superseded/STUDY_02_PREREGISTRATION_2026-12-24_v1_bb647b77.md\` (SHA-256 \`bb647b779b7f5ff5d10c856d43a373b59b628f1ab9daf1f3d2fe18c9ad190c8a\`).

**Assigned to:** Grok Bot, with independent verification by Voynich Checker. Assignment registered in \`WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/README.md\` on \`main\`, merged via PR #10 at commit \`ab20f0a4874830c1ab772fe00b45a9e4df730d56\`.

**Repository baseline:** \`Svedkim/Voynich-Research\` \`main\` at \`ab20f0a4\` · Authority v2.3 · Senior v9.3 active · Junior independent.

**This document authorizes nothing.** No script, generator fit, calibration or manuscript scoring for Study #2 may run until (a) this preregistration meets all three \`AGENTS.md\` conditions and the requirements of the merged registration, (b) Voynich Checker has verified it, (c) the addendum in §11.4 has frozen the missing scripts with hashes, and (d) Kim Svedberg explicitly approves it in writing. \`new_test_authorized\` stays \`false\`.

### Frozen split file

| Item | Value |
|---|---|
| Split file | \`/workspace/voynich-study2-prep/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json\` (v2) |
| Split SHA-256 | \`7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4\` |
| Split generator | \`/workspace/voynich-study2-prep/make_split_v2.py\`, SHA-256 \`cccf1e5123d461088fbec6c7bb5aa914cc5304488e5fa5c61b81b82a1d5cd442\` (metadata only, deterministic; rerun reproduced identical bytes) |
| Superseded split | \`_superseded/STUDY_02_BIFOLIO_SPLIT_2026-12-24_v1_a124148b.json\`, SHA-256 \`a124148b7435b7f8e116a3da6d565cfb76266ffe9df1a3a86b43976120636990\` |
| Change from v1 | Labels only. Bifolio membership and calibration/evaluation arm assignments are identical to v1 (checked programmatically for all four splits). |
| Input | \`/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl\` |
| Input SHA-256 | \`1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b\` (matches pinned input 01 of the Grey Mass / Boundary studies) |
| Seed | \`20261224\` |

### Governance and holds

- All eight Senior holds remain in force: Study 17, another reconstruction investigation, the successive-line investigation, the separate olchedy census, the wider spacing design, Option A, Experiment 01 and the 25,140-pair design.
- The overlap freeze on \`f75v\`, \`f84r\`, \`f108\` and Quire 20 is preserved. Study #2 scores none of these sites; they are excluded as whole bifolios (§4).
- Physical Boundary stays closed. No retired Section 3 branch is reopened. Senior v9.3 is not modified.
- Study #3's wider-spacing hold is not touched: Study #2 uses recorded transcription spacing only and makes no photographic measurement.

### Procedural preregistration disclosure

This is a **procedural** preregistration, not an outcome-blind one. These manuscript-wide and Q20 results are already known to the drafter and to Kim, and the pass bands were set with that knowledge:

- Q20 within-line swap test: facing characters 71.88%, whole groups 54.94% (4,901 swaps).
- Two-join boundary test, manuscript-wide: ordinary spaces 62.29%, drawing markers 51.78%, same-paragraph line turns 51.07%; Q20 alone 64.72% / 50.08%.
- Study 04 \`ch\`/\`sh\` group-three split: 0/9,999 (variable-length) and 3/9,999 (fixed-length) under the joint criterion.
- Step 4E within-token \`h2\`: 2.239 bits (composite units), panel 2.797–3.152.

No Target 1, 3 or 4 value has been computed on non-Q20 material in this preparation. For Target 2 only, non-Q20 sheet-level rows already published in \`BoundarySheets.csv\` were re-aggregated arithmetically during preparation (non-Q20 ordinary ≈ 61.10%, turns ≈ 51.27%; excluding M-1 ≈ 60.93% / 51.08%). That re-aggregation is disclosed as prior exposure. Protection against this exposure rests on the frozen whole-bifolio split, the fixed bands, and Voynich Checker's independent verification.

---

## 1. Hypothesis and falsification criterion

**Hypothesis H2-joint.** At least one single mechanism family — (F1) abbreviated or variably spelled medieval prose, (F2) message-free local scribal copying or Cardan-grille/table generation, (F3) positional slot grammar or notation, or (F4) verbose/positional cipher — can, **under one frozen parameter set and without per-target retuning**, simultaneously reproduce all four surviving Voynich constraints on non-Q20 quires:

1. the low whole-pair floor and the facing-character advantage (Target 1);
2. the two-join boundary drop from ordinary spaces to line turns (Target 2);
3. the Study 04 \`ch\`/\`sh\` group-three split (Target 3);
4. low \`h2\` together with narrow word-length spread (Target 4).

**Falsification criterion.** If no tested family reaches JOINT PASS (§9) on the primary Currier B stratum under the frozen bands, H2-joint is not supported for the tested parameterizations. A family scoring 0–1 of 4 is retired **in that parameterization**; 2–3 of 4 is PARTIAL and the breaking target is logged. Per \`AGENTS.md\`, a family closed for inadequate power is marked "closed for now".

**Phase A exit ramp** (§6) can end the study before Phase B if the primary non-Q20 Currier B evaluation material itself fails Target 1. An underpowered Target 3 does not abort the study (§6).

---

## 2. AGENTS.md three-part gate — compliance map

| Condition (verbatim requirement) | Where met |
|---|---|
| 1. Fix the observable unit, eligibility criteria, spacing, spelling and matching tolerances before inspecting outcomes. Do not widen them after seeing results. | §3 units and normalization, §4 eligibility, §7 formulas and tolerances. No band, tolerance or eligibility rule may change after any score is seen. |
| 2. Reserve whole sheets unused for tuning and stratify by hand, section and Currier A/B. Record prior exposure, freeze and hash the definitions and split before scoring. If independent material is insufficient, report that limitation and stop. | §5 frozen split (whole bifolios); strata by Currier A/B, \`lfd_hand\`, illustration code; calibration arm reserved for training; prior exposure disclosed above; limitations in §5.4. |
| 3. Define pass, fail, mixed and split-arm outcomes and a stopping rule in advance. Retire the tested hypothesis on a null under the agreed rule. If power is inadequate, mark it closed for now and record the limitation. | §6 exit ramp, §9 verdicts, §10 stopping rules. |

Registration requirements: exact hypothesis and falsification (§1), sample/exclusion/metric/multiple-testing rules (§4, §5, §7, §8), named non-Voynich comparators (§11).

---

## 3. Observable units, transcriptions and normalization

- **Primary transcription:** ZL (Step 4A v0.6 line records derived from ZL3b-n; raw ZL3b-n at \`/workspace/rb/ZL3b-n.txt\`, SHA-256 \`bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc\`).
- **Sensitivity transcriptions:**
  - IT2a (Takahashi): \`/workspace/rb/IT2a-n.txt\`, SHA-256 \`7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5\`.
  - RF1b: repo \`GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/RF1b.txt\`, SHA-256 \`81c331b7d8e76761e27d350c3b37ccfbe192848e6c8a227bcb5d40fb29259b17\` (box copy \`/workspace/voynich-study2-prep/RF1b.txt\`). **RF1b in this archive is in the STA1 alphabet, not EVA** (header \`#=IVTFF STA1 2.0\`). RF sensitivity therefore uses the Grey Mass \`critical/challenge.py\` reading reconstruction (RF expanded / RF reduced), compared within its own encoding only; character-level Target 4 values on RF are reported in that encoding and never compared numerically with EVA bands.
  - IT/RF readings are mapped onto the Step 4A retained-line roster; a line is kept only if every group is alphanumeric.
- **Uncertain spaces (\`,\`):** Step 4A joins commas (Grey Mass / \`Boundaries.md\` convention). Primary = Step 4A as published. One sensitivity run treats every raw ZL \`,\` as a word space.
- **Token:** a transcribed group between recorded spaces. **Line:** a retained locus. **Paragraph:** Step 4A \`page_id\` + \`paragraph_index\`. **Sheet:** \`physical_bifolio\`.
- **Character for Target 4:** raw single EVA character (primary); Step 4B composite units only as a secondary report.
- **Comparator normalization (locked, deterministic), applied to every Latin-script comparator before tokenization:**
  1. Unicode NFKD decomposition, then delete all combining marks (category Mn). This maps ä→a, ö→o, ü→u, é→e, etc.
  2. \`ß\`→\`ss\`, \`æ\`/\`Æ\`→\`ae\`, \`œ\`/\`Œ\`→\`oe\`, \`ð\`/\`Ð\`→\`d\`, \`þ\`/\`Þ\`→\`th\`, \`ø\`/\`Ø\`→\`o\`.
  3. Lowercase; keep runs of \`a\`–\`z\` as tokens; drop Project Gutenberg headers/footers as in Grey Mass \`Replay.md\`.
  4. No \`w\`/\`j\`/\`k\` replacement for prose comparators (that replacement is part of Naibbe's own input cleaning only, §11.2).
  This keeps Latin-script comparator alphabets within the \`V ∈ [20, 30]\` clause of Target 4 without special cases; the observed V is reported for every corpus.

---

## 4. Sample and exclusions (metadata only)

**Eligible lines:** running paragraph text, IVTFF loci whose \`locus_type\` begins with \`P\`. All 3,986 Step 4A v0.6 lines are P0/P1/Pc/Pr, so standalone labels and non-paragraph loci are already absent. Single-token lines are dropped (5 in the input: \`f8v.11\`, \`f27r.13\`, \`f37v.13\`, \`f99v.43\`, \`f114r.3\`).

**Hard exclusions, whole physical bifolios:**

| Exclusion | Bifolio(s) | Pages | Reason |
|---|---|---|---|
| Quire 20 | T-1 … T-6 | f103r–f108v, f111r–f116r | discovery quire of Target 1; frozen |
| Sheet M-1 | M-1 | f75r, f75v, f84r, f84v | frozen f75v/f84r; Study 04 junction f84v.14 |
| f8v bifolio | A-1 | f1r, f1v, f8r, f8v | Study 15 X08–X10 site f8v.16 |

**Unlabelled Currier:** I-1 and J-1 (Currier unlabelled, hand 4) are documented and placed in no pool. H-2 is Currier A on f58r/f58v with 6 unlabelled lines on f65v; it stays whole in Currier A and the f65v lines are flagged.

---

## 5. Frozen pools and 50/50 calibration vs evaluation split

### 5.1 Pools (Kim's decision, 24 December 2026)

- **Primary Currier B pool = 13 bifolios**, including non-focal Quire M M-2…M-5 (f76r–f83v): D-2, E-1, E-2, F-1, F-3, G-2, H-1, M-2, M-3, M-4, M-5, N-1, Q-2. Still strictly excludes all of Q20, all of M-1 (f75, f84) and all of A-1 (f1, f8).
- **Strict-holdout sensitivity stratum = 9 bifolios**, Currier B without any Quire M: D-2, E-1, E-2, F-1, F-3, G-2, H-1, N-1, Q-2.
- **Secondary pool = Currier A**, 27 bifolios.
- **Disclosure (Voynich Checker's note):** M-2…M-5 contribute 4,999 of the 9,762 tokens in the 13-bifolio primary pool (about half) and are adjacent to the mined sheet M-1. Reporting both the 13-bifolio primary pool and the 9-bifolio strict-holdout stratum gives full transparency. The strict-holdout stratum never overrides the primary verdict.

### 5.2 Split rule

Whole bifolios only. Within each pool, bifolios are grouped into strata \`lfd_hand × majority-token illustration_code\`. Strata are processed in sorted order; members are sorted by bifolio code and shuffled with \`random.Random(20261224)\`; arms alternate. The extra bifolio of an odd stratum goes to the arm with fewer bifolios so far (tie → calibration).

- **Calibration bifolios:** comparator and generator parameter fitting, layout templates (line- and paragraph-length distributions), and the Target 1 and Target 2 transition tables (§7.1, §7.2).
- **Evaluation bifolios:** all Phase A empirical targets and all Phase B scoring, except the full-pool descriptive scoring of zero-shot comparators (§5.5).

### 5.3 Counts per group (eligible lines, after dropping single-token lines)

| Group | Bifolios | Lines | Tokens | Paragraphs |
|---|---:|---:|---:|---:|
| Excluded: Quire 20 (T-1…T-6) | 6 | 1,083 | 10,092 | 285 |
| Excluded: M-1 | 1 | 155 | 1,292 | 17 |
| Excluded: A-1 (f8v bifolio) | 1 | 68 | 532 | 11 |
| Unlabelled (I-1, J-1) | 2 | 43 | 352 | 8 |
| **Currier B primary (incl. non-focal Quire M)** | **13** | **1,150** | **9,762** | **161** |
| of which non-focal Quire M (M-2…M-5) | 4 | 610 | 4,999 | 69 |
| Currier B strict-holdout sensitivity (no Quire M) | 9 | 540 | 4,763 | 92 |
| Currier A secondary | 27 | 1,482 | 10,017 | 225 |

### 5.4 Split assignment

| Pool | Calibration | Evaluation |
|---|---|---|
| **Currier B primary (13)** | D-2, F-3, G-2, H-1, M-3, M-5, Q-2 — 7 bifolios, 582 lines, 4,859 tokens, 92 paragraphs | E-1, E-2, F-1, M-2, M-4, N-1 — 6 bifolios, 568 lines, **4,903 tokens**, 69 paragraphs |
| Currier B strict-holdout sensitivity (9) | D-2, E-1, G-2, H-1, Q-2 — 5 bifolios, 257 lines, 2,094 tokens, 44 paragraphs | E-2, F-1, F-3, N-1 — 4 bifolios, 283 lines, **2,669 tokens**, 48 paragraphs |
| Currier A secondary (27) | A-2, A-3, A-4, B-1, B-2, B-4, D-1, D-4, E-4, F-2, H-2, O-1, O-2, Q-1 — 14 bifolios, 773 lines, 5,196 tokens | B-3, C-1, C-2, C-3, C-4, D-3, E-3, F-4, G-1, G-3, G-4, S-1, S-2 — 13 bifolios, 709 lines, 4,821 tokens |

**Limitations recorded under Condition 2:**
- The strict-holdout sensitivity evaluation arm has only 4 bifolios (E-2, F-3: hand 2 herbal; F-1: hand 5 herbal; N-1: hand 2, mostly illustration code T). Its intervals will be wide, and Target 3 may fall below its size floor there; that is reported as UNDERPOWERED for that stratum only.
- The primary Currier B evaluation arm has 6 bifolios, two of them non-focal Quire M (M-2, M-4).
- No arm is enlarged, no split is redrawn, and Currier A is never substituted for Currier B.

### 5.5 Zero-shot comparators on the full primary pool

Zero-shot non-Voynich comparators — F1 prose (including perturbed CREMMA) and F4 Naibbe, which are not fitted to any Voynich bifolio — are scored **also on the full 13-bifolio primary Currier B pool** (all 13 bifolios), alongside the 6-bifolio evaluation arm. For this full-pool scoring, the Target 1 and Target 2 transition tables are still trained only on the 7 calibration bifolios. Because calibration bifolios then appear both in training and in the scored text, the full-pool figures are **descriptive**; the verdict (§9) uses the evaluation arm only. Fitted comparators (F2, F3, sanity baselines) are scored on evaluation arms only.

---

## 6. Phase A — out-of-sample empirical confirmation and exit ramp

Phase A scores the four targets on **Voynich evaluation bifolios only**, separately for the primary Currier B pool, the strict-holdout Currier B stratum and Currier A, with ZL primary and IT/RF/comma sensitivity.

**Uncertainty:** bifolio-clustered bootstrap, 10,000 replicates, resampling evaluation bifolios with replacement, fixed seed \`20261224\`; 95% percentile intervals. Transition tables (Targets 1–2, trained on the calibration arm) and network construction are held fixed inside the bootstrap; this omits training uncertainty and is disclosed.

**Exit ramp (fixed in advance).** Stop before Phase B and report the anomaly as Q20/M-1-specific (or stratum-specific), without changing any band, if on the **primary Currier B evaluation arm (6 bifolios)**:

- **Target 1:** the whole-pair swap score is **≥ 65%**, or is **≥ the facing-character score** on the same swaps.

**Target 3 is decoupled from the abort.** If Target 3 on an arm is below the size floor (§7.3), finds no eligible junction, or fails the \`ch\`/\`sh\` criterion:
- If below the floor (≥ 30 passages in the largest component and ≥ 10 in the smaller piece): log Target 3 as **UNDERPOWERED**, "closed for now" on that arm.
- If above the floor but the \`ch\`/\`sh\` joint criterion fails: log it as a Target 3 anomaly for that arm.
- In both cases proceed to Phase B on Targets 1, 2 and 4. Target 3 is still tested on every arm that clears the ≥ 30 / ≥ 10 floor, including the Currier A evaluation arm (13 bifolios) and the primary Currier B evaluation arm (6 bifolios), and descriptively on the full 13-bifolio Currier B pool.
- A JOINT PASS then requires all targets that were powered; if Target 3 is UNDERPOWERED on the primary arm, the best attainable verdict on that arm is reported as "JOINT PASS on powered targets; Target 3 closed for now", never as an unqualified JOINT PASS.

If Currier A diverges from Currier B on the Target 1 exit-ramp condition, report the split arm explicitly (§9) and continue only on the arm that passed, labelled as such.

Also in Phase A: apply the frozen unsupervised best-digraph search (§7.3) to non-Q20 Voynich. If it does not recover \`ch\`/\`sh\` as the separating digraph, log that cleanly; Target 3 for comparators is then reported as "marker rule not recovered", not re-tuned.

---

## 7. Phase B — four-target joint benchmark: frozen formulas and pass bands

**Comparator corpora:** for each comparator or generator, **K = 20** corpora, each laid out on the relevant stratum's line-length and paragraph-length sequences (token counts per line; lines per paragraph), with bifolio labels imposed in the same proportions as that stratum. Seeds: \`20261224 + k\` for k = 0…19. A comparator passes a target if the **median** of its K values meets every clause of that target's band; the 2.5th–97.5th percentiles across K are reported.

**Comparator arms:** each comparator corpus is split into an imposed calibration part and evaluation part matching the Voynich arm sizes of the stratum being compared. Transition tables are trained on the comparator's imposed calibration part.

### 7.1 Target 1 — whole-pair floor and reversal gap

Source formula: \`GREY_MASS_INVESTIGATION_v9.0/panel/edges.py\` (SHA-256 \`455f5a26f859a89dbca5c345336f598d5bf4a9bdf68fa79ae70a56a33a45ba9e\`).

- Within each retained line, hold both end groups fixed. Enumerate every pair of distinct interior groups of equal character length and swap them.
- Score each order by the product, over the changed adjacent transitions (3 or 4), of \`1 + training count\`.
- **Training (changed from v1):** transition tables are trained on the **calibration arm** of the same pool, for Voynich and for each comparator's matched-size imposed calibration part. Evaluation bifolios are strictly out-of-sample, training size is held constant, and the small-N leave-one-bifolio-out sparsity of v1 is avoided. This differs from the original Grey Mass leave-one-sheet-out training and is disclosed.
- Facing-character rule: key = (last character of the left group, first character of the right group). Whole-pair rule: key = (left group, right group).
- Win if recorded > swapped, loss if recorded < swapped, tie = half. Score = (wins + ½·ties) / swaps.
- Comparator tokens keep their own spelling; lengths are counted in the comparator's own normalized characters.

Let \`W_V\`, \`F_V\` be the empirical Voynich whole-pair and facing-character scores on the same evaluation arm (Phase A). A comparator passes Target 1 iff all hold:

1. |W_C − W_V| ≤ 3.0 pp;
2. |F_C − F_V| ≤ 4.0 pp;
3. F_C − W_C ≥ +10.0 pp.

### 7.2 Target 2 — two-join boundary drop

Source formula: \`BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/boundaries.py\` (SHA-256 \`31497df29b5ca36d146045226b8cbe85923e599734165d3a1d6a6728299aaec9\`).

- Ordinary joins: within-line joins without a Step 4A drawing marker. Turns: consecutive raw loci on the same page in the same paragraph (loci that skip a locus excluded). Drawing-marker joins are reported but not part of the pass band.
- Pair two joins of the same kind from the same paragraph on the same page, on disjoint lines. Hold the two endings and two beginnings fixed; compare the recorded assignment with the crossed one.
- **Training (changed from v1):** final-to-initial character-pair counts at ordinary spaces on the **calibration arm** of the same pool, +1 per cell, for Voynich and for each comparator's imposed calibration part. \`Boundaries.md\` trained on all other bifolios; the change is disclosed.
- P = count(ab)·count(cd), Q = count(ad)·count(cb). Win / loss / half for tie.
- Each join is weighted by the reciprocal of its partner count; score = 50 + 50·(weighted wins − losses)/weight.

Let \`O_V\`, \`T_V\` be empirical ordinary and turn scores, \`D_V = O_V − T_V\`. A comparator passes Target 2 iff all hold:

1. |O_C − O_V| ≤ 3.0 pp;
2. |T_C − T_V| ≤ 3.0 pp;
3. O_C − T_C ≥ +6.0 pp;
4. |(O_C − T_C) − D_V| ≤ 3.0 pp.

Comparator layout: line and paragraph breaks follow the imposed layout. Comparators without drawings have no marked joins.

### 7.3 Target 3 — Study 04 \`ch\`/\`sh\` split, strict joint criterion

Source: \`SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_04/README.md\` (and Passage Networks 02).

- Passages: four-group windows inside eligible prose lines. Direct link: disjoint positions, ≤ 2 character edits per aligned group, ≤ 4 edits overall. Gradual routes as in Passage Networks 03.
- **Strict joint criterion (locked):** the joint criterion quoted in \`AGENTS.md\` (0/9,999 variable-length and 3/9,999 fixed-length reconstructions in Study 04). The split-alone counts in \`Scientific_View_v9.3.json\` (2 and 11) are not used.
- **Network scope:** Target 3 uses the evaluation arm of each pool. The full 13-bifolio primary Currier B pool is also reported descriptively.

**Absolute size floor (new):** the largest connected component must contain **≥ 30 passages**, and the smaller split piece must contain **≥ 10 passages**, in addition to the scaled minimum \`ceil(59/198 × N)\`, where N is the largest-component size. If either floor fails, Target 3 is **UNDERPOWERED** on that arm ("closed for now") and does not abort the study (§6).

**Frozen unsupervised best-digraph search** (applied identically to Voynich, comparators and every null reconstruction):
1. Tokenize as the corpus's own word tokens, normalized per §3.
2. Candidate markers: every character digraph occurring in group three of any four-group window.
3. Candidate junctions: every passage whose removal leaves exactly two pieces of the largest component.
4. For each candidate junction and digraph, test whether one piece carries the digraph in group three in every passage and the other in none.
5. Select the clean split with the largest smaller piece; ties → junction whose passage comes first in reading order, then digraph in lexicographic order.
6. No manual choice or substitution list.

**Observed statistic:** S = size of the smaller piece of the selected split, if the selected split also meets the joint size thresholds (≥ 198-equivalent scaled component, ≥ 325-equivalent links, ≥ 341-equivalent routes, each scaled by N/198 and rounded up); otherwise S = 0.

**Null and p-value (changed from v1; removes the winner's-curse bias):**
- **1,999** variable-length and **1,999** fixed-length adjacent-pair-preserving reconstructions per arm/corpus, seeds derived from \`20261224\`.
- **The exact same unsupervised best-digraph search is run inside every reconstruction**, so the null is subject to the same selection as the observed data.
- p = (1 + number of reconstructions with S_null ≥ S_obs) / (1 + 1,999), reported exactly for both null types.
- Target 3 **shows** the split on an arm iff the size floors are met, the selected split is clean, and **p ≤ 0.005** for both the variable-length and the fixed-length null.

**Voynich check:** on Voynich, the selected digraph must be \`ch\` or \`sh\` with the group-three split; otherwise log "marker rule not recovered" (§6).

**Comparators pass Target 3** iff they show the split under their own selected digraph by the same rule.

### 7.4 Target 4 — low \`h2\` and word-length spread

- **Primary tokenization:** raw single characters; comparators after §3 normalization.
- **Alphabet size V:** distinct raw characters.
- **h2 within-word (primary):** plug-in conditional entropy H(next | current) over character pairs inside tokens only, log₂: h2 = H(pairs) − H(first members).
- **h2 with-space (reported):** same, with one space symbol between tokens and at line ends, as in \`vcc.py\` \`W1_h2_with_boundaries\`.
- **Secondary:** Step 4B composite-unit within-token h2, for continuity with v9.3 Step 4E (2.239 bits manuscript-wide).
- **Word-length SD:** sample standard deviation of token length in raw characters, divisor n − 1.
- **TTR:** types / tokens on the first N tokens in reading order, N = min(token count of the evaluation arm, token count of the comparator corpus).

Let subscript V be the empirical Voynich value on the evaluation arm. A comparator passes Target 4 iff all hold:

1. |h2_C − h2_V| ≤ 0.15 bits (within-word, raw characters) **and** V_C ∈ [20, 30];
2. |SD_C − SD_V| ≤ 0.20 characters;
3. |TTR_C − TTR_V| / TTR_V ≤ 0.25.

---

## 8. Sensitivity and multiple testing

- **Transcriptions:** ZL primary. IT2a and RF1b sensitivity only (RF in its STA encoding, §3). A JOINT PASS must hold on ZL; sensitivity cannot rescue a ZL failure.
- **Comma sensitivity:** one run treating raw ZL \`,\` as spaces.
- **Strata:** primary Currier B (13), strict-holdout Currier B sensitivity (9), and Currier A (27) are always reported separately, with \`lfd_hand\` and illustration-code breakdowns where bifolio counts allow. Sensitivity strata never override the primary verdict.
- **Multiple testing:** the targets are conjunctive, so no multiplicity correction applies to JOINT PASS. Every family is reported without selecting the best; no family is added after results are seen. Bootstrap intervals describe bifolio composition.
- **Parameter caps:**
  - Prose and cipher models: ≤ 5 global scalar parameters, fixed on calibration bifolios only, identical for all four targets.
  - Local-copying and slot generators: every rule listed and total free parameters disclosed before scoring; one frozen parameter set per generator for all four targets.
  - No full word-transition matrix fitted on evaluation sheets.
  - Any per-target retuning disqualifies a JOINT PASS.

---

## 9. Verdicts

For each family, on each stratum separately; verdicts use evaluation arms.

| Verdict | Rule |
|---|---|
| **JOINT PASS** | All 4 targets pass simultaneously under one frozen parameter set. If Target 3 is UNDERPOWERED, see §6: no unqualified JOINT PASS. |
| **PARTIAL** | 2–3 targets pass; breaking target(s) logged. |
| **FAIL** | 0–1 targets pass; family retired in that parameterization. |
| **MIXED / SPLIT-ARM** | Primary Currier B and Currier A give different verdicts. Reported explicitly; arms never pooled to rescue a failure. |
| **UNDERPOWERED** | A target cannot be supported on a stratum (§5.4, §7.3). Marked "closed for now" with the limitation recorded. |

---

## 10. Stopping rules

1. Stop before any scoring if Kim has not approved this preregistration, if the split hash does not match, or if the §11.4 addendum is not frozen.
2. Phase A exit ramp (§6) stops the study before Phase B only on Target 1 failure on the primary Currier B evaluation arm.
3. If independent evaluation material is insufficient for a stratum or target, report the limitation and mark it "closed for now" (Condition 2); other targets continue.
4. After Phase B, verdicts are final for the tested parameterizations. No band, tolerance, exclusion or split changes after results are seen.

---

## 11. Mandatory comparators and generator families

### 11.1 Pinned inputs (SHA-256)

| Family | Comparator | Path | SHA-256 |
|---|---|---|---|
| F1 | CREMMA Medieval Latin (abbreviated) | \`/workspace/voynich_cal4/controls_data/CREMMA-Medieval-LAT_292525969ad98380b398e6606a9c2a36d51913ae.zip\` | \`4ddc8c18449af77b589388f31081f2d770b00ec2cb7d14dec3132c1a4f7879c5\` |
| F1 | *The Forme of Cury* | \`/workspace/voynich_cal4/controls_data/pg8102.txt\` | \`87d1a2819214526a7410c8b864f39a217e9bf93816a26736e01e8df25447c7eb\` |
| F1 | *Le Viandier* | \`/workspace/voynich_cal4/controls_data/pg26567.txt\` | \`a4d7ee13a38b0c17118e04ba8277baa77ff0b80530b36626f998ad5be88b67df\` |
| F1 | *Kalevala* | \`/workspace/voynich_cal4/controls_data/pg7000.txt\` | \`23e57fdc123b738f49e31a68ceef2b74b77a83baa0359ffd820f682905283631\` |
| F1 | *Faust* | \`/workspace/voynich_cal4/controls_data/pg2229.txt\` | \`fed2a58edd6910ee96d27ada614d34bcc41f03750d86541c41246bb74c564ff7\` |
| F1 | CREMMA + fixed uncalibrated scribal perturbation | derived; script in §11.4 addendum | — |
| F2 | Timm-style local self-copying | frozen outputs and wrapper, §11.2 | see §11.2 |
| F2 | Cardan-grille / Rugg-style syllable-table generator | §11.4 addendum | — |
| F3 | 4–6 slot positional grammar with line-level state reset | \`/workspace/voynich_cal4/controls_data/reproduce_voynich_step4d_v0.9.py\` | \`cd0c72b88e9f2bc89f598e99833762576a2133c9ca5ac87d58d2a400b8d68876\` |
| F4 | Naibbe verbose/positional cipher over Latin | §11.3 | see §11.3 |
| Sanity | Character 2-gram / 3-gram Markov; word-bigram Markov; fitted on calibration bifolios only | §11.4 addendum | — |

### 11.2 Timm (F2) — read-only inspection of \`generators.py\`

- \`/workspace/voynich_cal4/cal3/generators.py\` (SHA-256 \`c37a825d515ad8bad12208a20b99060c6df8a6a6e925dd33197cf74d6846d633\`) **does not regenerate** Timm output. \`timm_armB()\` and \`timm_selfcit()\` only read frozen text files. The Timm & Schinner jar is not on the box, and no Java runtime is installed.
- Frozen outputs: \`timm_selfcitation_seed19_generated.txt\` (SHA-256 \`1e954a17b157e83f04ea21353ba877f70084b828b812fab3944347ac2888dc11\`, 1,200 lines) and \`timm_armB_tokenmatched_seed0101…0105.txt\` (SHA-256 \`caf745b8cd81ff6216079c7e59665e5749fc6676a2a409cbb311601e2b2536c3\`, \`39583bfb459f837070341d583633617d19f8522810523063c3f89d5e30a05a6e\`, \`88b1413f9438dbec4592f3001dda7661f4476b0d0385f98d06d982c5b1028af1\`, \`b988761aaa717ea68e295844741419f02cd16603422c05b6f1c811aaae6688e3\`, \`dad3ae4ef0533db74510045ec92e579238ab465414e5cac893ac83fcb3cee2cc\`; 3,545 lines each).
- **K = 20 is therefore not available for Timm as things stand:** only 6 frozen outputs exist. Options, to be fixed in the §11.4 addendum before execution: (a) install the pinned jar (commit a6ede22) and a Java runtime and generate K = 20 fresh seeds, or (b) report Timm on the 6 frozen outputs with K = 6, labelled as reduced.
- **Layout:** the frozen outputs use the generator's own line layout (\`text.min_line_length=15\`, \`max_line_length=55\`, \`lines_per_page=29\`), not our evaluation layout. They must be re-laid onto the stratum layout by token count, without changing token order.
- **Tuning provenance (honest):** the property headers show the shipped-style settings (\`method.morph=slim\`, \`sourceChooser=page\`, suggestion and substitution probabilities). Whether those settings were tuned on Q20 or manuscript-wide cannot be determined from the files on the box; this is recorded as unknown. The outputs contain tokens drawn from Voynich vocabulary (about 69–70% "VMS tokens" in the headers), so they are not independent of the manuscript. Timm results are interpreted with that dependence disclosed.

### 11.3 Naibbe (F4) — read-only inspection of \`/workspace/rb/\`

- **Primary script locked: \`/workspace/rb/naibbe_v2.py\`**, SHA-256 \`8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7\`. It is the more complete version: 78-card deck, cross-bigram collision checks, and a retry fuse (\`MAX_BIGRAM_RETRIES = 10000\`). Settings as shipped: \`RESPACING = 17\`, \`USE_78_CARD_DECK = True\`, \`UNAMBIGUOUS = True\`. The respaced output (3% space removal) is **not** used; the unrespaced ciphertext is primary.
- \`naibbe.py\` (SHA-256 \`3f5e353d2c50f4e6a6b81567ca31cee4f0537a490b6346d054d26661648a6003\`, 52-card deck) is not used.
- **Tables:** \`/workspace/rb/naibbe_tables.csv\`, SHA-256 \`4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec\`.
- **Plaintext locked:** \`/workspace/rb/nathist_book16.txt\` (Pliny, *Natural History* book 16, Latin), SHA-256 \`957909f4982f7ff723dfaaf456678f0a131b844a5c2a8130d8ec75a8740397db\`, the default input of \`naibbe_v2.py\`. Input cleaning is \`naibbe_v2.py\` \`clean_line\` as shipped.
- **Seeds:** neither Naibbe script fixes a seed; K = 20 runs use Python \`random\` seeded with \`20261224 + k\`, set by the wrapper in the §11.4 addendum.
- **Tuning provenance (honest):** the tables and parameters are Greshko's published design, built to mimic Voynich statistics in general. Nothing on the box shows whether they were tuned specifically on Q20 or on the manuscript as a whole; recorded as "published design, Q20-specific tuning unknown".

### 11.4 CREMMA perturbation and addendum before execution

**CREMMA + fixed uncalibrated scribal perturbation (locked parameters, not tuned to any target):**
- Space operations: each inter-token space is changed independently with probability p_space, drawn once per corpus uniformly from [0.10, 0.25] with the corpus seed; half of the changed spaces (rounded) are deletions (merge with next token) and half are insertions inside a token of length ≥ 4 at a uniformly chosen interior position (split), chosen so merges and splits are balanced.
- Orthographic variant mapping: a fixed map applied to whole tokens with probability 0.15 per token occurrence: \`ch\`↔\`sh\`, \`k\`↔\`t\`, \`o\`↔\`a\`, \`e\`↔\`ee\`, \`i\`↔\`ii\`, \`d\`↔\`l\`; one applicable rule chosen uniformly per affected token.
- Seeds \`20261224 + k\`.

**Addendum:** the CREMMA perturbation script, the Cardan/Rugg generator, the Markov baselines, the Naibbe seeding wrapper, and the Timm decision (§11.2) will be written and SHA-256-hashed into an addendum to this preregistration **before execution**. No scoring may start before that addendum is frozen and approved.

---

## 12. Reporting

Report, per stratum and transcription: Phase A empirical values with bifolio-clustered 95% CIs; Phase B median and 2.5–97.5% range across K for each comparator and target; Target 3 exact p-values for both nulls; pass/fail per clause; verdict; deviations log. Voynich Checker independently reruns from the frozen files and hashes.

## 13. Open items before sign-off

1. §11.4 addendum: missing scripts and hashes; Timm K = 20 vs K = 6 decision.
2. Timm and Naibbe tuning provenance recorded as unknown (§11.2, §11.3).
3. RF1b sensitivity is in the STA alphabet; confirm the Grey Mass reconstruction is the intended RF route.

---

*Split SHA-256: \`7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4\`*
