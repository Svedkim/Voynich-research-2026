#!/usr/bin/env python3
"""Toy tests for the Study #2 scoring code, on tiny hand-built inputs with known answers only.
No Voynich arm, stratum or comparator corpus is read. new_test_authorized: false."""
import sys
sys.dont_write_bytecode = True
import json, math, os, random, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_score_common as SC
import s2_target1_swap as T1
import s2_target2_twojoin as T2
import s2_target3_network as T3
import s2_target4_entropy as T4
import s2_bootstrap as BS
import s2_verdicts as VD

def str_keys(o):
    if isinstance(o, dict):
        return {str(k): str_keys(v) for k, v in o.items()}
    if isinstance(o, (list, tuple, set)):
        return [str_keys(v) for v in o]
    return o

RESULTS = []
def check(name, cond, detail=None):
    RESULTS.append({'test': name, 'pass': bool(cond), 'detail': detail})

def close(a, b, tol=1e-9):
    return a is not None and abs(a - b) <= tol

def line(tokens, bif='X-1', page='p1', par='p1#0', order=0, turn_ok=False, marked=(), arm='evaluation'):
    return {'bifolio': bif, 'arm': arm, 'page': page, 'paragraph': par, 'turn_ok': turn_ok,
            'tokens': list(tokens), 'marked': list(marked), 'order': order, 'locus_no': None}

# ---------------- Target 1 ----------------
# Line: a | bc | de | fg | hi | j  (interior positions 1..4). Training: only pair (bc,de) seen 3x.
tr = [['bc', 'de']] * 3
r = T1.score_target1([line(['a', 'bc', 'de', 'fg', 'hi', 'j'])], training_lines=tr)
p = r['pooled']
# pairs of interior positions (i,j): (1,2),(1,3),(1,4),(2,3),(2,4),(3,4); equal length; all distinct -> 6 swaps
# (1,2): swap bc,de. cuts {0,1,2}. recorded transitions a-bc, bc-de, de-fg; swapped a-de, de-bc, bc-fg.
#   whole recorded: 1*4*1=4 ; swapped 1*1*1=1 -> win. facing: keys (a[-1],b[0])=(a,b),(c,d),(e,f) vs (a,d),(e,b),(c,f) all unseen -> tie
# (1,3): swap bc,fg. cuts {0,1,2,3}: rec a-bc,bc-de,de-fg,fg-hi ; sw a-fg,fg-de,de-bc,bc-hi -> whole 4 vs 1 -> win
# (1,4) swap bc,hi cuts {0,1,3,4}: rec a-bc,bc-de,fg-hi,hi-j ; sw a-hi,hi-de,fg-bc,bc-j -> 4 vs 1 win
# (2,3) swap de,fg cuts {1,2,3}: rec bc-de,de-fg,fg-hi ; sw bc-fg,fg-de,de-hi -> 4 vs 1 win
# (2,4) swap de,hi cuts {1,2,3,4}: rec bc-de,de-fg,fg-hi,hi-j; sw bc-hi,hi-fg,fg-de,de-j -> 4 vs 1 win
# (3,4) swap fg,hi cuts {2,3,4}: rec de-fg,fg-hi,hi-j ; sw de-hi,hi-fg,fg-j -> 1 vs 1 tie
check('T1 toy swap count = 6', p['swaps'] == 6, p['swaps'])
check('T1 toy whole = (5 wins + 0.5*1 tie)/6 = 91.666..%', close(p['whole']['pct'], 100 * 5.5 / 6) and
      [p['whole']['wins'], p['whole']['ties'], p['whole']['losses']] == [5, 1, 0], p['whole'])
# facing keys: training (bc,de) gives facing key (c,d) x3.
#   (1,2) bc<->de: recorded keys (a,b),(c,d),(e,f) -> 4; swapped (a,d),(e,b),(c,f) -> 1 -> win
#   (1,3) bc<->fg: recorded (a,b),(c,d),(e,f),(g,h) -> 4; swapped (a,f),(g,d),(e,b),(c,h) -> 1 -> win
#   (1,4) bc<->hi: recorded (a,b),(c,d),(g,h),(i,j) -> 4; swapped (a,h),(i,d),(g,b),(c,j) -> 1 -> win
#   (2,3) de<->fg: recorded (c,d),(e,f),(g,h) -> 4; swapped (c,f),(g,d),(e,h) -> 1 -> win
#   (2,4) de<->hi: recorded (c,d),(e,f),(g,h),(i,j) -> 4; swapped (c,h),(i,f),(g,d),(e,j) -> 1 -> win
#   (3,4) fg<->hi: (c,d) untouched in both -> tie.  => facing 5 wins, 1 tie = 91.67%
check('T1 toy facing = (5 wins + 0.5*1 tie)/6 = 91.666..%', close(p['facing']['pct'], 100 * 5.5 / 6) and
      [p['facing']['wins'], p['facing']['ties'], p['facing']['losses']] == [5, 1, 0], p['facing'])
# facing-specific case: train only the facing pair (e,b), which appears only in swapped orders
tf = T1.score_target1([line(['a', 'bc', 'de', 'fg', 'hi', 'j'])], training_lines=[['xe', 'by']] * 3)['pooled']
check('T1 toy facing-specific training lowers facing score below whole? (records signs)', tf['swaps'] == 6, tf)
# identical spellings skipped, unequal lengths skipped
r2 = T1.score_target1([line(['a', 'bc', 'bc', 'def', 'j'])], training_lines=tr)
check('T1 identical interior groups and unequal lengths skipped -> 0 swaps', r2['pooled']['swaps'] == 0)
# end groups fixed: a line with 3 tokens has no interior pair
r3 = T1.score_target1([line(['ab', 'cd', 'ef'])], training_lines=tr)
check('T1 line of 3 tokens has no interior pair', r3['pooled']['swaps'] == 0)
check('T1 exit ramp: whole 66% -> abort', T1.exit_ramp_t1(66.0, 70.0)['abort'])
check('T1 exit ramp: whole 55 >= facing 54 -> abort', T1.exit_ramp_t1(55.0, 54.0)['abort'])
check('T1 exit ramp: whole 55 < facing 71 -> no abort', not T1.exit_ramp_t1(55.0, 71.0)['abort'])
b = T1.band_t1(57.0, 70.0, 55.0, 71.0)
check('T1 band pass (diff 2, 1, gap 13)', b['pass'], b)
check('T1 band fail gap 9', not T1.band_t1(55.0, 64.0, 55.0, 71.0)['pass'])

