# Checker packet — Study #2 addendum v4.1 (bug fix only)

Date: 24 December 2026 (Oslo). For Voynich Checker. new_test_authorized: false. **Nothing scored.**

## Request

Please review the fix for the Phase B `NameError` you found in addendum v4 (23:49 Oslo). No locked rule
changed; no new Kim approval is needed beyond your review.

## Files

- Code: `addendum/scripts_v4_1/` (full copy of `scripts_v4/`; only `s2_run_study02.py` and `s2_toy_tests.py` differ).
- Addendum: `STUDY_02_ADDENDUM_v4_1_2026-12-24.md`.
- Manifest: `SHA256SUMS_v4_1_2026-12-24` (includes all `SHA256SUMS_v4_2026-12-24` entries unchanged, plus the new files).
- Evidence: `scoring_tests/v4_1_2026-12-24/` (diffs, toy and smoke results and logs, negative control, pyflakes output).
- `scripts_v4/` and `SHA256SUMS_v4_2026-12-24` are untouched; v4 still verifies on all 272 entries.

## Diff: runner (one line)

```
--- scripts_v4/s2_run_study02.py	2026-12-24 22:44:15.293196421 +0100
+++ scripts_v4_1/s2_run_study02.py	2026-12-24 23:49:56.668249558 +0100
@@ -165,7 +165,7 @@
     ev = SC.select_arm(recs, 'evaluation')
     r1 = T1.score_target1(ev, training_lines=[r['tokens'] for r in cal], training='calibration')['pooled']
     r2 = T2.score_target2(ev, training_records=cal, training='calibration')
-    r3 = T3.score_target3(ev, n_null=n_null, workers=workers)
+    r3 = T3.score_target3(ev, n_null=n_null, workers=_WORKERS)
     v4 = voynich['T4']
     r4 = T4.score_target4(ev, N_ttr=v4['tokens'])
     r4['is_fixed_text'] = text_kind == 'fixed_natural_text'
```

## Diff: toy tests (added checks only)

