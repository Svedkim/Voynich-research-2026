"""v3 serial reference: S for PN04 nulls via the v3 loop [analyze(d)['S'] for d in null_documents(...)]."""
import sys, json, time
sys.dont_write_bytecode = True
src = open('/workspace/s2v4_work/pn04_v4.py').read().split('mode = sys.argv[2]')[0]
sys.argv = ['x', '/workspace/voynich-study2-prep/addendum/scripts_v3']
exec(src)
frags = load()
n = 3
out = {}
t = time.time()
for kind in ('variable', 'fixed'):
    out[kind] = [T3.analyze(d)['S'] for d in T3.null_documents(frags, kind, n, 'page')]
dt = time.time() - t
res = {'code': 'scripts_v3', 'workers': 1, 'n_per_kind': n, 'S': out, 'seconds': round(dt, 1), 'peak_rss_gb': round(peak_gb(), 3)}
print(json.dumps(res))
open('/workspace/s2v4_work/pn04_nulls_v3_serial.json', 'w').write(json.dumps(res, indent=1) + '\n')
