#!/usr/bin/env python3
"""Study #2 single runner (Phase A and Phase B).

DRAFT ADDENDUM code. new_test_authorized: false.

REFUSES TO RUN unless the environment variable STUDY02_AUTHORIZED == '1'. Setting that variable is
permitted only after Kim Svedberg has signed off the preregistration and this addendum in writing.
Even when authorized, the runner checks the pinned SHA-256 of the preregistration, the split and
the Step 4A input before reading anything.

Usage (only after sign-off):
  STUDY02_AUTHORIZED=1 python3 s2_run_study02.py --phase A --out results_phaseA.json
  STUDY02_AUTHORIZED=1 python3 s2_run_study02.py --phase B --corpora <dir> --phaseA results_phaseA.json --out results_phaseB.json

Addendum v4: --workers N sets the Target 3 null worker count (1 = serial; default = safe cap, or
STUDY02_WORKERS). Values above the safe cap are refused. Results do not depend on the worker count.

Comparator corpora directory layout for Phase B (addendum v1 corpus format, JSONL):
  <dir>/<family_label>/<pool>/<k>.jsonl      k = 0..K_eff-1
  <dir>/<family_label>/kind.txt              optional; if present must equal the locked Target 4
                                             classification of <family_label>
                                             (s2_target4_entropy.FAMILY_TEXT_KIND)
"""
import sys
sys.dont_write_bytecode = True
import argparse, json, os
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_score_common as SC
import s2_common as C
import s2_target1_swap as T1
import s2_target2_twojoin as T2
import s2_target3_network as T3
import s2_target4_entropy as T4
import s2_bootstrap as BS
import s2_verdicts as VD

PREREG = C.PREP / 'STUDY_02_PREREGISTRATION_2026-12-24.md'
PRIMARY = 'currierB_primary'
LOCKED_NULLS = 1999
assert T3.N_NULL == LOCKED_NULLS
SENSITIVITY_READINGS = ('IT2a', 'RF1b_expanded', 'RF1b_reduced', 'RF1b_STA1')
STRATA = ('currierB_primary', 'currierB_strict_holdout', 'currierA_secondary')
_WORKERS = 1


def gate():
    if os.environ.get(SC.AUTH_ENV) != '1':
        raise SystemExit(f'REFUSED: Study #2 runner requires {SC.AUTH_ENV}=1, which may be set only '
                         'after Kim\'s written sign-off of the preregistration and addendum. '
                         'new_test_authorized: false.')
    C.check_pins()
    if C.sha256(PREREG) != C.PREREG_SHA:
        raise SystemExit('PIN MISMATCH preregistration')


def t4_clusters(recs):
    by = defaultdict(list)
    for r in recs:
        by[r['bifolio']].append(r)
    return by


def t4_stat(groups):
    recs = []
    for g in groups:
        recs.extend(g)
    recs = [dict(r, order=i) for i, r in enumerate(recs)]
    s = T4.score_target4(recs)
    return (s['h2_within_word'], s['word_length_sd'], s['ttr'])


def score_voynich_arm(pool, scope, comma_split=False, n_null=T3.N_NULL, boot=True, reading='ZL',
                      run_nulls=True, workers=1):
    src = f'study02_voynich_{pool}_{scope}'
    reading_log = None
    if reading == 'ZL':
        full = SC.voynich_records(SC.pool_bifolios(pool, 'full'), src, comma_split=comma_split)
    else:
        full, reading_log = SC.voynich_reading_records(SC.pool_bifolios(pool, 'full'), src, reading)
    SC.label_arms(full, pool)
    cal = SC.select_arm(full, 'calibration')
    ev = full if scope == 'full' else SC.select_arm(full, 'evaluation')
    r1 = T1.score_target1(ev, training_lines=[r['tokens'] for r in cal], training='calibration')
    r2 = T2.score_target2(ev, training_records=cal, training='calibration')
    r3 = T3.score_target3(ev, n_null=n_null, run_nulls=run_nulls, workers=workers)
    r4 = T4.score_target4(ev)
    out = {'pool': pool, 'scope': scope, 'comma_split': comma_split, 'reading': reading,
           'encoding': SC.READINGS[reading]['encoding'],
           'n_eval_lines': len(ev), 'n_calibration_lines': len(cal),
           'T1': {k: v for k, v in r1.items() if not k.startswith('_')},
           'T2': {k: v for k, v in r2.items() if not k.startswith('_')},
           'T3': r3, 'T4': r4}
    if reading_log is not None:
        out['reading_log'] = {k: (len(v) if isinstance(v, list) else v) for k, v in reading_log.items()}
        out['reading_log']['dropped_locus_ids'] = {k: reading_log[k] for k in ('absent', 'non_alphanumeric', 'single_token')}
    if reading.startswith('RF1b'):
        out['T4_note'] = ('RF reading: character-level Target 4 values are in the RF encoding and are '
                          'never compared numerically with EVA bands (prereg section 3). Sensitivity only.')
    if boot and scope != 'full':
        out['bootstrap'] = {
            'T1_whole_facing': BS.cluster_bootstrap(T1.cluster_stats_t1(r1), BS.t1_stat),
            'T2_ordinary': BS.cluster_bootstrap(r2['_clusters']['space'], BS.t2_stat),
            'T2_turn': BS.cluster_bootstrap(r2['_clusters']['turn'], BS.t2_stat),
            'T4_h2_sd_ttr': BS.cluster_bootstrap_generic(t4_clusters(ev), t4_stat)}
    return out


