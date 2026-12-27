#!/usr/bin/env python3
"""Hands study addendum v2 - toy tests. SYNTHETIC RECORDS ONLY.

No Voynich record is read by this file. Scoring functions are called only on toy records
(source labels are irrelevant here because the toy records are generated in memory).
Covers (a) route equivalence, (b) decision tables, (c) permutation floors, (d) pooled-only NO
block, (e) exclusions and M-2/N-1 handling, (f) seed determinism, (g) refusal without the env var,
plus bootstrap agreement with s2_bootstrap, Holm, and an end-to-end pipeline run on toy data.
v2 adds (h) the Hand 2 unique-most-extreme rule (Checker blocker) and (i) the extended
integrity ramp (A8) on MOCKED values only.
"""
import json
import math
import os
import random
import subprocess
import sys
import time
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / 'scripts_v4_1'))
import hands_driver as HD  # noqa: E402
import s2_bootstrap as BS  # noqa: E402

RESULTS = []
TIMING = {}


def check(group, name, cond, detail=None):
    RESULTS.append({'group': group, 'test': name, 'pass': bool(cond), 'detail': detail})
    return bool(cond)


# ------------------------------------------------------------------ synthetic generator
ALPHA = 'aeokydlrcsnt'
CONS = 'ktpfdlrs'


