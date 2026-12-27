# Checker verification of "Voynich Manuscript Research: What We Actually Know" v1.0 (26 Dec 2026)

Draft checked: `/workspace/voynich/knowledge_summary_2026-12-26/VOYNICH_WHAT_WE_KNOW_v1.0_2026-12-26.md` (sha256 77642655…8d82). Script: `exploratory_check.py` (e75babc4…a3f2).
Sources: GitHub `Svedkim/Voynich-Research` main (read-only). Cited files were read from the local snapshot `/workspace/voynich-scribe-check/repo/`, and the blob SHAs of the key files match main: Grey Mass README 360e0e92fd, BGT-1 v0.3 closeout 3d8c760fba, PN13 README 1c15d8ad0a, Study #2 results summary ff03fa83a2, hands summary v2 2ee8a145e9, hands prereg v3 9ce8994964. Hands files are also in `/workspace/voynich-hands-study/`. Notation Lab reports are in `/workspace/voynich_notation/`.

**Overall: NOT READY for Kim as written.** Most headline numbers are correct. Three framings are wrong or unfair: the Hand 2 "procedural block", the BGT-1 "procedural stop", and the bottom-line claim about "overly rigid statistical gates". The Hand 2 answer "Likely (yes)" also goes beyond the preregistered verdict of UNANSWERED.

## 1. Headline numbers

| # | Claim (draft line) | Verdict | Source / note |
|---|---|---|---|
| 1a | Q20 facing 71.88% vs whole 54.94%, 4,901 swaps (l.29) | CONFIRMED | `SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/README.md`: "Across 4,901 such choices… whole groups… 54.94%… facing… 71.88%". "All 14 unaltered reference texts favoured whole pairs" is also confirmed. |
| 1b | Study #2 69.59% vs 54.76%, CI 53.44–55.50 (l.29) | CONFIRMED, arm not named | `study02/run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md` l.28–30. This is the **primary held-out Currier B evaluation arm** (ZL, 568 lines). 53.44–55.50 is the CI of the **whole-pair** score; the facing CI is 65.16–71.98. Fix: say "primary held-out Currier B arm" and "whole-pair 95% CI 53.44–55.50". |
| 1c | 62.29 / 51.07 / 51.78 (l.33) | CONFIRMED, label OK | `BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/README.md` l.32 and `detail/Boundaries.md` l.17–19. 51.78% is the **drawing-marker** row (752 boundaries), not turns. The draft says "across drawing interruptions", which is correct. |
| 1d | d 1,051/1,088 (270/292); m over r 340/347 (134/140) (l.37) | CONFIRMED | `PASSAGE_LOCAL_PLACEMENT/README.md` l.11. C2 11/29 vs C4 0/42 confirmed (`Scientific_Synthesis_v9.0.md` l.19). |
| 1e | URT-0 8.17× (21.41% vs 2.62%) (l.43) | CONFIRMED | `GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md` l.13: 388/1,812 vs 527/20,100, arm U3. The source adds "supports non-exchangeability of the separator classes, not a true unit ontology". |
| 1f | olchedy 25/25/4 px; 18–27 vs 4–9 px, 9 settings (l.43) | CONFIRMED, selected sites | `PASSAGE_NETWORKS_13/README.md` l.12; `Scientific_Synthesis_v9.3.md` l.13. The 12 instances are on 9 of 29 photographed lines and were picked from transcriptions. The synthesis says "Neither the intended units nor a general rule follows." The draft admits this in §3.5. |
| 1g | 0 of 14 families (l.48) | CONFIRMED, wording incomplete | Study #2 summary l.7–9: **H2-joint NOT SUPPORTED for the tested parameterizations**. 0/14 pass T1, 0/14 pass T2, Naibbe passes T4. **Target 3 UNDERPOWERED** on all arms (0 of 577 comparator analyses powered). The draft never says "tested parameterizations" or that Target 3 was underpowered. Fix: add both. markov_char3 +23.32 pp and −0.15 pp are confirmed (l.302). |
| 1h | Masked prediction +0.00027 nats, CI −0.01240..+0.00820 (l.52) | CONFIRMED, but incomplete | `EXTERNAL_REVIEWS/VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_2026-12-24.md` l.32. The draft omits the **equal-sheet mean −0.00552** (opposite sign) and that it improved on only 8/16 sheets. Fix: add both. |
| 1i | IPR-1 1/76 vs 4/76 (l.52) | CONFIRMED | Memo l.33; `PASSAGE_IPR_1/README.md`. Note: the independence gates failed before scoring, and IPR-1 is recorded as INCONCLUSIVE. |
| 1j | M-1–f108 0/731; 454/999 (l.52) | CONFIRMED | `PASSAGE_M1_F108/README.md` l.22, l.36. |
| 1k | Study 12 "92 … match the adjacent-pair control median of 87.5" (l.52) | CONFIRMED | `Scientific_Synthesis_v9.3.md` l.21. 87.5 is the **control median**, and the draft presents it that way, not as an excess. §3.2 repeats it correctly. |
| 1l | Gregorian: p 0.127 ZL / 0.281 IT; neumes 1.72/1.16 vs null 1.59; 17/43 controls (l.56) | CONFIRMED | `06_VOYNICH_EVIDENCE.md` rows 3–4; `/workspace/voynich_notation/REPORT_2.md`, `REPORT_3.md`. LABEL-EXACT20 0/20, p 1.0 confirmed (memo l.45). |
| 1m | Study #4 CAR-R1D1R: 0/6 Holm, four arms wrong way (l.56) | CONFIRMED | `study04/results_2026-12-24/STUDY_04_RESULTS_SUMMARY_v2_2026-12-24.md` l.7–9: overall **NOT REPRODUCED**. It appears, as required. |
| 1n | §3.1 Cury 75.88%, Accomplisht Cook 71.09% | CONFIRMED | `GREY_MASS_INVESTIGATION_v9.0/panel/Comparisons.md` l.50, l.52. |
| 1o | §3.3 Missing Fourth 307 vs 363 | CONFIRMED | Memo l.47. |
| 1p | Item 10: 1,141 vs 1,034; 620 vs 556 (l.77) | CONFIRMED, caveat | `context/Context.md` l.26–30. After restricting shuffles to 12-row bands the excess shrinks to 1,141 vs 1,103.90 (p = .0026). Worth adding. |
| 1q | Item 12: 205 records (l.85) | CONFIRMED | `GRAPHICAL_RESEARCH/00_NAVIGATION/RESEARCH_STATUS.md` l.43. |
| 1r | Item 14: 14/24, 15/24; Study #3 0 of 138 (l.103) | CONFIRMED | `PHYSICAL_BOUNDARY_INVESTIGATION_v9.0/README.md` l.10; Study #3 native run check "Kept 0 / withheld 138 sides". |
| 1s | l.12: scientific_vote NONE, 398 questions | CONFIRMED | `CURRENT_AUTHORITY_v2.3_2026-12-21.json`. "2,659 files" not checked. |