```
--- scripts_v4/s2_toy_tests.py	2026-12-24 22:44:43.193141657 +0100
+++ scripts_v4_1/s2_toy_tests.py	2026-12-24 23:50:50.052125864 +0100
@@ -442,6 +442,114 @@
       _src.index("res['decision'] = VD.phase_a_decision(") < _src.index("res['sensitivity_readings'] = {}")
       and 'sensitivity' not in _src[_src.index("res['decision'] = VD.phase_a_decision("):_src.index("res['voynich_evaluation_V']")])
 
+# ---------------- v4.1: Phase B comparator path (score_comparator) on TOY comparators only ----------------
+# v4 bug (Voynich Checker, 24 Dec 2026, 23:49 Oslo): score_comparator passed workers=workers, a name not
+# defined in its scope, so the first Phase B comparator would raise NameError. No toy called
+# score_comparator, so the suite did not catch it. These checks call it directly and through phase_b.
+def _v41_call(fn, *a, **kw):
+    try:
+        return fn(*a, **kw), None
+    except Exception as e:          # a crash is a failed check, not a crashed suite
+        return None, f'{type(e).__name__}: {e}'
+
+def _v41_toy(n, pre, per_par=4):
+    recs = []
+    for i in range(n):
+        recs.append({'bifolio': f'{pre}{i // 6}', 'arm': 'calibration' if i < n // 2 else 'evaluation',
+                     'page': f'{pre}p{i // 6}', 'paragraph': f'{pre}p{i // 6}#{i // per_par}', 'locus_no': None,
+                     'turn_ok': True, 'tokens': ['chedy', 'qokain', 'shedy', 'okal', 'daiin', 'qokeedy'][i % 3:] + ['chol', 'or'],
+                     'marked': [], 'order': i, 'hand': None, 'section': None})
+    return recs
+
+# (1) direct call, underpowered toy comparator (as in the 5.5 toy), n_null=0
+_v41_tr = _v41_toy(24, 'Z')
+_v41_cal = SC.select_arm(_v41_tr, 'calibration'); _v41_ev = SC.select_arm(_v41_tr, 'evaluation')
+_v41_r1 = T1.score_target1(_v41_ev, training_lines=[r['tokens'] for r in _v41_cal], training='calibration')
+_v41_r2 = T2.score_target2(_v41_ev, training_records=_v41_cal, training='calibration')
+_v41_v = {'T1': {'pooled': {k: _v41_r1['pooled'][k] for k in ('whole', 'facing')}},
+          'T2': {'kinds': _v41_r2['kinds']}, 'T3': T3.score_target3(_v41_ev, run_nulls=False),
+          'T4': T4.score_target4(_v41_ev)}
+_v41_sc, _v41_err = _v41_call(RUN.score_comparator, _v41_tr, 'currierB_primary', 'fixed_natural_text', _v41_v, n_null=0)
+check('v4.1 toy: score_comparator runs end to end on a toy comparator and returns T1-T4',
+      _v41_sc is not None and set(_v41_sc) == {'T1', 'T2', 'T3', 'T4'}
+      and _v41_sc['T4']['tokens'] == sum(len(r['tokens']) for r in _v41_ev)
+      and _v41_sc['T4']['is_fixed_text'] is True,
+      _v41_err or {k: _v41_sc[k] for k in ('T1', 'T2', 'T3')})
+
+# (2) direct call, powered planted toy comparator, 3 nulls, workers 1 and 2 give identical output,
+#     and its T3 equals a direct score_target3 on the same evaluation lines
+_v41_pl = ([dict(r, arm='calibration', paragraph=r['page'] + '#0', turn_ok=True) for r in _v41_toy(12, 'K')]
+           + [dict(r, arm='evaluation', paragraph=r['page'] + '#0', turn_ok=True) for r in planted()])
+_v41_plev = SC.select_arm(_v41_pl, 'evaluation')
+_v41_direct = T3.score_target3(_v41_plev, n_null=3, workers=1)
+_v41_saved_w = RUN._WORKERS
+try:
+    RUN._WORKERS = 1
+    _v41_p1, _v41_e1 = _v41_call(RUN.score_comparator, _v41_pl, 'currierB_primary', 'generator',
+                                 {'T4': T4.score_target4(_v41_plev)}, n_null=3)
+    RUN._WORKERS = 2
+    _v41_p2, _v41_e2 = _v41_call(RUN.score_comparator, _v41_pl, 'currierB_primary', 'generator',
+                                 {'T4': T4.score_target4(_v41_plev)}, n_null=3)
+finally:
+    RUN._WORKERS = _v41_saved_w
+check('v4.1 toy: score_comparator on the powered planted toy runs 3 Target 3 nulls and matches direct score_target3',
+      _v41_p1 is not None and not _v41_direct['observed']['floor']['underpowered'] and 'nulls' in _v41_direct
+      and _v41_p1['T3'] == {'shows_split': _v41_direct.get('shows_split'),
+                            'status': _v41_direct.get('status', 'powered'),
+                            'selected_digraph': _v41_direct.get('selected_digraph')}
+      and _v41_p1['T4']['is_fixed_text'] is False,
+      _v41_e1 or {'comparator_T3': _v41_p1['T3'], 'direct_selected': _v41_direct.get('selected_digraph')})
+check('v4.1 toy: score_comparator output identical with _WORKERS 1 and 2',
+      _v41_p1 is not None and _v41_p2 is not None
+      and json.dumps(str_keys(_v41_p1), sort_keys=True) == json.dumps(str_keys(_v41_p2), sort_keys=True),
+      _v41_e1 or _v41_e2)
+
+# (3) phase_b end to end on a temporary directory of TOY comparator JSONL files (two toy families,
+#     two k each, primary pool only), with a toy stand-in for the Phase A result. The comparator
+#     loader gate labels its source 'study02_comparator_<family>', so STUDY02_AUTHORIZED is set for
+#     this call only and restored afterwards; only the toy files written here are read.
+_v41_root = Path(tempfile.mkdtemp(prefix='s2_toy_phase_b_'))
+for _fam in ('kalevala', 'timm'):
+    for _k in range(2):
+        _p = _v41_root / _fam / 'currierB_primary' / f'{_k}.jsonl'
+        _p.parent.mkdir(parents=True, exist_ok=True)
+        _p.write_text(''.join(json.dumps({'bifolio': r['bifolio'], 'arm': r['arm'], 'page': r['page'],
+                                          'paragraph': int(r['paragraph'].split('#')[1]), 'line_in_paragraph': 1,
+                                          'turn_ok': True, 'tokens': r['tokens']}) + '\n' for r in _v41_tr))
+_v41_pa = {'decision': {'proceed_phase_B': True, 'primary_exit_ramp': {'abort': False},
+                        'currierA_exit_ramp': {'abort': False}},
+           'strata': {p: {'evaluation': _v41_v} for p in RUN.STRATA}}
+_v41_pa['strata'][RUN.PRIMARY]['full_pool_descriptive'] = _v41_v
+_v41_env_saved = os.environ.get('STUDY02_AUTHORIZED')
+os.environ['STUDY02_AUTHORIZED'] = '1'
+try:
+    _v41_pb, _v41_pberr = _v41_call(RUN.phase_b, _v41_root, _v41_pa, n_null=0)
+finally:
+    if _v41_env_saved is None:
+        os.environ.pop('STUDY02_AUTHORIZED', None)
+    else:
+        os.environ['STUDY02_AUTHORIZED'] = _v41_env_saved
+_v41_ok = False
+_v41_detail = _v41_pberr
+if _v41_pb is not None:
+    try:
+        _fams = _v41_pb['families']
+        _v41_ok = (set(_fams) == {'kalevala', 'timm'}
+                   and all(set(_fams[f]['strata']) == {'currierB_primary'} for f in _fams)
+                   and all(_fams[f]['strata']['currierB_primary']['aggregate']['K_eff'] == 2 for f in _fams)
+                   and all(len(_fams[f]['strata']['currierB_primary']['per_k']) == 2 for f in _fams)
+                   and all(set(x) == {'T1', 'T2', 'T3', 'T4'}
+                           for f in _fams for x in _fams[f]['strata']['currierB_primary']['per_k'])
+                   and 'kalevala' in _v41_pb['full_pool_descriptive_5_5']
+                   and 'timm' not in _v41_pb['full_pool_descriptive_5_5'])
+        _v41_detail = {f: {s: d['verdict']['verdict'] for s, d in _fams[f]['strata'].items()} for f in _fams}
+    except Exception as e:
+        _v41_detail = f'{type(e).__name__}: {e}'
+check('v4.1 toy: phase_b runs end to end on toy comparator files (2 families x 2 k) incl. the 5.5 descriptive path',
+      _v41_ok, _v41_detail)
+check('v4.1 toy: STUDY02_AUTHORIZED restored after the phase_b toy',
+      os.environ.get('STUDY02_AUTHORIZED') == _v41_env_saved)
+
 out = {'n': len(RESULTS), 'passed': sum(r['pass'] for r in RESULTS), 'failed': sum(not r['pass'] for r in RESULTS),
        'results': RESULTS}
 dest = HERE.parent / 'scoring_tests' / 'toy_test_results.json'
```

