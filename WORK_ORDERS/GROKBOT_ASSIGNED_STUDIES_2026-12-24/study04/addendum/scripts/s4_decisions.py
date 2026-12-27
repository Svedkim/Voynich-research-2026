"""Study #4 addendum - Holm, arm classes, axes, overall and gate mapping (prereg section 9).

DRAFT ADDENDUM code. new_test_authorized: false.
Holm is the runbook's holm() (strict '<'), copied unchanged in behaviour.
"""
import s4_common as S

def holm(p, alpha=S.FWER):
    """Exactly car_robust.holm."""
    order = sorted(p, key=lambda k: (p[k], k)); m = len(order); rej = {}; still = True
    for i, k in enumerate(order):
        still = still and p[k] < alpha / (m - i); rej[k] = still
    return rej

def arm_class(r, rejected, bar=S.ATTEN_BAR):
    """r: car() result dict. NOT_EVALUABLE = B < 8 contributing bifolios."""
    if r['B'] < S.MIN_B: return 'NOT_EVALUABLE'
    if rejected and r['delta'] >= bar: return 'POS'
    if rejected: return 'POS_ATTENUATED'
    if r['delta'] is not None and r['delta'] > 0: return 'DIR'
    return 'NEG'

AXES = {'transcription': ('T_IT', 'T_RF'), 'currier': ('L_A', 'L_B'), 'section': ('S_H', 'S_NONH')}

def axis_from_classes(x, y):
    """Runbook axis rule, extended by prereg v3 9.2 (corrected axis rule, Kim-approved
    24 December 2026, 19:30 Oslo, t3549u "ok") for NOT_EVALUABLE arms.
    An axis with exactly one NOT_EVALUABLE arm is WEAKENED if the evaluable arm is POS or
    POS_ATTENUATED, and NOT_EVALUABLE otherwise; it is never CONFIRMED and never NOT_REPRODUCED.
    An axis is CONFIRMED only when both arms are POS. Returns (label, note)."""
    ne_x, ne_y = x == 'NOT_EVALUABLE', y == 'NOT_EVALUABLE'
    if ne_x and ne_y:
        return 'NOT_EVALUABLE', 'both arms NOT_EVALUABLE'
    if ne_x or ne_y:
        e = y if ne_x else x
        lab = 'WEAKENED' if e in ('POS', 'POS_ATTENUATED') else 'NOT_EVALUABLE'
        return lab, ('one arm NOT_EVALUABLE; evaluable arm %s -> %s (never CONFIRMED, never NOT_REPRODUCED)'
                     % (e, lab))
    if x == 'POS' and y == 'POS': return 'CONFIRMED', ''
    if x.startswith('POS') or y.startswith('POS'): return 'WEAKENED', ''
    return 'NOT_REPRODUCED', ''

def overall_from_axes(ax):
    """Runbook overall rule, extended by prereg v3 9.3: a NOT_EVALUABLE axis is handled explicitly
    as a power limitation (UNDERPOWERED), never counted as NOT_REPRODUCED. An actual
    NOT_REPRODUCED verdict (transcription axis NOT_REPRODUCED, or >= 2 axes NOT_REPRODUCED) takes
    precedence, as FAIL takes precedence over UNDERPOWERED in the gate."""
    vals = list(ax.values())
    nr = sum(v == 'NOT_REPRODUCED' for v in vals)
    if ax['transcription'] == 'NOT_REPRODUCED' or nr >= 2: return 'NOT REPRODUCED'
    if any(v == 'NOT_EVALUABLE' for v in vals): return 'UNDERPOWERED'
    if all(v == 'CONFIRMED' for v in vals): return 'CONFIRMED'
    return 'WEAKENED'

def within_axis_split(cls):
    for a, b in AXES.values():
        x, y = cls[a], cls[b]
        if (x.startswith('POS') and y == 'NEG') or (y.startswith('POS') and x == 'NEG'):
            return True
    return False

def classify_family(results):
    """results: {arm: car result}. Returns per-arm table, axes, overall."""
    p = {k: (results[k]['p_boot'] if results[k]['N'] else 1.0) for k in S.FAMILY}
    rej = holm(p, S.FWER)
    per = {}
    for k in S.FAMILY:
        r = results[k]
        per[k] = dict(cls=arm_class(r, rej[k]), p_boot=p[k], holm_reject=bool(rej[k]),
                      ratio_to_ref=(None if r['delta'] is None else r['delta'] / S.DELTA_REF))
    cls = {k: v['cls'] for k, v in per.items()}
    axes = {}; notes = {}
    for name, (a, b) in AXES.items():
        axes[name], notes[name] = axis_from_classes(cls[a], cls[b])
    return dict(per_arm=per, axes=axes, axis_notes=notes, overall=overall_from_axes(axes), classes=cls)

def gate(sanity_ok, hashes_ok, cls, axes, overall, specificity):
    """specificity: dict(status='SPECIFIC'|'NON_SPECIFIC'|'NOT_EVALUABLE'|'UNDERPOWERED', reasons=[...]).
    Prereg v2: specificity NOT_EVALUABLE (Voynich generic-family delta <= 0 or LB <= 0 on the primary
    stratum) is treated like UNDERPOWERED for the gate and is never read as non-specific.
    Returns dict(label, reasons, notes)."""
    reasons = []; notes = []
    if not sanity_ok or not hashes_ok:
        return dict(label='INVALID', reasons=['S1b/S2 failure' if not sanity_ok else 'input hash mismatch'], notes=[])
    spec = specificity['status']
    non_specific = spec == 'NON_SPECIFIC'
    spec_weak = spec in ('UNDERPOWERED', 'NOT_EVALUABLE')
    if overall == 'NOT REPRODUCED':
        reasons.append('overall NOT REPRODUCED (retired as a within-manuscript robustness claim)')
    if non_specific:
        reasons.append('a gating control is comparable (retired as a Voynich-specific discriminator)')
    if reasons:
        if any(c == 'NOT_EVALUABLE' for c in cls.values()) or spec_weak:
            notes.append('power limitation noted')
        return dict(label='FAIL', reasons=reasons, notes=notes)
    if any(c == 'NOT_EVALUABLE' for c in cls.values()):
        return dict(label='UNDERPOWERED', reasons=['a Holm arm is NOT_EVALUABLE (B < 8)'], notes=['closed for now'])
    if overall == 'UNDERPOWERED' or any(v == 'NOT_EVALUABLE' for v in axes.values()):
        return dict(label='UNDERPOWERED', reasons=['an axis is NOT_EVALUABLE (power limitation)'], notes=['closed for now'])
    if spec_weak:
        why = 'specificity NOT_EVALUABLE' if spec == 'NOT_EVALUABLE' else 'specificity cannot be evaluated'
        if overall == 'CONFIRMED':
            return dict(label='UNDERPOWERED', reasons=[why],
                        notes=['robustness CONFIRMED; specificity closed for now'] + list(specificity.get('reasons', [])))
        return dict(label='UNDERPOWERED', reasons=[why], notes=['closed for now'] + list(specificity.get('reasons', [])))
    if overall == 'CONFIRMED' and spec == 'SPECIFIC':
        return dict(label='PASS', reasons=[], notes=['within-manuscript robustness plus specificity against the tested controls'])
    vals = list(axes.values())
    axes_split = 'CONFIRMED' in vals and 'NOT_REPRODUCED' in vals
    if overall == 'WEAKENED' and (axes_split or within_axis_split(cls)):
        return dict(label='SPLIT', reasons=[], notes=[])
    return dict(label='MIXED', reasons=[], notes=[])
