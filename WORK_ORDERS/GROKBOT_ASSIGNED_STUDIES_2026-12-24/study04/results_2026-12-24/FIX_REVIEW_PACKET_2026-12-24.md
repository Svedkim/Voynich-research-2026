# Study #4 fix review packet — pre-scoring stream-length lookup (deviation 001)

Prepared 2026-12-24, about 21:00 Oslo, for Voynich Checker. Nothing has been rerun or scored.

## Summary
- The authorized run in `run_2026-12-24b/` stopped at 20:30:55 Oslo with `STOPPED_PRESCORING_CHECK` and gate `NOT_RUN`. It reported 16 failures, all `<generator>/<stratum>: empty stream`.
- Cause: `addendum/scripts/s4_prescoring.py` line 44 read the top-level `info['stream_len']`. Generator controls record `stream_len` per corpus in `info['per_corpus']`; only natural fixed texts have a top-level value. The toy tests missed this because their hand-built generator info had a top-level `stream_len=5000`.
- Kim approved at 20:48 Oslo: "Yes, fix it, have Checker confirm, then rerun".
- The original is preserved as a copy at `addendum/scripts/_superseded/s4_prescoring.py` (sha256 `621b5bf1952a79f638d6a64ad479ca3d809d2542014fbcb363b8f35099e8240f`).
- Fixed `addendum/scripts/s4_prescoring.py`: sha256 `fe1dfa66554023bff1235c07e15b486ac7d0928a6da9c75c12b1cc2316caafc2`.

## Unified diff
```diff
--- addendum/scripts/_superseded/s4_prescoring.py
+++ addendum/scripts/s4_prescoring.py
@@ -41,7 +41,12 @@
     for (name, st), (corpora, info, B_s) in sorted(built.items()):
         tag = '%s/%s' % (name, st)
         # ---- 1. lengths
-        if not info.get('stream_len'):
+        if name in CC.GENERATORS:
+            # generators record stream_len per corpus (per_corpus), not at top level (fix 2026-12-24, see DEVIATIONS_LOG)
+            _per = info.get('per_corpus') or []
+            if not _per or not all(pc.get('stream_len') for pc in _per):
+                fail('%s: empty stream' % tag)
+        elif not info.get('stream_len'):
             fail('%s: empty stream' % tag)
         if name in CC.GENERATORS:
             per = info.get('per_corpus', [])
```
Scope: for generators, the check fails if `per_corpus` is missing or empty, or if any per-corpus `stream_len` is missing or 0. That is the same truthiness test (`not x`) the old line applied. Natural texts keep the old top-level test. The failure message is unchanged. The existing per-seed check at lines 50–52 is untouched, as are all other checks, thresholds and locked parameters.

## Validation (no scoring)
Method: `fix_2026-12-24/validate_prescoring_2026-12-24.py` loaded the old and fixed modules. It rebuilt the `built` dict from the existing `run_2026-12-24b/control_corpora/` files, reading them only: 52 control/stratum infos and 465 corpus jsonl files. It then called only `check_built`, with the same `repeat` callable the runner uses, so the Timm/Naibbe determinism repeats ran too. Peak memory was about 720 MB.

Positive case:
- The OLD check reproduced the recorded `prescoring_check.json` exactly: ok, the 16 failures and the checks list.
- The FIXED check gave ok=True with 0 failures. The 52-entry checks list is identical to the old one. No new failures appeared.
- Every generator/stratum has 20 per-corpus entries, all `complete`, with minimum `stream_len` 34,548 (Naibbe), 34,760 (Cardan/Rugg, Markov) and 104,879 (Timm).

Negative cases: synthetic mutations on copies in `/tmp/s4fix/neg`. The fixed check failed every one:
- timm/L_A, all per-corpus `stream_len` set to 0: `timm/L_A: empty stream` plus the per-seed failures.
- naibbe/S_H, one per-corpus `stream_len` set to 0: `naibbe/S_H: empty stream` plus the seed failure.
- markov_char3, `per_corpus` set to an empty list: `empty stream` plus `0 generator runs`.
- cardan_rugg, per-corpus `stream_len` key removed: `empty stream` plus the per-seed failures.
- natural caesar/L_B, top-level `stream_len` set to 0: `caesar/L_B: empty stream`.

