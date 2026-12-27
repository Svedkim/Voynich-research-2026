"""Study #4 addendum - six robustness arms restricted to included bifolios, sensitivity strata,
REF_INCL and generic-family Voynich references (prereg v2 sections 5, 7, 10).

DRAFT ADDENDUM code. new_test_authorized: false.
Functions here SCORE. They are called only by s4_run_study04.py after the authorization check,
or by toy tests on hand-built inputs.
"""
import s4_common as S
import s4_estimator as E
import s4_decisions as D
import s4_generic_family as G
import s4_fitting_scope as FS
CORE = S.CORE

def arm_records(recs_by_tr, arm):
    if arm == 'T_IT': return S.included(recs_by_tr['IT'])
    if arm == 'T_RF': return S.included(recs_by_tr['RF'])
    return S.included(recs_by_tr['ZL'])

def run_arms(recs_by_tr, fam):
    res = {}
    res['REF_INCL'] = E.score_events(CORE.events(S.included(recs_by_tr['ZL']), fam))
    for arm in S.FAMILY:
        keep = S.ARM_LINE_FILTER[arm]
        res[arm] = E.score_events(CORE.events(arm_records(recs_by_tr, arm), fam, keep=keep))
    sens = {}
    for name, f in S.sensitivity_filters().items():
        ev = CORE.events(S.included(recs_by_tr['ZL']), fam, keep=f)
        if name != 'L_B_strict9':
            sens[name] = dict(eligible_events=len(ev), bifolios=len({e[0] for e in ev}),
                              note='B < 8: counts only, no inference')
        else:
            sens[name] = E.score_events(ev)
    dec = D.classify_family(res)
    return dict(results=res, sensitivity=sens, decision=dec)

def generic_voynich(recs_zl, stratum='included_all', table='primary', bifolio_set=None):
    fam_g = G.GenericFamilies('EVA', table)
    recs = S.included(recs_zl)
    if bifolio_set is not None:
        recs = [d for d in recs if d['physical_bifolio'] in bifolio_set]
    keep = S.ARM_LINE_FILTER.get(stratum, lambda d: True)   # included_all has no entry: keep all included lines (fix dev 002)
    if stratum == 'B_strict9':
        b9 = set(S.strata()['B_strict_9'])
        keep = lambda d: d['physical_bifolio'] in b9 and d['currier_language'] == 'B'
    if stratum == 'remaining_not_fitting':
        rem = FS.remaining_bifolios()
        recs = [d for d in recs if d['physical_bifolio'] in rem]
        keep = lambda d: True
    ev = CORE.events(recs, fam_g, keep=keep)
    r = E.score_events(ev)
    r['distinct_generic_families'] = G.family_counts(ev)
    r['eligible_events'] = len(ev)
    r['table'] = table
    return r

def r1_voynich(recs_zl, fam, stratum):
    recs = S.included(recs_zl)
    keep = S.ARM_LINE_FILTER.get(stratum, lambda d: True)
    if stratum == 'B_strict9':
        b9 = set(S.strata()['B_strict_9'])
        keep = lambda d: d['physical_bifolio'] in b9 and d['currier_language'] == 'B'
    if stratum == 'remaining_not_fitting':
        rem = FS.remaining_bifolios()
        recs = [d for d in recs if d['physical_bifolio'] in rem]
        keep = lambda d: True
    return E.score_events(CORE.events(recs, fam, keep=keep))
