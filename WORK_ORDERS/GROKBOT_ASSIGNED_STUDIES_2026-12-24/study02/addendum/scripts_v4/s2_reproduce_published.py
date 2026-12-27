#!/usr/bin/env python3
"""Reproductions of ALREADY-PUBLISHED results, on exactly the published inputs only.

Allowed inputs (whitelisted in s2_score_common.REPRO_SOURCES):
  * 'repro_published_q20_swap': Quire 20 (quire_code 'T') Step 4A lines, Grey Mass swap test with
    the published leave-one-sheet-out training (panel/edges.py).
    Published: 4,901 swaps; facing 71.88% (3,015 wins / 1,016 ties / 870 losses);
    whole-pair 54.94% (1,142 / 3,101 / 658).
  * 'repro_published_manuscript_twojoin': all 3,986 Step 4A lines, Boundaries two-join test with
    the published leave-one-sheet-out training (detail/boundaries.py).
    Published: ordinary 62.29%, drawing markers 51.78%, turns 51.07%; Q20 ordinary 64.72%, turns 50.08%.
No Study #2 arm, stratum or comparator is read. Nothing is tuned.
"""
import sys
sys.dont_write_bytecode = True
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_score_common as SC
import s2_common as C
import s2_target1_swap as T1
import s2_target2_twojoin as T2


def load_step4a(pred):
    C.check_pins()
    rows = [json.loads(l) for l in C.STEP4A.read_text().splitlines() if l.strip()]
    return rows, [r for r in rows if pred(r)]


def q20_swap():
    SC.require_authorization('repro_published_q20_swap')
    _, q = load_step4a(lambda r: r['quire_code'] == 'T')
    recs = [{'bifolio': r['physical_bifolio'], 'tokens': list(r['tokens']), 'order': i} for i, r in enumerate(q)]
    res = T1.score_target1(recs, training='published_leave_one_sheet_out')
    p = res['pooled']
    got = {'lines': len(q), 'tokens': sum(len(r['tokens']) for r in q), 'sheets': len({r['physical_bifolio'] for r in q}),
           'swaps': p['swaps'],
           'facing_pct': round(p['facing']['pct'], 2), 'facing': [p['facing']['wins'], p['facing']['ties'], p['facing']['losses']],
           'whole_pct': round(p['whole']['pct'], 2), 'whole': [p['whole']['wins'], p['whole']['ties'], p['whole']['losses']]}
    pub = {'swaps': 4901, 'facing_pct': 71.88, 'facing': [3015, 1016, 870],
           'whole_pct': 54.94, 'whole': [1142, 3101, 658]}
    match = all(got[k] == v for k, v in pub.items())
    return {'published': pub, 'reproduced': got, 'match': match}


def manuscript_twojoin():
    SC.require_authorization('repro_published_manuscript_twojoin')
    rows, _ = load_step4a(lambda r: True)
    recs = []
    prev = None
    for i, r in enumerate(rows):
        ln = SC.locus_number(r['locus_id'])
        turn_ok = bool(prev is not None and prev['page_id'] == r['page_id']
                       and prev['paragraph_index'] == r['paragraph_index']
                       and SC.locus_number(prev['locus_id']) + 1 == ln)
        recs.append({'bifolio': r['physical_bifolio'], 'page': r['page_id'],
                     'paragraph': f"{r['page_id']}#{r['paragraph_index']}", 'locus_no': ln,
                     'turn_ok': turn_ok, 'tokens': list(r['tokens']),
                     'marked': sorted(b['token_index_after_boundary'] for b in r['drawing_boundaries']),
                     'order': i})
        prev = r
    res = T2.score_target2(recs, training='published_leave_one_sheet_out')
    k = res['kinds']
    got = {'lines': len(recs),
           'ordinary': round(k['space']['score_pct'], 2), 'marked': round(k['marked']['score_pct'], 2),
           'turn': round(k['turn']['score_pct'], 2),
           'counts': {kk: {'available': k[kk]['available_joins'], 'eligible': k[kk]['eligible_joins'],
                           'choices': k[kk]['choices']} for kk in k}}
    # Q20 alone: aggregate per-bifolio stats of T sheets
    q = {}
    for kk in ('space', 'turn'):
        w = s = 0.0; el = ch = 0
        for b, st in k[kk]['per_bifolio'].items():
            if b.startswith('T-'):
                w += st['wsum']; s += st['signed']; el += st['eligible']; ch += st['choices']
        q[kk] = {'score': round(50 + 50 * s / w, 2) if w else None, 'eligible': el, 'choices': ch}
    got['q20_ordinary'] = q['space']; got['q20_turn'] = q['turn']
    pub = {'ordinary': 62.29, 'marked': 51.78, 'turn': 51.07,
           'counts': {'space': {'available': 27314, 'eligible': 27314, 'choices': 714960},
                      'marked': {'available': 752, 'eligible': 720, 'choices': 2497},
                      'turn': {'available': 3240, 'eligible': 2720, 'choices': 8669}},
           'q20_ordinary': {'score': 64.72, 'eligible': 9009}, 'q20_turn': {'score': 50.08, 'eligible': 449}}
    match = (got['ordinary'] == pub['ordinary'] and got['marked'] == pub['marked'] and got['turn'] == pub['turn']
             and got['counts'] == pub['counts']
             and got['q20_ordinary']['score'] == 64.72 and got['q20_ordinary']['eligible'] == 9009
             and got['q20_turn']['score'] == 50.08 and got['q20_turn']['eligible'] == 449)
    return {'published': pub, 'reproduced': got, 'match': match}


if __name__ == '__main__':
    out = {'q20_swap': q20_swap(), 'manuscript_twojoin': manuscript_twojoin()}
    dest = HERE.parent / 'scoring_tests' / 'reproduction_results.json'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))
