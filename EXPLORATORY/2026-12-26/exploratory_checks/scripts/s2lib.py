"""Exploratory 2026-12-26: thin wrapper around Study #2 locked scoring (scripts_v4_1).
Imports the locked modules unchanged; skips Target 3 (underpowered in Study #2, not asked)."""
import sys, os, json
sys.dont_write_bytecode = True
os.environ['STUDY02_AUTHORIZED'] = '1'   # local exploratory reuse of the locked scoring functions, requested by Kim 26 Dec 2026
S2 = '/workspace/voynich-study2-prep/addendum/scripts_v4_1'
sys.path.insert(0, S2)
import s2_score_common as SC
import s2_common as C
import s2_target1_swap as T1
import s2_target2_twojoin as T2
import s2_target4_entropy as T4
import s2_verdicts as VD

PRIMARY = 'currierB_primary'
STRATA = ('currierB_primary', 'currierB_strict_holdout', 'currierA_secondary')
PHASE_A = json.loads(open('/workspace/voynich-study2-prep/run_phaseA_2026-12-25/results_phaseA.json').read())

def voynich_eval(pool):
    return PHASE_A['strata'][pool]['evaluation']

def score_corpus(path, pool, kind):
    recs = SC.comparator_records(path, 'exploratory_comparator')
    cal = SC.select_arm(recs, 'calibration')
    ev = SC.select_arm(recs, 'evaluation')
    r1 = T1.score_target1(ev, training_lines=[r['tokens'] for r in cal], training='calibration')['pooled']
    r2 = T2.score_target2(ev, training_records=cal, training='calibration')
    v4 = voynich_eval(pool)['T4']
    r4 = T4.score_target4(ev, N_ttr=v4['tokens'])
    r4['is_fixed_text'] = kind == 'fixed_natural_text'
    return {'T1': {'whole': r1['whole']['pct'], 'facing': r1['facing']['pct'], 'swaps': r1.get('swaps')},
            'T2': {'ordinary': r2['kinds']['space']['score_pct'], 'turn': r2['kinds']['turn']['score_pct'],
                   'n_space': r2['kinds']['space']['eligible_joins'], 'n_turn': r2['kinds']['turn']['eligible_joins']},
            'T4': {k: r4[k] for k in ('h2_within_word', 'word_length_sd', 'ttr', 'V')}}

def aggregate_and_band(per_k, pool, kind):
    v = voynich_eval(pool)
    Wv, Fv = v['T1']['pooled']['whole']['pct'], v['T1']['pooled']['facing']['pct']
    Ov = v['T2']['kinds']['space']['score_pct']; Tv = v['T2']['kinds']['turn']['score_pct']
    agg = {'K_eff': len(per_k),
           'T1_whole': VD.across_k([x['T1']['whole'] for x in per_k]),
           'T1_facing': VD.across_k([x['T1']['facing'] for x in per_k]),
           'T2_ordinary': VD.across_k([x['T2']['ordinary'] for x in per_k]),
           'T2_turn': VD.across_k([x['T2']['turn'] for x in per_k]),
           'T4_h2': VD.across_k([x['T4']['h2_within_word'] for x in per_k]),
           'T4_sd': VD.across_k([x['T4']['word_length_sd'] for x in per_k]),
           'T4_ttr': VD.across_k([x['T4']['ttr'] for x in per_k]),
           'T4_V': VD.across_k([x['T4']['V'] for x in per_k])}
    b1 = T1.band_t1(agg['T1_whole']['median'], agg['T1_facing']['median'], Wv, Fv)
    b2 = T2.band_t2(agg['T2_ordinary']['median'], agg['T2_turn']['median'], Ov, Tv)
    c4 = {'h2_within_word': agg['T4_h2']['median'], 'word_length_sd': agg['T4_sd']['median'],
          'ttr': agg['T4_ttr']['median'], 'V': int(round(agg['T4_V']['median']))}
    b4 = T4.band_t4(c4, v['T4'], kind)
    status = {'T1': 'PASS' if b1['pass'] else 'FAIL', 'T2': 'PASS' if b2['pass'] else 'FAIL',
              'T4': 'PASS' if b4['pass'] else 'FAIL'}
    return {'aggregate': agg, 'bands': {'T1': b1, 'T2': b2, 'T4': b4}, 'status': status,
            'voynich': {'T1_whole': Wv, 'T1_facing': Fv, 'T2_ordinary': Ov, 'T2_turn': Tv,
                        'T4': {k: v['T4'][k] for k in ('h2_within_word', 'word_length_sd', 'ttr', 'V')}}}
