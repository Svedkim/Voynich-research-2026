"""Study #4 addendum - comparable-strength rule and specificity verdict (prereg v2 sections 11.4-11.5).

DRAFT ADDENDUM code. new_test_authorized: false.

Control summary: median delta and median LB across its K_eff corpora; for even K_eff the median is
the UPPER of the two middle values (conservative against a Voynich-specific claim). A median of
lower bounds is NOT a confidence bound.
Comparable: control median LB > 0 AND control median delta >= 0.5 * Voynich generic-family delta on
the same compared stratum.
Voynich reference edge case (v2): if the Voynich generic-family delta <= 0 OR its LB <= 0 on the
primary stratum, specificity is NOT_EVALUABLE (never 'non-specific').
Gating eligibility (v2): a control gates only if its corpora together hold >= 20 complete blocks;
otherwise it is NOT_EVALUABLE for gating and reported descriptively (fallback).
Gate rule when a natural-language control cannot be evaluated: it is reported as NOT_EVALUABLE; the
specificity verdict uses the evaluable gating controls. If NO natural-language gating control is
evaluable, specificity is UNDERPOWERED ('closed for now') unless an evaluable control is comparable
(then NON_SPECIFIC). Same for message-free/cipher controls as a group.
'Any control comparable' has no multiplicity correction (conservative against a specificity claim).
"""
import s4_layout_chunks as L

MIN_BLOCKS_GATE = L.MIN_BLOCKS_GATE

def control_summary(corpus_results, blocks_in_corpora):
    """corpus_results: list of car() results, one per corpus."""
    ev = [r for r in corpus_results if r['N'] and r['B'] >= 8]
    out = dict(K_eff=len(corpus_results), K_evaluable=len(ev), blocks_in_corpora=blocks_in_corpora)
    if not ev:
        out.update(median_delta=None, median_LB=None, status='NOT_EVALUABLE (no evaluable corpus)')
        return out
    out['median_delta'] = L.upper_median([r['delta'] for r in ev])
    out['median_LB'] = L.upper_median([r['LB'] for r in ev])
    out['median_rule'] = 'upper of the two middle values when the count is even'
    if blocks_in_corpora < MIN_BLOCKS_GATE:
        out['status'] = 'NOT_EVALUABLE for gating (< %d complete blocks); descriptive fallback' % MIN_BLOCKS_GATE
        out['gating'] = False
    else:
        out['status'] = 'OK'; out['gating'] = True
    return out

def comparable(summary, voynich_delta):
    if not summary.get('gating') or summary['median_delta'] is None:
        return None
    if not summary['median_LB'] > 0:
        return False
    return bool(summary['median_delta'] >= 0.5 * voynich_delta)

def specificity(voynich_generic, summaries, kinds, primary=True):
    """voynich_generic: car() result of Voynich under the generic rule on the compared stratum.
    summaries: {control: control_summary}; kinds: {control: 'natural'|'generator'}."""
    reasons = []
    if voynich_generic['B'] < 8:
        return dict(status='UNDERPOWERED', reasons=['Voynich generic-family B < 8'], comparable={})
    if not (voynich_generic['delta'] > 0 and voynich_generic['LB'] > 0):
        return dict(status='NOT_EVALUABLE', reasons=['Voynich generic-family delta <= 0 or LB <= 0 on the compared stratum'], comparable={})
    comp = {c: comparable(s, voynich_generic['delta']) for c, s in summaries.items()}
    if any(v is True for v in comp.values()):
        return dict(status='NON_SPECIFIC', reasons=['comparable control(s): ' + ', '.join(c for c, v in comp.items() if v)], comparable=comp)
    nat_ok = any(comp[c] is not None for c in comp if kinds[c] == 'natural')
    gen_ok = any(comp[c] is not None for c in comp if kinds[c] == 'generator')
    if not nat_ok or not gen_ok:
        if not nat_ok: reasons.append('no natural-language gating control evaluable')
        if not gen_ok: reasons.append('no message-free/cipher gating control evaluable')
        return dict(status='UNDERPOWERED', reasons=reasons, comparable=comp)
    ne = [c for c, v in comp.items() if v is None]
    return dict(status='SPECIFIC', reasons=(['not evaluable, descriptive only: ' + ', '.join(ne)] if ne else []), comparable=comp)
