# Study #4 — fix review packet, deviation 002 (bug 2: `generic_voynich` / `included_all`)

Prepared 24 December 2026, about 21:35 Oslo, for Voynich Checker review. Kim approved at 21:22 Oslo: "Fix bug 2, Checker confirms, rerun to finish".

**Nothing was rerun or scored.** No real Voynich token was scored during this work. Every reproduction and dry pass used hand-built toy records, or real Step 4A metadata (bifolio, Currier, section, paragraph flags) with synthetic random tokens, plus synthetic control corpora. All dry-pass outputs are in `/tmp/s4_dev002/`, and copies of the evidence are in `fix_dev002_2026-12-24/`.

## 1. Failure
`run_2026-12-24c` (20:59:52–21:12:28 Oslo) passed sanity and the fixed pre-scoring check. It wrote `coverage_tables.json`, `robustness_arms.json` (overall **NOT REPRODUCED**) and `paired_descriptive.json`. It then crashed at runner line 120:
```
File "s4_run_study04.py", line 120, in main
    gen[st] = dict(generic_primary=AR.generic_voynich(zl, st, 'primary'),
File "s4_arms.py", line 50, in generic_voynich
    ev = CORE.events(recs, fam_g, keep=keep)
File "car_core.py", line 27, in events
    if d['locus_type'] != 'P0' or d['paragraph_start'] is not False or not keep(d):
TypeError: 'NoneType' object is not callable
```
The generic-family Voynich references, the specificity controls, the specificity status, the gate and the overall verdict were never computed.

## 2. Root cause: confirmed
- `s4_arms.py` line 42 (pre-fix): `keep = S.ARM_LINE_FILTER.get(stratum)`.
- `ARM_LINE_FILTER` (`s4_common.py` lines 111–119) has the keys REF_INCL, T_IT, T_RF, L_A, L_B, S_H and S_NONH. It has no `included_all`, and `included_all` is the first stratum in the runner loop (line 119). So `keep` is None.
- B_strict9 and remaining_not_fitting are also missing from the dict, but lines 43–49 overwrite `keep` for them. So only `included_all` fails.
- The sibling `r1_voynich` (line 59) already uses `.get(stratum, lambda d: True)`.
- **Reproduction on toy records, pre-fix module** (`repro_bug2_before_fix.txt`, and again with the preserved pre-fix copy, `repro_bug2_oldmodule.txt`):
```
ARM_LINE_FILTER.get("included_all") = None
generic_voynich(included_all): TypeError: 'NoneType' object is not callable  at car_core.py line 27
generic_voynich(L_A): OK ...   L_B: OK ...   B_strict9: OK ...   S_H: OK ...   S_NONH: OK ...   remaining_not_fitting: OK
```
- **Reproduction through the full runner** on synthetic inputs, pre-fix module (`dp_oldarms_normal`, `dp_oldarms_fallback`): the same traceback at runner line 120 → `s4_arms.py` line 50 → `car_core.py` line 27. The run wrote the same five pre-crash files as run c and nothing after them.
- **After the fix** (`repro_bug2_after_fix_fixedmodule.txt`): `included_all` runs (240 eligible toy events).

**Intended filter for `included_all`.** Prereg v3:
- line 315: "Voynich Δ under the generic rule is computed on the included 42 bifolios (ZL), and on each stratum that controls are compared against."
- line 346: "Primary comparison stratum: **included, all (42 bifolios)**."
- line 384: "the primary comparison stratum (included, all)".
- line 163: I-1 and J-1 are "included in 'included, all'".

The existing code reads it the same way. `s4_layout_chunks.stratum_line_filter('included_all')` is `lambda d: True` (line 47), and the runner's coverage strata use `included_all=lambda d: True` (line 101). So `included_all` keeps every line of the included bifolios.