def phase_a(n_null=T3.N_NULL, workers=1):
    res = {'phase': 'A', 'strata': {}}
    for pool in STRATA:
        res['strata'][pool] = {'evaluation': score_voynich_arm(pool, 'evaluation', n_null=n_null, workers=workers)}
        res['strata'][pool]['comma_sensitivity'] = score_voynich_arm(pool, 'evaluation', comma_split=True,
                                                                     n_null=n_null, boot=False, workers=workers)
    res['strata'][PRIMARY]['full_pool_descriptive'] = score_voynich_arm(PRIMARY, 'full', n_null=n_null, boot=False,
                                                                        workers=workers)
    p = res['strata'][PRIMARY]['evaluation']['T1']['pooled']
    a = res['strata']['currierA_secondary']['evaluation']['T1']['pooled']
    t3s = {pool: ('UNDERPOWERED' if res['strata'][pool]['evaluation']['T3']['observed']['floor']['underpowered']
                  else ('shows split' if res['strata'][pool]['evaluation']['T3'].get('shows_split') else 'no split'))
           for pool in STRATA}
    res['decision'] = VD.phase_a_decision(
        T1.exit_ramp_t1(p['whole']['pct'], p['facing']['pct']),
        T1.exit_ramp_t1(a['whole']['pct'], a['facing']['pct']), t3s)
    res['voynich_evaluation_V'] = {pool: res['strata'][pool]['evaluation']['T4']['V'] for pool in STRATA}
    res['marker_rule'] = {pool: {'selected_digraph': res['strata'][pool]['evaluation']['T3'].get('selected_digraph'),
                                 'tied_marker_classes': res['strata'][pool]['evaluation']['T3'].get('tied_marker_classes'),
                                 'recovered_ch_sh': res['strata'][pool]['evaluation']['T3'].get('marker_rule_ch_sh'),
                                 'selected_label_ch_sh_v3_rule': res['strata'][pool]['evaluation']['T3'].get('marker_rule_selected_label_ch_sh')}
                          for pool in STRATA}
    res['marker_rule_definition'] = ('addendum v4 (Kim-approved 24 December 2026, 22:42 Oslo): recovered_ch_sh is TRUE '
                                     'iff ch+sh, ch or sh is among the classes tied at the selected split (same '
                                     'junction, same smaller piece). The lexicographic tie-break still selects '
                                     'selected_digraph; it is disclosed. S does not depend on the label.')
    # Sensitivity transcriptions (prereg sections 3 and 8): reported per stratum, never used for the
    # Phase A decision, and unable to rescue a ZL failure.
    # Addendum v4 (Kim-approved 24 December 2026, 22:42 Oslo): the 12 readings (4 readings x 3 strata)
    # are report-only. They compute the observed T1/T2/T3/T4 descriptives but run NO Target 3 nulls,
    # and are labelled descriptive-only. phase_a_decision above has already been computed from the
    # ZL evaluation arms only.
    res['sensitivity_readings'] = {}
    for reading in SENSITIVITY_READINGS:
        res['sensitivity_readings'][reading] = {}
        for pool in STRATA:
            r = score_voynich_arm(pool, 'evaluation', n_null=n_null, boot=False, reading=reading,
                                  run_nulls=False)
            r['descriptive_only'] = True
            r['nulls_note'] = 'DESCRIPTIVE ONLY (addendum v4): no Target 3 nulls run for sensitivity readings'
            t3 = r['T3']
            if t3.get('nulls') is None and 'status' not in t3:
                t3['status'] = 'descriptive only: nulls not run (sensitivity reading, addendum v4)'
            t3['shows_split'] = None
            res['sensitivity_readings'][reading][pool] = r
    res['sensitivity_note'] = ('ZL is primary. IT2a, RF1b expanded and RF1b reduced (Grey Mass '
                               'reconstructions of the STA1 RF1b source) and raw STA1 RF1b are '
                               'sensitivity only; sensitivity cannot rescue a ZL failure.')
    return res


