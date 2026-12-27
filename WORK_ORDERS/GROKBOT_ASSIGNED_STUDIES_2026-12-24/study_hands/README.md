# Hands study · Completed 25 Dec 2026: UNANSWERED (closed for now)

**Status:** Completed 25 Dec 2026: UNANSWERED (closed for now)

Kim Svedberg signed off preregistration v3 on 25 December 2026 at 11:06 Oslo: "I sign off prereg v3; file it in GitHub and build the code addendum, no scoring yet". Voynich Checker judged v3 **FIT TO LOCK** on 25 December 2026 at 10:59 Oslo. Kim confirmed at 10:53 Oslo that h2 and word-length SD are secondary measures. Kim authorized the single locked scoring run at 11:41 Oslo on 25 December 2026. The run started at 11:41:51 Oslo and wrote its output at 13:38 Oslo.

The frozen question is: **Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?** The study compares Hand 1 herbal vs pharmaceutical and Hand 2 herbal vs biological.

The overall verdict is **UNANSWERED (closed for now)**. Hand 1 is UNANSWERED. Hand 2 is UNANSWERED. Voynich Checker confirmed the verdict. The question was not answered. Results: [RESULTS_README.md](RESULTS_README.md).

## Prior work · 25 December 2026

Currier A/B by Davis hand is already known (Step 3 Cramér's V about 0.97; Davis 2020; Zandbergen 2024). This study tests only the locked line-bound measures by section within a hand.

## Filed records

The source package was copied byte-exact from the bot store, keeping `_superseded/`. Preregistration v3 states that v1 and v2 were kept unchanged in place as well as in `_superseded/`. Those two in-place copies were restored from the byte-identical `_superseded/` files so that `SHA256SUMS_v3` can be checked. `sha256sum -c SHA256SUMS_v3` passes for all 8 entries. Preregistration v3 hashes to `a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2`.

The code addendum and the locked run were copied byte-exact into `addendum/` and `run_2026-12-25/`, keeping `addendum/_superseded/` and `addendum/scripts_v4_1/`. Inside those new folders, `sha256sum -c SHA256SUMS_addendum_v2` gives 26 OK and `sha256sum -c SHA256SUMS_run` gives 4 OK. `SHA256SUMS_addendum_v1` shows 2 FAILED for the driver and toy tests, which were edited in place; the v1 copies are in `_superseded/`.

- [Results README](RESULTS_README.md)
- [Results summary v2](run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_v2_2026-12-25.md)
- [Results summary v1](run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_2026-12-25.md)
- [Score results](run_2026-12-25/hands_score_results.json)
- [Addendum v2](addendum/STUDY_HANDS_ADDENDUM_v2_2026-12-25.md)
- [Addendum v1](addendum/STUDY_HANDS_ADDENDUM_v1_2026-12-25.md)
- [Preregistration v3](STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md) · SHA-256 `a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2`
- [SHA256SUMS_v3](SHA256SUMS_v3)
- [Question draft](QUESTION_DRAFT.md)
- [Data volume](DATA_VOLUME.md)
- [Hand × section volume table](hand_x_section_volume.csv)
- [Preregistration v1, in place](STUDY_HANDS_PREREGISTRATION_v1_2026-12-25.md)
- [Preregistration v2, in place](STUDY_HANDS_PREREGISTRATION_v2_2026-12-25.md)
- [Preregistration v1, superseded copy](_superseded/STUDY_HANDS_PREREGISTRATION_v1_2026-12-25.md)
- [Preregistration v2, superseded copy](_superseded/STUDY_HANDS_PREREGISTRATION_v2_2026-12-25.md)

## What this filing does not do

- It does not change `new_test_authorized`, Senior v9.3, Studies #1–#4, Junior, or the overlap freeze.
- It does not reopen the study. The single locked run is final. The outcome is UNANSWERED (closed for now).

## Related records

- [Grok Bot-assigned studies #2 and #4](../README.md)
- [Adopted freeze and three-part gate](../../../AGENTS.md)
- [Publication procedure](../../../00_AI_NAVIGATION/PUBLICATION.md)