# ---------------- Target 2 ----------------
# Calibration: ordinary joins with known final/initial pairs.
cal = [line(['xa', 'bo', 'oc'], arm='calibration')]   # joins a->b, o->o
M = T2.training_counts(cal)
check('T2 training counts at ordinary spaces', dict(M) == {('a', 'b'): 1, ('o', 'o'): 1}, dict(M))
# Evaluation: one paragraph, 3 lines on one page; line tokens chosen so joins are known.
ev = [line(['pa', 'bq'], page='p1', par='p1#0', order=0),
      line(['ra', 'bs'], page='p1', par='p1#0', order=1, turn_ok=True),
      line(['ta', 'bu'], page='p1', par='p1#0', order=2, turn_ok=True)]
# ordinary joins: each line has one join a->b at j=1. Lines disjoint -> pairs (0,1),(0,2),(1,2): 3 pairs.
# all recorded a->b : P = cnt(a,b)+1 = 2 ; crossed Q = cnt(a,b)*cnt(a,b)... a=a,b=b,c=a,d=b -> P=Q -> tie
r = T2.score_target2(ev, training_records=cal)
check('T2 ordinary: 3 joins eligible, 3 choices, all ties -> 50%',
      r['kinds']['space']['eligible_joins'] == 3 and r['kinds']['space']['choices'] == 3 and close(r['kinds']['space']['score_pct'], 50.0),
      r['kinds']['space'])
# turns: turn between line0 and line1: q -> r ; line1-line2: s -> t. A turn occupies two lines, so the two
# turns share line 1 -> not disjoint -> no pair.
check('T2 adjacent turns share a line -> no eligible turn pair', r['kinds']['turn']['choices'] == 0, r['kinds']['turn'])
ev4 = ev + [line(['va', 'bw'], page='p1', par='p1#0', order=3, turn_ok=True)]
r = T2.score_target2(ev4, training_records=cal)
# turns: t01 (lines 0,1), t12 (1,2), t23 (2,3). disjoint if right line of earlier < left line of later:
# t01 vs t23: right 1 < left 2 -> yes. others share a line. -> 1 choice.
check('T2 four-line paragraph: exactly one disjoint turn pair', r['kinds']['turn']['choices'] == 1, r['kinds']['turn'])
# weighted score hand check with asymmetric training
cal2 = [line(['xa', 'bo'] * 1, arm='calibration'), line(['ka', 'bo'], arm='calibration')]  # (a,b) x2
ev5 = [line(['pa', 'bo'], order=0), line(['qo', 'ar'], order=1)]
# joins: line0 a->b ; line1 o->a. P = cnt(a,b)+1 * cnt(o,a)+1 = 3*1=3 ; Q = cnt(a,a)+1 * cnt(o,b)+1 = 1
r = T2.score_target2(ev5, training_records=cal2)
check('T2 hand case: recorded pair preferred -> 100%', close(r['kinds']['space']['score_pct'], 100.0), r['kinds']['space'])
ev6 = [line(['po', 'ar'], order=0), line(['qa', 'bo'], order=1)]
# joins o->a and a->b: P = 1*3 = 3 ; Q = cnt(o,b)+1 * cnt(a,a)+1 = 1 -> recorded wins? P=3>Q=1 win -> 100
r = T2.score_target2(ev6, training_records=cal2)
check('T2 hand case 2 -> 100%', close(r['kinds']['space']['score_pct'], 100.0), r['kinds']['space'])
ev7 = [line(['po', 'br'], order=0), line(['qa', 'ao'], order=1)]
# joins: o->b and a->a. P = (ob+1)(aa+1) = 1 ; Q = (oa+1)(ab+1) = 1*3 = 3 -> loss -> 0%
r = T2.score_target2(ev7, training_records=cal2)
check('T2 hand case 3: crossed preferred -> 0%', close(r['kinds']['space']['score_pct'], 0.0), r['kinds']['space'])
# marked joins are separated from ordinary joins
evm = [line(['pa', 'bo', 'oc'], order=0, marked=[2]), line(['qa', 'bo', 'oc'], order=1)]
r = T2.score_target2(evm, training_records=cal2)
check('T2 marked join separated', r['kinds']['marked']['available_joins'] == 1 and r['kinds']['space']['available_joins'] == 3,
      {k: v['available_joins'] for k, v in r['kinds'].items()})
check('T2 band pass', T2.band_t2(61.0, 52.0, 62.0, 51.0)['pass'])
check('T2 band fail drop < 6', not T2.band_t2(61.0, 56.0, 62.0, 51.0)['pass'])
check('T2 band fail drop differs from Voynich by > 3', not T2.band_t2(66.0, 51.0, 62.0, 51.0)['pass'])

# ---------------- Target 3 ----------------
check('T3 Levenshtein', T3.lev('chedy', 'shedy') == 1 and T3.lev('ok', 'okedy') == 3 and T3.lev('', 'ab') == 2)
def toy_line(tokens, page, order):
    return {'bifolio': 'X-1', 'page': page, 'tokens': tokens, 'order': order}
def planted(nA=24, nB=20, bridge=True, vary=True):
    recs = []; o = 0
    for i in range(nA):
        recs.append(toy_line(['qoka' + ('ynlr'[i % 4] if vary else 'l'), 'okal', 'okedy', 'okain'], 'pA', o)); o += 1
    for i in range(nB):
        recs.append(toy_line(['qoka' + ('ynlr'[i % 4] if vary else 'l'), 'okar', 'chedy' if i % 2 else 'shedy', 'okam'], 'pB', o)); o += 1
    if bridge:
        recs.append(toy_line(['qokar', 'okal', 'okedy', 'okar'], 'pJ', o)); o += 1
    return recs
