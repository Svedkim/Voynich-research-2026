"""CAR-R1D1R robustness driver.  python3 car_robust.py --inputs INPUTS_DIR --ivtff IVTFF_DIR --out OUT_DIR
INPUTS_DIR = the handoff INPUTS folder (step4a jsonl + step4b csv); IVTFF_DIR holds ZL3b-n.txt, IT2a-n.txt, RF1b-e.txt."""
import argparse, hashlib, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import car_core as C
from ivtff_parse import parse

SHA = {'voynich_step4a_line_records_v0.6.jsonl': '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b',
       'voynich_step4b_token_types_v0.7(1).csv': 'd36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a',
       'ZL3b-n.txt': 'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc',
       'IT2a-n.txt': '7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5',
       'RF1b-e.txt': 'e7d3238e35743e06c63367a933909ec37b1e2de7ada3a1b449447eafa1918782'}
KNOWN = dict(N=18983, B=50, delta=0.014475086367733125, LB=0.008430004866682158)
FAMILY = ['T_IT', 'T_RF', 'L_A', 'L_B', 'S_H', 'S_NONH']        # the Holm family (FWER 0.05), fixed before any run
FWER = 0.05; MIN_B = 8; ATTEN = 0.5

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def holm(p, alpha):
    order = sorted(p, key=lambda k: (p[k], k)); m = len(order); rej = {}; still = True
    for i, k in enumerate(order):
        still = still and p[k] < alpha / (m - i); rej[k] = still
    return rej
