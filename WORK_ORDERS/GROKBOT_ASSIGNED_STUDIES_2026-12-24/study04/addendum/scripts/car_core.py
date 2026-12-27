"""CAR-R1D1 frozen estimator, parametrised so robustness arms reuse it unchanged.
Inputs: step4a records (list of dicts) and step4b CSV path. Python>=3.10, NumPy>=1.24."""
import csv, json, re, math
import numpy as np
from collections import defaultdict

def load_families(step4b_csv):
    fam = {}
    with open(step4b_csv, encoding='utf-8-sig') as f:          # file has a BOM
        for r in csv.DictReader(f):
            t = r['three_layer_profile'] if r['three_layer_valid'] == 'True' else 'UNPARSED'
            s = r['soft_hard_pattern'] if r['soft_hard_valid'] == 'True' else 'UNPARSED'
            if int(r['slot_parse_count'] or 0) > 0:
                o = ';'.join(sorted({','.join(re.findall(r'(\d+):', p)) for p in r['slot_parses'].split(' | ')}))
            else:
                o = 'UNPARSED'
            fam[r['token']] = f'TLP={t}|SHP={s}|OCC={o}'
    return fam

def load_step4a(path):
    return [json.loads(l) for l in open(path, encoding='utf-8')]

def events(records, fam, keep=lambda rec: True):
    """OPEN=0, INTERIOR=1, LANDING=2. P0 lines, paragraph_start False; antepenult+penult excluded."""
    ev = []
    for d in records:
        if d['locus_type'] != 'P0' or d['paragraph_start'] is not False or not keep(d):
            continue
        T = d['tokens']; n = len(T)
        if n == 0: continue
        lab = [(0, 0)] + [(i, 1) for i in range(1, n - 3)] + ([(n - 1, 2)] if n >= 2 else [])
        for i, s in lab:
            if T[i] in fam:
                ev.append((d['physical_bifolio'], T[i], fam[T[i]], s, (d['currier_language'], d['illustration_code'], d['lfd_hand'])))
    return ev

def car(ev, seed=20260813, n_boot=10000, score=lambda e: True):
    """score: optional filter on events that are SCORED (training always uses all events of ev except the held-out bifolio)."""
    byb = defaultdict(list)
    for e in ev: byb[e[0]].append(e)
    bifs = sorted(byb)
    tokN = defaultdict(int); famC = defaultdict(lambda: np.zeros(3))
    for e in ev: tokN[e[1]] += 1; famC[e[2]][e[3]] += 1
    d_by = {}
    for b in bifs:
        test = byb[b]
        tokTr = dict(tokN)
        for e in test: tokTr[e[1]] -= 1
        famTr = {k: v.copy() for k, v in famC.items()}
        for e in test: famTr[e[2]][e[3]] -= 1
        enh = defaultdict(lambda: np.zeros(3))
        for e in ev:
            if e[0] == b: continue
            c = e[1] if tokTr[e[1]] >= 2 else '<RARE_OR_UNSEEN>'
            enh[(e[2], c)][e[3]] += 1
        ds = []
        for e in test:
            if not score(e): continue
            f0 = famTr[e[2]]
            if f0.sum() <= 0: continue                     # family unseen in training -> not scored
            c = e[1] if tokTr.get(e[1], 0) >= 2 else '<RARE_OR_UNSEEN>'
            f1 = enh.get((e[2], c), np.zeros(3))
            p0 = (f0[e[3]] + .5) / (f0.sum() + 1.5); p1 = (f1[e[3]] + .5) / (f1.sum() + 1.5)
            ds.append(math.log(p1) - math.log(p0))       # = logloss(R1) - logloss(R1+token)
        if ds: d_by[b] = ds
    con = sorted(d_by)
    if not con:
        return dict(N=0, B=0, delta=None, LB=None, p_boot=None, events=len(ev))
    s = np.array([math.fsum(d_by[b]) for b in con]); n = np.array([len(d_by[b]) for b in con])
    N = int(n.sum()); B = len(con); delta = float(s.sum() / N)
    g = np.random.Generator(np.random.PCG64(seed))
    reps = np.sort([s[k].sum() / n[k].sum() for k in (g.integers(0, B, size=B) for _ in range(n_boot))])
    p_boot = (1 + int((reps <= 0).sum())) / (n_boot + 1)
    return dict(N=N, B=B, delta=delta, LB=float(reps[499]), p_boot=p_boot, events=len(ev),
                bifolios_total=len(bifs))