def toy_word(rng, n=None):
    n = n or rng.choice([2, 3, 3, 4, 4, 5, 6])
    w = rng.choice(CONS) + ''.join(rng.choice('aeo') + rng.choice(CONS) for _ in range(n // 2))
    if rng.random() < 0.3:
        w += 'y'
    return w


def toy_line(rng, ntok):
    toks = [toy_word(rng) for _ in range(ntok)]
    # inject neighbour dependence: sometimes copy the ending char to the next start
    for i in range(1, len(toks)):
        if rng.random() < 0.5:
            toks[i] = toks[i - 1][-1] + toks[i][1:]
    return toks


def make_records(spec, seed=1):
    """spec: list of (bifolio, page, hand, section, n_lines). Lines grouped into paragraphs of
    3-6 lines. Returns unified records like the v4.1 loader, single-token lines dropped."""
    rng = random.Random(seed)
    recs = []
    order = 0
    for bif, page, hand, section, n in spec:
        prev_par = None
        par = -1
        left = 0
        lip = 0
        for i in range(n):
            if left == 0:
                par += 1
                left = rng.randint(3, 6)
                lip = 0
            left -= 1
            ntok = rng.choice([4, 5, 6, 7, 8, 9, 10])
            toks = toy_line(rng, ntok)
            marked = [rng.randint(2, ntok - 1)] if rng.random() < 0.1 and ntok > 3 else []
            turn_ok = lip > 0
            recs.append({'bifolio': bif, 'arm': None, 'page': page, 'paragraph': f'{page}#{par}',
                         'locus_no': i + 1, 'turn_ok': turn_ok, 'tokens': toks, 'marked': marked,
                         'order': order, 'hand': hand, 'section': section,
                         'locus_id': f'{page}.{i + 1},P0', '_lip': lip})
            order += 1
            lip += 1
    return HD.annotate(recs)


def toy_corpus():
    """Toy analogue of the study layout: Hand 1 herbal (6 bifolios) + pharma (3); Hand 2 herbal (5)
    + bio (4, one mixed bifolio 'M-2' with bio and text-only pages) + text-only N-1 (text + cosmo);
    other hands; excluded bifolios T-1, M-1, A-1."""
    spec = []
    for k, b in enumerate(['A-2', 'A-3', 'B-1', 'B-2', 'C-1', 'D-1']):
        spec.append((b, f'h1h{k}r', '1', 'H', 14))
        spec.append((b, f'h1h{k}v', '1', 'H', 12))
    for k, b in enumerate(['O-2', 'S-1', 'S-2']):
        spec.append((b, f'h1p{k}r', '1', 'P', 12))
    for k, b in enumerate(['D-2', 'E-1', 'E-2', 'F-3', 'G-2']):
        spec.append((b, f'h2h{k}r', '2', 'H', 12))
    # M-2 analogue: text-only page + biological pages
    spec += [('M-2', 'm2t', '2', 'T', 10), ('M-2', 'm2b1', '2', 'B', 12), ('M-2', 'm2b2', '2', 'B', 11)]
    for k, b in enumerate(['M-3', 'M-4', 'M-5']):
        spec.append((b, f'h2b{k}r', '2', 'B', 13))
    # N-1 analogue: text-only + cosmological
    spec += [('N-1', 'n1t', '2', 'T', 12), ('N-1', 'n1c', '2', 'C', 5)]
    # other hands in the pooled pool
    spec += [('H-2', 'o3', '3', 'H', 10), ('H-1', 'o5', '5', 'H', 10), ('J-1', 'o4', '4', 'A', 8)]
    # excluded bifolios
    spec += [('T-1', 'q20', '3', 'S', 10), ('M-1', 'f75v', '2', 'B', 10), ('A-1', 'a1', '1', 'H', 10)]
    return make_records(spec, seed=7)


# ------------------------------------------------------------------ (a) route equivalence
def test_route_equivalence():
    recs = toy_corpus()
    ex = HD.apply_exclusions(recs)
    t0 = time.time()
    summary = {}
    for scheme in HD.SCHEMES:
        r1 = HD.per_bifolio_stats(ex, scheme, route=1)
        r2 = HD.per_bifolio_stats(ex, scheme, route=2)
        keys = sorted(set(r1) | set(r2))
        diffs = []
        nonempty = 0
        for k in keys:
            a, b = r1.get(k), r2.get(k)
            for f in ('t1', 't2_space', 't2_turn', 't2_marked'):
                if a is None or b is None or [round(x, 9) for x in a[f]] != [round(x, 9) for x in b[f]]:
                    diffs.append((k, f, a and a[f], b and b[f]))
            if a and a['t1'][0] > 0:
                nonempty += 1
        summary[scheme] = {'units': len(keys), 'units_with_swaps': nonempty, 'differences': diffs}
        check('a_route_equivalence', f'{scheme}: route 1 == route 2 on all units and stats',
              not diffs and len(keys) == len(HD.scored_units(ex)) and nonempty > 0,
              {'units': len(keys), 'units_with_swaps': nonempty, 'n_differences': len(diffs),
               'differences': diffs[:5]})
    TIMING['route_equivalence_seconds'] = time.time() - t0
    return summary


# ------------------------------------------------------------------ (b) decision tables
def flags_for(kind, thr=5.0):
    """Synthetic test statistics producing a chosen classification."""
    if kind == 'meaningful':
        t = dict(delta_primary=8.0, holm_primary=0.001, ci_primary=(4.0, 12.0), delta_pooled=7.0, holm_pooled=0.002)
    elif kind == 'equivalent':
        t = dict(delta_primary=0.5, holm_primary=0.8, ci_primary=(-2.0, 3.0), delta_pooled=0.4, holm_pooled=0.9)
    elif kind == 'wide':  # not equivalent, not significant -> UNANSWERED
        t = dict(delta_primary=1.0, holm_primary=0.6, ci_primary=(-7.0, 9.0), delta_pooled=1.2, holm_pooled=0.5)
    elif kind == 'pooled_only':  # equivalent under primary, pooled signal
        t = dict(delta_primary=0.5, holm_primary=0.8, ci_primary=(-2.0, 3.0), delta_pooled=7.5, holm_pooled=0.004)
    elif kind == 'primary_only':  # primary change, pooled disagrees, CI not equivalent
        t = dict(delta_primary=8.0, holm_primary=0.001, ci_primary=(3.0, 13.0), delta_pooled=2.0, holm_pooled=0.4)
    elif kind == 'opposite':  # both meet Holm+threshold, opposite directions
        t = dict(delta_primary=8.0, holm_primary=0.001, ci_primary=(3.0, 13.0), delta_pooled=-7.0, holm_pooled=0.004)
    else:
        raise ValueError(kind)
    return HD.classify_test(t, thr)


def hand_from(k1, k2, ramp=False, vol=False):
    return HD.hand_outcome([flags_for(k1), flags_for(k2)], ramp, vol)


def test_decision_tables():
    # classification sanity
    f = flags_for('meaningful'); check('b_decision', 'classify meaningful', f['meaningful_section_change'] and not f['pooled_only_section_signal'])
    f = flags_for('equivalent'); check('b_decision', 'classify equivalent', f['equivalent_within_threshold_primary'] and not f['meaningful_section_change'])
    f = flags_for('pooled_only'); check('b_decision', 'classify pooled-only', f['pooled_only_section_signal'] and not f['meaningful_section_change'])
    f = flags_for('primary_only'); check('b_decision', 'classify primary-only', f['primary_change_without_pooled_agreement'] and not f['meaningful_section_change'])
    f = flags_for('opposite'); check('b_decision', 'opposite directions: not meaningful, pooled-only', (not f['meaningful_section_change']) and f['pooled_only_section_signal'])
    # CI boundary: entirely inside is strict (open interval)
    check('b_decision', 'CI endpoint equal to threshold is not equivalent', not HD.equivalent((-5.0, 1.0), 5.0))
    check('b_decision', 'CI strictly inside is equivalent', HD.equivalent((-4.99, 4.99), 5.0))
    # per-hand outcomes
    H = {
        'YES': hand_from('meaningful', 'wide'),
        'NO': hand_from('equivalent', 'equivalent'),
        'UNANSWERED': hand_from('equivalent', 'wide'),
    }
    for k, v in H.items():
        check('b_decision', f'per-hand {k} constructed', v == k, v)
    check('b_decision', 'ramp fire turns NO into UNANSWERED', hand_from('equivalent', 'equivalent', ramp=True) == 'UNANSWERED')
    check('b_decision', 'ramp fire does not block YES', hand_from('meaningful', 'equivalent', ramp=True) == 'YES')
    check('b_decision', 'volume floor turns NO into UNANSWERED', hand_from('equivalent', 'equivalent', vol=True) == 'UNANSWERED')
    check('b_decision', 'pooled-only signal blocks Hand NO', hand_from('equivalent', 'pooled_only') == 'UNANSWERED')
    check('b_decision', 'primary-only change blocks Hand NO', hand_from('equivalent', 'primary_only') == 'UNANSWERED')
    expected = {
        ('YES', 'YES'): 'YES', ('YES', 'NO'): 'YES', ('YES', 'UNANSWERED'): 'YES',
        ('NO', 'YES'): 'YES', ('UNANSWERED', 'YES'): 'YES', ('NO', 'NO'): 'NO',
        ('NO', 'UNANSWERED'): 'UNANSWERED', ('UNANSWERED', 'NO'): 'UNANSWERED',
        ('UNANSWERED', 'UNANSWERED'): 'UNANSWERED'}
    table = []
    for h1 in ('YES', 'NO', 'UNANSWERED'):
        for h2 in ('YES', 'NO', 'UNANSWERED'):
            o = HD.overall_from_hands(H[h1], H[h2])
            ok = o['overall'] == expected[(h1, h2)] and (o['mixed_split_hand'] == (h1 != h2))
            if h1 != h2 and o['overall'] == 'YES':
                ok = ok and 'MIXED' in o['note']
            table.append({'hand1': h1, 'hand2': h2, 'overall': o['overall'], 'note': o['note'],
                          'mixed': o['mixed_split_hand'], 'expected': expected[(h1, h2)], 'pass': ok})
            check('b_decision', f'mapping 0.3: H1 {h1} / H2 {h2} -> {expected[(h1, h2)]}', ok, o)
    st = HD.overall_from_hands('YES', 'YES', stopped=True)
    check('b_decision', 'stopped study: no per-hand outcome, STOPPED', st['overall'] == 'STOPPED')
    # cross-check overall from 0.1 directly
    f4_no = [flags_for('equivalent')] * 4
    check('b_decision', '0.1 direct: all equivalent -> NO', HD.overall_from_tests(f4_no, False) == 'NO')
    check('b_decision', '0.1 direct: pooled-only blocks overall NO',
          HD.overall_from_tests([flags_for('equivalent')] * 3 + [flags_for('pooled_only')], False) == 'UNANSWERED')
    check('b_decision', '0.1 direct: one meaningful -> YES',
          HD.overall_from_tests([flags_for('equivalent')] * 3 + [flags_for('meaningful')], False) == 'YES')
    check('b_decision', '0.1 direct: ramp blocks NO', HD.overall_from_tests(f4_no, True) == 'UNANSWERED')
    return table


# ------------------------------------------------------------------ (c) permutation floors
def synth_pb(units, rng):
    pb = {}
    for u in units:
        sw = rng.randint(40, 120)
        fw = rng.randint(0, sw); ft = rng.randint(0, sw - fw)
        ww = rng.randint(0, sw); wt = rng.randint(0, sw - ww)
        pb[u] = {'t1': [sw, fw, ft, ww, wt],
                 't2_space': [float(rng.randint(20, 80)), rng.uniform(-30, 30)],
                 't2_turn': [float(rng.randint(10, 60)), rng.uniform(-30, 30)],
                 't2_marked': [0.0, 0.0]}
    return pb


def brute_p(units, k, pb, measure):
    vals = []
    idx = range(len(units))
    for comb in combinations(idx, k):
        non = [units[i] for i in comb]
        her = [units[i] for i in idx if i not in comb]
        f = HD.m1_value if measure == 'M1' else HD.m2_value
        vals.append(f([pb[u] for u in non]) - f([pb[u] for u in her]))
    obs = vals[-1]  # placeholder, replaced by caller
    return vals


def test_permutation_floors():
    rng = random.Random(11)
    out = {}
    for hand, nh, nn in (('H1', 23, 3), ('H2', 5, 4)):
        hc, nc = HD.COMPARISONS[hand]
        units = [(hc, f'{hand}h{i}') for i in range(nh)] + [(nc, f'{hand}n{i}') for i in range(nn)]
        by_bif = {hc: {b: [] for c, b in units if c == hc}, nc: {b: [] for c, b in units if c == nc}}
        n_assign = math.comb(nh + nn, nn)
        for measure in ('M1', 'M2'):
            ps = []
            uniq_found = None
            for trial in range(60):
                pb = synth_pb(units, rng)
                r = HD.exact_permutation(hand, measure, pb, by_bif)
                ps.append(r['p_two_sided'])
                if r['assignments'] != n_assign:
                    check('c_permutation_floor', f'{hand} {measure} assignment count', False, r['assignments'])
                if r['unique_most_extreme'] and uniq_found is None:
                    uniq_found = r['p_two_sided']
            mn = min(ps)
            non_unique = [p for p in ps]
            out[f'{hand}_{measure}'] = {'assignments': n_assign, 'min_p_over_trials': mn,
                                        'unique_extreme_p': uniq_found,
                                        'floor_2_over_N': 2 / n_assign}
            check('c_permutation_floor', f'{hand} {measure}: assignments = C({nh + nn},{nn}) = {n_assign}',
                  n_assign == (2600 if hand == 'H1' else 126))
            check('c_permutation_floor', f'{hand} {measure}: no p below 1/N', mn >= 1 / n_assign - 1e-15, mn)
            if uniq_found is not None:
                check('c_permutation_floor', f'{hand} {measure}: unique most extreme gives p = 1/N',
                      abs(uniq_found - 1 / n_assign) < 1e-15, uniq_found)
        # constructed unique most extreme: observed non-herbal bifolios strongly facing-favouring /
        # turn-favouring, herbal bifolios the opposite
        pb = {}
        for (c, b) in units:
            non = c == nc
            pb[(c, b)] = {'t1': [100, 95 if non else 20, 0, 20 if non else 80, 0],
                          't2_space': [50.0, 40.0 if non else -10.0],
                          't2_turn': [40.0, -30.0 if non else 20.0], 't2_marked': [0.0, 0.0]}
        for measure in ('M1', 'M2'):
            r = HD.exact_permutation(hand, measure, pb, by_bif)
            check('c_permutation_floor', f'{hand} {measure}: constructed unique most extreme -> p = 1/N = {1 / n_assign:.6f}',
                  r['unique_most_extreme'] and abs(r['p_two_sided'] - 1 / n_assign) < 1e-15,
                  {'p': r['p_two_sided'], 'unique': r['unique_most_extreme']})
        # tie construction: make two assignments identical by giving all bifolios identical stats
        pb = {u: {'t1': [50, 30, 5, 20, 5], 't2_space': [30.0, 5.0], 't2_turn': [20.0, 1.0], 't2_marked': [0.0, 0.0]}
              for u in units}
        r = HD.exact_permutation(hand, 'M1', pb, by_bif)
        check('c_permutation_floor', f'{hand}: all assignments tied -> p = 1 (ties count as extreme)',
              abs(r['p_two_sided'] - 1.0) < 1e-15, r['p_two_sided'])
    # Hand 2 floor vs Holm
    check('c_permutation_floor', 'Hand 2 two-sided floor 2/126 = 0.01587 > 0.0125', 2 / 126 > 0.05 / 4)
    check('c_permutation_floor', 'Hand 2 unique extreme 1/126 = 0.00794 <= 0.0125', 1 / 126 <= 0.05 / 4)
    adj = HD.holm([1 / 126, 0.5, 0.6, 0.7])
    check('c_permutation_floor', 'Holm: Hand 2 unique extreme can be significant', adj[0] <= 0.05, adj)
    adj = HD.holm([2 / 126, 0.5, 0.6, 0.7])
    check('c_permutation_floor', 'Holm: Hand 2 at 2/126 cannot be significant', adj[0] > 0.05, adj)
    check('c_permutation_floor', 'floor-limited flag for Hand 2 at floor', HD.floor_limited('H2', adj[0], 2 / 126))
    # Holm reference
    adj = HD.holm([0.01, 0.04, 0.03, 0.005])
    exp = [0.03, 0.06, 0.06, 0.02]
    check('c_permutation_floor', 'Holm adjusted p reference [0.01,0.04,0.03,0.005] -> [0.03,0.06,0.06,0.02]',
          all(abs(a - b) < 1e-12 for a, b in zip(adj, exp)), adj)
    return out


# ------------------------------------------------------------------ (d) pooled-only NO block
def test_pooled_only_block():
    po = flags_for('pooled_only')
    eq = flags_for('equivalent')
    h = HD.hand_outcome([eq, po], False)
    check('d_pooled_only_block', 'hand with both primary CIs equivalent but a pooled-only signal -> UNANSWERED',
          h == 'UNANSWERED', h)
    o = HD.overall_from_hands('NO', h)
    check('d_pooled_only_block', 'overall NO blocked when Hand 2 blocked by pooled-only', o['overall'] == 'UNANSWERED', o)
    o = HD.overall_from_hands(HD.hand_outcome([po, eq], False), 'NO')
    check('d_pooled_only_block', 'overall NO blocked when Hand 1 blocked by pooled-only', o['overall'] == 'UNANSWERED', o)
    check('d_pooled_only_block', 'pooled-only never counts toward YES',
          HD.hand_outcome([po, po], False) != 'YES')
    # pooled signal that is also a meaningful change (both agree) -> YES, not a block case
    m = flags_for('meaningful')
    check('d_pooled_only_block', 'agreement of both schemes -> YES', HD.hand_outcome([m, eq], False) == 'YES')


# ------------------------------------------------------------------ (e) exclusions and M-2
def test_exclusions_m2():
    recs = toy_corpus()
    ex = HD.apply_exclusions(recs)
    left = {r['bifolio'] for r in ex}
    check('e_exclusions_m2', 'T-1, M-1, A-1 removed', not ({'T-1', 'M-1', 'A-1'} & left), sorted(left))
    check('e_exclusions_m2', 'frozen-site page f75v removed (inside M-1)', not any(r['page'] == 'f75v' for r in ex))
    # frozen site page on a non-excluded bifolio is also removed
    extra = [dict(r, page='f108r', bifolio='Z-9') for r in recs[:2]]
    ex2 = HD.apply_exclusions(recs + HD.annotate(extra))
    check('e_exclusions_m2', 'frozen-site page f108r removed even on another bifolio',
          not any(r['page'] == 'f108r' for r in ex2))
    bio = HD.cell_records(ex, 'H2_bio')
    txt = HD.cell_records(ex, 'H2_text')
    m2_bio = [r for r in bio if r['bifolio'] == 'M-2']
    m2_txt = [r for r in txt if r['bifolio'] == 'M-2']
    check('e_exclusions_m2', 'M-2 in biological cell: only biological lines',
          m2_bio and all(r['section'] == 'B' for r in m2_bio) and len(m2_bio) == sum(1 for r in ex if r['bifolio'] == 'M-2' and r['section'] == 'B'),
          len(m2_bio))
    check('e_exclusions_m2', 'M-2 in text-only cell: only text-only lines',
          m2_txt and all(r['section'] == 'T' for r in m2_txt), len(m2_txt))
    n1 = [r for r in txt if r['bifolio'] == 'N-1']
    check('e_exclusions_m2', 'N-1 in text-only cell: only text-only lines (cosmological dropped)',
          n1 and all(r['section'] == 'T' for r in n1), len(n1))
    for scheme in HD.SCHEMES:
        for cell in ('H2_bio', 'H2_text'):
            tr = HD.training_records(ex, 'M-2', scheme, '2', HD.SECTION_OF_CELL[cell])
            check('e_exclusions_m2', f'{scheme}/{cell}: scoring M-2 excludes all of M-2 from training',
                  not any(r['bifolio'] == 'M-2' for r in tr))
        tr = HD.training_records(ex, 'M-3', scheme, '2', 'B')
        m2_in = [r for r in tr if r['bifolio'] == 'M-2']
        if scheme in ('same_hand', 'pooled'):
            check('e_exclusions_m2', f'{scheme}: scoring M-3 includes all M-2 lines (bio + text-only)',
                  len(m2_in) == sum(1 for r in ex if r['bifolio'] == 'M-2'), len(m2_in))
        else:
            check('e_exclusions_m2', 'section_excluded: scoring M-3 (bio) includes M-2 text-only, not M-2 bio',
                  m2_in and all(r['section'] == 'T' for r in m2_in), len(m2_in))
    tr = HD.training_records(ex, 'A-2', 'same_hand', '1', 'H')
    check('e_exclusions_m2', 'same-hand Hand 1 training has only hand 1 and excludes A-2',
          all(r['hand'] == '1' for r in tr) and not any(r['bifolio'] == 'A-2' for r in tr))
    tr = HD.training_records(ex, 'A-2', 'section_excluded', '1', 'H')
    check('e_exclusions_m2', 'section-excluded Hand 1 herbal trains on Hand 1 pharma only',
          tr and all(r['hand'] == '1' and r['section'] == 'P' for r in tr))
    tr = HD.training_records(ex, 'D-2', 'section_excluded', '2', 'H')
    check('e_exclusions_m2', 'section-excluded Hand 2 herbal trains on Hand 2 non-herbal only',
          tr and all(r['hand'] == '2' and r['section'] != 'H' for r in tr))
    # join rule: construct a page where a text-only line directly precedes a biological line
    base = make_records([('X-1', 'xp', '2', 'T', 4)], seed=3)
    more = make_records([('X-1', 'xp', '2', 'B', 4)], seed=4)
    # put them on one page consecutively
    comb = []
    for i, r in enumerate(base + more):
        r = dict(r); r['page'] = 'xp'; r['order'] = i; r['locus_id'] = f'xp.{i + 1},P0'
        r['paragraph'] = 'xp#0'; r['_lip'] = i
        comb.append(r)
    comb[len(base)]['turn_ok'] = True
    comb = HD.annotate(comb)
    cb = HD.cell_records(comb, 'H2_bio')
    first_bio = sorted(cb, key=lambda r: r['order'])[0]
    check('e_exclusions_m2', 'join across cell boundary (text-only -> biological) is cut',
          first_bio['turn_ok'] is False)
    check('e_exclusions_m2', 'joins within the cell are kept',
          all(r['turn_ok'] for r in sorted(cb, key=lambda r: r['order'])[1:]))
    ct = HD.cell_records(comb, 'H2_text')
    check('e_exclusions_m2', 'text-only cell keeps its own joins', sum(r['turn_ok'] for r in ct) == 3,
          sum(r['turn_ok'] for r in ct))


# ------------------------------------------------------------------ (f) seeds / bootstrap
def test_seeds():
    recs = toy_corpus()
    ex = HD.apply_exclusions(recs)
    pb = HD.per_bifolio_stats(ex, 'same_hand', route=1)
    by_bif = {c: {} for c in HD.CELLS}
    for c in HD.CELLS:
        for r in HD.cell_records(ex, c):
            by_bif[c].setdefault(r['bifolio'], []).append(r)
    same = True
    detail = {}
    for hand in ('H1', 'H2'):
        for m in HD.MEASURES:
            a = HD.bootstrap_delta(hand, m, pb, by_bif, reps=500)
            b = HD.bootstrap_delta(hand, m, pb, by_bif, reps=500)
            c = HD.bootstrap_delta(hand, m, pb, by_bif, reps=500, seed=HD.SEED_PERM)
            same = same and a == b
            detail[f'{hand}_{m}'] = {'seed_20261225': a['ci95'], 'seed_20261226': c['ci95']}
            check('f_seed_determinism', f'{hand} {m}: same seed -> identical CI', a == b)
    # agreement with s2_bootstrap.cluster_bootstrap on the same clusters
    hc, nc = HD.COMPARISONS['H1']
    cl = {b: pb[(nc, b)]['t1'] for b in by_bif[nc]}
    ref = BS.cluster_bootstrap(cl, lambda s: HD._m1_adv(s), reps=500, seed=HD.SEED_BOOT)
    mine = HD.boot_draws_counts(cl, HD._m1_adv, 500, HD.SEED_BOOT)
    ci = (HD._pct(mine, 0.025), HD._pct(mine, 0.975))
    check('f_seed_determinism', 'driver bootstrap reproduces s2_bootstrap.cluster_bootstrap CI',
          all(abs(x - y) < 1e-12 for x, y in zip(ci, ref['ci95'])), {'driver': ci, 's2': ref['ci95']})
    clg = {b: by_bif[nc][b] for b in by_bif[nc]}
    ref = BS.cluster_bootstrap_generic(clg, lambda parts: (HD.t4_values([r for p in parts for r in p])['M3'],),
                                       reps=300, seed=HD.SEED_BOOT)
    mine = HD.boot_draws_generic(clg, lambda parts: HD.t4_values([r for p in parts for r in p])['M3'], 300, HD.SEED_BOOT)
    ci = (HD._pct(mine, 0.025), HD._pct(mine, 0.975))
    check('f_seed_determinism', 'driver generic bootstrap reproduces s2_bootstrap.cluster_bootstrap_generic CI',
          all(abs(x - y) < 1e-12 for x, y in zip(ci, ref['ci95'][0])), {'driver': ci, 's2': ref['ci95']})
    pa = HD.exact_permutation('H2', 'M1', pb, by_bif)
    pbb = HD.exact_permutation('H2', 'M1', pb, by_bif)
    check('f_seed_determinism', 'exact permutation deterministic', pa == pbb)
    return detail


# ------------------------------------------------------------------ end-to-end on toy
def test_pipeline_toy():
    recs = toy_corpus()
    t0 = time.time()
    res = HD.analyse_reading(recs, reps=300)
    v = HD.decide(res)
    TIMING['toy_pipeline_seconds_3_schemes_300_reps'] = time.time() - t0
    check('pipeline_toy', 'toy end-to-end pipeline runs and verdict consistent (0.1 vs 0.3)',
          v['consistent'] and v['overall']['overall'] in ('YES', 'NO', 'UNANSWERED'),
          {'per_hand': v['per_hand'], 'overall': v['overall']})
    return {'per_hand': v['per_hand'], 'overall': v['overall']['overall']}


# ------------------------------------------------------------------ (g) refusal
def test_refusal():
    drv = str(HERE / 'hands_driver.py')
    env = {k: v for k, v in os.environ.items() if k not in (HD.AUTH_ENV, HD.SCORE_ENV, 'STUDY02_AUTHORIZED')}
    for args in (['--dry-run-counts'], ['--score']):
        p = subprocess.run([sys.executable, drv] + args, env=env, capture_output=True, text=True)
        check('g_refusal', f'{" ".join(args)} without {HD.AUTH_ENV} refused',
              p.returncode != 0 and 'REFUSED' in (p.stderr + p.stdout), (p.stderr + p.stdout).strip()[-200:])
    env2 = dict(env, **{HD.AUTH_ENV: '0'})
    p = subprocess.run([sys.executable, drv, '--dry-run-counts'], env=env2, capture_output=True, text=True)
    check('g_refusal', f'{HD.AUTH_ENV}=0 refused', p.returncode != 0 and 'REFUSED' in p.stderr)
    env3 = dict(env, **{HD.AUTH_ENV: '1'})
    p = subprocess.run([sys.executable, drv, '--score'], env=env3, capture_output=True, text=True)
    check('g_refusal', f'--score with {HD.AUTH_ENV}=1 but without {HD.SCORE_ENV}=1 refused (nothing scored)',
          p.returncode != 0 and 'REFUSED' in p.stderr and HD.SCORE_ENV in p.stderr,
          (p.stderr + p.stdout).strip()[-200:])
    # v4.1 loader gate respected: authorized for hands but STUDY02_AUTHORIZED unset -> loader refuses
    code = ('import sys; sys.path.insert(0, %r); import hands_driver as HD\n'
            'try:\n    HD.load_real("ZL"); print("LOADED")\n'
            'except SystemExit as e:\n    print("REFUSED_BY_LOADER", e)\n') % str(HERE)
    p = subprocess.run([sys.executable, '-c', code], env=env3, capture_output=True, text=True)
    check('g_refusal', 'v4.1 loader gate: STUDY02_AUTHORIZED unset -> real load refused',
          'REFUSED_BY_LOADER' in p.stdout and 'LOADED' not in p.stdout, p.stdout.strip()[-200:])


# ------------------------------------------------------------------ (h) Hand 2 unique-most-extreme rule (v2)
def h2_case(p_family_primary, p_family_pooled, uq_primary, uq_pooled, dp=8.0, dq=7.0,
            ci=(3.0, 13.0), idx=2, thr=5.0, hand='H2'):
    """Build one classified test from made-up p-values (Holm over the family of 4) and unique flags."""
    t = {'delta_primary': dp, 'holm_primary': HD.holm(p_family_primary)[idx], 'ci_primary': ci,
         'delta_pooled': dq, 'holm_pooled': HD.holm(p_family_pooled)[idx],
         'unique_most_extreme_primary': uq_primary, 'unique_most_extreme_pooled': uq_pooled}
    return t, HD.classify_test(t, thr, hand=hand)


def fake_zl(h2_primary, h2_pooled, h1_p=(0.0004, 0.0008)):
    """Synthetic decide() input. h2_*: dict measure -> (p_exact, unique, delta, ci) for Hand 2;
    Hand 1 tests are null results with equivalent intervals. Ramp values present in every cell."""
    cells = {c: {'lines': 500, 'line_joins_volume_def': 400, 'bifolios': 5} for c in HD.PRIMARY_CELLS}
    schemes = {}
    for scheme, h2 in (('same_hand', h2_primary), ('pooled', h2_pooled)):
        T = {}
        for m in HD.MEASURES:
            h1pe = h1_p[HD.MEASURES.index(m)] if m in HD.PRIMARY_MEASURES else 0.8
            T['H1_' + m] = {'permutation': {'observed_delta': 0.5, 'p_two_sided': h1pe, 'unique_most_extreme': False},
                            'bootstrap': {'ci95': (-2.0, 3.0) if m in HD.PRIMARY_MEASURES else (-0.05, 0.05)}}
            pe, uq, d, ci = h2[m]
            T['H2_' + m] = {'permutation': {'observed_delta': d, 'p_two_sided': pe, 'unique_most_extreme': uq},
                            'bootstrap': {'ci95': ci}}
        keys = [h + '_' + m for h in ('H1', 'H2') for m in HD.PRIMARY_MEASURES]
        for k, a in zip(keys, HD.holm([T[k]['permutation']['p_two_sided'] for k in keys])):
            T[k]['holm_adjusted_p'] = a
        schemes[scheme] = {'tests': T, 'cell_values': {c: {'M1': {'facing_advantage_pp': 15.0},
                                                          'M2': {'boundary_drop_pp': 10.0}} for c in HD.PRIMARY_CELLS}}
    return {'cells': cells, 'schemes': schemes}


def test_hand2_unique_rule():
    out = {}
    repro = [0.0004, 0.0008, 2 / 126, 0.3]   # Voynich Checker's repro
    adj = HD.holm(repro)
    check('h_hand2_unique', "Checker's repro: Holm-adjusted p for Hand 2 M1 = 0.0317 (<= 0.05)",
          abs(adj[2] - 0.0317460317) < 1e-9, adj)
    t, f_nohand = h2_case(repro, repro, False, False, hand=None)
    check('h_hand2_unique', 'without hand argument (Hand 1 semantics) repro would be meaningful',
          f_nohand['meaningful_section_change'])
    t, f = h2_case(repro, repro, False, False)
    h = HD.hand_outcome([f, flags_for('equivalent')], False)
    check('h_hand2_unique', "Checker's repro, Hand 2, not unique under either scheme -> not meaningful",
          not f['meaningful_section_change'], f)
    check('h_hand2_unique', "Checker's repro -> Hand 2 outcome not YES", h != 'YES', h)
    out['checker_repro'] = {'holm_adjusted': adj, 'flags': f, 'hand2_outcome': h}
    uniq = [0.0004, 0.0008, 1 / 126, 0.3]
    t, f = h2_case(uniq, uniq, True, True)
    h = HD.hand_outcome([f, flags_for('equivalent')], False)
    check('h_hand2_unique', 'Hand 2 unique most extreme under both schemes, both pass -> meaningful', f['meaningful_section_change'], f)
    check('h_hand2_unique', 'Hand 2 unique most extreme under both schemes -> Hand YES', h == 'YES', h)
    o = HD.overall_from_hands('NO', h)
    check('h_hand2_unique', 'overall NO/YES -> YES with MIXED note', o['overall'] == 'YES' and 'MIXED' in o['note'], o)
    out['unique_both'] = {'flags': f, 'hand2_outcome': h}
    for up, uq, lab in ((True, False, 'primary only'), (False, True, 'pooled only')):
        t, f = h2_case(uniq, uniq, up, uq)
        h = HD.hand_outcome([f, flags_for('equivalent')], False)
        check('h_hand2_unique', 'Hand 2 unique most extreme under ' + lab + ' scheme -> not meaningful, not YES',
              (not f['meaningful_section_change']) and h != 'YES', {'flags': f, 'hand2_outcome': h})
        out['unique_' + lab.replace(' ', '_')] = {'flags': f, 'hand2_outcome': h}
    t = dict(delta_primary=8.0, holm_primary=0.001, ci_primary=(3.0, 13.0), delta_pooled=7.0, holm_pooled=0.002)
    f = HD.classify_test(t, 5.0, hand='H2')
    check('h_hand2_unique', 'Hand 2 with missing unique flags -> not meaningful (conservative)', not f['meaningful_section_change'])
    f = HD.classify_test(t, 5.0, hand='H1')
    check('h_hand2_unique', 'Hand 1 meaningful without unique flags (rule is Hand 2 only)', f['meaningful_section_change'])
    t, f = h2_case([0.8, 0.8, 0.8, 0.8], repro, False, False, dp=0.5, ci=(-2.0, 3.0))
    h = HD.hand_outcome([f, flags_for('equivalent')], False)
    check('h_hand2_unique', 'Hand 2 pooled-only signal (Holm+threshold, not unique) still blocks Hand NO -> UNANSWERED',
          f['pooled_only_section_signal'] and h == 'UNANSWERED', {'flags': f, 'hand2_outcome': h})
    t, f = h2_case(repro, repro, False, False, ci=(-2.0, 3.0))
    h = HD.hand_outcome([f, flags_for('equivalent')], False)
    check('h_hand2_unique', 'Hand 2 repro-type change with equivalent primary CI -> not YES, NO blocked',
          h == 'UNANSWERED', h)
    base = {m: (0.8, False, 0.5, (-2.0, 3.0)) for m in HD.MEASURES}
    cases = {
        'repro': ({'M1': (2 / 126, False, 8.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))},
                  {'M1': (2 / 126, False, 7.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))}, False),
        'unique_both': ({'M1': (1 / 126, True, 8.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))},
                        {'M1': (1 / 126, True, 7.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))}, True),
        'unique_primary_only': ({'M1': (1 / 126, True, 8.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))},
                                {'M1': (1 / 126, False, 7.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))}, False),
        'unique_pooled_only': ({'M1': (1 / 126, False, 8.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))},
                               {'M1': (1 / 126, True, 7.0, (3.0, 13.0)), 'M2': (0.3, False, 0.5, (-2.0, 3.0))}, False),
    }
    for name, (hp, hq, want_yes) in cases.items():
        P = dict(base, **hp); Q = dict(base, **hq)
        v = HD.decide(fake_zl(P, Q))
        got_yes = v['per_hand']['H2'] == 'YES'
        check('h_hand2_unique', 'decide() wiring, ' + name + ': Hand 2 YES = ' + str(want_yes),
              got_yes == want_yes and v['consistent'],
              {'per_hand': v['per_hand'], 'overall': v['overall']['overall'],
               'holm': v['tests']['H2_M1'], 'flags': v['flags']['H2_M1']})
        out['decide_' + name] = {'per_hand': v['per_hand'], 'overall': v['overall']['overall'],
                                 'H2_M1': v['tests']['H2_M1']}
    return out


