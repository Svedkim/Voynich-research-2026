#!/usr/bin/env python3
"""Study #4 single runner (prereg v3 sections 6-12).

DRAFT ADDENDUM code. new_test_authorized: false.
REFUSES to run unless the environment variable STUDY04_AUTHORIZED=1 is set, which may only be done
after Voynich Checker's review and Kim Svedberg's written sign-off of the preregistration and this
addendum. Outputs are new files only, written to --out (must not exist).

Order: pins (INVALID on mismatch) -> S1b -> S2 (INVALID stops everything) -> control corpora built
and PRE-SCORING CHECK (generator lengths, corpus files, Timm/Naibbe output; stops on failure) ->
coverage tables -> six arms + Holm/classes/
axes/overall -> sensitivity strata -> paired descriptive -> generic-family Voynich references ->
controls -> comparable strength / specificity -> gate label.
"""
import argparse, json, os, platform, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np

def refuse_unless_authorized():
    if os.environ.get('STUDY04_AUTHORIZED') != '1':
        sys.exit('REFUSED: Study #4 scoring is not authorized (new_test_authorized: false). '
                 'Set STUDY04_AUTHORIZED=1 only after Voynich Checker review and Kim\'s written sign-off.')

def main():
    refuse_unless_authorized()
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--skip-controls', action='store_true', help='robustness half only (debug)')
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        sys.exit('REFUSE: %s exists (never overwrite)' % out)

    import s4_common as S, s4_sanity as SAN, s4_arms as AR, s4_coverage_paired as CP
    import s4_control_corpora as CC, s4_layout_chunks as L, s4_comparable as CMP
    import s4_generic_family as G, s4_decisions as D, s4_fitting_scope as FS
    t0 = time.time()
    pins, hashes_ok, pin_bad = S.pin_report()
    if not hashes_ok:
        out.mkdir(parents=True)
        S.write_new(out / 'study04_result.json', dict(status='INVALID', gate='INVALID',
                    reasons=['input hash mismatch'], pin_mismatches=pin_bad, input_sha256=pins))
        sys.exit('STOP: INVALID (input hash mismatch); nothing is scored or interpreted: %r' % pin_bad)
    fam, recs = S.load_inputs()
    out.mkdir(parents=True)
    manifest = dict(input_sha256=pins, python=platform.python_version(), numpy=np.__version__,
                    code_sha256={p.name: S.sha256(p) for p in sorted(HERE.glob('*.py'))},
                    reused_sha256={p.name: S.sha256(p) for p in sorted((S.ADD / 'reused_s2').glob('*.py'))})

    # ---- sanity
    s1, _ = SAN.s1b(fam, recs)
    s2 = SAN.s2(fam, recs, s1['result'])
    sanity_ok = bool(s1['exact'] and s2['bridge'])
    S.write_new(out / 'sanity.json', dict(S1b=s1, S2=s2, ok=sanity_ok))
    if not sanity_ok:
        S.write_new(out / 'study04_result.json', dict(status='INVALID', gate='INVALID', manifest=manifest))
        sys.exit('STOP: INVALID (S1b/S2 failed); nothing else is run or interpreted')

    zl = recs

    # ---- pre-scoring check (prereg v3): build all control corpora, verify generator lengths,
    # corpus files and Timm/Naibbe output; stop before any scoring if anything fails.
    built = {}; jobs = []
    if not a.skip_controls:
        import s4_prescoring as PS
        cdir = out / 'control_corpora'
        rem = FS.remaining_bifolios()
        jobs = [(st, L.layout_template(zl, st), L.FROZEN_M[st], L.FROZEN_B[st], [n for n in CC.GATING if n not in CC.FITTED])
                for st in ('included_all', 'L_A', 'L_B', 'B_strict9', 'S_H', 'S_NONH')]
        # fitted controls (Cardan/Rugg, Markov): laid out on the remaining (non-fitting) included bifolios
        jobs.append(('remaining_not_fitting', L.layout_template(zl, 'included_all', bifolio_set=rem),
                     L.FROZEN_M['remaining_not_fitting'], L.FROZEN_B['remaining_not_fitting'], sorted(CC.FITTED)))
        try:
            for st, template, M, B_s, names in jobs:
                for name in names:
                    corpora, info = CC.build_control(name, st, template, M, B_s, cdir)
                    built[(name, st)] = (corpora, info, B_s)
            budgets = {}
            for st, template, M, B_s, names in jobs:
                budgets[st] = 6 * B_s * (M + 40) + 2000
            big = max(budgets.values())
            pre = PS.check_built(built, cdir, repeat=lambda n, seed: CC.generator_stream(n, seed, big))
        except Exception as e:
            pre = dict(ok=False, failures=['exception while building/checking control corpora: %r' % e], checks=[])
        S.write_new(out / 'prescoring_check.json', pre)
        if not pre['ok']:
            S.write_new(out / 'study04_result.json', dict(status='STOPPED_PRESCORING_CHECK', gate='NOT_RUN',
                        prescoring_failures=pre['failures'], manifest=manifest))
            sys.exit('STOP: pre-scoring check failed; nothing is scored or interpreted: %r' % pre['failures'][:10])

    it, miss_it = S.retokenise(recs, S.IVTFF / 'IT2a-n.txt')
    rf, miss_rf = S.retokenise(recs, S.IVTFF / 'RF1b-e.txt')
    by = dict(ZL=zl, IT=it, RF=rf)
    inc = lambda b: b not in S.EXCLUDED

    # ---- coverage tables (counts)
    cov = {}
    alt_maps = dict(ZL=None, IT=CP.align_alt(zl, it), RF=CP.align_alt(zl, rf))
    strata_f = dict(included_all=lambda d: True, L_A=S.ARM_LINE_FILTER['L_A'], L_B=S.ARM_LINE_FILTER['L_B'],
                    S_H=S.ARM_LINE_FILTER['S_H'], S_NONH=S.ARM_LINE_FILTER['S_NONH'])
    strata_f.update(S.sensitivity_filters())
    for sname, f in strata_f.items():
        cov[sname] = {tr: CP.coverage(zl, alt_maps[tr], fam, f, inc, tr) for tr in ('ZL', 'IT', 'RF')}
    S.write_new(out / 'coverage_tables.json', cov)

    # ---- robustness arms
    arms = AR.run_arms(by, fam)
    S.write_new(out / 'robustness_arms.json', arms)

    # ---- paired descriptive
    paired = dict(T_IT=CP.paired_analysis(S.included(zl), S.included(it), fam),
                  T_RF=CP.paired_analysis(S.included(zl), S.included(rf), fam))
    S.write_new(out / 'paired_descriptive.json', paired)

    # ---- generic-family Voynich references
    gen = {}
    for st in ('included_all', 'L_A', 'L_B', 'B_strict9', 'S_H', 'S_NONH', 'remaining_not_fitting'):
        gen[st] = dict(generic_primary=AR.generic_voynich(zl, st, 'primary'),
                       generic_sensitivity_table=AR.generic_voynich(zl, st, 'sensitivity'),
                       r1=AR.r1_voynich(zl, fam, st))
    S.write_new(out / 'voynich_generic_references.json', gen)

    spec = dict(status='UNDERPOWERED', reasons=['controls skipped'])
    controls_out = {}
    if not a.skip_controls:
        import s4_estimator as E
        for st, template, M, B_s, names in jobs:
            for name in names:
                corpora, info, _ = built[(name, st)]
                fg = G.GenericFamilies(CC.ALPHABET[name], 'primary')
                fs = G.GenericFamilies(CC.ALPHABET[name], 'sensitivity')
                cres = []; sens_fams = []; prim_fams = []
                for corp in corpora:
                    cres.append(E.score_events(L.corpus_events(corp, fg)))
                    prim_fams.append(G.family_counts(L.corpus_events(corp, fg)))
                    sens_fams.append(G.family_counts(L.corpus_events(corp, fs)))
                summ = CMP.control_summary(cres, info['blocks_in_corpora'])
                ref = gen[st]['generic_primary']
                controls_out.setdefault(st, {})[name] = dict(
                    info=info, corpora=cres, summary=summ, voynich_reference=st,
                    comparable=CMP.comparable(summ, ref['delta']) if ref['delta'] is not None else None,
                    distinct_generic_families_primary=prim_fams,
                    distinct_generic_families_sensitivity_table=sens_fams)
        # ---- primary specificity: unfitted controls on included_all + fitted controls on remaining
        prim = dict(controls_out['included_all'])
        prim.update(controls_out['remaining_not_fitting'])
        kinds = {n: ('natural' if n in CC.NATURAL else 'generator') for n in prim}
        unfitted = {n: c['summary'] for n, c in prim.items() if n not in CC.FITTED}
        spec = CMP.specificity(gen['included_all']['generic_primary'], unfitted,
                               {n: kinds[n] for n in unfitted})
        vref = gen['remaining_not_fitting']['generic_primary']
        fitted_comp = {n: (CMP.comparable(prim[n]['summary'], vref['delta']) if vref['delta'] is not None else None)
                       for n in CC.FITTED}
        comp_all = dict(spec.get('comparable', {}))
        comp_all.update({n + ' (fitted; vs remaining-bifolio Voynich reference)': v for n, v in fitted_comp.items()})
        v_ok = gen['included_all']['generic_primary']['delta'] is not None and \
            gen['included_all']['generic_primary']['delta'] > 0 and gen['included_all']['generic_primary']['LB'] > 0
        if v_ok and any(v is True for v in fitted_comp.values()):
            spec = dict(status='NON_SPECIFIC', reasons=list(spec['reasons']) + ['fitted control comparable: ' +
                        ', '.join(n for n, v in fitted_comp.items() if v is True)], comparable=comp_all)
        elif v_ok and spec['status'] == 'SPECIFIC' and not (vref['N'] and vref['delta'] > 0 and vref['LB'] > 0):
            spec = dict(status='NOT_EVALUABLE', reasons=['remaining-bifolio Voynich generic-family delta <= 0 or LB <= 0'], comparable=comp_all)
        elif v_ok and spec['status'] == 'SPECIFIC' and not any(v is not None for v in fitted_comp.values()) \
                and not any(v is not None for n, v in spec['comparable'].items() if kinds.get(n) == 'generator'):
            spec = dict(status='UNDERPOWERED', reasons=['no message-free/cipher gating control evaluable'], comparable=comp_all)
        else:
            spec = dict(spec, comparable=comp_all)
        S.write_new(out / 'controls.json', controls_out)

    dec = arms['decision']
    _, hashes_ok_end, _ = S.pin_report()      # re-hash pins at the end of the run
    g = D.gate(sanity_ok, bool(hashes_ok and hashes_ok_end), dec['classes'], dec['axes'], dec['overall'], spec)
    S.write_new(out / 'study04_result.json', dict(status='OK', robustness=dec, specificity=spec, gate=g,
                                                   manifest=manifest, seconds=round(time.time() - t0, 1)))
    print(json.dumps(dict(overall=dec['overall'], axes=dec['axes'], specificity=spec['status'], gate=g), indent=1))

if __name__ == '__main__':
    main()