## 2. Hands study, Hand 2: DISPUTED framing

Draft l.17: "Study Hands' 'UNANSWERED' verdict on Hand 2 … [was a] **procedural block** that hid real signals".
Draft l.66: "**Answer:** **Likely (yes).** | **Confidence:** **Medium.**"
Draft l.69: "**Procedural-block flag:** Study Hands labelled this **UNANSWERED ("closed for now")** solely because multiplying `0.0159 × 4` … gives `0.0635 > 0.05`, making a "YES" mathematically impossible for Hand 2 regardless of the data."

Facts (`study_hands/run_2026-12-25/hands_score_results.json`, summary v2 §4.2, §7; prereg v3 §0.2 l.66, §7.2 l.343–348):
- Same-hand H2 M1 Δ +8.91 pp, CI [+5.15, +11.97]; H2 M2 Δ +9.69 pp, CI [+4.56, +14.43]. Raw p 2/126 = 0.0159 for both; Holm 4 × 0.0159 = 0.0635.
- Neither test is the unique most extreme: 2 of 126 assignments are at least as extreme, under both schemes. So "every Biological bifolio separated from every Herbal bifolio" (l.68) is **not supported**. If the bifolio values separated completely, the observed labelling would be the unique extreme. Fix: delete that clause.
- The limit was **pre-registered and disclosed in advance** (prereg §0.2 "Hand 2 limit, declared in advance"; §7.2 table: Hand 2 can reach significance "Only if the observed labelling is the single most extreme of the 126"). It was reviewed and agreed before scoring. It is a design consequence of having only 9 Hand 2 bifolios (5 vs 4), not a gate imposed after seeing the result.
- Pooled training: H2 M1 Δ +7.59, p 0.0635, Holm 0.254; H2 M2 Δ +7.10, CI [−0.35, +12.86], p 0.0794. Section-excluded: H2 M2 Δ +7.03, CI [−0.20, +12.35], p 0.0635. A YES needed pooled agreement, and the pooled results are weaker.
- Confounds, prereg §4.5, declared in advance: biological pages have circular and radial text; line length, the mix of label-like and paragraph lines, and quire position differ by section. The study can say whether the measures change with section, not whether subject matter causes it.
- Layout evidence in the results: the Hand 2 text-only pages (descriptive only, 2 mixed bifolios) have M1 15.48 and M2 11.93, close to biological (16.80, 17.27) and well above Hand 2 herbal (7.89, 7.58). That argues against circular/radial layout alone as the cause, but it is untested and descriptive.
- The exploratory line-length split does **not** measure the study's M1 or M2. It scores two-join facing-character order on ordinary spaces. The gaps are small: medium lines 62.98% vs 61.00% (+1.98 pp), long lines 62.67% vs 59.04% (+3.63 pp), short lines 61.39% vs 61.48% (none). There is no test, no CI, and the split is post hoc. "So it is not just short-line layout" overstates it. A layout or line-length artefact cannot be excluded.