## 3. Fix
The original was copied first to `addendum/scripts/_superseded/s4_arms_pre_dev002.py` (sha256 `28d8bbcc…3a66`, identical to the original). Then one line was changed:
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
- `s4_arms.py`: before `28d8bbccd5d871b6cd9431605ececbfe45e1e99fa719c745d82ba63a7e5f3a66`, after `c3930d9bac757de3291c8dc6abe39b192b7bbe9d2e984ae5839f581686d5ea19`.
- No threshold, seed or locked parameter changed. No other file was edited, except that deviation 002 was appended to `DEVIATIONS_LOG.md`.
- Effect on the other strata: none. L_A, L_B, S_H and S_NONH are found in the dict, so the default is never used. B_strict9 and remaining_not_fitting are overwritten after line 42.

## 4. Downstream dry pass (synthetic inputs, full runner code)
Harness `fix_dev002_2026-12-24/dry_runner.py`. It executes the real `s4_run_study04.main()` unchanged, except that the authorization guard line is bypassed in memory. `STUDY04_AUTHORIZED` was never set. These are patched to synthetic values:
- `load_inputs` returns the real R1 family map, plus real Step 4A metadata with synthetic tokens;
- `retokenise` returns synthetic perturbed tokens;
- S1b/S2 are forced ok;
- `build_control` returns synthetic corpora;
- the prescoring check is forced ok.

The harness asserts which `s4_arms` module is loaded. Outputs went to fresh `/tmp` folders.

| Dry pass | Module | Outcome |
|---|---|---|
| dp_oldarms_normal | pre-fix | crash, same traceback as run c; stopped after paired_descriptive.json |
| dp_oldarms_fallback | pre-fix | crash, same traceback |
| dp_fixedarms_normal | fixed | completed: overall CONFIRMED (synthetic), specificity NON_SPECIFIC (fitted controls comparable), gate FAIL |
| dp_fixedarms_gating | fixed | completed: specificity NON_SPECIFIC (naibbe comparable + fitted comparable), gate FAIL |
| dp_fixedarms_fallback | fixed | completed: specificity UNDERPOWERED (no gating control evaluable), gate UNDERPOWERED |
| dp_fixedarms_specific2 | fixed | completed: specificity SPECIFIC, gate PASS |
| dp_fixedarms_vneg | fixed | completed: included_all generic Δ forced ≤ 0 → specificity NOT_EVALUABLE, gate UNDERPOWERED |

In every fixed-module pass, all seven strata produced `generic_primary`, `generic_sensitivity_table` and `r1` references. Every control × stratum combination was scored: 8 controls on each of the 6 strata, plus 4 fitted controls on remaining_not_fitting. `controls.json`, `voynich_generic_references.json` and `study04_result.json` were written.

**Further bugs found: none.**
- Code reading of everything after the crash point (runner lines 117–177, `s4_comparable.py`, `s4_decisions.gate`, `L.corpus_events`, `G.GenericFamilies`, `E.score_events`) found no other missing dict key and no unguarded None path that real data could hit.
- One theoretical edge: `CMP.specificity` line 54 evaluates `delta > 0` without a None check. It is only reached when B ≥ 8, and B ≥ 8 implies N > 0 and a non-None delta, so it cannot trigger. It was left unchanged.
- The dry pass also covers the `spec['comparable']` key on the early-return paths of `specificity`, because NOT_EVALUABLE was reached in dp_fixedarms_vneg.

## 5. Validation
- **Strata filters after the fix** (`check_included_all_after_fix.txt`; real metadata, synthetic tokens; event counts only): for both class tables, `generic_voynich` eligible events equal the events from the expected filter for all seven strata. included_all 12,147 (= all included lines), L_A 6,732, L_B 5,277, B_strict9 2,428, S_H 7,086, S_NONH 5,061, remaining_not_fitting 5,970. These counts come from synthetic tokens and say nothing about the real result.
- **Toy suite:** 110/110 passed. The results list is identical to the recorded `addendum/toy_results.json`, and the output file `toy_results_after_fix.json` is byte-identical to it (sha256 `cdf81729…18d5`).
- **Robustness outputs unchanged:**
  - By code: `run_arms` (lines 20–35) and `r1_voynich` do not call `generic_voynich`. The changed line is only reached from runner line 120, after `robustness_arms.json` (line 110) and `paired_descriptive.json` (line 115) are written. Everything before that point is untouched code.
  - By check: in the synthetic dry pass, `sanity.json`, `prescoring_check.json`, `coverage_tables.json`, `robustness_arms.json` and `paired_descriptive.json` are byte-identical between the pre-fix and fixed module, in both the normal and fallback modes.
  - `run_2026-12-24c/robustness_arms.json` (`39e709e2…0fdf`) is unchanged, and `SHA256SUMS_run_v2` still verifies with 0 failures.