def retokenise(recs, path):
    P = {x['locus']: x['tokens'] for x in parse(path)}
    out = [dict(d, tokens=P[d['locus_id'].split(',')[0]]) for d in recs if d['locus_id'].split(',')[0] in P]
    return out, len(recs) - len(out)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--inputs', required=True); ap.add_argument('--ivtff', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    if os.path.exists(a.out): sys.exit('REFUSE: %s exists (never overwrite)' % a.out)
    paths = {k: os.path.join(a.inputs if k.startswith('voynich') else a.ivtff, k) for k in SHA}
    got = {k: sha(p) for k, p in paths.items()}; bad = [k for k in SHA if got[k] != SHA[k]]
    if bad: sys.exit('STOP: checksum mismatch %s' % bad)
    os.makedirs(a.out)
    fam = C.load_families(paths['voynich_step4b_token_types_v0.7(1).csv']); recs = C.load_step4a(paths['voynich_step4a_line_records_v0.6.jsonl'])
    res = {}; t0 = time.time()
    # ---- S1 sanity: the frozen result, exactly
    ev_ref = C.events(recs, fam); res['REF'] = C.car(ev_ref)
    exact = all(res['REF'][k] == v for k, v in KNOWN.items())
    # ---- S2 parser bridge: ZL3b re-tokenised by ivtff_parse must give identical tokens and the identical result
    zl, miss = retokenise(recs, paths['ZL3b-n.txt'])
    ident = miss == 0 and all(x['tokens'] == y['tokens'] for x, y in zip(zl, recs))
    res['REF_ZL_REBUILT'] = C.car(C.events(zl, fam))
    bridge = ident and all(res['REF_ZL_REBUILT'][k] == res['REF'][k] for k in ('N', 'B', 'delta', 'LB'))
    if not (exact and bridge):
        json.dump(dict(status='INVALID: sanity failed', exact=exact, bridge=bridge, results=res), open(os.path.join(a.out, 'car_robustness_result.json'), 'x'), indent=1)
        sys.exit('STOP: sanity step failed (exact=%s bridge=%s); no robustness arm is interpretable' % (exact, bridge))
    # ---- transcription arms (same lines, same metadata, only the token strings change)
    cov = {}
    for arm, f in (('T_IT', 'IT2a-n.txt'), ('T_RF', 'RF1b-e.txt')):
        alt, miss = retokenise(recs, paths[f]); ev = C.events(alt, fam); res[arm] = C.car(ev)
        cov[arm] = dict(missing_loci=miss, events=len(ev), events_ref=len(ev_ref),
                        lines_identical_to_ZL=sum(x['tokens'] == y['tokens'] for x, y in zip(alt, [r for r in recs if r['locus_id'].split(',')[0] in {z['locus_id'].split(',')[0] for z in alt}])))
    # ---- split arms: subset-native (train and score inside the subset; leave-one-bifolio-out; same seed)
    sub = lambda f: C.car(C.events(recs, fam, keep=f))
    res['L_A'] = sub(lambda d: d['currier_language'] == 'A'); res['L_B'] = sub(lambda d: d['currier_language'] == 'B')
    res['S_H'] = sub(lambda d: d['illustration_code'] == 'H'); res['S_NONH'] = sub(lambda d: d['illustration_code'] != 'H')
    # ---- descriptive (never in the Holm family)
    desc = {}
    for s_ in ('S', 'B', 'P', 'T', 'C', 'A'): desc['S_%s' % s_] = sub(lambda d, s_=s_: d['illustration_code'] == s_)
    for h in ('1', '2', '3', '4', '5'): desc['HAND_%s' % h] = sub(lambda d, h=h: d['lfd_hand'] == h)
    for s_ in ('H', 'S', 'B', 'P', 'T'): desc['DROP_S_%s' % s_] = sub(lambda d, s_=s_: d['illustration_code'] != s_)
    for lab, fn in (('SCOREONLY_L_A', lambda e: e[4][0] == 'A'), ('SCOREONLY_L_B', lambda e: e[4][0] == 'B'),
                    ('SCOREONLY_S_H', lambda e: e[4][1] == 'H'), ('SCOREONLY_S_NONH', lambda e: e[4][1] != 'H')):
        desc[lab] = C.car(ev_ref, score=fn)
    for k, v in desc.items(): v['evaluable'] = bool(v['B'] >= MIN_B)
    # ---- decision
    p = {k: res[k]['p_boot'] if res[k]['N'] else 1.0 for k in FAMILY}; rej = holm(p, FWER)
    d0 = res['REF']['delta']; cls = {}
    for k in FAMILY:
        r = res[k]
        if r['B'] < MIN_B: c = 'NOT_EVALUABLE'
        elif rej[k] and r['delta'] >= ATTEN * d0: c = 'POS'
        elif rej[k]: c = 'POS_ATTENUATED'
        elif r['delta'] is not None and r['delta'] > 0: c = 'DIR'
        else: c = 'NEG'
        cls[k] = dict(cls=c, p_boot=p[k], holm_reject=rej[k], ratio_to_ref=(None if r['delta'] is None else r['delta'] / d0))
    def axis(a_, b_):
        x, y = cls[a_]['cls'], cls[b_]['cls']
        if x == 'POS' and y == 'POS': return 'CONFIRMED'
        if x.startswith('POS') or y.startswith('POS'): return 'WEAKENED'
        return 'NOT_REPRODUCED'
    ax = dict(transcription=axis('T_IT', 'T_RF'), currier=axis('L_A', 'L_B'), section=axis('S_H', 'S_NONH'))
    nr = sum(v == 'NOT_REPRODUCED' for v in ax.values())
    overall = ('CONFIRMED' if all(v == 'CONFIRMED' for v in ax.values()) else
               'NOT_REPRODUCED' if (ax['transcription'] == 'NOT_REPRODUCED' or nr >= 2) else 'WEAKENED')
    out = dict(status='OK', sanity=dict(exact=exact, known=KNOWN, parser_bridge=bridge), input_sha256=got, results=res, coverage=cov,
               holm_family=FAMILY, fwer=FWER, per_arm=cls, axes=ax, overall=overall, descriptive=desc, seconds=round(time.time() - t0, 1),
               python=sys.version.split()[0], numpy=np.__version__)
    json.dump(out, open(os.path.join(a.out, 'car_robustness_result.json'), 'x'), indent=1)
    with open(os.path.join(a.out, 'car_robustness_table.tsv'), 'x') as f:
        f.write('arm\trole\tN\tB\tdelta\tLB95\tp_boot\tholm_reject\tclass\tratio_to_ref\n')
        for k in ['REF', 'REF_ZL_REBUILT'] + FAMILY:
            r = res[k]; c = cls.get(k, {})
            f.write('%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' % (k, 'family' if k in FAMILY else 'sanity', r['N'], r['B'], r['delta'], r['LB'], r['p_boot'],
                                                                  c.get('holm_reject', ''), c.get('cls', ''), c.get('ratio_to_ref', '')))
        for k, r in desc.items():
            f.write('%s\tdescriptive\t%s\t%s\t%s\t%s\t%s\t\t%s\t\n' % (k, r['N'], r['B'], r['delta'], r['LB'], r['p_boot'], 'evaluable' if r['evaluable'] else 'B<8: no inference'))
    print(json.dumps(dict(overall=overall, axes=ax, per_arm={k: v['cls'] for k, v in cls.items()}), indent=1))
if __name__ == '__main__': main()