Proposed fix for l.66–69: "**Answer:** Can't tell (UNANSWERED). | **Confidence:** Low–medium." Evidence: "Hand 2 biological is higher than herbal on both primary measures (Δ +8.91 and +9.69 pp; CIs 5.15–11.97 and 4.56–14.43). Both raw p-values are 2/126 = 0.0159, the smallest two-sided value possible for 5 vs 4 bifolios unless the labelling is the unique extreme, and it was not unique (2 of 126). After the preregistered Holm correction across 4 tests this is 0.0635. The preregistration stated in advance that Hand 2 could effectively reach only NO or UNANSWERED unless its labelling was the unique most extreme. With 9 bifolios the test is underpowered by design. The point estimates are large but not established. Under pooled training the differences are smaller and not significant (Holm 0.254), and layout, line length and quire position differ between sections (§4.5)."
Proposed fix for l.17: replace "procedural blocks that hid real signals or prevented scoring" with "Study Hands' Hand 2 result is UNANSWERED because the test was underpowered by design, a limit declared in advance; BGT-1 v0.3 stopped because two readers could not measure gap widths reliably enough (see §3 below)."

## 3. BGT-1 v0.3 calibration stop: DISPUTED

Draft l.17 "procedural blocks … prevented scoring"; l.85 "**(Procedural-block flag: BGT-1 v0.3 stopped at calibration … missing by 0.03 body heights**"; l.103 "**procedural stop**".
Source: `GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md`. The 95th percentile of absolute disagreement between two independent readers was **0.279901** body heights against a limit of **0.250**; 15 of 180 clear pairs exceeded the limit. The other three criteria passed (180 pairs, 8/8 rows, 82.51% registration). The closeout says: "Their numerical gap measurements exceeded the permitted disagreement."
This is a **measurement-reliability gate**: the readers could not measure the same gap widths consistently enough. That is a substantive failure of the measuring instrument, not mere procedure. "Missing by 0.03" also plays down a 12% overshoot.
Fix: "BGT-1 v0.3 stopped at calibration because two independent readers' gap-width measurements disagreed too much (95th percentile 0.2799 vs the 0.250 body-height limit). The measurement method was not reliable enough to score the candidate and sham photos."

Bottom line l.6, "overly rigid statistical gates that turned real findings into 'NONE' or 'UNANSWERED'": DISPUTED as a general claim. `scientific_vote: "NONE"` is a governance field, not a statistical verdict. The UNANSWERED hands verdict follows rules fixed before scoring.

## 4. exploratory_check.py rerun: CONFIRMED numbers, must be labelled exploratory