def score_comparator(recs, pool, text_kind, voynich, n_null=T3.N_NULL):
    cal = SC.select_arm(recs, 'calibration')
    ev = SC.select_arm(recs, 'evaluation')
    r1 = T1.score_target1(ev, training_lines=[r['tokens'] for r in cal], training='calibration')['pooled']
    r2 = T2.score_target2(ev, training_records=cal, training='calibration')
    r3 = T3.score_target3(ev, n_null=n_null, workers=_WORKERS)
    v4 = voynich['T4']
    r4 = T4.score_target4(ev, N_ttr=v4['tokens'])
    r4['is_fixed_text'] = text_kind == 'fixed_natural_text'
    return {'T1': {'whole': r1['whole']['pct'], 'facing': r1['facing']['pct']},
            'T2': {'ordinary': r2['kinds']['space']['score_pct'], 'turn': r2['kinds']['turn']['score_pct']},
            'T3': {'shows_split': r3.get('shows_split'), 'status': r3.get('status', 'powered'),
                   'selected_digraph': r3.get('selected_digraph')},
            'T4': r4}


ZERO_SHOT = ('cremma_diplomatic', 'cremma_perturbed', 'cremma_stripped_az', 'forme_of_cury',
             'viandier', 'kalevala', 'faust', 'naibbe')


def score_comparator_full_pool(recs, text_kind, voynich_full, n_null=T3.N_NULL):
    """Prereg 5.5: zero-shot comparators scored on the full 13-bifolio primary Currier B pool.
    Target 1 and Target 2 tables are still trained only on the imposed calibration lines.
    DESCRIPTIVE only; never enters a verdict."""
    cal = SC.select_arm(recs, 'calibration')
    full = list(recs)
    r1 = T1.score_target1(full, training_lines=[r['tokens'] for r in cal], training='calibration')['pooled']
    r2 = T2.score_target2(full, training_records=cal, training='calibration')
    r3 = T3.score_target3(full, n_null=n_null, workers=_WORKERS)
    r4 = T4.score_target4(full, N_ttr=voynich_full['T4']['tokens'])
    r4['is_fixed_text'] = text_kind == 'fixed_natural_text'
    return {'T1': {'whole': r1['whole']['pct'], 'facing': r1['facing']['pct']},
            'T2': {'ordinary': r2['kinds']['space']['score_pct'], 'turn': r2['kinds']['turn']['score_pct']},
            'T3': {'shows_split': r3.get('shows_split'), 'status': r3.get('status', 'powered'),
                   'selected_digraph': r3.get('selected_digraph')},
            'T4': r4}


