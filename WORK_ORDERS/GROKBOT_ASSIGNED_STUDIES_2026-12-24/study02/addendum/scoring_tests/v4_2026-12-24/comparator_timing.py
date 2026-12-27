"""Timing of Target 3 on Phase B COMPARATOR corpora written by the v3 writer tests (not Study #2
Voynich data). Observed analysis + a few nulls at the planned parallelism. Source label 'toy_timing'
passes the loader gate as a toy source; no Study #2 data is read."""
import sys, json, time, resource
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich-study2-prep/addendum/scripts_v4')
import s2_score_common as SC
import s2_target3_network as T3
W = T3.worker_cap()
cases = [
  ('cremma_diplomatic', 'currierB_primary', '/workspace/s2v3_work/writer_test_prose/cremma_diplomatic/currierB_primary/0.jsonl', 'evaluation'),
  ('naibbe', 'currierB_strict_holdout', '/workspace/s2v3_work/writer_test_gen/naibbe/currierB_strict_holdout/0.jsonl', 'evaluation'),
]
out = {'workers': W, 'cases': []}
for fam, pool, path, scope in cases:
    recs = SC.comparator_records(path, 'toy_timing_comparator')
    ev = SC.select_arm(recs, scope)
    t = time.time(); r = T3.score_target3(ev, run_nulls=False); t_obs = time.time() - t
    frags = T3.fragments_from_records(ev)
    t = time.time(); S1 = T3.null_S_lists(frags, 3, 'page', 1); t_ser = time.time() - t
    t = time.time(); Sp = T3.null_S_lists(frags, 3, 'page', W); t_par = time.time() - t
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576
    cpeak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1048576
    c = {'family': fam, 'pool': pool, 'scope': scope, 'path': path, 'n_lines_total': len(recs), 'n_lines_scored': len(ev),
         'largest_component': r['observed']['largest_component'], 'floor': r['observed']['floor'],
         'selected': r['observed']['selected'] and r['observed']['selected']['digraph'],
         'observed_seconds': round(t_obs, 2), 'nulls_3plus3_serial_seconds': round(t_ser, 2),
         'nulls_3plus3_parallel_seconds': round(t_par, 2), 'S_serial': S1, 'S_parallel': Sp,
         'serial_equals_parallel': S1 == Sp, 'parent_peak_rss_gb': round(peak, 3), 'child_peak_rss_gb': round(cpeak, 3)}
    print(json.dumps(c), flush=True)
    out['cases'].append(c)
open('/workspace/s2v4_work/comparator_timing.json', 'w').write(json.dumps(out, indent=1) + '\n')
