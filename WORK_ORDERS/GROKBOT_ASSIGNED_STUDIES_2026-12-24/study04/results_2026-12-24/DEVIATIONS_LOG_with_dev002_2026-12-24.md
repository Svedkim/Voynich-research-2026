# Study #4 deviations log

## Deviation 001 — 2026-12-24 20:58 Oslo — pre-scoring stream-length lookup fix (s4_prescoring.py)

- **Run affected:** authorized Study #4 run in `run_2026-12-24b/` (attempt 2, started 20:18:28 Oslo), which ended 20:30:55 Oslo with status `STOPPED_PRESCORING_CHECK`, gate `NOT_RUN`.
- **What failed:** the pre-scoring check reported 16 failures, all `<generator>/<stratum>: empty stream`: cardan_rugg, markov_char2, markov_char3, markov_word2 (remaining_not_fitting) and naibbe, timm (all six strata).
- **Root cause:** `addendum/scripts/s4_prescoring.py` line 44 tested the top-level `info.get('stream_len')`. Only natural fixed texts record a top-level `stream_len`; generator controls (`s4_control_corpora.build_control`) record `stream_len` per corpus inside `info['per_corpus']`. So every generator was reported as an empty stream. The toy tests had not caught this because their hand-built generator info included a top-level `stream_len=5000`. The generator outputs themselves are complete: 20 per-corpus entries per generator/stratum, every per-corpus `stream_len` > 0 (minimum 34,548 for Naibbe, 34,760 for Cardan/Rugg and Markov, 104,879 for Timm), all `complete`.
- **Timing:** found before any scoring. No arm, stratum or control had been scored; `study04_result.json` contains only status, gate, failures and manifest.
- **Approval:** Kim Svedberg approved at 20:48 Oslo on 2026-12-24: "Yes, fix it, have Checker confirm, then rerun". The approval covers fixing only this lookup, having Voynich Checker confirm it, and then rerunning.
- **Fix:** only the stream-length check at lines 44–45 was changed. For generators it now reads per-corpus `stream_len` and fails with the same message `<name>/<stratum>: empty stream` if `per_corpus` is missing or empty, or if any per-corpus `stream_len` is missing or 0. That is the same truthiness threshold the old check used. For natural texts the check is unchanged. No threshold, other logic or locked parameter was changed. The original file is preserved as a copy at `addendum/scripts/_superseded/s4_prescoring.py`.
- **Hashes:** `s4_prescoring.py` before `621b5bf1952a79f638d6a64ad479ca3d809d2542014fbcb363b8f35099e8240f`, after `fe1dfa66554023bff1235c07e15b486ac7d0928a6da9c75c12b1cc2316caafc2`. The locked `addendum/SHA256SUMS` (sha256 `33e3efdde2336e7d503a9a52569f5664a4dd9d103d5f974d14f45e408a049a10`) is left untouched. The new manifest is `addendum/SHA256SUMS_v2_2026-12-24`.
- **Exact diff:**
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
- **Validation (no scoring):** see `fix_2026-12-24/validation_output_2026-12-24.txt` and `FIX_REVIEW_PACKET_2026-12-24.md`. The old check, re-run on the existing `run_2026-12-24b` outputs, reproduced the recorded `prescoring_check.json` exactly (16 failures). The fixed check gives ok=True with 0 failures, and the 52-entry checks list is identical. Synthetic empty-stream cases in /tmp still fail. The toy suite gives 110/110, identical to the recorded `toy_results.json`.
- **Record note:** the first write of this new log file (20:57 Oslo) lost its backtick-quoted terms because of a shell quoting error. That broken draft is kept as `_superseded/DEVIATIONS_LOG_draft_broken_quoting_2026-12-24.md`, and this corrected file replaces it. No pre-existing file was affected.
- **Status:** fix packet prepared for Voynich Checker review. Nothing has been rerun or scored. The proposed rerun is in a fresh folder, `run_2026-12-24c/`.

## Deviation 002 — 2026-12-24 21:23 Oslo — generic-family Voynich reference filter fix (s4_arms.py generic_voynich)