- **File integrity:** a sha256 snapshot of the whole prep folder before and after shows only two changes: `addendum/scripts/s4_arms.py` was modified, and `addendum/scripts/_superseded/s4_arms_pre_dev002.py` was added. The later new files are `DEVIATIONS_LOG.md` (appended), the manifest, the packet and `fix_dev002_2026-12-24/`. No `__pycache__` was created.

## 6. Hashes and manifests
- Locked `addendum/SHA256SUMS`: unchanged, `33e3efdd…9a10`. It now fails on `s4_prescoring.py` (deviation 001) and `s4_arms.py` (deviation 002), as expected.
- `addendum/SHA256SUMS_v2_2026-12-24`: unchanged, `5e6d1e5a…525f`. It now fails only on `s4_arms.py`.
- **New `addendum/SHA256SUMS_v3_2026-12-24`: `250b7967965164c257c0f01252d64c7e5215b27e2ecd1d1fe71ffaf29fed014d`.** It has the same 34 entries as v2, with only `s4_arms.py` updated, followed by the extra entries. `sha256sum -c` gives 0 failures.
- `DEVIATIONS_LOG.md` after appending 002: `c77c89155f01e907957cd357cbaee7d4c318e491bd9c2a6bcefa50ee4c2c6408`.
- Prereg v3 `08438f29…34b8` and addendum v2 `96f61101…36ab0` are unchanged. The addendum v2 table (line 34) still lists the old `s4_arms.py` hash, because it is locked. The results report must cite deviations 001 and 002 and `SHA256SUMS_v3_2026-12-24` as the governing manifest. The runner records code hashes in its manifest and does not pin them, so the rerun will not stop on this change.

## 7. Blinding
The robustness results of run c were already known when this fix was made, so the specificity, gate and overall-verdict steps are **no longer blind**. The robustness verdict itself is unaffected. This is recorded in deviation 002.

## 8. Proposed rerun (only after Checker confirms)
The runner has no option to run only the specificity part. Its only option is `--skip-controls`, which does the opposite (robustness half only). So this is a full rerun. It is deterministic, and the robustness outputs should reproduce `run_2026-12-24c` byte for byte, which is a useful check (`cmp run_2026-12-24c/robustness_arms.json run_2026-12-24d/robustness_arms.json`). Control corpora are rebuilt from the locked seeds, not reused from run c.
```bash
cd /workspace/voynich-study4-prep && \
test ! -e run_2026-12-24d && test ! -e run_2026-12-24d.log && \
( cd addendum && grep -v '^#' SHA256SUMS_v3_2026-12-24 | grep -v '^$' | sha256sum -c ) && \
cd addendum/scripts && \
setsid nohup env STUDY04_AUTHORIZED=1 PYTHONDONTWRITEBYTECODE=1 python3 s4_run_study04.py \
  --out /workspace/voynich-study4-prep/run_2026-12-24d \
  > /workspace/voynich-study4-prep/run_2026-12-24d.log 2>&1 < /dev/null &
```
Before launching, check `free -m`. Run c took about 12.5 minutes.

## 9. Notes
1. Some shell calls in this session were executed twice by the tool layer, which produced "REFUSE: exists" messages in `/tmp` dry-pass folders. No prep-folder file was affected. The dry passes reported above are the `dp_*` runs, each in its own fresh folder.
2. `drylog_dp_fixedarms_specific.log` is an earlier SPECIFIC attempt whose natural controls had only 18 blocks, so it ended UNDERPOWERED. It is kept for completeness. The valid SPECIFIC pass is `specific2`.
3. v3 omits the extra v2 entry for `../_superseded/DEVIATIONS_LOG_draft_broken_quoting_2026-12-24.md`. That file is unchanged.
