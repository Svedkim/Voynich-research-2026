#!/usr/bin/env python3
"""EXPLORATORY: apply Study #2 band criteria (T1, T2) to check-2 corpora, against the Voynich
reference scored on the same check-2 layout (primary pool currierB_primary). Also per-k ranges."""
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
from pathlib import Path
r = json.loads(Path('/workspace/voynich/exploratory_2026-12-26/results/check2_results.json').read_text())
v = r['voynich_same_layout']['currierB_primary']
out = {}
for fam, s in r['prose'].items():
    if not s.get('K_eff'):
        continue
    b1 = T1.band_t1(s['T1_whole'], s['T1_facing'], v['T1_whole'], v['T1_facing'])
    b2 = T2.band_t2(s['T2_ordinary'], s['T2_turn'], v['T2_ordinary'], v['T2_turn']) if s['T2_turn'] is not None else None
    rng = lambda f: (round(min(f(x) for x in s['per_k']), 2), round(max(f(x) for x in s['per_k']), 2))
    out[fam] = {'T1': 'PASS' if b1['pass'] else 'FAIL', 'T2': ('PASS' if b2['pass'] else 'FAIL') if b2 else None,
                'T1_clauses': {k: b1[k] for k in b1 if k.startswith('clause')},
                'T2_clauses': {k: b2[k] for k in b2 if k.startswith('clause')} if b2 else None,
                'per_k_range_drop': rng(lambda x: x['T2']['ordinary'] - x['T2']['turn']),
                'per_k_range_gap': rng(lambda x: x['T1']['facing'] - x['T1']['whole'])}
    print(fam, out[fam]['T1'], out[fam]['T2'], 'drop range', out[fam]['per_k_range_drop'], 'gap range', out[fam]['per_k_range_gap'])
vv = r['voynich_same_layout']
for p, s in vv.items():
    print('Voynich', p, 'drop per k', [round(x['T2']['ordinary'] - x['T2']['turn'], 2) for x in s['per_k']], 'gap per k', [round(x['T1']['facing'] - x['T1']['whole'], 2) for x in s['per_k']])
Path('/workspace/voynich/exploratory_2026-12-26/results/check2_bands.json').write_text(json.dumps(out, indent=1))