# ------------------------------------------------------------------ (i) integrity ramp A8 on mocked values
def mock_arm(pool):
    pub = HD.PUBLISHED_POOL_ARMS[pool]
    c = pub['counts']
    r = pub['rounded']
    return {'n_eval_lines': c['n_eval_lines'], 'n_calibration_lines': c['n_calibration_lines'],
            'T1': {'pooled': {'swaps': c['swaps'],
                              'facing': {'wins': c['facing_wins'], 'ties': c['facing_ties'], 'losses': c['facing_losses'], 'pct': r['facing'] + 0.001},
                              'whole': {'wins': c['whole_wins'], 'ties': c['whole_ties'], 'losses': c['whole_losses'], 'pct': r['whole'] - 0.001}}},
            'T2': {'kinds': {'space': {'available_joins': c['space_available'], 'eligible_joins': c['space_eligible'],
                                       'choices': c['space_choices'], 'score_pct': r['ordinary'] + 0.002},
                             'turn': {'available_joins': c['turn_available'], 'eligible_joins': c['turn_eligible'],
                                      'choices': c['turn_choices'], 'score_pct': r['turn'] - 0.002}}},
            'T4': {'tokens': c['tokens'], 'V': c['V'], 'h2_within_word': r['h2'] + 0.0002,
                   'word_length_sd': r['sd'] - 0.0002, 'ttr': r['ttr'] + 0.0002}}