Extra regression: the toy suite `s4_toy_tests.py` with the fixed module gave 110/110 passed, and its results are identical to the recorded `addendum/toy_results.json`. Output: `fix_2026-12-24/toy_results_fixed_prescoring_2026-12-24.json`.

Full validation output:
```
controls loaded from run_2026-12-24b: 52 | corpora files: 465
Total ambiguity retries: 0

[A] OLD check on reconstructed built: ok=False failures=16
    identical to recorded prescoring_check.json (failures, checks, ok): True

[B] NEW (fixed) check on same built: ok=True failures=0
    checks list identical old vs new: True | n checks: 52
    old failures minus new failures = 16 ; new failures not in old = []
    old failures all "empty stream": True
    cardan_rugg                  remaining_not_fitting  per_corpus=20 min stream_len=34760 all complete=True
    markov_char2                 remaining_not_fitting  per_corpus=20 min stream_len=34760 all complete=True
    markov_char3                 remaining_not_fitting  per_corpus=20 min stream_len=34760 all complete=True
    markov_word2                 remaining_not_fitting  per_corpus=20 min stream_len=34760 all complete=True
    naibbe                       B_strict9              per_corpus=20 min stream_len=34548 all complete=True
    naibbe                       L_A                    per_corpus=20 min stream_len=34548 all complete=True
    naibbe                       L_B                    per_corpus=20 min stream_len=34548 all complete=True
    naibbe                       S_H                    per_corpus=20 min stream_len=34548 all complete=True
    naibbe                       S_NONH                 per_corpus=20 min stream_len=34548 all complete=True
    naibbe                       included_all           per_corpus=20 min stream_len=34548 all complete=True
    timm                         B_strict9              per_corpus=20 min stream_len=104879 all complete=True
    timm                         L_A                    per_corpus=20 min stream_len=104879 all complete=True
    timm                         L_B                    per_corpus=20 min stream_len=104879 all complete=True
    timm                         S_H                    per_corpus=20 min stream_len=104879 all complete=True
    timm                         S_NONH                 per_corpus=20 min stream_len=104879 all complete=True
    timm                         included_all           per_corpus=20 min stream_len=104879 all complete=True

[NEG] generator_timm_L_A_all_per_corpus_stream_len_0
    old: ok=False failures=['cardan_rugg/remaining_not_fitting: empty stream', 'markov_char2/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: empty stream', 'markov_word2/remaining_not_fitting: empty stream', 'naibbe/B_strict9: empty stream', 'naibbe/L_A: empty stream', 'naibbe/L_B: empty stream', 'naibbe/S_H: empty stream', 'naibbe/S_NONH: empty stream', 'naibbe/included_all: empty stream', 'timm/B_strict9: empty stream', 'timm/L_A: empty stream', 'timm/L_A seed 20261224: empty generator stream', 'timm/L_A seed 20261225: empty generator stream', 'timm/L_A seed 20261226: empty generator stream', 'timm/L_A seed 20261227: empty generator stream', 'timm/L_A seed 20261228: empty generator stream', 'timm/L_A seed 20261229: empty generator stream', 'timm/L_A seed 20261230: empty generator stream', 'timm/L_A seed 20261231: empty generator stream', 'timm/L_A seed 20261232: empty generator stream', 'timm/L_A seed 20261233: empty generator stream', 'timm/L_A seed 20261234: empty generator stream', 'timm/L_A seed 20261235: empty generator stream', 'timm/L_A seed 20261236: empty generator stream', 'timm/L_A seed 20261237: empty generator stream', 'timm/L_A seed 20261238: empty generator stream', 'timm/L_A seed 20261239: empty generator stream', 'timm/L_A seed 20261240: empty generator stream', 'timm/L_A seed 20261241: empty generator stream', 'timm/L_A seed 20261242: empty generator stream', 'timm/L_A seed 20261243: empty generator stream', 'timm/L_B: empty stream', 'timm/S_H: empty stream', 'timm/S_NONH: empty stream', 'timm/included_all: empty stream']
    new: ok=False failures=['timm/L_A: empty stream', 'timm/L_A seed 20261224: empty generator stream', 'timm/L_A seed 20261225: empty generator stream', 'timm/L_A seed 20261226: empty generator stream', 'timm/L_A seed 20261227: empty generator stream', 'timm/L_A seed 20261228: empty generator stream', 'timm/L_A seed 20261229: empty generator stream', 'timm/L_A seed 20261230: empty generator stream', 'timm/L_A seed 20261231: empty generator stream', 'timm/L_A seed 20261232: empty generator stream', 'timm/L_A seed 20261233: empty generator stream', 'timm/L_A seed 20261234: empty generator stream', 'timm/L_A seed 20261235: empty generator stream', 'timm/L_A seed 20261236: empty generator stream', 'timm/L_A seed 20261237: empty generator stream', 'timm/L_A seed 20261238: empty generator stream', 'timm/L_A seed 20261239: empty generator stream', 'timm/L_A seed 20261240: empty generator stream', 'timm/L_A seed 20261241: empty generator stream', 'timm/L_A seed 20261242: empty generator stream', 'timm/L_A seed 20261243: empty generator stream']

[NEG] generator_naibbe_S_H_one_per_corpus_stream_len_0
    old: ok=False failures=['cardan_rugg/remaining_not_fitting: empty stream', 'markov_char2/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: empty stream', 'markov_word2/remaining_not_fitting: empty stream', 'naibbe/B_strict9: empty stream', 'naibbe/L_A: empty stream', 'naibbe/L_B: empty stream', 'naibbe/S_H: empty stream', 'naibbe/S_H seed 20261231: empty generator stream', 'naibbe/S_NONH: empty stream', 'naibbe/included_all: empty stream', 'timm/B_strict9: empty stream', 'timm/L_A: empty stream', 'timm/L_B: empty stream', 'timm/S_H: empty stream', 'timm/S_NONH: empty stream', 'timm/included_all: empty stream']
    new: ok=False failures=['naibbe/S_H: empty stream', 'naibbe/S_H seed 20261231: empty generator stream']

[NEG] generator_markov_char3_per_corpus_empty_list
    old: ok=False failures=['cardan_rugg/remaining_not_fitting: empty stream', 'markov_char2/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: 0 generator runs, expected 20', 'markov_word2/remaining_not_fitting: empty stream', 'naibbe/B_strict9: empty stream', 'naibbe/L_A: empty stream', 'naibbe/L_B: empty stream', 'naibbe/S_H: empty stream', 'naibbe/S_NONH: empty stream', 'naibbe/included_all: empty stream', 'timm/B_strict9: empty stream', 'timm/L_A: empty stream', 'timm/L_B: empty stream', 'timm/S_H: empty stream', 'timm/S_NONH: empty stream', 'timm/included_all: empty stream']
    new: ok=False failures=['markov_char3/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: 0 generator runs, expected 20']

[NEG] generator_cardan_rugg_per_corpus_stream_len_missing
    old: ok=False failures=['cardan_rugg/remaining_not_fitting: empty stream', 'cardan_rugg/remaining_not_fitting seed 20261224: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261225: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261226: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261227: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261228: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261229: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261230: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261231: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261232: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261233: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261234: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261235: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261236: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261237: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261238: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261239: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261240: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261241: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261242: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261243: empty generator stream', 'markov_char2/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: empty stream', 'markov_word2/remaining_not_fitting: empty stream', 'naibbe/B_strict9: empty stream', 'naibbe/L_A: empty stream', 'naibbe/L_B: empty stream', 'naibbe/S_H: empty stream', 'naibbe/S_NONH: empty stream', 'naibbe/included_all: empty stream', 'timm/B_strict9: empty stream', 'timm/L_A: empty stream', 'timm/L_B: empty stream', 'timm/S_H: empty stream', 'timm/S_NONH: empty stream', 'timm/included_all: empty stream']
    new: ok=False failures=['cardan_rugg/remaining_not_fitting: empty stream', 'cardan_rugg/remaining_not_fitting seed 20261224: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261225: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261226: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261227: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261228: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261229: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261230: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261231: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261232: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261233: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261234: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261235: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261236: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261237: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261238: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261239: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261240: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261241: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261242: empty generator stream', 'cardan_rugg/remaining_not_fitting seed 20261243: empty generator stream']

[NEG] natural_caesar_L_B_top_level_stream_len_0
    old: ok=False failures=['caesar/L_B: empty stream', 'cardan_rugg/remaining_not_fitting: empty stream', 'markov_char2/remaining_not_fitting: empty stream', 'markov_char3/remaining_not_fitting: empty stream', 'markov_word2/remaining_not_fitting: empty stream', 'naibbe/B_strict9: empty stream', 'naibbe/L_A: empty stream', 'naibbe/L_B: empty stream', 'naibbe/S_H: empty stream', 'naibbe/S_NONH: empty stream', 'naibbe/included_all: empty stream', 'timm/B_strict9: empty stream', 'timm/L_A: empty stream', 'timm/L_B: empty stream', 'timm/S_H: empty stream', 'timm/S_NONH: empty stream', 'timm/included_all: empty stream']
    new: ok=False failures=['caesar/L_B: empty stream']

max RSS MB: 720
```

