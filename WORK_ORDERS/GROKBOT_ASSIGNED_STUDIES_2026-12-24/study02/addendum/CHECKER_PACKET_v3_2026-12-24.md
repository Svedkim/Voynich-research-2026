# Voynich Checker review packet — Study #2 addendum v3 (24 December 2026)

Status: DRAFT, awaiting review. **No Study #2 arm has been scored.** Scoring needs Kim's go-ahead after this review.

## Documents
- Addendum v3 (new): `addendum/STUDY_02_ADDENDUM_v3_2026-12-24.md` — `4e3a6980b945bc128c67d09b4378e51b1bbaed8b0be5b752f5d1d0744ead4c9d`
- Addendum v2 (unchanged): `98062def364596bdcc2dbbbb6090aa387968455b81c69b302c06cdb20b95eb7e`
- Prereg v2: `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`; split v2: `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`
- Governing manifest: `addendum/SHA256SUMS_v3` (new). The old `SHA256SUMS` (v2, `efaba6ee…5f76`) fails on 7 files edited in place by the earlier v3 session; expected.

## Code to review: `addendum/scripts_v3/` (new folder; `scripts/` left as the interrupted session left it)
| Script | SHA-256 | vs v2 |
|---|---|---|
| s2_target3_network.py | `cb3019bdf68654595e5c272f303f4709115657d1e5171bc39311a281e1024c25` | changed: class search (amendment 4) |
| s2_score_common.py | `c6cd0ef3cc4e911d9f1977240c33e176dd4d55953b8f96ea721f67fa57730a93` | changed: IT2a/RF1b/STA1 readings |
| s2_target4_entropy.py | `50c8bdceb080eee554539d1f3c459acc93442e22fb8c9552132a7754c7c1a116` | changed: locked FAMILY_TEXT_KIND (perturbed CREMMA = fixed) |
| s2_run_study02.py | `03185579701f2d7e9bc54fd9a95ee9c951da36eb2654f8d06da1458116fc8f21` | changed: readings, locked kind, --nulls lock, §5.5 |
| s2_toy_tests.py | `94bb3f7a53bafb7de220a934901d8361bcf4aae18fbb36af259a67e767f18089` | changed: toy expectations/new checks |
| s2_write_comparator_corpora.py | `1a32c871f9f8ebe04990024ebaf819cf320fbde13ca214f83bf009d9db3adf36` | new |
All other scripts unchanged from v2 (hashes in SHA256SUMS_v3).
v2 backups of the changed scripts are in `scoring_sources/*_v2_backup.py`.

## Please check
1. **Class search = amendment 4.** Classes = singles + unordered pairs; membership = OR; selection and tie-breaks as prereg 7.3; same search inside every null (it sits in `analyze()`).
2. **PN04 result.** Classes search selects `ch+sh`, junction f84v.14:5-8, pieces 59/138, S 59; single-digraph diagnostic `dc` 1/196; network 198/325/341. Rerun 21:59–22:04 identical to the 19:30 output. **Tie:** `{hd, he}` also gives 59 at the same junction and marks exactly the same 59 passages; `ch+sh` wins only by lexicographic order. Evidence: `scoring_tests/pn04_classes_v3/`.
3. **Toy change.** Planted toy now expects `ch+he` (tie with `he`, same 24/20 split). Confirm this is a corrected expectation, not tuning: single-digraph mode still gives `he`.
4. **--nulls lock** refuses any value other than 1,999 before reading data.
5. **§5.5**: zero-shot families only, full primary pool, T1/T2 trained on imposed calibration lines, descriptive, outside verdicts.
6. **Sensitivity readings**: reported only, not used in `phase_a_decision`; tokenization choices for IT2a/RF1b/STA1.
7. **Writer**: family labels = locked T4 classes; K rules; perturbed CREMMA chunk-k / seed-k pairing; full layout.

## Test results
- Toy: 90/90 (`scoring_tests/toy_test_results_v3_2026-12-24.json`, `d101d8e0…71ac`). Before final edits: 79/80.
- Smoke: 100/100, identical to earlier smoke output (`smoke/smoke_results_v3_2026-12-24.json`).
- Writer tests: `scoring_tests/writer_v3/`.

## Open disclosures
Amendment 4 was approved after the single-digraph failure was seen on PN04 (before any Study #2 scoring). Target 3 power and null runtime on the small Study #2 arms are unknown. ZL-only decision. The tie-break dependence of the PN04 marker label.