## Static check (pyflakes 4.1.0)

```
pyflakes 4.1.0 (uv tool run pyflakes)
=== scripts_v4
scripts_v4/s2_common.py:13:1: 'os' imported but unused
scripts_v4/s2_common.py:13:1: 'random' imported but unused
scripts_v4/s2_comparators_f1.py:84:5: local variable 't' is assigned to but never used
scripts_v4/s2_reproduce_published.py:16:1: 're' imported but unused
scripts_v4/s2_run_study02.py:168:54: undefined name 'workers'
scripts_v4/s2_run_study02.py:206:5: local variable 'workers' is assigned to but never used
scripts_v4/s2_score_common.py:175:9: 'hashlib as _h' imported but unused
scripts_v4/s2_smoke_tests.py:9:1: 'random' imported but unused
scripts_v4/s2_target3_network.py:237:5: local variable 'full' is assigned to but never used
scripts_v4/s2_timm_wrapper.py:16:1: 'os' imported but unused
=== scripts_v4_1
scripts_v4_1/s2_common.py:13:1: 'os' imported but unused
scripts_v4_1/s2_common.py:13:1: 'random' imported but unused
scripts_v4_1/s2_comparators_f1.py:84:5: local variable 't' is assigned to but never used
scripts_v4_1/s2_reproduce_published.py:16:1: 're' imported but unused
scripts_v4_1/s2_run_study02.py:206:5: local variable 'workers' is assigned to but never used
scripts_v4_1/s2_score_common.py:175:9: 'hashlib as _h' imported but unused
scripts_v4_1/s2_smoke_tests.py:9:1: 'random' imported but unused
scripts_v4_1/s2_target3_network.py:237:5: local variable 'full' is assigned to but never used
scripts_v4_1/s2_timm_wrapper.py:16:1: 'os' imported but unused
```

The only undefined name in v4 was `workers` at runner l.168. In v4.1 it is gone. The unused local
`workers = _WORKERS` at `phase_b` l.206 remains; harmless, left unchanged to keep the fix to one line.
All other reports are unused imports/locals already present in v3.

## Test results

- Toy: **106/106** (101 v4 tests unchanged and passing, plus 5 new v4.1 checks exercising
  `score_comparator` directly and `phase_b` end to end on toy comparator files).
- Negative control: v4.1 toys against the unfixed v4 runner: **102/106**, the four comparator/Phase B
  checks fail with `NameError: name 'workers' is not defined`.
- Smoke: **100/100**, byte-identical to v4 and v3.
- Both suites were run in fresh scratch copies (`/workspace/s2v41_work/`).

## Note on the phase_b toy

The comparator loader gate labels its source `study02_comparator_<family>`, so the `phase_b` toy sets
`STUDY02_AUTHORIZED=1` inside the test process for that one call and restores it afterwards (checked).
It reads only toy JSONL files written by the test into a temporary directory.