## Hashes
- Locked `addendum/SHA256SUMS`: unchanged, sha256 `33e3efdde2336e7d503a9a52569f5664a4dd9d103d5f974d14f45e408a049a10`. `sha256sum -c` on it now reports only `scripts/s4_prescoring.py: FAILED`, as expected after the fix.
- New manifest `addendum/SHA256SUMS_v2_2026-12-24`:
```
5e6d1e5ac461e7cb959c8b29cb26b5e1cf8aeb6e8e79386c7236f220dc3d525f  SHA256SUMS_v2_2026-12-24
# SHA256SUMS_v2_2026-12-24 — Study #4 addendum manifest after deviation 001 (s4_prescoring.py stream-length fix).
# Same 34 entries and paths as the locked SHA256SUMS (sha256 33e3efdde2336e7d503a9a52569f5664a4dd9d103d5f974d14f45e408a049a10), which is untouched.
# Only scripts/s4_prescoring.py differs: 621b5bf1952a79f638d6a64ad479ca3d809d2542014fbcb363b8f35099e8240f -> fe1dfa66554023bff1235c07e15b486ac7d0928a6da9c75c12b1cc2316caafc2.
# Additional entries (not in the locked manifest) are listed after the blank line.
96f611014214781b3ec5fb4da80e1c325d73476e49b67a02123ee556a1036ab0  ./STUDY_04_ADDENDUM_v2_2026-12-24.md
466f209941bfa58b6011301c5c8bf0eb80030bed33a1b772ac990a3c289ec7f9  ./_superseded/STUDY_04_ADDENDUM_2026-12-24.md
1d4a988b0fdef313777a8f8a763f87152e70edc185856135716e395ea08d962d  ./reused_s2/car_robust_runbook_reference.py
377e1bca3f688becedb717baf825775a13f8156f533b31dcf48506726656dec8  ./reused_s2/s2_cardan_rugg.py
944dc4d6db4caf47a1c7aae4043ceab55ce957e778b53c4ddae8d6d5bd821c15  ./reused_s2/s2_common.py
dd5ea906f4ae4783da8b9e75ea165e2b52e819696c501f060a72153d84d54a2d  ./reused_s2/s2_comparators_f1.py
8baf1c78484150c54c827e0513e505c74aea8ba6334d008f70d3529b640b96c1  ./reused_s2/s2_markov_baselines.py
d5f68aa320be941594383dd44cafad7c5f8b91122656516ac2a3f82712cbccdf  ./reused_s2/s2_naibbe_wrapper.py
913f074e85b1b6df2d5470866d0ebf24c4856ff107382b43cc3c4f49b63f7b1b  ./reused_s2/s2_timm_wrapper.py
1fbdbe0ef532396c51849096e63ac11a1b6226182c11e46c316b5dc2de0fd684  ./reused_s2/s2_voynich_calibration.py
0874ac24c9262d4fdc26080477e472758e4b8834520774329eb7deedd5ee9f8c  ./sanity/S1b_S2_reproduction.json
ae6a4e7d40ba43548f3049a2fb5456bf8ec68d8b167116e94e923efe61418a35  ./_superseded/S1b_S2_reproduction.json
db7a489ab304d6074ef4df9a214af4fde0c29d3fe3542e3a8f230c3f71bdd01d  ./scripts/car_core.py
12ca460527b3255b7b5b643198038d674abb64d08fd73b38b6304c892e3a5f4c  ./scripts/ivtff_parse.py
28d8bbccd5d871b6cd9431605ececbfe45e1e99fa719c745d82ba63a7e5f3a66  ./scripts/s4_arms.py
6c6925121b36854ca2dbd6ed098d66c5aba4bde62554dd486287178803539327  ./scripts/s4_caesar.py
96c00b89cbd24195de5ef4a5b4e81687b8bcbe587952530c41531798f97a9882  ./scripts/s4_common.py
6b19b59cf962e117d709757282d3b8012524069118cebd1aee4c286a81debb5b  ./scripts/s4_comparable.py
66f541fb561b27026b4d0f65a76d6c7c5bd304e2c253e37de3b5d1b198fa4055  ./scripts/s4_control_corpora.py
cfa0b87477ab5a2ddd50d826d319ff38956c58ea3d309bb81c6630b94bb1ee94  ./scripts/s4_coverage_paired.py
a7970f7a4f49a1e1956f32ddcaa8c765019aea06521f7098dca974d928b27a79  ./scripts/s4_decisions.py
b7c9816c5429395cd350e8149867d6cc6acdebc65400bd0fcd1df401f0dec0b5  ./scripts/s4_estimator.py
5dd57ee63b2faffe25e983c79cdc6bfb4a8a4da4a1c91b8a2628d78fb4de9edc  ./scripts/s4_fitting_scope.py
36e10e379ba6e2946f0cdb7cc87bae220e5b6cfb360858a909641306adb55b44  ./scripts/s4_generic_family.py
18352658d057e160e2e653e09c9a9af8b75f9e037e9ff511bbe087cb927ecfa2  ./scripts/s4_layout_chunks.py
fe1dfa66554023bff1235c07e15b486ac7d0928a6da9c75c12b1cc2316caafc2  ./scripts/s4_prescoring.py
9dfd26da91418c3740d2a5067bc46632c0c5f19cb5ccd4e7b91e914dbc27459c  ./scripts/s4_run_study04.py
49b1fb8ed5117817847386bd93fdd756c59e8bf113b8df66ad93bbc639607e20  ./scripts/s4_sanity.py
77d6a670f2cab55acd7d5dd2c36a4bcd7d3b7703f9aca59aae3ffa919d03e214  ./scripts/s4_toy_tests.py
cdf81729180271a9d511a1feb31a7502551c8e5ff3e60c60d88b820f281718d5  ./toy_results.json
6bf3adcdfed5bb59b86d37d6d670f4f5d58466a0fb8a605fa2cd12871587cbcf  ./_superseded/toy_results.json
08438f291f3a83c01a4d3e5c365ceca22de2ce977cdc24d6ce2aefe4eba134b8  ./../STUDY_04_PREREGISTRATION_v3_2026-12-24.md
c679c5ac9d0b44251bef9050fd57b4f75aba99bb6616074f5a58c944b45ca3c9  ./../_superseded/STUDY_04_PREREGISTRATION_v2_2026-12-24.md
80360085e9c2b4038520d451911329ce040ecf10029fdd141e9fd334fa99e7ad  ./../_superseded/STUDY_04_PREREGISTRATION_2026-12-24.md

621b5bf1952a79f638d6a64ad479ca3d809d2542014fbcb363b8f35099e8240f  scripts/_superseded/s4_prescoring.py
9d7e4533895c0809edb3fc25b3476700dbb31087d0b64a7220bc60a5d085d991  ../DEVIATIONS_LOG.md
809f59c40457c0d34a69f6293bd4e356788f05ce6ca37aaee6b498739e52cb41  ../fix_2026-12-24/toy_results_fixed_prescoring_2026-12-24.json
5532995ea6e2610cc23c78befa1d1edb2e80ee8e5f1da83677813ae4a89b89b3  ../fix_2026-12-24/validate_prescoring_2026-12-24.py
2c90994f2c76a4870bf7ece947442a0d5dc221795898b5c93f1ae72ae706fc60  ../fix_2026-12-24/validation_output_2026-12-24.txt
17ee329ca9fe435136972a9b938b2157d7d8d56d032636baa7e0fa3dc83f5145  ../_superseded/DEVIATIONS_LOG_draft_broken_quoting_2026-12-24.md
```
- Prereg v3 `08438f29…34b8` and addendum v2 `96f61101…36ab0` are unchanged.
- Note: the addendum v2 table (line 43) lists the old `s4_prescoring.py` hash. It is a locked document and was not edited, so the new hash is recorded in the deviations log and in SHA256SUMS_v2. The runner does not pin code hashes; it only records them in its manifest. So the rerun will not stop on this change, and the new run's manifest will show the fixed hash.

