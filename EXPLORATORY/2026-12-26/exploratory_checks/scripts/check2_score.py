#!/usr/bin/env python3
"""EXPLORATORY check 2: score sentence-line and flowed prose corpora with Study #2 locked T1/T2,
plus a Voynich reference laid onto the same check-2 layout (ZL Step 4A lines of each Study #2 pool,
in reading order, disjoint chunks of 288 lines)."""
import sys, json, statistics
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
from check2_build import SLOTS, N_LINES
from pathlib import Path

OUT = Path('/workspace/voynich/exploratory_2026-12-26/corpora_check2')

def score_recs(recs):
    cal = SC.select_arm(recs, 'calibration')
    ev = SC.select_arm(recs, 'evaluation')
    r1 = T1.score_target1(ev, training_lines=[r['tokens'] for r in cal], training='calibration')['pooled']
    r2 = T2.score_target2(ev, training_records=cal, training='calibration')
    return {'T1': {'whole': r1['whole']['pct'], 'facing': r1['facing']['pct'], 'swaps': r1.get('swaps')},
            'T2': {'ordinary': r2['kinds']['space']['score_pct'], 'turn': r2['kinds']['turn']['score_pct'],
                   'n_space': r2['kinds']['space']['eligible_joins'], 'n_turn': r2['kinds']['turn']['eligible_joins']}}

def summarize(per_k):
    def med(f):
        vals = [f(x) for x in per_k if f(x) is not None]
        return statistics.median(vals) if vals else None
    W = med(lambda x: x['T1']['whole']); F = med(lambda x: x['T1']['facing'])
    O = med(lambda x: x['T2']['ordinary']); T = med(lambda x: x['T2']['turn'])
    return {'K_eff': len(per_k), 'T1_whole': W, 'T1_facing': F, 'T1_gap': (F - W) if W is not None and F is not None else None,
            'T2_ordinary': O, 'T2_turn': T, 'T2_drop': (O - T) if O is not None and T is not None else None,
            'per_k': per_k}

res = {'label': 'EXPLORATORY', 'prose': {}, 'voynich_same_layout': {}}
for d in sorted(p for p in OUT.iterdir() if p.is_dir()):
    files = sorted(d.glob('*.jsonl'), key=lambda p: int(p.stem))
    per_k = [score_recs(SC.comparator_records(f, 'exploratory_comparator')) for f in files]
    if not per_k:
        res['prose'][d.name] = {'K_eff': 0}
        print(d.name, 'no corpus'); continue
    s = summarize(per_k)
    res['prose'][d.name] = s
    print(f"{d.name:36s} K={s['K_eff']:2d} whole={s['T1_whole']:.2f} facing={s['T1_facing']:.2f} gap={s['T1_gap']:.2f} "
          f"ord={s['T2_ordinary']:.2f} turn={s['T2_turn'] if s['T2_turn'] is None else round(s['T2_turn'],2)} drop={s['T2_drop'] if s['T2_drop'] is None else round(s['T2_drop'],2)}", flush=True)

for pool in STRATA:
    full = SC.voynich_records(SC.pool_bifolios(pool, 'full'), 'exploratory_voynich')
    per_k = []
    for k in range(len(full) // N_LINES):
        chunk = full[k * N_LINES:(k + 1) * N_LINES]
        recs = [dict(s, tokens=list(r['tokens']), marked=[], order=i, locus_no=None) for i, (s, r) in enumerate(zip(SLOTS, chunk))]
        per_k.append(score_recs(recs))
    s = summarize(per_k)
    res['voynich_same_layout'][pool] = s
    print(f"VOYNICH {pool:28s} K={s['K_eff']:2d} whole={s['T1_whole']:.2f} facing={s['T1_facing']:.2f} gap={s['T1_gap']:.2f} "
          f"ord={s['T2_ordinary']:.2f} turn={s['T2_turn']:.2f} drop={s['T2_drop']:.2f}")
Path('/workspace/voynich/exploratory_2026-12-26/results/check2_results.json').write_text(json.dumps(res, indent=1, default=str))
