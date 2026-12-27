"""Study #4 addendum - toy tests on small hand-built inputs with known answers.

DRAFT ADDENDUM code. new_test_authorized: false.
No Voynich arm, stratum or control is scored. Real files are touched only for: hash checks,
metadata-only template/fitting-scope checks (bifolio membership, line counts, token counts,
median eligible-event counts), the Caesar loader token count/pin check, and the runner refusal.
"""
import json, math, os, subprocess, sys, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np
import s4_common as S, s4_estimator as E, s4_decisions as D, s4_generic_family as G
import s4_coverage_paired as CP, s4_caesar as CAE, s4_layout_chunks as L
import s4_fitting_scope as FS, s4_comparable as CMP, s4_control_corpora as CC, s4_arms as AR, s4_prescoring as PS

RESULTS = []
def check(name, cond, detail=None):
    RESULTS.append(dict(test=name, passed=bool(cond), detail=detail))

def brute_car(ev):
    """Independent brute-force CAR (counts recomputed from scratch per fold)."""
    bifs = sorted({e[0] for e in ev})
    d_by = {}
    for b in bifs:
        train = [e for e in ev if e[0] != b]
        ds = []
        for e in [e for e in ev if e[0] == b]:
            f0 = [t for t in train if t[2] == e[2]]
            if not f0: continue
            tokcount = sum(1 for t in train if t[1] == e[1])
            if tokcount >= 2:
                f1 = [t for t in f0 if t[1] == e[1]]
            else:
                f1 = [t for t in f0 if sum(1 for u in train if u[1] == t[1]) < 2]
            p0 = (sum(1 for t in f0 if t[3] == e[3]) + .5) / (len(f0) + 1.5)
            p1 = (sum(1 for t in f1 if t[3] == e[3]) + .5) / (len(f1) + 1.5)
            ds.append(math.log(p1) - math.log(p0))
        if ds: d_by[b] = ds
    N = sum(len(v) for v in d_by.values())
    return (math.fsum(math.fsum(v) for v in d_by.values()) / N if N else None), N, len(d_by)

def toy_events(seed=1, nb=10, per=12):
    rng = random.Random(seed)
    toks = ['daiin', 'chol', 'shedy', 'qokedy', 'ol', 'chey', 'dar']
    fam = {t: 'F%d' % (i % 3) for i, t in enumerate(toks)}
    ev = []
    for b in range(nb):
        for j in range(per):
            t = rng.choice(toks); s = rng.randrange(3)
            ev.append(('B%02d' % b, t, fam[t], s, (None, None, None)))
    return ev

def rec(locus, bif, toks, pstart=False, cur='A', ill='H', lt='P0'):
    return dict(locus_id=locus + ',@P0', locus_type=lt, tokens=list(toks), paragraph_start=pstart,
                physical_bifolio=bif, currier_language=cur, illustration_code=ill, lfd_hand='1',
                page_id=locus.split('.')[0])