- **Run affected:** authorized Study #4 rerun in `run_2026-12-24c/` (attempt 3, 20:59:52–21:12:28 Oslo). It passed sanity and the fixed pre-scoring check, wrote coverage tables, scored the six robustness arms (`robustness_arms.json`, overall NOT REPRODUCED) and the paired descriptive analysis, then crashed with exit by traceback in `s4_run_study04.py` line 120.
- **What failed:** `addendum/scripts/s4_arms.py` `generic_voynich`, line 50, `ev = CORE.events(recs, fam_g, keep=keep)` → `car_core.py` line 27 `not keep(d)` → `TypeError: 'NoneType' object is not callable`. The generic-family Voynich references, specificity controls, specificity status, gate label and overall Study #4 verdict were never computed.
- **Root cause (confirmed by reproduction):** line 42 is `keep = S.ARM_LINE_FILTER.get(stratum)`. `ARM_LINE_FILTER` (`s4_common.py` lines 111–119) has keys REF_INCL, T_IT, T_RF, L_A, L_B, S_H, S_NONH and no `included_all`, which is the first stratum in the runner loop (runner line 119). So `keep` is None. B_strict9 and remaining_not_fitting are also absent from the dict but are overwritten at lines 43–49. The sibling `r1_voynich` (line 59) already uses `.get(stratum, lambda d: True)`. Reproduced on hand-built toy records before the fix (`fix_dev002_2026-12-24/repro_bug2_before_fix.txt`): `included_all` raises the same TypeError at `car_core.py` line 27, and the other six strata run. Reproduced again through the full runner on synthetic inputs with the pre-fix module (`dp_oldarms_*`), with the same traceback as `run_2026-12-24c.log`.
- **Prereg intent for `included_all`:** prereg v3 line 315: "Voynich Δ under the generic rule is computed on the included 42 bifolios (ZL), and on each stratum that controls are compared against." Line 346: "Primary comparison stratum: **included, all (42 bifolios)**." Line 384 names it "the primary comparison stratum (included, all)". The layout code uses the same reading: `s4_layout_chunks.stratum_line_filter('included_all')` is `lambda d: True` (line 47), and the runner's coverage table uses `included_all=lambda d: True` (line 101). So `included_all` means every line of the included bifolios, i.e. a filter that accepts all lines.
- **Approval:** Kim Svedberg approved at 21:22 Oslo on 2026-12-24: "Fix bug 2, Checker confirms, rerun to finish".
- **Blinding note:** the robustness-arm results of `run_2026-12-24c` (overall NOT REPRODUCED, all three axes NOT_REPRODUCED) were already known when this fix was made. The specificity, gate and overall-verdict steps are therefore no longer blind. The robustness verdict itself is unaffected: it was computed and written before the crash, and the fix touches only `generic_voynich`, which runs after the robustness arms and the paired analysis.
- **Fix:** one line in `s4_arms.py`, line 42: `.get(stratum)` → `.get(stratum, lambda d: True)`, the same default the sibling `r1_voynich` uses. For every stratum other than `included_all` the result is unchanged: L_A, L_B, S_H and S_NONH are found in the dict, and B_strict9 and remaining_not_fitting are overwritten afterwards. No threshold, seed, locked parameter or other logic was changed, and no other file was edited. The original is preserved as `addendum/scripts/_superseded/s4_arms_pre_dev002.py`.
- **Hashes:** `s4_arms.py` before `28d8bbccd5d871b6cd9431605ececbfe45e1e99fa719c745d82ba63a7e5f3a66`, after `c3930d9bac757de3291c8dc6abe39b192b7bbe9d2e984ae5839f581686d5ea19`. The locked `addendum/SHA256SUMS` (`33e3efdd…9a10`) and `addendum/SHA256SUMS_v2_2026-12-24` (`5e6d1e5a…525f`) are untouched. The new governing manifest is `addendum/SHA256SUMS_v3_2026-12-24`.
- **Exact diff:**
```diff
--- addendum/scripts/_superseded/s4_arms_pre_dev002.py
+++ addendum/scripts/s4_arms.py
@@ -39,7 +39,7 @@
     recs = S.included(recs_zl)
     if bifolio_set is not None:
         recs = [d for d in recs if d['physical_bifolio'] in bifolio_set]
-    keep = S.ARM_LINE_FILTER.get(stratum)
+    keep = S.ARM_LINE_FILTER.get(stratum, lambda d: True)   # included_all has no entry: keep all included lines (fix dev 002)
     if stratum == 'B_strict9':
         b9 = set(S.strata()['B_strict_9'])
         keep = lambda d: d['physical_bifolio'] in b9 and d['currier_language'] == 'B'
```
- **Validation (no real scoring; synthetic or toy inputs only):** see `fix_dev002_2026-12-24/` and `FIX_REVIEW_PACKET_DEV002_2026-12-24.md`. After the fix, `included_all` runs and its eligible-event count equals the count from "all included lines" for both class tables. All seven strata match their expected filters. The full runner, executed on synthetic inputs, now completes through the generic references, controls, specificity, gate and result writing in five synthetic scenarios (NON_SPECIFIC, UNDERPOWERED, SPECIFIC, NOT_EVALUABLE reached). No further bug was found downstream. Toy suite 110/110, identical to the recorded `toy_results.json`. In the synthetic dry pass, every output written before the crash point (sanity, prescoring_check, coverage_tables, robustness_arms, paired_descriptive) is byte-identical between the pre-fix and fixed module.
- **Status:** fix packet prepared for Voynich Checker review. Nothing has been rerun or scored. The proposed rerun is a full rerun in a fresh folder, `run_2026-12-24d/`.