def mock_q20():
    return {'reproduced': {'lines': 1084, 'swaps': 4901, 'facing_pct': 71.88, 'facing': [3015, 1016, 870],
                           'whole_pct': 54.94, 'whole': [1142, 3101, 658]}}


def mock_twojoin():
    return {'reproduced': {'lines': 3986, 'ordinary': 62.29, 'marked': 51.78, 'turn': 51.07,
                           'counts': {'space': {'available': 27314, 'eligible': 27314, 'choices': 714960},
                                      'turn': {'available': 3240, 'eligible': 2720, 'choices': 8669},
                                      'marked': {'available': 752, 'eligible': 720, 'choices': 2497}}}}


def test_integrity_ramp_mocked():
    import copy
    arms = {p: mock_arm(p) for p in HD.PUBLISHED_POOL_ARMS}
    calls = []
    def scorer(pool):
        calls.append(pool); return arms[pool]
    res = HD.integrity_ramp(arm_scorer=scorer, baseline_fns=(mock_q20, mock_twojoin))
    check('i_integrity_ramp_mocked', 'mocked published values: all four checks reproduced',
          set(res) == {'currierB_primary', 'currierB_strict_holdout', 'currierA_secondary', 'locked_baseline'}
          and all(v['reproduced'] for v in res.values()), {k: v['reproduced'] for k, v in res.items()})
    check('i_integrity_ramp_mocked', 'all three Study #2 pool arms scored (mocked)',
          calls == ['currierB_primary', 'currierB_strict_holdout', 'currierA_secondary'], calls)
    for pool in HD.PUBLISHED_POOL_ARMS:
        bad = copy.deepcopy(arms); bad[pool]['T2']['kinds']['turn']['score_pct'] += 0.02
        r = HD.integrity_ramp(arm_scorer=lambda p: bad[p], baseline_fns=(mock_q20, mock_twojoin))
        check('i_integrity_ramp_mocked', pool + ': rounded value off by 0.02 detected',
              not r[pool]['reproduced'] and not r[pool]['rounded_match']['turn'])
    for pool in HD.PUBLISHED_POOL_ARMS:
        bad = copy.deepcopy(arms); bad[pool]['T1']['pooled']['swaps'] += 1
        r = HD.integrity_ramp(arm_scorer=lambda p: bad[p], baseline_fns=(mock_q20, mock_twojoin))
        check('i_integrity_ramp_mocked', pool + ': integer count off by 1 detected',
              not r[pool]['reproduced'] and all(r[pool]['rounded_match'].values()))
    bad = copy.deepcopy(arms); bad['currierA_secondary']['T4']['h2_within_word'] = 2.1266
    r = HD.integrity_ramp(arm_scorer=lambda p: bad[p], baseline_fns=(mock_q20, mock_twojoin))
    check('i_integrity_ramp_mocked', 'h2 compared at 3 dp (2.1266 -> 2.127 != 2.126)', not r['currierA_secondary']['reproduced'])
    q = mock_q20(); q['reproduced']['facing'][0] = 3014
    r = HD.integrity_ramp(arm_scorer=scorer, baseline_fns=(lambda: q, mock_twojoin))
    check('i_integrity_ramp_mocked', 'locked baseline: Q20 facing win count off by 1 detected', not r['locked_baseline']['reproduced'])
    tj = mock_twojoin(); tj['reproduced']['turn'] = 51.08
    r = HD.integrity_ramp(arm_scorer=scorer, baseline_fns=(mock_q20, lambda: tj))
    check('i_integrity_ramp_mocked', 'locked baseline: manuscript turn 51.08 != 51.07 detected', not r['locked_baseline']['reproduced'])
    tj = mock_twojoin(); tj['reproduced']['counts']['space']['choices'] = 714961
    r = HD.integrity_ramp(arm_scorer=scorer, baseline_fns=(mock_q20, lambda: tj))
    check('i_integrity_ramp_mocked', 'locked baseline: ordinary choice count off by 1 detected', not r['locked_baseline']['reproduced'])
    return {k: v['reproduced'] for k, v in res.items()}