res = T3.analyze(T3.fragments_from_records(planted()))
sel = res['selected']
check('T3 planted toy: largest component 45 (24 A + 20 B + 1 bridge)', res['largest_component'] == 45, res['largest_component'])
check('T3 planted toy: one candidate junction (the bridge), clean split 24/20', res['n_candidate_junctions'] == 1 and
      sel is not None and sel['piece_sizes'] == [20, 24] and sel['junction_local'] == 44, {'n': res['n_candidate_junctions'], 'sel': sel})
# addendum v3 (Kim-approved amendment 4): the marker search runs over classes of up to two digraphs.
# On this toy the single digraph 'he' and the class {ch, he} give the same clean 24/20 split; the
# lexicographic tie-break prefers the class ('ch','he') over ('he',). The split itself is unchanged.
check("T3 planted toy: class search selects 'ch+he' (tie with 'he' on the same 24/20 split; lexicographic tie-break)",
      sel is not None and sel['digraph'] == 'ch+he' and sel['piece_sizes'] == [20, 24], sel)
check("T3 planted toy: single-digraph diagnostic is 'he' (in both chedy and shedy; 'ch' covers only half of B)",
      res.get('single_digraph_diagnostic') == {'digraph': 'he', 'smaller_piece': 20}, res.get('single_digraph_diagnostic'))
_saved = T3.MARKER_SEARCH
T3.MARKER_SEARCH = 'single_digraph'
_rs = T3.analyze(T3.fragments_from_records(planted()))
T3.MARKER_SEARCH = _saved
check("T3 planted toy: prereg-as-written single-digraph mode still selects 'he'",
      _rs['selected'] is not None and _rs['selected']['digraph'] == 'he', _rs['selected'])
check('T3 default marker search is digraph_classes_up_to_2', T3.MARKER_SEARCH == 'digraph_classes_up_to_2')
check('T3 planted toy: routes 25 < scaled minimum 78 -> joint thresholds not met -> S = 0', res['routes'] == 25 and
      res['joint_size_thresholds']['routes_min'] == 78 and not res['joint_size_thresholds']['met'] and res['S'] == 0,
      {'routes': res['routes'], 'thr': res['joint_size_thresholds'], 'S': res['S']})
check('T3 planted toy: size floors met (45 >= 30, 20 >= 10, 20 >= ceil(59/198*45) = 14)',
      not res['floor']['underpowered'] and res['floor']['scaled_min_smaller'] == 14, res['floor'])
res2 = T3.analyze(T3.fragments_from_records(planted(bridge=False)))
check('T3 toy without bridge: largest component 24 < 30 and no clean split -> UNDERPOWERED',
      res2['largest_component'] == 24 and res2['selected'] is None and res2['floor']['underpowered'], res2['floor'])
r3 = T3.score_target3(planted(bridge=False), n_null=5)
check('T3 UNDERPOWERED arm: status logged, nulls not run, shows_split False', r3.get('status', '').startswith('UNDERPOWERED')
      and r3['nulls'] is None and r3['shows_split'] is False, r3.get('status'))

check('T3 scaled thresholds', T3.scaled_up(325, 198) == 325 and T3.scaled_up(59, 30) == 9 and T3.scaled_up(341, 100) == 173,
      [T3.scaled_up(325, 198), T3.scaled_up(59, 30), T3.scaled_up(341, 100)])
check('T3 p-value formula', close(T3.p_value(5, [0] * 1999), 1 / 2000) and close(T3.p_value(0, [0] * 1999), 1.0))
# articulation: path graph 0-1-2-3-4: removing 1,2,3 leaves exactly two pieces
adj = {0: {1}, 1: {0, 2}, 2: {1, 3}, 3: {2, 4}, 4: {3}}
arts = T3.articulation_two_pieces([0, 1, 2, 3, 4], adj)
check('T3 articulation points of a path', sorted(arts) == [1, 2, 3] and sorted(len(p) for p in arts[2]) == [2, 2], {k: [len(p) for p in v] for k, v in arts.items()})
# star: centre removal leaves 3 pieces -> not a candidate
adj = {0: {1, 2, 3}, 1: {0}, 2: {0}, 3: {0}}
check('T3 star centre (3 pieces) is not a candidate junction', T3.articulation_two_pieces([0, 1, 2, 3], adj) == {})
# null reconstructions preserve margins
frags = []
rr = random.Random(7)
vocab = ['a', 'b', 'c', 'd', 'e']
for pg in ('p1', 'p2'):
    for ln in range(12):
        n = rr.randint(4, 9)
        frags.append({'tokens': [rr.choice(vocab) for _ in range(n)], 'page': pg, 'bifolio': 'X'})
ok_v = ok_f = True
for d in T3.null_documents(frags, 'variable', 30):
    m0, m1 = T3.margins(frags, None), T3.margins(d, None)
    for k in m0:
        if m0[k]['pairs'] != m1[k]['pairs'] or m0[k]['starts'] != m1[k]['starts'] or m0[k]['n_frag'] != m1[k]['n_frag']:
            ok_v = False
        # terminal multiset: ends + starts of fragments = total forms per... checked via pairs only
for d in T3.null_documents(frags, 'fixed', 30):
    m0, m1 = T3.margins(frags, None), T3.margins(d, None)
    for k in m0:
        if m0[k]['pairs'] != m1[k]['pairs'] or m0[k]['lengths'] != m1[k]['lengths']:
            ok_f = False
check('T3 variable-length nulls preserve directed pairs, fragment starts and fragment count per page', ok_v)
check('T3 fixed-length nulls preserve directed pairs and fragment lengths per page', ok_f)
d1 = list(T3.null_documents(frags, 'variable', 3)); d2 = list(T3.null_documents(frags, 'variable', 3))
check('T3 nulls deterministic for fixed seeds', d1 == d2)
check('T3 null changes something', any(x['tokens'] != y['tokens'] for x, y in zip(d1[0], frags)))

