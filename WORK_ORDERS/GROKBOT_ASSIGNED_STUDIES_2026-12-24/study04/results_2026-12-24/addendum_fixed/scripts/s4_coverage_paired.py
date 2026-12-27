"""Study #4 addendum - IT/RF coverage tables (prereg 8.1) and paired common-eligibility (8.2).

DRAFT ADDENDUM code. new_test_authorized: false.
Coverage functions return COUNTS only (metadata). The paired analysis calls the unchanged
estimator and is descriptive; it runs only from the authorized runner.
"""
from collections import Counter, defaultdict
import s4_common as S
import s4_estimator as E
CORE = S.CORE

def positions(n):
    """Event positions of a line with n tokens: 0 = OPEN, 1..n-4 = INTERIOR, n-1 = LANDING."""
    if n == 0:
        return []
    return [0] + list(range(1, n - 3)) + ([n - 1] if n >= 2 else [])

def eligible_line(d):
    return d['locus_type'] == 'P0' and d['paragraph_start'] is False

def align_alt(recs_zl, alt):
    """Map locus -> alternative record (None if missing)."""
    A = {S.locus_key(d): d for d in alt}
    return {S.locus_key(d): A.get(S.locus_key(d)) for d in recs_zl}

def coverage(recs_zl, alt_by_locus, fam, line_filter=lambda d: True, bifolio_filter=lambda b: True,
             alt_name='ZL'):
    """Counts for one transcription on one arm/stratum, restricted to bifolios passing bifolio_filter.
    recs_zl: Step 4A records (metadata source). alt_by_locus: None for ZL itself, else map from align_alt."""
    c = Counter(); per_bif = Counter(); fams = set()
    zl_by = {S.locus_key(d): d for d in recs_zl}
    for d in recs_zl:
        b = d['physical_bifolio']
        if not bifolio_filter(b) or not line_filter(d):
            continue
        k = S.locus_key(d)
        a = d if alt_by_locus is None else alt_by_locus.get(k)
        c['loci_total'] += 1
        if a is None:
            c['loci_missing'] += 1
            continue
        c['loci_present'] += 1
        if not eligible_line(d):
            continue
        T = a['tokens']
        c['eligible_lines'] += 1
        c['tokens_on_eligible_lines'] += len(T)
        if list(T) == list(zl_by[k]['tokens']):
            c['lines_token_identical_to_ZL'] += 1
        for i in positions(len(T)):
            c['event_position_tokens'] += 1
            t = T[i]
            if t in fam:
                c['eligible_events'] += 1; per_bif[b] += 1; fams.add(fam[t])
            else:
                c['no_family'] += 1
                if 'x' in t: c['no_family_contains_x'] += 1
                else: c['no_family_absent_from_step4b'] += 1
    out = {k: c[k] for k in ('loci_total', 'loci_present', 'loci_missing', 'eligible_lines',
                             'tokens_on_eligible_lines', 'event_position_tokens', 'eligible_events',
                             'no_family', 'no_family_contains_x', 'no_family_absent_from_step4b',
                             'lines_token_identical_to_ZL')}
    out['distinct_families'] = len(fams)
    out['bifolios_with_eligible_events'] = sum(1 for v in per_bif.values() if v > 0)
    out['eligible_events_per_bifolio'] = dict(sorted(per_bif.items()))
    out['transcription'] = alt_name
    return out

def paired_positions(recs_zl, alt, fam, bifolio_filter=lambda b: True, line_filter=lambda d: True):
    """Paired positions (prereg 8.2) between ZL records and an alternative-token record list.
    Returns dict with per-transcription event lists restricted to paired positions, and counts."""
    A = {S.locus_key(d): d for d in alt}
    keys = set(); cnt = Counter(); bif_pairs = defaultdict(set)
    for d in recs_zl:
        b = d['physical_bifolio']
        if not bifolio_filter(b) or not line_filter(d) or not eligible_line(d):
            continue
        k = S.locus_key(d)
        a = A.get(k)
        if a is None:
            cnt['lines_missing_in_alt'] += 1; continue
        TZ, TA = d['tokens'], a['tokens']
        if len(TZ) != len(TA):
            cnt['lines_token_count_differs'] += 1
            cnt['unpaired_event_positions_on_such_lines'] += len(positions(len(TZ)))
            continue
        cnt['lines_same_token_count'] += 1
        for i in positions(len(TZ)):
            z_ok, a_ok = TZ[i] in fam, TA[i] in fam
            if z_ok and a_ok:
                keys.add((k, i)); bif_pairs[b].add((k, i))
            elif z_ok:
                cnt['positions_family_ZL_only'] += 1
            elif a_ok:
                cnt['positions_family_alt_only'] += 1
            else:
                cnt['positions_family_neither'] += 1
    cnt['paired_positions'] = len(keys)
    def restrict(recs):
        ev = []
        for d in recs:
            if not eligible_line(d) or not bifolio_filter(d['physical_bifolio']) or not line_filter(d):
                continue
            k = S.locus_key(d); T = d['tokens']
            for i, s in _labelled(len(T)):
                if (k, i) in keys and T[i] in fam:
                    ev.append((d['physical_bifolio'], T[i], fam[T[i]], s,
                               (d['currier_language'], d['illustration_code'], d['lfd_hand'])))
        return ev
    return dict(keys=keys, counts=dict(cnt), bifolios_with_pairs=len(bif_pairs),
                events_zl=restrict(recs_zl), events_alt=restrict(alt))

def _labelled(n):
    if n == 0: return []
    return [(0, 0)] + [(i, 1) for i in range(1, n - 3)] + ([(n - 1, 2)] if n >= 2 else [])

def paired_analysis(recs_zl, alt, fam, bifolio_filter=lambda b: True):
    """Descriptive paired scoring: ZL and alt on the same paired positions, unchanged estimator."""
    P = paired_positions(recs_zl, alt, fam, bifolio_filter)
    out = dict(counts=P['counts'], bifolios_with_pairs=P['bifolios_with_pairs'], label='paired, descriptive')
    if P['bifolios_with_pairs'] < S.MIN_B:
        out['status'] = 'NOT_EVALUABLE (paired positions cover fewer than 8 bifolios)'
        return out
    out['ZL_on_paired'] = E.score_events(P['events_zl'])
    out['ALT_on_paired'] = E.score_events(P['events_alt'])
    assert len(P['events_zl']) == len(P['events_alt']) == P['counts']['paired_positions']
    out['status'] = 'OK'
    return out