def main():
    # ---------- estimator
    ev = toy_events()
    r = S.CORE.car(ev)
    bd, bN, bB = brute_car(ev)
    check('estimator: car() delta equals independent brute force', r['delta'] == bd and r['N'] == bN and r['B'] == bB,
          dict(car=r['delta'], brute=bd, N=r['N']))
    ts = E.training_support(ev)
    check('estimator: diagnostic replay equals car() delta', ts['delta_replay'] == r['delta'])
    # hand-computed 2-bifolio case: tokens perfectly predict state
    ev2 = []
    for b in ('X', 'Y'):
        for _ in range(3):
            ev2 += [(b, 'aa', 'F', 0, ()), (b, 'bb', 'F', 2, ())]
    # fold X: training = Y: family F counts [3,0,3]; token aa count 3 -> enh (aa) [3,0,0]; bb [0,0,3]
    # event aa OPEN: p0=(3.5)/7.5=..., p1=3.5/4.5 ; bb LANDING symmetric. d = log(3.5/4.5) - log(3.5/7.5) = log(7.5/4.5)
    r2 = S.CORE.car(ev2)
    check('estimator: hand-computed delta = log(7.5/4.5)', abs(r2['delta'] - math.log(7.5 / 4.5)) < 1e-15,
          dict(delta=r2['delta'], expected=math.log(7.5 / 4.5), N=r2['N']))
    # rare rule: token seen once in training -> pooled
    ev3 = [('X', 'aa', 'F', 0, ()), ('Y', 'aa', 'F', 0, ()), ('Y', 'cc', 'F', 2, ()), ('X', 'cc', 'F', 2, ()),
           ('X', 'zz', 'F', 1, ()), ('Y', 'qq', 'F', 1, ())]
    bd3, _, _ = brute_car(ev3)
    check('estimator: rare/unseen pooling matches brute force', S.CORE.car(ev3)['delta'] == bd3)

    # events definition
    lines = [rec('f1r.1', 'A-2', ['a', 'b', 'c', 'd', 'e', 'f'], pstart=True),
             rec('f1r.2', 'A-2', ['a', 'b', 'c', 'd', 'e', 'f']),
             rec('f1r.3', 'A-2', ['a', 'b', 'c']),
             rec('f1r.4', 'A-2', ['a', 'b'], lt='P1')]
    famall = {t: 'F' for t in 'abcdef'}
    evs = S.CORE.events(lines, famall)
    # line2 n=6: pos0 OPEN, 1,2 INTERIOR, 5 LANDING -> 4; line3 n=3: pos0 OPEN, 2 LANDING -> 2
    check('events: paragraph-start dropped, non-P0 dropped, positions', len(evs) == 6 and [e[3] for e in evs] == [0, 1, 1, 2, 0, 2],
          [(e[1], e[3]) for e in evs])

    # ---------- Holm
    h = D.holm({'a': 0.001, 'b': 0.009, 'c': 0.02, 'd': 0.03, 'e': 0.04, 'f': 0.5})
    # thresholds .05/6=.00833, .05/5=.01, .05/4=.0125 -> c .02 fails, stop
    check('Holm: step-down stops at first failure', h == dict(a=True, b=True, c=False, d=False, e=False, f=False), h)
    h2 = D.holm({'a': 0.05 / 6, 'b': 0.9, 'c': 1, 'd': 1, 'e': 1, 'f': 1})
    check('Holm: strict < (p equal to 0.05/6 is not rejected)', h2['a'] is False, h2)
    h3 = D.holm({'a': 0.0083, 'b': 0.0095, 'c': 1, 'd': 1, 'e': 1, 'f': 1})
    check('Holm: second threshold 0.05/5 applies after first rejection', h3['a'] is True and h3['b'] is True, h3)

    # ---------- classes
    bar = S.ATTEN_BAR
    check('attenuation bar = 0.0072375431838665625', bar == 0.0072375431838665625, bar)
    C_ = lambda d, B=10: dict(delta=d, B=B)
    check('class POS', D.arm_class(C_(0.01), True) == 'POS')
    check('class POS at bar', D.arm_class(C_(bar), True) == 'POS')
    check('class POS_ATTENUATED', D.arm_class(C_(0.005), True) == 'POS_ATTENUATED')
    check('class DIR', D.arm_class(C_(0.02), False) == 'DIR')
    check('class NEG', D.arm_class(C_(-0.01), False) == 'NEG')
    check('class NEG delta 0', D.arm_class(C_(0.0), False) == 'NEG')
    check('class NOT_EVALUABLE B=7', D.arm_class(C_(0.02, 7), True) == 'NOT_EVALUABLE')

    # ---------- axes / overall / gate
    ax = lambda x, y: D.axis_from_classes(x, y)[0]
    check('axis CONFIRMED', ax('POS', 'POS') == 'CONFIRMED')
    check('axis WEAKENED (POS+ATT)', ax('POS', 'POS_ATTENUATED') == 'WEAKENED')
    check('axis WEAKENED (POS+NEG)', ax('POS', 'NEG') == 'WEAKENED')
    check('axis NOT_REPRODUCED', ax('DIR', 'NEG') == 'NOT_REPRODUCED')
    # corrected axis rule (prereg v3 9.2, Kim-approved 24 Dec 2026 19:30 Oslo, t3549u)
    for e in ('POS', 'POS_ATTENUATED'):
        check('axis v3: one NE + %s -> WEAKENED' % e, ax('NOT_EVALUABLE', e) == 'WEAKENED' and ax(e, 'NOT_EVALUABLE') == 'WEAKENED')
    for e in ('DIR', 'NEG'):
        check('axis v3: one NE + %s -> NOT_EVALUABLE' % e, ax('NOT_EVALUABLE', e) == 'NOT_EVALUABLE' and ax(e, 'NOT_EVALUABLE') == 'NOT_EVALUABLE')
    one_ne = [ax(x, y) for x in ('NOT_EVALUABLE',) for y in ('POS', 'POS_ATTENUATED', 'DIR', 'NEG')] + \
             [ax(x, 'NOT_EVALUABLE') for x in ('POS', 'POS_ATTENUATED', 'DIR', 'NEG')]
    check('axis v3: one NE arm never gives CONFIRMED or NOT_REPRODUCED',
          all(v not in ('CONFIRMED', 'NOT_REPRODUCED') for v in one_ne), one_ne)
    check('axis v3: CONFIRMED only when both arms POS',
          all((ax(x, y) == 'CONFIRMED') == (x == 'POS' and y == 'POS')
              for x in ('POS', 'POS_ATTENUATED', 'DIR', 'NEG') for y in ('POS', 'POS_ATTENUATED', 'DIR', 'NEG')))
    check('axis both NE', ax('NOT_EVALUABLE', 'NOT_EVALUABLE') == 'NOT_EVALUABLE')
    ov = lambda t, c, s: D.overall_from_axes(dict(transcription=t, currier=c, section=s))
    check('overall CONFIRMED', ov('CONFIRMED', 'CONFIRMED', 'CONFIRMED') == 'CONFIRMED')
    check('overall NOT REPRODUCED (transcription)', ov('NOT_REPRODUCED', 'CONFIRMED', 'CONFIRMED') == 'NOT REPRODUCED')
    check('overall NOT REPRODUCED (2 axes)', ov('WEAKENED', 'NOT_REPRODUCED', 'NOT_REPRODUCED') == 'NOT REPRODUCED')
    check('overall WEAKENED', ov('CONFIRMED', 'NOT_REPRODUCED', 'CONFIRMED') == 'WEAKENED')
    check('overall v3: NOT_EVALUABLE axis -> UNDERPOWERED', ov('CONFIRMED', 'NOT_EVALUABLE', 'CONFIRMED') == 'UNDERPOWERED')
    check('overall v3: NOT_EVALUABLE transcription axis -> UNDERPOWERED', ov('NOT_EVALUABLE', 'CONFIRMED', 'CONFIRMED') == 'UNDERPOWERED')
    check('overall v3: NOT_EVALUABLE + one NOT_REPRODUCED -> UNDERPOWERED (NE not counted as NR)',
          ov('CONFIRMED', 'NOT_EVALUABLE', 'NOT_REPRODUCED') == 'UNDERPOWERED')
    check('overall v3: NOT_EVALUABLE axis never NOT REPRODUCED unless an actual NR verdict applies',
          all(ov(t, c, s_) != 'NOT REPRODUCED' for t in ('CONFIRMED', 'WEAKENED', 'NOT_EVALUABLE')
              for c in ('CONFIRMED', 'WEAKENED', 'NOT_EVALUABLE') for s_ in ('CONFIRMED', 'WEAKENED', 'NOT_EVALUABLE')
              if 'NOT_EVALUABLE' in (t, c, s_)))
    check('overall v3: actual NOT REPRODUCED takes precedence over a NOT_EVALUABLE axis',
          ov('NOT_REPRODUCED', 'NOT_EVALUABLE', 'CONFIRMED') == 'NOT REPRODUCED' and
          ov('NOT_EVALUABLE', 'NOT_REPRODUCED', 'NOT_REPRODUCED') == 'NOT REPRODUCED')
    # Holm stays m = 6 when an arm is NOT_EVALUABLE
    res6 = {k: dict(delta=0.02, B=10, N=100, p_boot=0.001) for k in S.FAMILY}
    res6['S_NONH'] = dict(delta=0.02, B=7, N=50, p_boot=0.001)
    cf = D.classify_family(res6)
    res6b = dict(res6); res6b['S_NONH'] = dict(delta=0.02, B=10, N=50, p_boot=0.001)
    cfb = D.classify_family(res6b)
    check('Holm m = 6 kept when an arm is NOT_EVALUABLE (same rejections as all-evaluable)',
          cf['classes']['S_NONH'] == 'NOT_EVALUABLE' and
          {k: v['holm_reject'] for k, v in cf['per_arm'].items()} == {k: v['holm_reject'] for k, v in cfb['per_arm'].items()}
          and len(cf['per_arm']) == 6, cf['classes'])
    res6c = {k: dict(delta=0.02, B=10, N=100, p_boot=0.009) for k in S.FAMILY}
    res6c['S_NONH'] = dict(delta=0.02, B=7, N=50, p_boot=0.009)
    check('Holm m = 6 kept: p = 0.009 rejected by neither m=6 first step (0.00833) ',
          not any(v['holm_reject'] for v in D.classify_family(res6c)['per_arm'].values()))
    allpos = {k: 'POS' for k in S.FAMILY}
    AXC = dict(transcription='CONFIRMED', currier='CONFIRMED', section='CONFIRMED')
    g = lambda ok, cls, axes, overall, spec, hok=True: D.gate(ok, hok, cls, axes, overall, dict(status=spec))['label']
    check('gate PASS', g(True, allpos, AXC, 'CONFIRMED', 'SPECIFIC') == 'PASS')
    check('gate FAIL non-specific', g(True, allpos, AXC, 'CONFIRMED', 'NON_SPECIFIC') == 'FAIL')
    check('gate INVALID', g(False, allpos, AXC, 'CONFIRMED', 'SPECIFIC') == 'INVALID')
    check('gate INVALID hash', g(True, allpos, AXC, 'CONFIRMED', 'SPECIFIC', hok=False) == 'INVALID')
    AXW = dict(transcription='CONFIRMED', currier='NOT_REPRODUCED', section='CONFIRMED')
    check('gate SPLIT (axes disagree)', g(True, allpos, AXW, 'WEAKENED', 'SPECIFIC') == 'SPLIT')
    cw = dict(allpos, L_A='POS', L_B='NEG')
    check('gate SPLIT (within axis POS vs NEG)', g(True, cw, dict(AXC, currier='WEAKENED'), 'WEAKENED', 'SPECIFIC') == 'SPLIT')
    cm = dict(allpos, L_B='DIR')
    check('gate MIXED', g(True, cm, dict(AXC, currier='WEAKENED'), 'WEAKENED', 'SPECIFIC') == 'MIXED')
    cn = dict(allpos, S_H='NOT_EVALUABLE')
    check('gate UNDERPOWERED (arm NE)', g(True, cn, AXC, 'CONFIRMED', 'SPECIFIC') == 'UNDERPOWERED')
    check('gate UNDERPOWERED specificity NE (v2 edge case)', g(True, allpos, AXC, 'CONFIRMED', 'NOT_EVALUABLE') == 'UNDERPOWERED')
    check('gate FAIL beats UNDERPOWERED', g(True, cn, AXC, 'NOT REPRODUCED', 'SPECIFIC') == 'FAIL')
    axe = dict(AXC, section='NOT_EVALUABLE')
    check('gate v3: UNDERPOWERED overall (NOT_EVALUABLE axis)', g(True, cn, axe, 'UNDERPOWERED', 'SPECIFIC') == 'UNDERPOWERED')
    cne = dict(allpos, S_H='NOT_EVALUABLE', S_NONH='NOT_EVALUABLE')
    check('gate v3: both arms NE -> axis NE -> UNDERPOWERED',
          D.axis_from_classes('NOT_EVALUABLE', 'NOT_EVALUABLE')[0] == 'NOT_EVALUABLE' and
          g(True, cne, axe, ov('CONFIRMED', 'CONFIRMED', 'NOT_EVALUABLE'), 'SPECIFIC') == 'UNDERPOWERED')

    # ---------- generic family
    cases = [('daiin', 'EVA', 'LB=L56|F=K|L=K'), ('ol', 'EVA', 'LB=L12|F=V|L=K'), ('y', 'EVA', 'LB=L12|F=V|L=V'),
             ('chedy', 'EVA', 'LB=L56|F=K|L=V'), ('xokan', 'EVA', 'LB=L56|F=X|L=K'), ('qokeedy', 'EVA', 'LB=L7p|F=K|L=V'),
             ('ched\ue000', 'LATIN', 'LB=L56|F=K|L=X'), ('unde', 'LATIN', 'LB=L34|F=V|L=V'), ('kal', 'LATIN', 'LB=L34|F=K|L=K')]
    bad = [(t, a, G.generic_family(t, a), e) for t, a, e in cases if G.generic_family(t, a) != e]
    check('generic family: hand-built primary cases', not bad, bad)
    check('generic family: max 36 families', len(G.all_families()) == 36)
    check('sensitivity table: EVA u in V', G.generic_family('utah', 'EVA', 'sensitivity').endswith('F=V|L=K') or 'F=V' in G.generic_family('utah', 'EVA', 'sensitivity'))
    check('primary table: EVA u in X', 'F=X' in G.generic_family('utah', 'EVA', 'primary'))
    check('sensitivity table: CREMMA U+E000 in K', G.generic_family('a\ue000', 'LATIN', 'sensitivity') == 'LB=L12|F=V|L=K')
    check('primary table: CREMMA U+E000 in X', G.generic_family('a\ue000', 'LATIN', 'primary') == 'LB=L12|F=V|L=X')
    gf = G.GenericFamilies('EVA')
    check('generic mapping contains every non-empty token', ('anything' in gf) and ('' not in gf))

    # ---------- coverage + paired
    fam = {'aa': 'F1', 'bb': 'F1', 'cx': 'F2', 'dd': 'F2', 'ee': 'F1', 'ff': 'F2'}
    zl = [rec('f2r.1', 'A-2', ['aa', 'bb', 'cx', 'dd', 'ee', 'ff']),       # n=6: positions 0,1,2,5
          rec('f2r.2', 'A-2', ['aa', 'bb', 'dd', 'ee']),                  # n=4: positions 0,3
          rec('f2r.3', 'A-2', ['bb', 'cx', 'ee', 'ff', 'aa']),            # n=5: positions 0,1,4
          rec('f2r.4', 'A-2', ['aa', 'bb', 'dd', 'ee'], pstart=True)]
    alt = [rec('f2r.1', 'A-2', ['aa', 'bb', 'cx', 'dd', 'ee', 'zz']),      # zz no family
           rec('f2r.2', 'A-2', ['aa', 'bb', 'dd']),                       # token count differs
           rec('f2r.4', 'A-2', ['aa', 'bb', 'dd', 'ee'])]                 # f2r.3 missing
    amap = CP.align_alt(zl, alt)
    cov = CP.coverage(zl, amap, fam, alt_name='ALT')
    check('coverage: loci present/missing', cov['loci_present'] == 3 and cov['loci_missing'] == 1, cov)
    # eligible alt lines f2r.1 (4 positions, zz at pos5 no family -> 3 eligible, contains? zz no x), f2r.2 n=3: pos 0, 2 -> 2
    check('coverage: eligible events', cov['eligible_events'] == 5, cov['eligible_events'])
    check('coverage: no-family split', cov['no_family'] == 1 and cov['no_family_absent_from_step4b'] == 1, cov)
    P = CP.paired_positions(zl, alt, fam)
    # f2r.1 positions 0,1,2,5: pos5 alt zz no family -> paired 0,1,2 ; f2r.2 differs; f2r.3 missing
    check('paired: positions and unpaired line counts', P['counts']['paired_positions'] == 3 and
          P['counts']['lines_token_count_differs'] == 1 and P['counts']['lines_missing_in_alt'] == 1 and
          P['counts']['positions_family_ZL_only'] == 1, P['counts'])
    check('paired: same positions on both sides', len(P['events_zl']) == len(P['events_alt']) == 3)

    # ---------- Caesar cleaner on hand-built HTML
    h = '''<html><head><title>Caesar: Bellum Gallicum I</title></head><body><div class="page_wrapper">
    <h1>C. IVLI CAESARIS LIBER PRIMVS</h1><p class="internal_navigation"><a href="#1">1</a></p>
    <p>[<a name="1">1</a>] <font size=2>1</font> Gallia est omnis, divisa. <font size=2>2</font> Is M. Messala, [et P.] M. Pisone consulibus.</p>
    <p>[<a name="2">2</a>] C\u00e6sar v\u00e9nit; [delendum] finis.</p></div>
    <div class="footer"><p><a href="/caes.html">Caesar</a></p></div></body></html>'''
    toks = CAE.tokenize_normalized(CAE.clean_html(h))
    exp = ['gallia', 'est', 'omnis', 'divisa', 'is', 'm', 'messala', 'm', 'pisone', 'consulibus', 'caesar', 'venit', 'finis']
    check('Caesar cleaner: headings, nav, markers, brackets, footer removed; normalized', toks == exp, toks)

    # ---------- layout / blocks / corpora
    check('positions: n=6 -> 4 events; n=3 -> 2; n=1 -> 1', [len(L.positions(n)) for n in (6, 3, 1)] == [4, 2, 1])
    check('round half up', L.round_half_up(224.5) == 225 and L.round_half_up(175.5) == 176)
    template = [dict(n=6, paragraph_start=False, bifolio='X')] * 3 + [dict(n=6, paragraph_start=True, bifolio='X')]
    stream = ['t%d' % i for i in range(6 * 9 + 2)]
    lines, used = L.lay_stream(stream, template)
    check('layout: template repeated cyclically, partial tail discarded', len(lines) == 9 and used == 54 and
          lines[3]['paragraph_start'] and not lines[4]['paragraph_start'] and lines[7]['paragraph_start'], len(lines))
    # each non-pstart line of 6 tokens has 4 events; M=9 -> blocks close after 3 eligible lines (12 events)
    blocks, rem = L.cut_blocks(lines, 9)
    sizes = [sum(L.line_events(x) for x in b) for b in blocks]
    check('blocks: closed once >= M events', sizes == [12, 12] and rem == 2, dict(sizes=sizes, rem=rem))
    corps, info = L.fixed_text_corpora(list(range(7)), 3)
    check('fixed corpora: disjoint stretches of B_s blocks', [len(c) for c in corps] == [3, 3] and info['K_eff'] == 2 and info['blocks_unused_tail'] == 1, info)
    corps, info = L.fixed_text_corpora(list(range(5)), 42)
    check('fixed corpora: fallback single corpus when < B_s blocks', len(corps) == 1 and info['fallback_single_corpus_all_blocks'] and not info['gating_eligible'], info)
    check('generator corpus: exactly B_s blocks', L.generator_corpus(list(range(50)), 42) == list(range(42)) and L.generator_corpus(list(range(41)), 42) is None)
    check('upper median: odd and even', L.upper_median([3, 1, 2]) == 2 and L.upper_median([1, 2, 3, 4]) == 3)
    ev_c = L.corpus_events(blocks, G.GenericFamilies('LATIN'))
    check('corpus events: block ids as resampling units', sorted({e[0] for e in ev_c}) == ['blk0000', 'blk0001'] and len(ev_c) == 24, len(ev_c))

    # metadata-only checks on real Step 4A (no scoring)
    recs = S.CORE.load_step4a(str(S.STEP4A))
    meta = {}
    for st in [k for k in L.FROZEN_M if k != 'remaining_not_fitting']:
        tp = L.layout_template(recs, st)
        med, nb = L.median_events_per_bifolio(tp)
        meta[st] = dict(median=med, bifolios=nb, frozen_M=L.FROZEN_M[st], lines=len(tp))
        check('metadata: frozen M reproduced for %s' % st, L.round_half_up(med) == L.FROZEN_M[st] and nb == L.FROZEN_B[st], meta[st])
    fs = FS.fitting_scope()
    check('fitting scope: 21 calibration + 21 remaining = 42 included', len(fs['fitting']) == 21 and len(fs['remaining']) == 21 and len(fs['included']) == 42, fs)
    check('fitting scope: no excluded bifolio; I-1/J-1 in remaining', not (set(fs['fitting']) & S.EXCLUDED) and {'I-1', 'J-1'} <= set(fs['remaining']))
    tp_rem = L.layout_template(recs, 'included_all', bifolio_set=set(fs['remaining']))
    med_rem, nb_rem = L.median_events_per_bifolio(tp_rem)
    meta['remaining_not_fitting'] = dict(median=med_rem, bifolios=nb_rem, M=L.round_half_up(med_rem), lines=len(tp_rem))

    # ---------- comparable / specificity
    cs = lambda d, lb, blocks=42, k=1: dict(CMP.control_summary([dict(delta=d, LB=lb, N=100, B=blocks)] * k, blocks))
    v = dict(delta=0.02, LB=0.01, B=42, N=1000)
    check('comparable yes', CMP.comparable(cs(0.011, 0.002), 0.02) is True)
    check('comparable no (LB <= 0)', CMP.comparable(cs(0.03, -0.001), 0.02) is False)
    check('comparable no (delta < half)', CMP.comparable(cs(0.009, 0.002), 0.02) is False)
    s_short = cs(0.03, 0.01, blocks=12)
    check('short control not gating', s_short['gating'] is False and CMP.comparable(s_short, 0.02) is None, s_short['status'])
    kinds = dict(a='natural', b='generator')
    check('specificity SPECIFIC', CMP.specificity(v, dict(a=cs(0.001, -0.01), b=cs(0.0, -0.01)), kinds)['status'] == 'SPECIFIC')
    check('specificity NON_SPECIFIC', CMP.specificity(v, dict(a=cs(0.05, 0.01), b=cs(0.0, -0.01)), kinds)['status'] == 'NON_SPECIFIC')
    check('specificity NOT_EVALUABLE when Voynich LB <= 0', CMP.specificity(dict(delta=0.01, LB=-0.001, B=42, N=9), dict(a=cs(0.05, 0.01), b=cs(0, -1)), kinds)['status'] == 'NOT_EVALUABLE')
    check('specificity NOT_EVALUABLE when Voynich delta <= 0', CMP.specificity(dict(delta=-0.01, LB=-0.02, B=42, N=9), dict(a=cs(0.05, 0.01)), kinds)['status'] == 'NOT_EVALUABLE')
    check('specificity UNDERPOWERED when no natural control gating', CMP.specificity(v, dict(a=cs(0.05, 0.01, blocks=10), b=cs(0, -1)), kinds)['status'] == 'UNDERPOWERED')
    even = CMP.control_summary([dict(delta=x, LB=x / 2, N=10, B=42) for x in (0.01, 0.04, 0.02, 0.03)], 168)
    check('control summary: even K upper median', even['median_delta'] == 0.03 and even['median_LB'] == 0.015, even)

    # ---------- arms machinery on toy records (exclusion + line filters), no real data
    toy_recs = [rec('f3r.1', 'A-2', list('abcdef'), cur='A'), rec('f3r.2', 'T-1', list('abcdef'), cur='B'),
                rec('f3r.3', 'D-2', list('abcdef'), cur='B'), rec('f3r.4', 'M-1', list('abcdef'))]
    incs = S.included(toy_recs)
    check('exclusions: T-1 and M-1 removed as whole bifolios', [d['physical_bifolio'] for d in incs] == ['A-2', 'D-2'])

    # ---------- generator streams on toy fitting lines (determinism; no Voynich fitting)
    orig_fit = FS.fitting_lines
    FS.fitting_lines = lambda recs=None: [dict(tokens=['qokeedy', 'chedy', 'daiin', 'ol', 'shedy', 'qokain'],
                                               paragraph_start=(i % 5 == 0)) for i in range(20)]
    try:
        for gname in ('cardan_rugg', 'markov_char2', 'markov_char3', 'markov_word2'):
            x, _ = CC.generator_stream(gname, 20261224, 500)
            y, _ = CC.generator_stream(gname, 20261224, 500)
            check('generator %s: 500 tokens, deterministic in seed' % gname, len(x) == 500 and x == y and all(x))
        x, _ = CC.generator_stream('cardan_rugg', 20261225, 500)
        y, _ = CC.generator_stream('cardan_rugg', 20261224, 500)
        check('generator cardan_rugg: different seed gives different stream', x != y)
    finally:
        FS.fitting_lines = orig_fit

    # ---------- pin report (hashes_ok computed from the actual pin check)
    got, ok, bad = S.pin_report()
    check('pin_report: all pins match, ok True', ok and not bad and str(S.PREREG) in got)
    check('pin_report: final prereg path is prereg v3', S.PREREG.name == 'STUDY_04_PREREGISTRATION_v3_2026-12-24.md')
    got2, ok2, bad2 = S.pin_report({S.STEP4B: '0' * 64})
    check('pin_report: wrong expected hash -> ok False', (not ok2) and len(bad2) == 1)
    got3, ok3, bad3 = S.pin_report({Path('/nonexistent/s4_pin_test'): '0' * 64})
    check('pin_report: missing file -> ok False, no exception', (not ok3) and len(bad3) == 1)

    # ---------- pre-scoring check on hand-built toy corpora (no generator, no scoring)
    import tempfile, shutil
    tmpd = Path(tempfile.mkdtemp(prefix='s4_toy_pre_'))
    try:
        def mk_corpus(nb, seed):
            rng = random.Random(seed)
            return [[dict(tokens=[rng.choice(['daiin', 'chol', 'ol', 'shedy']) for _ in range(5)], paragraph_start=False)]
                    for _ in range(nb)]
        def write(cdir, name, st, corpora, info):
            cdir.mkdir(parents=True, exist_ok=True)
            for ci, corp in enumerate(corpora):
                (cdir / ('%s__%s__c%02d.jsonl' % (name, st, ci))).write_text(
                    ''.join(json.dumps(r) + '\n' for r in PS.corpus_records(corp)))
            (cdir / ('%s__%s__info.json' % (name, st))).write_text(json.dumps(info))
        Bs = 3
        gc = [mk_corpus(Bs, 100 + k) for k in range(L.K_GEN)]
        ginfo = dict(stream_len=5000, K_eff=L.K_GEN, blocks_in_corpora=Bs * L.K_GEN,
                     per_corpus=[dict(k=k, seed=20261224 + k, stream_len=5000, blocks_available=Bs + 1, complete=True,
                                      raw_output_sha256='%064x' % (k + 1)) for k in range(L.K_GEN)])
        nc = [mk_corpus(Bs, 7)]
        ninfo = dict(stream_len=900, K_eff=1, blocks_in_corpora=Bs)
        def fresh(sub):
            cdir = tmpd / sub
            write(cdir, 'timm', 'included_all', gc, ginfo)
            write(cdir, 'naibbe', 'included_all', gc, ginfo)
            write(cdir, 'forme_of_cury', 'included_all', nc, ninfo)
            return cdir, {('timm', 'included_all'): (gc, ginfo, Bs), ('naibbe', 'included_all'): (gc, ginfo, Bs),
                          ('forme_of_cury', 'included_all'): (nc, ninfo, Bs)}
        rep = lambda n, seed: (['daiin'] * 5000, dict(raw_output_sha256='%064x' % (seed - 20261224 + 1)))
        cdir, b = fresh('ok')
        r_ = PS.check_built(b, cdir, repeat=rep)
        check('pre-scoring: valid toy corpora pass', r_['ok'], r_['failures'])
        cdir, b = fresh('short')
        gi2 = json.loads(json.dumps(ginfo)); gi2['per_corpus'][3]['complete'] = False; gi2['per_corpus'][3]['blocks_available'] = 1
        gi2['K_eff'] = L.K_GEN - 1
        b[('timm', 'included_all')] = (gc[:-1], gi2, Bs)
        r_ = PS.check_built(b, cdir, repeat=rep)
        check('pre-scoring: short generator (incomplete corpus) fails', not r_['ok'] and any('too short' in f for f in r_['failures']), r_['failures'])
        cdir, b = fresh('missing')
        (cdir / 'naibbe__included_all__c05.jsonl').unlink()
        r_ = PS.check_built(b, cdir, repeat=rep)
        check('pre-scoring: missing corpus file fails', not r_['ok'] and any('missing' in f for f in r_['failures']), r_['failures'])
        cdir, b = fresh('corrupt')
        (cdir / 'forme_of_cury__included_all__c00.jsonl').write_text(json.dumps(dict(block=0, paragraph_start=False, tokens=['xxx'])) + '\n')
        r_ = PS.check_built(b, cdir, repeat=rep)
        check('pre-scoring: corpus file differing from memory fails', not r_['ok'] and any('differs' in f for f in r_['failures']), r_['failures'])
        cdir, b = fresh('timmhash')
        bad_rep = lambda n, seed: (['daiin'] * 5000, dict(raw_output_sha256='f' * 64))
        r_ = PS.check_built(b, cdir, repeat=bad_rep)
        check('pre-scoring: Timm raw output not reproducible fails', not r_['ok'] and any('Timm' in f for f in r_['failures']), r_['failures'])
        cdir, b = fresh('naibbe')
        cnt = {}
        def nd_rep(n, seed):
            cnt[(n, seed)] = cnt.get((n, seed), 0) + 1
            return (['daiin'] * (5000 - (cnt[(n, seed)] % 2)), dict(raw_output_sha256='%064x' % (seed - 20261224 + 1)))
        r_ = PS.check_built(b, cdir, repeat=nd_rep)
        check('pre-scoring: non-deterministic Naibbe output fails', not r_['ok'] and any('Naibbe' in f for f in r_['failures']), r_['failures'])
        cdir, b = fresh('extra')
        (cdir / 'stray.txt').write_text('x')
        r_ = PS.check_built(b, cdir, repeat=rep)
        check('pre-scoring: unexpected file in corpus folder fails', not r_['ok'] and any('unexpected' in f for f in r_['failures']), r_['failures'])
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)

    # ---------- runner refusal
    env = dict(os.environ); env.pop('STUDY04_AUTHORIZED', None); env['PYTHONDONTWRITEBYTECODE'] = '1'
    p = subprocess.run([sys.executable, str(HERE / 's4_run_study04.py'), '--out', '/tmp/s4_toy_refused_out'],
                       env=env, capture_output=True, text=True)
    check('runner refuses without STUDY04_AUTHORIZED=1', p.returncode != 0 and 'REFUSED' in (p.stderr + p.stdout)
          and not Path('/tmp/s4_toy_refused_out').exists(), (p.stderr + p.stdout).strip())

    # ---------- reused Study #2 copies pinned
    pins_ok = all(S.sha256(CC.RS / n) == h for n, h in CC.REUSED_PINS.items())
    check('reused Study #2 script copies match pinned hashes', pins_ok)
    check('input pins match', bool(S.check_pins()))

    n_ok = sum(r['passed'] for r in RESULTS)
    out = dict(tests=len(RESULTS), passed=n_ok, failed=len(RESULTS) - n_ok, results=RESULTS, metadata_only=meta,
               numpy=np.__version__, python=sys.version.split()[0])
    print(json.dumps(out, indent=1, default=str))
    return out

if __name__ == '__main__':
    o = main()
    if len(sys.argv) > 1:
        S.write_new(sys.argv[1], o)
    sys.exit(0 if o['failed'] == 0 else 1)