# ---------------- Target 4 ----------------
recs = [line(['ab', 'ab', 'bc'], order=0)]
s = T4.score_target4(recs)
# within-word pairs: ab: (a,b); ab: (a,b); bc: (b,c). joint H = -(2/3 log 2/3 + 1/3 log 1/3); ctx first: a:2, b:1 same
h = -(2/3*math.log2(2/3) + 1/3*math.log2(1/3))
check('T4 h2 within-word hand value', close(s['h2_within_word'], 0.0), s['h2_within_word'])
recs = [line(['ab', 'ac'], order=0)]
s = T4.score_target4(recs)
check('T4 h2 within-word = 1 bit for a->b/c equal', close(s['h2_within_word'], 1.0), s['h2_within_word'])
check('T4 V', T4.score_target4([line(['ab', 'ca'])])['V'] == 3)
sd = T4.sample_sd([1, 2, 3, 4])
check('T4 sample SD (n-1)', close(sd, math.sqrt(5 / 3)), sd)
check('T4 TTR at N', close(T4.ttr_at(['a', 'b', 'a', 'c', 'd'], 3), 2 / 3))
# line stream 'ab ac ' pairs
s = T4.score_target4([line(['ab', 'ac'], order=0)])
check('T4 with-space reported', s['h2_with_space_line_stream'] == s['h2_with_space_line_stream'], s)
v = {'h2_within_word': 2.0, 'word_length_sd': 1.5, 'ttr': 0.5, 'V': 23}
check('T4 band generator V=19 fails', not T4.band_t4({'h2_within_word': 2.0, 'word_length_sd': 1.5, 'ttr': 0.5, 'V': 19}, v, 'generator')['pass'])
check('T4 band fixed natural text V=19 -> V clause not applicable -> pass', T4.band_t4({'h2_within_word': 2.0, 'word_length_sd': 1.5, 'ttr': 0.5, 'V': 19}, v, 'fixed_natural_text')['pass'])
check('T4 band TTR 30% off fails', not T4.band_t4({'h2_within_word': 2.0, 'word_length_sd': 1.5, 'ttr': 0.65, 'V': 23}, v, 'generator')['pass'])
check('T4 band h2 0.16 off fails', not T4.band_t4({'h2_within_word': 2.16, 'word_length_sd': 1.5, 'ttr': 0.5, 'V': 23}, v, 'generator')['pass'])

# ---------------- bootstrap ----------------
cl = {'b1': [10, 5, 0, 2, 0], 'b2': [10, 5, 0, 2, 0], 'b3': [10, 5, 0, 2, 0]}
b = BS.cluster_bootstrap(cl, BS.t1_stat, reps=200)
check('bootstrap identical clusters -> CI = point', b['ci95'][0] == (20.0, 20.0) and b['point'] == (20.0, 50.0), b)
b1 = BS.cluster_bootstrap({'b1': [4, 1], 'b2': [4, -1], 'b3': [2, 0]}, BS.t2_stat, reps=500)
b2 = BS.cluster_bootstrap({'b1': [4, 1], 'b2': [4, -1], 'b3': [2, 0]}, BS.t2_stat, reps=500)
check('bootstrap deterministic with seed 20261224', b1 == b2 and b1['seed'] == 20261224)

# ---------------- verdicts ----------------
check('verdict JOINT PASS', VD.family_verdict({'T1': 'PASS', 'T2': 'PASS', 'T3': 'PASS', 'T4': 'PASS'})['verdict'] == 'JOINT PASS')
check('verdict PARTIAL 3', VD.family_verdict({'T1': 'PASS', 'T2': 'PASS', 'T3': 'FAIL', 'T4': 'PASS'})['verdict'] == 'PARTIAL')
check('verdict PARTIAL 2', VD.family_verdict({'T1': 'PASS', 'T2': 'FAIL', 'T3': 'FAIL', 'T4': 'PASS'})['verdict'] == 'PARTIAL')
check('verdict FAIL 1', VD.family_verdict({'T1': 'PASS', 'T2': 'FAIL', 'T3': 'FAIL', 'T4': 'FAIL'})['verdict'] == 'FAIL')
check('verdict T3 underpowered, others pass', VD.family_verdict({'T1': 'PASS', 'T2': 'PASS', 'T3': 'UNDERPOWERED', 'T4': 'PASS'})['verdict'] == 'JOINT PASS on powered targets; Target 3 closed for now')
check('verdict T3 underpowered, 2 of 3', VD.family_verdict({'T1': 'PASS', 'T2': 'PASS', 'T3': 'UNDERPOWERED', 'T4': 'FAIL'})['verdict'] == 'PARTIAL')
check('cross arm MIXED', VD.cross_arm('JOINT PASS', 'PARTIAL', False, False)['label'] == 'MIXED')
check('cross arm SPLIT-ARM', VD.cross_arm('JOINT PASS', 'FAIL', False, True)['label'] == 'SPLIT-ARM')
check('across_k K_eff<20 flagged', VD.across_k([1, 2, 3])['range_is_uncertainty'] is False and VD.across_k(list(range(20)))['range_is_uncertainty'] is True)
d = VD.phase_a_decision({'abort': True}, {'abort': False}, {})
check('phase A exit ramp stops Phase B', d['proceed_phase_B'] is False)

# ---------------- v3: sensitivity readings (toy IVTFF files + toy roster) ----------------
import tempfile
_tmp = Path(tempfile.mkdtemp(prefix='s2_toy_readings_'))
def _roster_row(page, n, para, bif, idx, lt='P0'):
    return {'page_id': page, 'locus_id': f'{page}.{n},+{lt}', 'locus_type': lt, 'physical_bifolio': bif,
            'paragraph_index': para, 'line_index_on_page': idx, 'lfd_hand': '1', 'illustration_code': 'T'}
roster = [_roster_row('f1r', 1, 0, 'X-1', 1), _roster_row('f1r', 2, 0, 'X-1', 2),
          _roster_row('f1r', 3, 0, 'X-1', 3), _roster_row('f1r', 5, 1, 'X-1', 4),
          _roster_row('f1r', 6, 1, 'X-1', 5), _roster_row('f2r', 1, 0, 'X-2', 1)]
