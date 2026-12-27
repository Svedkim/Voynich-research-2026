"""Study #2 - Phase B band checks, median rule across K, and verdict table (prereg sections 6, 7, 9).

Target status per family and stratum: 'PASS', 'FAIL', or 'UNDERPOWERED' (Target 3 only).
Verdicts (evaluation arms only):
  JOINT PASS  - all 4 targets pass under one frozen parameter set.
  PARTIAL     - 2-3 targets pass; breaking targets logged.
  FAIL        - 0-1 targets pass; family retired in that parameterization.
  If Target 3 is UNDERPOWERED on the arm, the best attainable verdict is
  'JOINT PASS on powered targets; Target 3 closed for now' (never an unqualified JOINT PASS);
  otherwise verdicts count the powered targets among Targets 1, 2, 4 (PARTIAL if 2 of 3 pass,
  FAIL if 0-1 of 3 pass).
Cross-arm (primary Currier B vs Currier A):
  SPLIT-ARM   - the two arms give different verdicts because Currier A diverges from Currier B on
                the Phase A Target 1 exit-ramp condition (prereg section 6, last paragraph);
  MIXED       - the two arms give different verdicts otherwise.
  Sensitivity strata (strict holdout) never override the primary verdict.
Median rule: a comparator passes a target if the MEDIAN of its K values meets every clause.
With disjoint prose chunks K_eff may be < 20 (addendum v2): the median is taken over the K_eff
available corpora; percentile ranges are reported but never presented as uncertainty when
K_eff < 20.
"""
import statistics

TARGETS = ('T1', 'T2', 'T3', 'T4')


def median(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def percentile(vals, q):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    pos = q * (len(vals) - 1)
    lo = int(pos); hi = min(lo + 1, len(vals) - 1)
    return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)


def across_k(vals):
    k = len([v for v in vals if v is not None])
    return {'K_eff': k, 'median': median(vals),
            'p2.5': percentile(vals, 0.025), 'p97.5': percentile(vals, 0.975),
            'range_is_uncertainty': k >= 20,
            'note': None if k >= 20 else f'K_eff = {k} < 20: percentile range is descriptive only, not uncertainty'}


def family_verdict(status):
    """status: dict target -> 'PASS'/'FAIL'/'UNDERPOWERED'."""
    t3 = status.get('T3')
    powered = [t for t in TARGETS if not (t == 'T3' and t3 == 'UNDERPOWERED')]
    n_pass = sum(1 for t in powered if status.get(t) == 'PASS')
    breaking = [t for t in powered if status.get(t) != 'PASS']
    if t3 == 'UNDERPOWERED':
        if n_pass == 3:
            v = 'JOINT PASS on powered targets; Target 3 closed for now'
        elif n_pass == 2:
            v = 'PARTIAL'
        else:
            v = 'FAIL'
    else:
        if n_pass == 4:
            v = 'JOINT PASS'
        elif n_pass >= 2:
            v = 'PARTIAL'
        else:
            v = 'FAIL'
    return {'verdict': v, 'targets_passed': n_pass, 'powered_targets': powered,
            'breaking_targets': breaking, 'target3': t3}


def cross_arm(primary_verdict, currierA_verdict, exit_ramp_primary_abort, exit_ramp_A_abort):
    if primary_verdict == currierA_verdict:
        return {'label': 'CONSISTENT', 'primary': primary_verdict, 'currierA': currierA_verdict}
    split = bool(exit_ramp_primary_abort) != bool(exit_ramp_A_abort)
    return {'label': 'SPLIT-ARM' if split else 'MIXED', 'primary': primary_verdict,
            'currierA': currierA_verdict,
            'note': 'arms never pooled to rescue a failure; primary verdict governs'}


def phase_a_decision(primary_t1, currierA_t1, target3_status_by_arm):
    """primary_t1 / currierA_t1: dicts from exit_ramp_t1. Target 3 never aborts (prereg section 6)."""
    out = {'primary_exit_ramp': primary_t1, 'currierA_exit_ramp': currierA_t1,
           'target3_status_by_arm': target3_status_by_arm}
    if primary_t1['abort']:
        out['proceed_phase_B'] = False
        out['decision'] = ('STOP before Phase B: Target 1 anomaly on the primary Currier B evaluation '
                           'arm; report as Q20/M-1-specific (or stratum-specific); no band changes')
    else:
        out['proceed_phase_B'] = True
        out['decision'] = 'proceed to Phase B'
        if currierA_t1['abort']:
            out['decision'] += '; Currier A fails the Target 1 exit-ramp condition: split arm reported, continue only on arms that passed'
    return out