def phase_b(corpora_dir, phase_a_res, n_null=T3.N_NULL):
    if not phase_a_res['decision']['proceed_phase_B']:
        raise SystemExit('Phase A exit ramp fired on the primary arm: Phase B is not run.')
    corpora_dir = Path(corpora_dir)
    res = {'phase': 'B', 'families': {}}
    workers = _WORKERS
    verdicts = defaultdict(dict)
    for fam_dir in sorted(p for p in corpora_dir.iterdir() if p.is_dir()):
        fam = fam_dir.name
        # Locked classification (implementation decision under Kim-approved amendment 2); a
        # kind.txt, if present, must agree, otherwise the run stops.
        kind = T4.family_text_kind(fam)
        kf = fam_dir / 'kind.txt'
        if kf.exists() and kf.read_text().strip() != kind:
            raise SystemExit(f'{fam}: kind.txt says {kf.read_text().strip()!r} but the locked '
                             f'classification is {kind!r}')
        res['families'][fam] = {'text_kind': kind, 'strata': {}}
        for pool in STRATA:
            v = phase_a_res['strata'][pool]['evaluation']
            files = sorted((fam_dir / pool).glob('*.jsonl')) if (fam_dir / pool).exists() else []
            per_k = []
            for f in files:
                recs = SC.comparator_records(f, f'study02_comparator_{fam}')
                per_k.append(score_comparator(recs, pool, kind, v, n_null=n_null))
            if not per_k:
                continue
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
            v3_under = v['T3']['observed']['floor']['underpowered']
            if v3_under:
                s3 = 'UNDERPOWERED'
            else:
                share = sum(1 for x in per_k if x['T3']['shows_split']) / len(per_k)
                s3 = 'PASS' if share > 0.5 else 'FAIL'   # median of a 0/1 indicator = majority
                agg['T3_share_showing_split'] = share
            status = {'T1': 'PASS' if b1['pass'] else 'FAIL', 'T2': 'PASS' if b2['pass'] else 'FAIL',
                      'T3': s3, 'T4': 'PASS' if b4['pass'] else 'FAIL'}
            fv = VD.family_verdict(status)
            res['families'][fam]['strata'][pool] = {'aggregate': agg, 'bands': {'T1': b1, 'T2': b2, 'T4': b4},
                                                    'status': status, 'verdict': fv, 'per_k': per_k}
            verdicts[fam][pool] = fv['verdict']
    # Prereg 5.5 descriptive scoring: zero-shot families on the full primary pool.
    vfull = phase_a_res['strata'][PRIMARY].get('full_pool_descriptive')
    res['full_pool_descriptive_5_5'] = {
        'note': ('DESCRIPTIVE (prereg 5.5): zero-shot families scored on the full 13-bifolio primary '
                 'Currier B pool; T1/T2 tables trained on the 7 imposed calibration bifolios only; '
                 'never used for any verdict.')}
    if vfull is None:
        res['full_pool_descriptive_5_5']['status'] = 'not computed: Phase A output lacks full_pool_descriptive'
    else:
        for fam_dir in sorted(p for p in corpora_dir.iterdir() if p.is_dir()):
            fam = fam_dir.name
            if fam not in ZERO_SHOT:
                continue
            kind = T4.family_text_kind(fam)
            files = sorted((fam_dir / PRIMARY).glob('*.jsonl')) if (fam_dir / PRIMARY).exists() else []
            per_k = [score_comparator_full_pool(SC.comparator_records(f, f'study02_comparator_{fam}'),
                                                kind, vfull, n_null=n_null) for f in files]
            if not per_k:
                continue
            agg = {'K_eff': len(per_k),
                   'T1_whole': VD.across_k([x['T1']['whole'] for x in per_k]),
                   'T1_facing': VD.across_k([x['T1']['facing'] for x in per_k]),
                   'T2_ordinary': VD.across_k([x['T2']['ordinary'] for x in per_k]),
                   'T2_turn': VD.across_k([x['T2']['turn'] for x in per_k]),
                   'T4_h2': VD.across_k([x['T4']['h2_within_word'] for x in per_k]),
                   'T4_sd': VD.across_k([x['T4']['word_length_sd'] for x in per_k]),
                   'T4_ttr': VD.across_k([x['T4']['ttr'] for x in per_k]),
                   'T4_V': VD.across_k([x['T4']['V'] for x in per_k]),
                   'T3_share_showing_split': sum(1 for x in per_k if x['T3']['shows_split']) / len(per_k)}
            Wv, Fv = vfull['T1']['pooled']['whole']['pct'], vfull['T1']['pooled']['facing']['pct']
            bands = {'T1': T1.band_t1(agg['T1_whole']['median'], agg['T1_facing']['median'], Wv, Fv),
                     'T2': T2.band_t2(agg['T2_ordinary']['median'], agg['T2_turn']['median'],
                                      vfull['T2']['kinds']['space']['score_pct'],
                                      vfull['T2']['kinds']['turn']['score_pct']),
                     'T4': T4.band_t4({'h2_within_word': agg['T4_h2']['median'],
                                       'word_length_sd': agg['T4_sd']['median'],
                                       'ttr': agg['T4_ttr']['median'],
                                       'V': int(round(agg['T4_V']['median']))}, vfull['T4'], kind)}
            res['full_pool_descriptive_5_5'][fam] = {'aggregate': agg, 'bands_descriptive': bands,
                                                     'per_k': per_k}
    for fam, d in verdicts.items():
        if PRIMARY in d and 'currierA_secondary' in d:
            dec = phase_a_res['decision']
            res['families'][fam]['cross_arm'] = VD.cross_arm(
                d[PRIMARY], d['currierA_secondary'],
                dec['primary_exit_ramp']['abort'], dec['currierA_exit_ramp']['abort'])
    return res


def main():
    gate()
    ap = argparse.ArgumentParser()
    ap.add_argument('--phase', choices=['A', 'B'], required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--corpora')
    ap.add_argument('--phaseA')
    ap.add_argument('--nulls', type=int, default=T3.N_NULL)
    ap.add_argument('--workers', type=int, default=None,
                    help='Target 3 null workers (1 = serial). Default: safe cap or STUDY02_WORKERS.')
    a = ap.parse_args()
    # addendum v3: --nulls is locked at the preregistered 1,999 per null type (prereg 7.3).
    if a.nulls != LOCKED_NULLS:
        raise SystemExit(f'REFUSED: --nulls is locked at {LOCKED_NULLS} (prereg 7.3); got {a.nulls}')
    global _WORKERS
    _WORKERS = T3.resolve_workers(a.workers)
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists; results are written as new files only')
    if a.phase == 'A':
        res = phase_a(a.nulls, _WORKERS)
    else:
        res = phase_b(a.corpora, json.loads(Path(a.phaseA).read_text()), a.nulls)
    res['t3_workers'] = _WORKERS
    Path(a.out).write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str) + '\n')
    print('written', a.out)


if __name__ == '__main__':
    main()