def main():
    t0 = time.time()
    routes = test_route_equivalence()
    table = test_decision_tables()
    floors = test_permutation_floors()
    test_pooled_only_block()
    test_exclusions_m2()
    seeds = test_seeds()
    pipe = test_pipeline_toy()
    test_refusal()
    h2u = test_hand2_unique_rule()
    integ = test_integrity_ramp_mocked()
    groups = {}
    for r in RESULTS:
        g = groups.setdefault(r['group'], {'pass': 0, 'fail': 0})
        g['pass' if r['pass'] else 'fail'] += 1
    out = {'note': 'Addendum v2. Synthetic toy records and mocked integrity values only; no Voynich record read or scored.',
           'total': len(RESULTS), 'passed': sum(r['pass'] for r in RESULTS),
           'failed': sum(not r['pass'] for r in RESULTS), 'by_group': groups,
           'route_equivalence': routes, 'decision_table_0_3': table, 'permutation_floors': floors,
           'seed_checks': seeds, 'toy_pipeline': pipe, 'hand2_unique_rule': h2u, 'integrity_ramp_mocked': integ, 'timing': dict(TIMING, total_seconds=time.time() - t0),
           'results': RESULTS}
    (HERE / 'toy_test_results_v2.json').write_text(json.dumps(out, indent=1, default=str) + '\n')
    print(json.dumps({k: out[k] for k in ('total', 'passed', 'failed', 'by_group', 'timing')}, indent=1))
    for r in RESULTS:
        if not r['pass']:
            print('FAIL', r)
    return 0 if out['failed'] == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
