"""Study #4 addendum - CAR estimator access and descriptive diagnostics.

DRAFT ADDENDUM code. new_test_authorized: false.

The estimator itself is car_core.car() from the byte-identical copy of the runbook's car_core.py
(SHA-256 db7a489a...01d). Nothing in it is changed. `score_events` calls it unchanged and adds
only descriptive quantities required by prereg section 9.5 / 14 (training-support share, interval
width) by replaying the same fold arithmetic; the replayed delta must equal car()'s delta bitwise,
otherwise the run stops.
"""
import math
from collections import defaultdict
import numpy as np
import s4_common as S
CORE = S.CORE

def training_support(ev):
    """Replay of car()'s fold scoring (same arithmetic, same order) that also counts, among scored
    events, those whose test token had < 2 training occurrences (mapped to <RARE_OR_UNSEEN>)."""
    byb = defaultdict(list)
    for e in ev: byb[e[0]].append(e)
    bifs = sorted(byb)
    tokN = defaultdict(int); famC = defaultdict(lambda: np.zeros(3))
    for e in ev: tokN[e[1]] += 1; famC[e[2]][e[3]] += 1
    d_by = {}; rare = 0; scored = 0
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
            f0 = famTr[e[2]]
            if f0.sum() <= 0: continue
            unseen = tokTr.get(e[1], 0) < 2
            c = e[1] if not unseen else '<RARE_OR_UNSEEN>'
            f1 = enh.get((e[2], c), np.zeros(3))
            p0 = (f0[e[3]] + .5) / (f0.sum() + 1.5); p1 = (f1[e[3]] + .5) / (f1.sum() + 1.5)
            ds.append(math.log(p1) - math.log(p0))
            scored += 1; rare += int(unseen)
        if ds: d_by[b] = ds
    con = sorted(d_by)
    if not con:
        return dict(delta_replay=None, rare_share=None)
    s = np.array([math.fsum(d_by[b]) for b in con]); n = np.array([len(d_by[b]) for b in con])
    return dict(delta_replay=float(s.sum() / int(n.sum())), rare_share=rare / scored if scored else None,
                rare_scored=rare)

def bootstrap_upper(ev, seed=S.SEED, n_boot=S.N_BOOT):
    """Descriptive only: the 9500th ascending bootstrap replicate (upper one-sided 95% bound), from
    the same replicate sequence car() uses. Never used in any decision rule."""
    byb = defaultdict(list)
    for e in ev: byb[e[0]].append(e)
    # replicate car()'s per-bifolio sums by rerunning its scoring logic through training_support? No:
    # recompute d_by exactly as car() does, without the rare counter.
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
            f0 = famTr[e[2]]
            if f0.sum() <= 0: continue
            c = e[1] if tokTr.get(e[1], 0) >= 2 else '<RARE_OR_UNSEEN>'
            f1 = enh.get((e[2], c), np.zeros(3))
            p0 = (f0[e[3]] + .5) / (f0.sum() + 1.5); p1 = (f1[e[3]] + .5) / (f1.sum() + 1.5)
            ds.append(math.log(p1) - math.log(p0))
        if ds: d_by[b] = ds
    con = sorted(d_by)
    if not con: return None
    s = np.array([math.fsum(d_by[b]) for b in con]); n = np.array([len(d_by[b]) for b in con])
    B = len(con)
    g = np.random.Generator(np.random.PCG64(seed))
    reps = np.sort([s[k].sum() / n[k].sum() for k in (g.integers(0, B, size=B) for _ in range(n_boot))])
    return float(reps[9499])          # 9500th ascending, 1-indexed

def score_events(ev, seed=S.SEED, n_boot=S.N_BOOT, diagnostics=True):
    """Run the unchanged estimator on an event list; attach descriptive diagnostics."""
    r = dict(CORE.car(ev, seed=seed, n_boot=n_boot))
    if diagnostics and r['N']:
        ts = training_support(ev)
        if ts['delta_replay'] != r['delta']:
            raise SystemExit('STOP: diagnostic replay differs from car() delta (%r vs %r)' % (ts['delta_replay'], r['delta']))
        ub = bootstrap_upper(ev, seed, n_boot)
        r.update(training_support_rare_share=ts['rare_share'], UB_descriptive=ub,
                 interval_width_descriptive=(None if ub is None else ub - r['LB']),
                 events_per_bifolio=r['N'] / r['B'])
    for k in ('delta', 'LB', 'p_boot'):
        if r.get(k) is not None and not math.isfinite(r[k]):
            raise SystemExit('STOP: non-finite %s' % k)
    return r

def r1_events(records, fam, keep=lambda d: True):
    return CORE.events(records, fam, keep=keep)