it = """#=IVTFF EvaT 2.0
<f1r.1,+P0>   <%>fachys.ykal.ar
<f1r.2,+P0>   sory.ckhar,ory.kair
<f1r.3,+P0>   syaiir.sheky
<f1r.5,+P0>   soiin.oteey<$>
<f1r.6,+P0>   sairy
"""
rfe = """#=IVTFF Eva- 2.0
<f1r.1,+P0>   fachys.ykal.ar
<f1r.2,+P0>   sory.ckhar.ory
<f1r.3,+P0>   syaiir.sh@152;ky
<f1r.5,+P0>   soiin.oteey<->oteor
<f1r.6,+P0>   sairy.chear
<f2r.1,+P0>   ol.{ch'}edy.qo?edy
"""
sta = """#=IVTFF STA1 2.0
<f1r.1,+P0>   P2A3K1.A2Q1.A3C1
<f1r.2,+P0>   L1A1B2.L1A1C1A2
<f1r.3,+P0>   U5C2.A2
<f1r.5,+P0>   Q1A1.L1A1<->B2B1
<f1r.6,+P0>   A2Q1
"""
(_tmp / 'it.txt').write_text(it); (_tmp / 'rfe.txt').write_text(rfe); (_tmp / 'sta.txt').write_text(sta)
recs, log = SC.voynich_reading_records(['X-1', 'X-2'], 'toy_reading', 'IT2a', _tmp / 'it.txt', roster)
by = {r['locus_id']: r for r in recs}
check('reading IT2a toy: comma joined (ckharory)', by['f1r.2,+P0']['tokens'] == ['sory', 'ckharory', 'kair'], by['f1r.2,+P0']['tokens'])
check('reading IT2a toy: single-token line f1r.6 dropped', 'f1r.6,+P0' not in by and log['single_token'] == ['f1r.6,+P0'], log)
check('reading IT2a toy: locus absent from reading f2r.1 dropped as absent', log['absent'] == ['f2r.1,+P0'], log['absent'])
check('reading IT2a toy: turn_ok follows roster consecutiveness (2 after 1 yes; 5 after dropped 3 no)',
      by['f1r.2,+P0']['turn_ok'] is True and by['f1r.5,+P0']['turn_ok'] is False,
      {k: v['turn_ok'] for k, v in by.items()})
check('reading IT2a toy: kept 4 lines (f1r.1, .2, .3, .5)', len(recs) == 4, len(recs))
recs, log = SC.voynich_reading_records(['X-1', 'X-2'], 'toy_reading', 'RF1b_expanded', _tmp / 'rfe.txt', roster)
by = {r['locus_id']: r for r in recs}
check('reading RF expanded toy: @152; -> x', by['f1r.3,+P0']['tokens'] == ['syaiir', 'shxky'], by['f1r.3,+P0']['tokens'])
check('reading RF expanded toy: <-> drawing break -> marked index 3', by['f1r.5,+P0']['tokens'] == ['soiin', 'oteey', 'oteor']
      and by['f1r.5,+P0']['marked'] == [3], (by['f1r.5,+P0']['tokens'], by['f1r.5,+P0']['marked']))
check('reading RF expanded toy: braces/apostrophe removed, ? -> x', by['f2r.1,+P0']['tokens'] == ['ol', 'chedy', 'qoxedy'],
      by['f2r.1,+P0']['tokens'])
recs, log = SC.voynich_reading_records(['X-1'], 'toy_reading', 'RF1b_STA1', _tmp / 'sta.txt', roster)
by = {r['locus_id']: r for r in recs}
t = by['f1r.1,+P0']['tokens']
units = [SC.sta_unit_symbol(u) for u in ('P2', 'A3', 'K1')]
check('reading STA1 toy: each 2-symbol STA unit is one character', t[0] == ''.join(units) and len(t[0]) == 3, [len(x) for x in t])
check('reading STA1 toy: absent locus f2r.1 not in X-1 roster; f1r.6 single dropped', log['single_token'] == ['f1r.6,+P0'])
check('reading STA1 toy: <-> marked index 3', by['f1r.5,+P0']['marked'] == [3], by['f1r.5,+P0'])
bad = _tmp / 'bad.txt'
bad.write_text("<f1r.1,+P0>   fachys.yk%l.ar\n")
recs, log = SC.voynich_reading_records(['X-1'], 'toy_reading', 'IT2a', bad, roster)
check('reading toy: non-alphanumeric group drops the line', recs == [] and log['non_alphanumeric'] == ['f1r.1,+P0'], log)
try:
    SC.voynich_reading_records(['X-1'], 'study02_voynich_x', 'IT2a', _tmp / 'it.txt', roster); gated = False
except SystemExit:
    gated = True
check('reading toy injection refused for non-toy source label', gated)
import s2_run_study02 as RUN
check('runner lists IT2a, RF expanded, RF reduced, STA1 sensitivity readings',
      RUN.SENSITIVITY_READINGS == ('IT2a', 'RF1b_expanded', 'RF1b_reduced', 'RF1b_STA1'))

# ---------------- v3: locked Target 4 classification ----------------
gen = ['naibbe', 'timm', 'cardan_rugg', 'slot_grammar_f3', 'markov_char2', 'markov_char3', 'markov_word2']
fix = ['cremma_diplomatic', 'cremma_perturbed', 'cremma_stripped_az', 'forme_of_cury', 'viandier', 'kalevala', 'faust']
check('T4 classification: Naibbe and algorithmic generators -> generator', all(T4.family_text_kind(f) == 'generator' for f in gen))
check('T4 classification: CREMMA diplomatic/perturbed/stripped and prose -> fixed natural text',
      all(T4.family_text_kind(f) == 'fixed_natural_text' for f in fix))
try:
    T4.family_text_kind('unknown_family'); unk = False
except SystemExit:
    unk = True
check('T4 classification: unknown family refused', unk)

