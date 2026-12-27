"""Study #4 addendum - Study #4's own fitting-scope code (prereg v2, checker item 5).

DRAFT ADDENDUM code. new_test_authorized: false.
Cardan/Rugg and the Markov baselines are fitted ONLY on Study #2's calibration-half bifolios among
the included bifolios, taken from the frozen Study #2 split file:
  calibration(currierA_secondary) UNION calibration(currierB_primary_with_nonfocal_quireM).
The unlabelled included bifolios I-1 and J-1 are in neither Study #2 pool, so they are not fitting
bifolios; they belong to the remaining (comparison) bifolios.
The comparison of these fitted controls against Voynich uses the Voynich generic-family delta
computed on the REMAINING included bifolios (included minus fitting bifolios).
Fitting lines: all Step 4A lines (locus_type starting with 'P') of the fitting bifolios, as in
Study #2's calibration loader. The excluded bifolios T-1..T-6, M-1, A-1 are never used.
"""
import json
import s4_common as S

def fitting_scope():
    sp = S.load_split()
    s = sp['splits']
    cal = set(s['currierA_secondary']['calibration']['bifolios']) | \
          set(s['currierB_primary_with_nonfocal_quireM']['calibration']['bifolios'])
    assert not (cal & S.EXCLUDED), 'excluded bifolio in fitting set'
    recs = S.CORE.load_step4a(str(S.STEP4A))
    allb = {d['physical_bifolio'] for d in recs}
    included = allb - S.EXCLUDED
    assert cal <= included
    remaining = included - cal
    return dict(fitting=sorted(cal), remaining=sorted(remaining), included=sorted(included))

def fitting_lines(recs=None):
    fs = fitting_scope()
    fit = set(fs['fitting'])
    if recs is None:
        recs = S.CORE.load_step4a(str(S.STEP4A))
    return [r for r in recs if r['physical_bifolio'] in fit and str(r['locus_type']).startswith('P')]

def remaining_bifolios():
    return set(fitting_scope()['remaining'])