## Proposed rerun (only after Checker confirms)
The runner is single-process and has no parallelism option, so it runs one process. It is launched detached so a dropped tool call cannot kill it, which is the likely cause of attempt 1.
```bash
cd /workspace/voynich-study4-prep && \
test ! -e run_2026-12-24c && test ! -e run_2026-12-24c.log && \
( cd addendum && grep -v '^#' SHA256SUMS_v2_2026-12-24 | grep -v '^$' | sha256sum -c ) && \
cd addendum/scripts && \
setsid nohup env STUDY04_AUTHORIZED=1 PYTHONDONTWRITEBYTECODE=1 python3 s4_run_study04.py \
  --out /workspace/voynich-study4-prep/run_2026-12-24c \
  > /workspace/voynich-study4-prep/run_2026-12-24c.log 2>&1 < /dev/null &
```
Fresh folder `run_2026-12-24c/`, same locked settings, no `--skip-controls`. Before launching, check that free memory is adequate (`free -m`).

## Notes and unexpected items
1. No `DEVIATIONS_LOG.md` existed, so it was created new in the prep folder with entry 001. Its first write lost the backtick-quoted terms through a shell quoting error. The broken draft is kept at `_superseded/DEVIATIONS_LOG_draft_broken_quoting_2026-12-24.md`, and the corrected log is in place. An early draft of SHA256SUMS_v2 that hashed the broken log is kept at `addendum/_superseded/SHA256SUMS_v2_draft_with_broken_log_hash_2026-12-24`.
2. A `py_compile` syntax check briefly created `addendum/scripts/__pycache__/`. It was removed straight away, and no such folder existed before.
3. Validation reconstructs the in-memory corpora from the written jsonl files. The file-vs-memory comparison is therefore partly circular for that one sub-check. The recorded run had already passed it, and the old-check reproduction matching exactly shows the reconstruction is faithful.
4. Negative cases ran with `repeat=None` to save time. The positive case ran with the full repeat callable.