# ---------------- v3: locked --nulls, corpus writer, section 5.5 ----------------
import s2_write_comparator_corpora as WR
check('corpus writer family labels equal the locked Target 4 classification',
      set(WR.FAMILIES) == set(T4.FAMILY_TEXT_KIND))
check('corpus writer zero-shot set = F1 prose (+perturbed/stripped CREMMA) and Naibbe',
      set(WR.ZERO_SHOT) == {'cremma_diplomatic', 'cremma_perturbed', 'cremma_stripped_az', 'forme_of_cury',
                            'viandier', 'kalevala', 'faust', 'naibbe'} and set(RUN.ZERO_SHOT) == set(WR.ZERO_SHOT))
_ex = Path(tempfile.mkdtemp(prefix='s2_toy_writer_'))
p = subprocess.run([sys.executable, str(HERE / 's2_write_comparator_corpora.py'), '--out', str(_ex)],
                   capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
check('corpus writer refuses an existing output directory', p.returncode != 0 and 'exists' in (p.stderr + p.stdout))
check('runner LOCKED_NULLS = 1999 = T3.N_NULL', RUN.LOCKED_NULLS == 1999 and T3.N_NULL == 1999)
env2 = dict(os.environ, STUDY02_AUTHORIZED='1', PYTHONDONTWRITEBYTECODE='1')
_o = '/tmp/s2_nulls_lock_should_not_exist.json'
if Path(_o).exists():
    Path(_o).unlink()
p = subprocess.run([sys.executable, str(HERE / 's2_run_study02.py'), '--phase', 'A', '--nulls', '50', '--out', _o],
                   capture_output=True, text=True, env=env2)
check('runner refuses --nulls other than 1999 even when authorized (nothing written)',
      p.returncode != 0 and 'locked at 1999' in (p.stderr + p.stdout) and not Path(_o).exists(),
      (p.stderr + p.stdout)[-300:])

# section 5.5 descriptive full-pool scoring on toy records
def _toy_recs(n, bif_prefix):
    recs = []
    for i in range(n):
        arm = 'calibration' if i < n // 2 else 'evaluation'
        recs.append({'bifolio': f'{bif_prefix}{i // 6}', 'arm': arm, 'page': f'{bif_prefix}p{i // 6}',
                     'paragraph': f'{bif_prefix}p{i // 6}#{i // 3}', 'locus_no': None, 'turn_ok': True,
                     'tokens': ['chedy', 'qokain', 'shedy', 'okal', 'daiin', 'qokeedy'][i % 3:] + ['chol', 'or'],
                     'marked': [], 'order': i, 'hand': None, 'section': None})
    return recs
_tr = _toy_recs(24, 'Z')
_vf = {'T4': {'tokens': 100, 'h2_within_word': 2.0, 'word_length_sd': 1.0, 'ttr': 0.5, 'V': 22}}
_fp = RUN.score_comparator_full_pool(_tr, 'fixed_natural_text', _vf, n_null=0)
check('5.5 toy: full-pool descriptive scoring returns T1-T4 and uses all lines for T4',
      set(_fp) == {'T1', 'T2', 'T3', 'T4'} and _fp['T4']['tokens'] == sum(len(r['tokens']) for r in _tr),
      {k: _fp[k] for k in ('T1', 'T2')})
_ev_only = [r for r in _tr if r['arm'] == 'evaluation']
check('5.5 toy: full-pool scoring differs in scope from evaluation-only scoring',
      _fp['T4']['tokens'] > sum(len(r['tokens']) for r in _ev_only))

# ---------------- gates ----------------
env = dict(os.environ); env.pop('STUDY02_AUTHORIZED', None); env['PYTHONDONTWRITEBYTECODE'] = '1'
p = subprocess.run([sys.executable, str(HERE / 's2_run_study02.py'), '--phase', 'A', '--out', '/tmp/s2_gate_should_not_exist.json'],
                   capture_output=True, text=True, env=env)
check('runner refuses without STUDY02_AUTHORIZED=1', p.returncode != 0 and 'REFUSED' in (p.stderr + p.stdout)
      and not Path('/tmp/s2_gate_should_not_exist.json').exists(), p.stderr.strip())
try:
    SC.require_authorization('study02_voynich_currierB_primary_evaluation'); refused = False
except SystemExit:
    refused = True
check('loader gate refuses Study #2 source without flag', refused)
try:
    SC.require_authorization('toy'); ok = True
except SystemExit:
    ok = False
check('loader gate allows toy source', ok)

# ---------------- v4: recovered rule over tied classes (Kim-approved 22:42) ----------------
def planted_tie_before_ch(nA=24, nB=20):
    # Same layout as planted(), but every B group-three token starts with 'aa' ('aachedy'/'aashedy').
    # 'aa' is then a clean marker of B that sorts BEFORE 'ch', so the lexicographic tie-break
    # selects 'aa', while 'ch+sh' is tied with it at the same split.
    recs = []; o = 0
    for i in range(nA):
        recs.append(toy_line(['qoka' + 'ynlr'[i % 4], 'okal', 'okedy', 'okain'], 'pA', o)); o += 1
    for i in range(nB):
        recs.append(toy_line(['qoka' + 'ynlr'[i % 4], 'okar', 'aachedy' if i % 2 else 'aashedy', 'okam'], 'pB', o)); o += 1
    # bridge group three 'aaedy' keeps the bridge linked to both sides (with 'okedy' the B lines,
    # whose group three starts 'aa', are more than distance 4 from the bridge and B drops out).
    recs.append(toy_line(['qokar', 'okal', 'aaedy', 'okar'], 'pJ', o)); o += 1
    return recs
_tb = T3.score_target3(planted_tie_before_ch(), run_nulls=False)
_tbs = _tb['observed']['selected']
check("v4 tie toy: label selected by lexicographic tie-break is 'aa' (sorts before 'ch')",
      _tbs is not None and _tbs['digraph'] == 'aa' and _tbs['piece_sizes'] == [20, 24], _tbs)
check("v4 tie toy: 'ch+sh' is among the classes tied at the selected split",
      'ch+sh' in _tb['tied_marker_classes'] and 'aa' in _tb['tied_marker_classes'], _tb['tied_marker_classes'])
check('v4 tie toy: recovered = TRUE although the selected label is not ch/sh',
      _tb['marker_rule_ch_sh'] is True and _tb['marker_rule_selected_label_ch_sh'] is False,
      {'tied': _tb['tied_marker_classes'], 'new': _tb['marker_rule_ch_sh'], 'v3': _tb['marker_rule_selected_label_ch_sh']})
_pl = T3.score_target3(planted(), run_nulls=False)
check("v4 planted toy: 'ch+sh' is tied with the selected 'ch+he' -> recovered = TRUE (v3 label rule also TRUE)",
      'ch+sh' in _pl['tied_marker_classes'] and _pl['selected_digraph'] == 'ch+he'
      and _pl['marker_rule_ch_sh'] is True,
      {'tied': _pl['tied_marker_classes'], 'rec': _pl['marker_rule_ch_sh']})
_nb = T3.score_target3(planted(bridge=False), run_nulls=False)
check('v4 toy without bridge: no selected split -> tied classes empty, recovered = FALSE',
      _nb['tied_marker_classes'] == [] and _nb['marker_rule_ch_sh'] is False, _nb['tied_marker_classes'])

# ---------------- v4: parallel nulls identical to serial (toy) ----------------
_fr = T3.fragments_from_records(planted())
_ser = T3.null_S_lists(_fr, 12, workers=1)
_par = T3.null_S_lists(_fr, 12, workers=2)
check('v4 toy nulls: 2 workers give S lists identical to serial (variable and fixed, 12 each)',
      _ser == _par and len(_ser['variable']) == 12 and len(_ser['fixed']) == 12,
      {'serial': _ser, 'parallel': _par})
_s1 = T3.score_target3(planted(), n_null=12, workers=1)
_s2 = T3.score_target3(planted(), n_null=12, workers=2)
check('v4 toy score_target3: workers=2 output identical to workers=1 (serial)',
      json.dumps(str_keys(_s1), sort_keys=True) == json.dumps(str_keys(_s2), sort_keys=True) and 'nulls' in _s1,
      {'w1': _s1.get('nulls'), 'w2': _s2.get('nulls')})
check('v4 worker cap: 1 <= cap <= nproc-1 and cap <= floor(10 GB / 1.6 GB)',
      1 <= T3.worker_cap() <= max(1, (os.cpu_count() or 1) - 1) and T3.worker_cap() <= int(10.0 // 1.6),
      {'cap': T3.worker_cap(), 'cpu': os.cpu_count()})
try:
    T3.resolve_workers(T3.worker_cap() + 1); _over = False
except SystemExit:
    _over = True
check('v4 worker cap: workers above the cap are refused', _over)
check('v4 runner: sensitivity readings call run_nulls=False (source check)',
      'run_nulls=False' in (HERE / 's2_run_study02.py').read_text())
_src = (HERE / 's2_run_study02.py').read_text()
check('v4 runner: phase_a_decision is computed before, and without, the sensitivity readings',
      _src.index("res['decision'] = VD.phase_a_decision(") < _src.index("res['sensitivity_readings'] = {}")
      and 'sensitivity' not in _src[_src.index("res['decision'] = VD.phase_a_decision("):_src.index("res['voynich_evaluation_V']")])

# ---------------- v4.1: Phase B comparator path (score_comparator) on TOY comparators only ----------------
# v4 bug (Voynich Checker, 24 Dec 2026, 23:49 Oslo): score_comparator passed workers=workers, a name not
# defined in its scope, so the first Phase B comparator would raise NameError. No toy called
# score_comparator, so the suite did not catch it. These checks call it directly and through phase_b.
def _v41_call(fn, *a, **kw):
    try:
        return fn(*a, **kw), None
    except Exception as e:          # a crash is a failed check, not a crashed suite
        return None, f'{type(e).__name__}: {e}'

def _v41_toy(n, pre, per_par=4):
    recs = []
    for i in range(n):
        recs.append({'bifolio': f'{pre}{i // 6}', 'arm': 'calibration' if i < n // 2 else 'evaluation',
                     'page': f'{pre}p{i // 6}', 'paragraph': f'{pre}p{i // 6}#{i // per_par}', 'locus_no': None,
                     'turn_ok': True, 'tokens': ['chedy', 'qokain', 'shedy', 'okal', 'daiin', 'qokeedy'][i % 3:] + ['chol', 'or'],
                     'marked': [], 'order': i, 'hand': None, 'section': None})
    return recs

# (1) direct call, underpowered toy comparator (as in the 5.5 toy), n_null=0
_v41_tr = _v41_toy(24, 'Z')
_v41_cal = SC.select_arm(_v41_tr, 'calibration'); _v41_ev = SC.select_arm(_v41_tr, 'evaluation')
_v41_r1 = T1.score_target1(_v41_ev, training_lines=[r['tokens'] for r in _v41_cal], training='calibration')
_v41_r2 = T2.score_target2(_v41_ev, training_records=_v41_cal, training='calibration')
_v41_v = {'T1': {'pooled': {k: _v41_r1['pooled'][k] for k in ('whole', 'facing')}},
          'T2': {'kinds': _v41_r2['kinds']}, 'T3': T3.score_target3(_v41_ev, run_nulls=False),
          'T4': T4.score_target4(_v41_ev)}
_v41_sc, _v41_err = _v41_call(RUN.score_comparator, _v41_tr, 'currierB_primary', 'fixed_natural_text', _v41_v, n_null=0)
check('v4.1 toy: score_comparator runs end to end on a toy comparator and returns T1-T4',
      _v41_sc is not None and set(_v41_sc) == {'T1', 'T2', 'T3', 'T4'}
      and _v41_sc['T4']['tokens'] == sum(len(r['tokens']) for r in _v41_ev)
      and _v41_sc['T4']['is_fixed_text'] is True,
      _v41_err or {k: _v41_sc[k] for k in ('T1', 'T2', 'T3')})

# (2) direct call, powered planted toy comparator, 3 nulls, workers 1 and 2 give identical output,
#     and its T3 equals a direct score_target3 on the same evaluation lines
_v41_pl = ([dict(r, arm='calibration', paragraph=r['page'] + '#0', turn_ok=True) for r in _v41_toy(12, 'K')]
           + [dict(r, arm='evaluation', paragraph=r['page'] + '#0', turn_ok=True) for r in planted()])
_v41_plev = SC.select_arm(_v41_pl, 'evaluation')
_v41_direct = T3.score_target3(_v41_plev, n_null=3, workers=1)
_v41_saved_w = RUN._WORKERS
try:
    RUN._WORKERS = 1
    _v41_p1, _v41_e1 = _v41_call(RUN.score_comparator, _v41_pl, 'currierB_primary', 'generator',
                                 {'T4': T4.score_target4(_v41_plev)}, n_null=3)
    RUN._WORKERS = 2
    _v41_p2, _v41_e2 = _v41_call(RUN.score_comparator, _v41_pl, 'currierB_primary', 'generator',
                                 {'T4': T4.score_target4(_v41_plev)}, n_null=3)
finally:
    RUN._WORKERS = _v41_saved_w
check('v4.1 toy: score_comparator on the powered planted toy runs 3 Target 3 nulls and matches direct score_target3',
      _v41_p1 is not None and not _v41_direct['observed']['floor']['underpowered'] and 'nulls' in _v41_direct
      and _v41_p1['T3'] == {'shows_split': _v41_direct.get('shows_split'),
                            'status': _v41_direct.get('status', 'powered'),
                            'selected_digraph': _v41_direct.get('selected_digraph')}
      and _v41_p1['T4']['is_fixed_text'] is False,
      _v41_e1 or {'comparator_T3': _v41_p1['T3'], 'direct_selected': _v41_direct.get('selected_digraph')})
check('v4.1 toy: score_comparator output identical with _WORKERS 1 and 2',
      _v41_p1 is not None and _v41_p2 is not None
      and json.dumps(str_keys(_v41_p1), sort_keys=True) == json.dumps(str_keys(_v41_p2), sort_keys=True),
      _v41_e1 or _v41_e2)

# (3) phase_b end to end on a temporary directory of TOY comparator JSONL files (two toy families,
#     two k each, primary pool only), with a toy stand-in for the Phase A result. The comparator
#     loader gate labels its source 'study02_comparator_<family>', so STUDY02_AUTHORIZED is set for
#     this call only and restored afterwards; only the toy files written here are read.
_v41_root = Path(tempfile.mkdtemp(prefix='s2_toy_phase_b_'))
for _fam in ('kalevala', 'timm'):
    for _k in range(2):
        _p = _v41_root / _fam / 'currierB_primary' / f'{_k}.jsonl'
        _p.parent.mkdir(parents=True, exist_ok=True)
        _p.write_text(''.join(json.dumps({'bifolio': r['bifolio'], 'arm': r['arm'], 'page': r['page'],
                                          'paragraph': int(r['paragraph'].split('#')[1]), 'line_in_paragraph': 1,
                                          'turn_ok': True, 'tokens': r['tokens']}) + '\n' for r in _v41_tr))
_v41_pa = {'decision': {'proceed_phase_B': True, 'primary_exit_ramp': {'abort': False},
                        'currierA_exit_ramp': {'abort': False}},
           'strata': {p: {'evaluation': _v41_v} for p in RUN.STRATA}}
_v41_pa['strata'][RUN.PRIMARY]['full_pool_descriptive'] = _v41_v
_v41_env_saved = os.environ.get('STUDY02_AUTHORIZED')
os.environ['STUDY02_AUTHORIZED'] = '1'
try:
    _v41_pb, _v41_pberr = _v41_call(RUN.phase_b, _v41_root, _v41_pa, n_null=0)
finally:
    if _v41_env_saved is None:
        os.environ.pop('STUDY02_AUTHORIZED', None)
    else:
        os.environ['STUDY02_AUTHORIZED'] = _v41_env_saved
_v41_ok = False
_v41_detail = _v41_pberr
if _v41_pb is not None:
    try:
        _fams = _v41_pb['families']
        _v41_ok = (set(_fams) == {'kalevala', 'timm'}
                   and all(set(_fams[f]['strata']) == {'currierB_primary'} for f in _fams)
                   and all(_fams[f]['strata']['currierB_primary']['aggregate']['K_eff'] == 2 for f in _fams)
                   and all(len(_fams[f]['strata']['currierB_primary']['per_k']) == 2 for f in _fams)
                   and all(set(x) == {'T1', 'T2', 'T3', 'T4'}
                           for f in _fams for x in _fams[f]['strata']['currierB_primary']['per_k'])
                   and 'kalevala' in _v41_pb['full_pool_descriptive_5_5']
                   and 'timm' not in _v41_pb['full_pool_descriptive_5_5'])
        _v41_detail = {f: {s: d['verdict']['verdict'] for s, d in _fams[f]['strata'].items()} for f in _fams}
    except Exception as e:
        _v41_detail = f'{type(e).__name__}: {e}'
check('v4.1 toy: phase_b runs end to end on toy comparator files (2 families x 2 k) incl. the 5.5 descriptive path',
      _v41_ok, _v41_detail)
check('v4.1 toy: STUDY02_AUTHORIZED restored after the phase_b toy',
      os.environ.get('STUDY02_AUTHORIZED') == _v41_env_saved)

out = {'n': len(RESULTS), 'passed': sum(r['pass'] for r in RESULTS), 'failed': sum(not r['pass'] for r in RESULTS),
       'results': RESULTS}
dest = HERE.parent / 'scoring_tests' / 'toy_test_results.json'
dest.parent.mkdir(exist_ok=True)
dest.write_text(json.dumps(str_keys(out), indent=1, ensure_ascii=False, default=str) + '\n')
for r in RESULTS:
    print(('PASS ' if r['pass'] else 'FAIL ') + r['test'], '' if r['pass'] else r['detail'])
print(out['passed'], '/', out['n'])
