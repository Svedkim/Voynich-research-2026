"""Study #2 addendum - loader of CALIBRATION-arm Voynich lines (ZL, Step 4A v0.6) for fitting
generators and Markov baselines.

DRAFT ADDENDUM code. new_test_authorized: false.
Guard: by default only bifolios in the calibration arm of the requested pool are returned.
Evaluation-arm and full-pool scopes are refused unless allow_evaluation=True, which exists only
for a later descriptive check and must not be used for fitting.
"""
import json
import s2_common as C

def calibration_lines(pool, allow_evaluation=False, scope='calibration'):
    if scope != 'calibration' and not allow_evaluation:
        raise PermissionError('fitting may use calibration bifolios only (prereg 5.2, 8)')
    sp = C.load_split()
    s = sp['splits'][C.POOLS[pool]]
    bifs = set(s['pool_counts']['bifolios'] if scope == 'full' else s[scope]['bifolios'])
    C.check_pins()
    rows = []
    for raw in C.STEP4A.read_text().splitlines():
        if not raw.strip():
            continue
        r = json.loads(raw)
        if r['physical_bifolio'] not in bifs or not str(r['locus_type']).startswith('P'):
            continue
        if len(r['tokens']) < 2:
            continue
        rows.append(r)
    return rows

def calibration_tokens(pool):
    return [list(r['tokens']) for r in calibration_lines(pool)]
