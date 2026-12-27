# Hands study results · locked line-bound measures by section within a hand

**Completed 25 December 2026.** Verdict: **UNANSWERED (closed for now).** Hand 1 UNANSWERED. Hand 2 UNANSWERED. Voynich Checker confirmed the verdict.

This folder files the code addendum and the single locked scoring run. The preregistration files already on `main` from PR #15 are unchanged.

## Frozen question

**Do the locked line-bound measures change with section when the scribal hand is held fixed?**

The study compares Hand 1 herbal vs pharmaceutical and Hand 2 herbal vs biological. Primary measures are M1 (facing advantage) and M2 (boundary drop). h2 and word-length SD are secondary and cannot by themselves give YES.

## Authorization and run times

Kim Svedberg authorized the single locked run at 11:41 Oslo on 25 December 2026. The run started at 11:41:51 Oslo (`run_start.txt`: `2026-12-25 11:41:51 CET`) and wrote its output at 13:38 Oslo. The integrity ramp reproduced Study #2's published values exactly.

Governing records:

- [Preregistration v3](STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md) · SHA-256 `a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2`
- [Addendum v2](addendum/STUDY_HANDS_ADDENDUM_v2_2026-12-25.md) · SHA-256 `cfcb3690feff59b56e71bef9d23fca2f759dec78a166a2e0448330d53551ac7e`
- [SHA256SUMS_addendum_v2](addendum/SHA256SUMS_addendum_v2) · SHA-256 `2cd5130dcb27781c0bdbdaa197ed607b4cf15fca30cc7439dd51bc5c15bd224d`
- [Score results](run_2026-12-25/hands_score_results.json) · SHA-256 `63faad0ebd8f3508a7d59a8f3faf2de0e4dc93284c1c125299b54fdebceeedb8`
- [Results summary v2](run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_v2_2026-12-25.md) · SHA-256 `b93324b665a0213e1349cc38e03d05cb71a41089ca966b9cdfb99aa1d560c815`
- [SHA256SUMS_run](run_2026-12-25/SHA256SUMS_run) · SHA-256 `20e9d183febc318714f4469ba6120554fce9d99fc78cfa7c6d453d5fa38c799d`

The numbers below were checked against `hands_score_results.json` and summary v2. Where a rounded figure is given, the JSON value is the source.

## Verdict

Overall: **UNANSWERED** (`"closed for now"`). Hand 1: **UNANSWERED**. Hand 2: **UNANSWERED**. The driver reports `consistent: true`. The direct §0.1 cross-check also gives UNANSWERED.

No primary test is a meaningful section change. None of the four primary-scheme 95% intervals for Δ lies inside its equivalence threshold. The baseline-presence ramp fires in at least one cell of each hand, which independently blocks NO.

## Hand 2 · herbal vs biological

Same-hand (primary) scheme:

- M1 Δ +8.91 pp, 95% CI [5.15, 11.97]
- M2 Δ +9.69 pp, 95% CI [4.56, 14.43]
- both raw p 2/126 (0.015873015873015872)
- both Holm 0.0635 (0.06349206349206349)
- neither unique most extreme

This is a visible, consistent difference that is not significant at the preregistered bar. Hand 2 could only reach NO or UNANSWERED by design, unless its observed labelling was the single most extreme of the 126.

## Hand 1 · herbal vs pharmaceutical

No meaningful change and no equivalence, with wide confidence intervals. The pharmaceutical cell has only 3 bifolios.

Same-hand (primary) scheme:

- M1 Δ +2.23 pp, 95% CI [−1.81, +7.03], Holm 0.9508
- M2 Δ −4.17 pp, 95% CI [−14.95, +7.35], Holm 0.9508

## Secondary measures

Hand 2 h2 Δ −0.271 bits (JSON −0.2714099598875106), Holm 0.0317, unique most extreme of the 126. This is secondary only and cannot give YES.

## Baseline-presence ramp

Under same-hand training the ramp fired in 3 of 4 cells. Only Hand 2 biological is clearly above the cut-offs (M1 16.80 pp, M2 17.27 pp). This is descriptive, not a test, and depends on the training scheme.

## Was the question answered?

No. A decisive answer would need more bifolios than the manuscript supplies. Hand 1 pharmaceutical has 3 bifolios. Hand 2 biological has 4.

## Lesson for future runs

Record code hashes in the run manifest.

## Summary versions

Summary v2 corrects three transcription slips found by the Checker. v1 is kept unchanged beside it.

- [Results summary v2](run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_v2_2026-12-25.md)
- [Results summary v1](run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_2026-12-25.md) · SHA-256 `ec1afc8f18981d65ed5f5e44e0b211cb6cfff68365feb3e72d8927a8d5a16a91`

## Checksums

Inside `addendum/`, `sha256sum -c SHA256SUMS_addendum_v2` gives 26 OK.

Inside `run_2026-12-25/`, `sha256sum -c SHA256SUMS_run` gives 4 OK.

`SHA256SUMS_addendum_v1` shows 2 FAILED for `hands_driver.py` and `hands_toy_tests.py`, which were edited in place. The v1 copies are in `_superseded/`:

- [`hands_driver_v1_before_hand2_unique_extreme_and_A8_fix.py`](addendum/_superseded/hands_driver_v1_before_hand2_unique_extreme_and_A8_fix.py) · SHA-256 `04f6e61be5364e0498c70a884ef2538073e3dc5234622cd0a45355cc8ef50957`
- [`hands_toy_tests_v1_before_hand2_and_A8_tests.py`](addendum/_superseded/hands_toy_tests_v1_before_hand2_and_A8_tests.py) · SHA-256 `7b4a633d22270323ec9980557959581fb515d2e1080219b9778f78a812262e8b`

## What is filed here

Filed: the full `addendum/` tree, including `_superseded/` and `scripts_v4_1/`, and the full `run_2026-12-25/` tree. No `__pycache__` was present. Existing preregistration files were not overwritten.

This filing does not change `new_test_authorized`, Senior v9.3, Studies #1–#4, Junior, PR #7, `_support`, or the overlap freeze.

## Related records

- [Hands study README](README.md)
- [Addendum v1](addendum/STUDY_HANDS_ADDENDUM_v1_2026-12-25.md)
- [Addendum v2](addendum/STUDY_HANDS_ADDENDUM_v2_2026-12-25.md)
- [Work-order registration](../README.md)