I read the script first. It only reads `ZL3b-n.txt` and prints; it writes nothing. I ran a copy in `/workspace/vc12_review/` with `python3 -B`; stderr was empty. Output:
- 4,103 prose lines, 206 folios.
- Certain spaces 60.07% (n = 27,719); uncertain 70.00% (n = 2,462). Currier A 57.03% → 68.67%; Currier B 61.50% → 70.67%. Mid-paragraph line turns 53.55%; paragraph breaks 50.43%.
- Hand 2 by line length: as in §2 above.
- Jaccard: same-paragraph adjacent 3.20% (n = 3,322); across paragraph breaks 1.67% (n = 575); 5 lines apart 2.64% (n = 3,076).

All summary numbers reproduce. Caveats:
- These checks are **exploratory and post hoc**, with no preregistration, no permutation test and no CI. Label every use "exploratory, post hoc, untested".
- The script's two-join facing score is **not** the locked Study #2 / hands measure. Its line-turn value (53.55%) differs from the locked 51.07%, so the two should not be compared directly.
- The training counts include uncertain-space joins as well as certain ones.
- The paragraph-break Jaccard drop could partly reflect line length or position. Not tested.

## 5. Confidence levels and literature

- Item 1 (facing vs whole), **High**: acceptable. It is replicated on held-out bifolios and reverses in all 14 reference texts. But Grey Mass itself shows that variable relabelling can produce the contrast in recipe texts, so the *cause* is not high-confidence. The draft's alternative covers this.
- Item 2 (line-turn collapse), **High**: acceptable as a measurement; replicated in Study #2 (62.13 vs 51.11).
- Item 3 (line-edge letter preferences), **High**: the effect is real, but it is **long known** (Currier 1976, Stolfi). §4 says so in general; item 3 should say "confirms a known line-position effect".
- Item 4 (spaces not uniform), **High**: too strong for the pixel part. The olchedy sites were selected, and URT-0 supports only non-exchangeability of separator classes. Suggest **Medium** for a two-tier spacing reading, or keep High only for "uncertain and certain spaces behave differently in URT-0".
- Item 5 (0 of 14), **High**: acceptable only as "none of the 14 tested parameterizations". Target 3 was underpowered.
- Item 6 (networks don't predict), **High**: acceptable for the tested literal methods.
- Item 7 (chant, labels, CAR), **High**: acceptable as "no positive support".
- Item 8 (Hand 2), "Likely (yes)", Medium: DISPUTED. The preregistered verdict is UNANSWERED. See §2.
- Items 9–10 lean on post hoc exploratory checks. Medium is acceptable only if labelled exploratory.

## 6. Notation Lab firm results

- No Psalm-like repetition (Voynich about 1/12–1/16 of the Psalms; `REPORT.md` l.18): **missing** from the draft. Add it.
- No zodiac cycle (`REPORT.md` Test 3, NULL): **missing**. Add it.
- Gallows-as-clefs likely no (p 0.127 / 0.281): present (item 7).
- No neume model (PLAN_3): present (item 7).
- CAL4 TFR1 not notation-specific (17/43 controls): present (item 7).
- Study #4 CAR NOT REPRODUCED: present (item 7).

## Required corrections (summary)
1. l.6, l.17, l.66–69: remove the "procedural block" framing for Hand 2. Say underpowered by design, declared in advance. Change "Likely (yes)" to "Can't tell (UNANSWERED)". Delete "every Biological bifolio separated…". Do not claim the exploratory line-length split rules out layout.
2. l.17, l.85, l.103: BGT-1 v0.3 is a measurement-reliability (instrument) failure, not a procedural stop. Drop "missing by 0.03".
3. l.48: add "for the tested parameterizations" and "Target 3 underpowered".
4. l.52: add the equal-sheet mean −0.00552 and 8/16 sheets.
5. l.29: name the Study #2 arm (primary held-out Currier B) and say the CI belongs to the whole-pair score.
6. Item 3: say the line-edge preferences are known from earlier scholarship.
7. Item 4: lower the confidence for the spacing-classes reading, or restrict High to the URT-0 separator difference.
8. Label all exploratory_check results exploratory and post hoc.
9. Add the Notation Lab negatives: no Psalm-like repetition, no zodiac cycle.
