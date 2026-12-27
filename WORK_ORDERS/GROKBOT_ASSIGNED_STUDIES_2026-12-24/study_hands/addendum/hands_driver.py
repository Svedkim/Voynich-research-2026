#!/usr/bin/env python3
"""Hands study - code addendum v2 (25 December 2026). Thin driver.

Preregistration: STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md
  SHA-256 a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2
Question (frozen, unchanged): "Do the locked line-bound measures change with section (subject)
when the scribal hand is held fixed?"  This addendum does not change what the question asks.

STATUS: v2 fixes Voynich Checker's code-addendum v1 review (Hand 2 unique-most-extreme rule;
A8 integrity ramp extended). Built on the box only; NOT frozen, NOT reviewed, NOT authorized
for scoring.
new_test_authorized: false.

Gates
-----
* Every mode except --toy refuses unless HANDS_STUDY_AUTHORIZED=1 (checked before anything is read).
* --score additionally refuses unless HANDS_STUDY_SCORING_APPROVED=1, which may be set only after
  Kim's separate written go-ahead for the single scoring run. (Extra guard added by this addendum;
  see addendum document, deviations.)
* Real Voynich records are loaded only through the reused v4.1 loaders
  (s2_score_common.voynich_records / voynich_reading_records), which call require_authorization()
  and therefore also need STUDY02_AUTHORIZED=1. The driver never sets that variable itself.
* --dry-run-counts loads records and prints COUNTS only (lines, bifolios, pages, tokens,
  within-line pairs, joins, training-set sizes). It never calls a scoring function.

Reused, unmodified (byte-exact copies in scripts_v4_1/, verified against
Study #2 SHA256SUMS_v4_1_2026-12-24): s2_target1_swap, s2_target2_twojoin, s2_target4_entropy,
s2_bootstrap, s2_score_common, and s2_score_common's import s2_common.
"""
import argparse
import hashlib
import json
import math
import os
import random
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
V41 = HERE / 'scripts_v4_1'
sys.path.insert(0, str(V41))

AUTH_ENV = 'HANDS_STUDY_AUTHORIZED'
SCORE_ENV = 'HANDS_STUDY_SCORING_APPROVED'

PREREG = HERE.parent / 'STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md'
PREREG_SHA = 'a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2'
STEP4A = Path('/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl')
STEP4A_SHA = '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
REUSED_SHA = {
    's2_target1_swap.py': 'f0d136f3f90cbd859b58bb91c3fbf5a84b2df238e17fed79d8250c8e0136d45c',
    's2_target2_twojoin.py': '77135b5c6bfaaa7d0f4d419472accbf0069deeb63a738b23043513bfc01dcdc9',
    's2_target4_entropy.py': '50c8bdceb080eee554539d1f3c459acc93442e22fb8c9552132a7754c7c1a116',
    's2_bootstrap.py': '1e2e313763054cdb6d8102d352a3be18ac87f9498671051a4ba9dfc660b53304',
    's2_score_common.py': 'c6cd0ef3cc4e911d9f1977240c33e176dd4d55953b8f96ea721f67fa57730a93',
    's2_common.py': '944dc4d6db4caf47a1c7aae4043ceab55ce957e778b53c4ddae8d6d5bd821c15',
    # imported only by the integrity ramp (8.2), which runs inside --score only:
    's2_run_study02.py': '76ffb0196729b248ea70daa80c1a0fccff97c2402c07e4a6a2ebe7e64afe008d',
    's2_target3_network.py': '6e2532ded3cfb4b87189c693db198a90bfd4eb1fea1099d17200ee4e3c4223b6',
    's2_verdicts.py': '3f9666a19e4407ff13a579c7e28adee43046504ec2b46fea34f03595d1da4ac8',
    # v2 (A8): locked-baseline reproductions for the integrity ramp (8.2), inside --score only:
    's2_reproduce_published.py': '4b06d385045c7c3cd4ee44f7f84e58759cd7ad6749cd2db26f71468e20b98f3a',
}

SEED_BOOT = 20261225          # prereg 6.4
SEED_PERM = 20261226          # prereg 6.4 (only if permutations were sampled; exact here)
BOOT_REPS = 10000             # prereg 6.2
ALPHA = 0.05
MAX_WORKERS = 6

EXCLUDED_BIFOLIOS = {'T-1', 'T-2', 'T-3', 'T-4', 'T-5', 'T-6', 'M-1', 'A-1'}   # prereg 4.1
FROZEN_SITE_PAGES = {'f75v', 'f84r', 'f108r', 'f108v'}                         # overlap freeze

# Cells (prereg 4.2). Membership is by line: lfd_hand x illustration_code.
CELLS = {
    'H1_herbal': ('1', 'H'), 'H1_pharma': ('1', 'P'),
    'H2_herbal': ('2', 'H'), 'H2_bio': ('2', 'B'),
    'H2_text': ('2', 'T'),
}
PRIMARY_CELLS = ['H1_herbal', 'H1_pharma', 'H2_herbal', 'H2_bio']
COMPARISONS = {  # hand -> (herbal cell, non-herbal cell); Delta = non-herbal - herbal (6.1)
    'H1': ('H1_herbal', 'H1_pharma'),
    'H2': ('H2_herbal', 'H2_bio'),
}
HAND_OF_CELL = {'H1_herbal': '1', 'H1_pharma': '1', 'H2_herbal': '2', 'H2_bio': '2', 'H2_text': '2'}
SECTION_OF_CELL = {k: v[1] for k, v in CELLS.items()}

# Prereg 4.2 bifolio lists (checked against the data in the dry run).
EXPECTED_BIFOLIOS = {
    'H1_herbal': ['A-2', 'A-3', 'A-4', 'B-1', 'B-2', 'B-3', 'B-4', 'C-1', 'C-2', 'C-3', 'C-4',
                  'D-1', 'D-3', 'D-4', 'E-3', 'E-4', 'F-2', 'F-4', 'G-1', 'G-3', 'G-4', 'O-1', 'Q-1'],
    'H1_pharma': ['O-2', 'S-1', 'S-2'],
    'H2_herbal': ['D-2', 'E-1', 'E-2', 'F-3', 'G-2'],
    'H2_bio': ['M-2', 'M-3', 'M-4', 'M-5'],
    'H2_text': ['M-2', 'N-1'],
}
# Prereg 4.4 cell volumes: pages, bifolios, lines, tokens, within-line pairs, line joins.
EXPECTED_VOLUMES = {
    'H1_herbal': (92, 23, 1173, 7123, 5950, 1001),
    'H1_pharma': (16, 3, 223, 2161, 1938, 179),
    'H2_herbal': (20, 5, 253, 2209, 1956, 211),
    'H2_bio': (15, 4, 563, 4483, 3920, 498),
    'H2_text': (4, 2, 166, 1657, 1491, 144),
}
EXPECTED_POOLS = {'same_hand_H1': (1396, 26), 'same_hand_H2': (995, 10), 'pooled': (2675, 42)}

MEASURES = ['M1', 'M2', 'M3', 'M4']
PRIMARY_MEASURES = ['M1', 'M2']
SECONDARY_MEASURES = ['M3', 'M4']
THRESHOLD = {'M1': 5.0, 'M2': 3.0, 'M3': 0.15, 'M4': 0.20}      # prereg 6.3 (tolerance-based)
RAMP_MIN = {'M1': 10.0, 'M2': 6.0}                               # prereg 8.4
VOLUME_FLOOR = {'lines': 200, 'joins': 150, 'bifolios': 3}      # prereg 7.1
SCHEMES = ['same_hand', 'pooled', 'section_excluded']
EPS = 1e-12


class Refused(SystemExit):
    pass


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def require_hands_authorization():
    if os.environ.get(AUTH_ENV) != '1':
        raise Refused(f'REFUSED: {AUTH_ENV}=1 is not set (hands study not authorized).')
    return True


def check_pins():
    bad = []
    for p, want in [(PREREG, PREREG_SHA), (STEP4A, STEP4A_SHA)] + \
            [(V41 / f, h) for f, h in REUSED_SHA.items()]:
        got = sha256(p) if Path(p).exists() else 'MISSING'
        if got != want:
            bad.append(f'{p}: {got} != {want}')
    if bad:
        raise SystemExit('PIN MISMATCH (exit ramp 8.1): ' + '; '.join(bad))
    return True


# ============================================================================ loading
def _page_key(pid):
    import re
    m = re.match(r'^f(\d+)([rv])(\d*)$', pid)
    if not m:
        return (10**6, pid, 0, pid)
    return (int(m.group(1)), m.group(2), int(m.group(3) or 0), pid)


def annotate(records):
    """Attach reading-order index and 'prev_locus' (locus_id of the previous retained line on the
    same page, in reading order) so that the M-2/N-1 join rule can be applied per cell.
    Records must be the loader output (already in reading order, 'order' field)."""
    recs = sorted(records, key=lambda r: r['order'])
    last_on_page = {}
    out = []
    for i, r in enumerate(recs):
        r = dict(r)
        r['_idx'] = i
        r['prev_locus'] = last_on_page.get(r['page'])
        last_on_page[r['page']] = r['locus_id']
        out.append(r)
    return out


def apply_exclusions(records):
    """Prereg 4.1: drop whole bifolios Q20 (T-1..T-6), M-1, A-1; frozen-site pages."""
    return [r for r in records if r['bifolio'] not in EXCLUDED_BIFOLIOS
            and r['page'] not in FROZEN_SITE_PAGES]


def load_real(reading='ZL'):
    """Load Step 4A v0.6 retained paragraph lines through the gated v4.1 loader."""
    import s2_score_common as SC
    bifs = sorted({json.loads(l)['physical_bifolio']
                   for l in STEP4A.read_text().splitlines() if l.strip()})
    src = 'hands_study_' + reading
    if reading == 'ZL':
        recs = SC.voynich_records(bifs, src)                       # gated
    elif reading == 'comma':
        recs = SC.voynich_records(bifs, src, comma_split=True)     # gated
    elif reading == 'IT2a':
        recs, _log = SC.voynich_reading_records(bifs, src, 'IT2a')  # gated
    else:
        raise ValueError(reading)
    return annotate(recs)


# ============================================================================ cells
def in_cell(r, cell):
    h, s = CELLS[cell]
    return str(r['hand']) == h and r['section'] == s


def cell_records(records_ex, cell):
    """Cell lines (M-2/N-1 rule: only the cell's own lines) with turns cut where the previous
    retained line on the page is not in the cell ('a line join is kept only if both of its lines
    belong to the cell being scored', prereg 5.1)."""
    sel = [r for r in records_ex if in_cell(r, cell)]
    ids = {r['locus_id'] for r in sel}
    out = []
    for r in sel:
        r = dict(r)
        if r.get('turn_ok') and r['prev_locus'] not in ids:
            r['turn_ok'] = False
        out.append(r)
    return out


def line_joins_volume(cell_recs):
    """DATA_VOLUME / prereg 4.4 'line joins': consecutive retained lines within the same paragraph
    (line_in_paragraph consecutive), both in the cell."""
    ids = {r['locus_id'] for r in cell_recs}
    by_page = defaultdict(list)
    for r in cell_recs:
        by_page[r['page']].append(r)
    n = 0
    for v in by_page.values():
        v = sorted(v, key=lambda r: r['_idx'])
        for a, b in zip(v, v[1:]):
            if b.get('_lip') is not None and a.get('_lip') is not None:
                if b['_lip'] == a['_lip'] + 1 and b['paragraph'] == a['paragraph']:
                    n += 1
            else:
                if b.get('turn_ok') and a['locus_id'] in ids:
                    n += 1
    return n


def t2_turns(cell_recs):
    """Turns as the reused T2 code sees them (turn_ok, same page and paragraph)."""
    recs = sorted(cell_recs, key=lambda r: r['order'])
    n = 0
    for prev, r in zip(recs, recs[1:]):
        if r.get('turn_ok') and prev['page'] == r['page'] and prev['paragraph'] == r['paragraph']:
            n += 1
    return n


def cell_counts(cell_recs):
    marked = 0
    for r in cell_recs:
        marked += len(r.get('marked') or [])
    toks = sum(len(r['tokens']) for r in cell_recs)
    return {'pages': len({r['page'] for r in cell_recs}),
            'bifolios': len({r['bifolio'] for r in cell_recs}),
            'bifolio_list': sorted({r['bifolio'] for r in cell_recs}),
            'lines': len(cell_recs), 'tokens': toks, 'within_line_pairs': toks - len(cell_recs),
            'line_joins_volume_def': line_joins_volume(cell_recs),
            'turns_t2_locus_consecutive': t2_turns(cell_recs),
            'drawing_marked_joins': marked,
            'ordinary_within_line_joins': toks - len(cell_recs) - marked}


# ============================================================================ training sets
def training_records(records_ex, scored_bifolio, scheme, hand, section):
    """Training lines for a scored bifolio under a scheme (prereg 5.1). Always excludes every
    line of the scored bifolio (M-2 rule: all of M-2 excluded when M-2 is scored)."""
    pool = [r for r in records_ex if r['bifolio'] != scored_bifolio]
    if scheme == 'same_hand':
        return [r for r in pool if str(r['hand']) == str(hand)]
    if scheme == 'pooled':
        return pool
    if scheme == 'section_excluded':
        return [r for r in pool if str(r['hand']) == str(hand) and r['section'] != section]
    raise ValueError(scheme)


def scored_units(records_ex):
    """(cell, bifolio) units to score: each bifolio of each cell, including descriptive H2_text."""
    units = []
    for cell in ['H1_herbal', 'H1_pharma', 'H2_herbal', 'H2_bio', 'H2_text']:
        for b in sorted({r['bifolio'] for r in records_ex if in_cell(r, cell)}):
            units.append((cell, b))
    return units


# ============================================================================ scoring (route 1)
def _clusters_t2(res, kind):
    return {b: list(v) for b, v in res['_clusters'][kind].items()}


def score_unit_route1(cell_recs_bif, train_recs, T1, T2):
    """Route 1 (prereg 5.1): score one bifolio's cell lines with training='calibration', passing
    exactly the training lines defined for that bifolio and scheme."""
    r1 = T1.score_target1(cell_recs_bif, training_lines=[t['tokens'] for t in train_recs],
                          training='calibration')
    r2 = T2.score_target2(cell_recs_bif, training_records=train_recs, training='calibration')
    b = cell_recs_bif[0]['bifolio']
    t1c = T1.cluster_stats_t1(r1).get(b, [0, 0, 0, 0, 0])
    return {'t1': list(t1c),
            't2_space': _clusters_t2(r2, 'space').get(b, [0.0, 0.0]),
            't2_turn': _clusters_t2(r2, 'turn').get(b, [0.0, 0.0]),
            't2_marked': _clusters_t2(r2, 'marked').get(b, [0.0, 0.0]),
            't2_available': {k: r2['kinds'][k]['available_joins'] for k in ('space', 'turn', 'marked')}}


def score_unit_route2(cell_recs_bif, train_recs, T1, T2):
    """Route 2 (prereg 5.1): pass the scheme's training pool plus the scored bifolio's cell lines
    in leave-one-bifolio-out mode, then keep the per-bifolio statistics of the scored bifolio
    (which holds only the cell's lines)."""
    b = cell_recs_bif[0]['bifolio']
    recs = [dict(t) for t in train_recs if t['bifolio'] != b] + [dict(c) for c in cell_recs_bif]
    recs.sort(key=lambda r: r['_idx'])
    for i, r in enumerate(recs):
        r['order'] = i
    r1 = T1.score_target1(recs, training='published_leave_one_sheet_out')
    r2 = T2.score_target2(recs, training='published_leave_one_sheet_out')
    t1c = T1.cluster_stats_t1(r1).get(b, [0, 0, 0, 0, 0])
    return {'t1': list(t1c),
            't2_space': _clusters_t2(r2, 'space').get(b, [0.0, 0.0]),
            't2_turn': _clusters_t2(r2, 'turn').get(b, [0.0, 0.0]),
            't2_marked': _clusters_t2(r2, 'marked').get(b, [0.0, 0.0]),
            't2_available': {k: r2['kinds'][k]['available_joins'] for k in ('space', 'turn', 'marked')}}


def per_bifolio_stats(records_ex, scheme, route=1, units=None):
    import s2_target1_swap as T1
    import s2_target2_twojoin as T2
    fn = score_unit_route1 if route == 1 else score_unit_route2
    out = {}
    cells_cache = {}
    for cell, b in (units or scored_units(records_ex)):
        if cell not in cells_cache:
            cells_cache[cell] = cell_records(records_ex, cell)
        cb = [r for r in cells_cache[cell] if r['bifolio'] == b]
        tr = training_records(records_ex, b, scheme, HAND_OF_CELL[cell], SECTION_OF_CELL[cell])
        out[(cell, b)] = fn(cb, tr, T1, T2)
    return out


# ============================================================================ statistics
def m1_value(stats):
    import s2_target1_swap as T1
    s = [sum(x['t1'][i] for x in stats) for i in range(5)]
    w, f = T1.t1_from_counts(s)
    return None if w is None else f - w


def m1_components(stats):
    import s2_target1_swap as T1
    s = [sum(x['t1'][i] for x in stats) for i in range(5)]
    w, f = T1.t1_from_counts(s)
    return {'whole_pair_pct': w, 'facing_pct': f, 'facing_advantage_pp': None if w is None else f - w,
            'swaps': s[0]}


def m2_value(stats):
    import s2_target2_twojoin as T2
    o = [sum(x['t2_space'][i] for x in stats) for i in range(2)]
    t = [sum(x['t2_turn'][i] for x in stats) for i in range(2)]
    so, st = T2.t2_from_counts(o), T2.t2_from_counts(t)
    return None if so is None or st is None else so - st


def m2_components(stats):
    import s2_target2_twojoin as T2
    o = [sum(x['t2_space'][i] for x in stats) for i in range(2)]
    t = [sum(x['t2_turn'][i] for x in stats) for i in range(2)]
    mk = [sum(x['t2_marked'][i] for x in stats) for i in range(2)]
    so, st = T2.t2_from_counts(o), T2.t2_from_counts(t)
    return {'ordinary_pct': so, 'turn_pct': st, 'boundary_drop_pp': None if so is None or st is None else so - st,
            'marked_pct_reported_only': T2.t2_from_counts(mk)}


def t4_values(recs):
    import s2_target4_entropy as T4
    r = T4.score_target4(recs)
    return {'M3': r['h2_within_word'], 'M4': r['word_length_sd'],
            'h2_with_space_line_stream_reported': r['h2_with_space_line_stream'],
            'h2_with_boundaries_vcc_reported': r['h2_with_boundaries_vcc'], 'tokens': r['tokens']}


def cell_measure(measure, bifolios, pb, cell, cell_recs_by_bif):
    if measure == 'M1':
        return m1_value([pb[(cell, b)] for b in bifolios])
    if measure == 'M2':
        return m2_value([pb[(cell, b)] for b in bifolios])
    recs = [r for b in bifolios for r in cell_recs_by_bif[cell].get(b, [])]
    v = t4_values(recs)
    return v[measure]


def exact_permutation(hand, measure, pb, cell_recs_by_bif):
    """Exact two-sided bifolio-label permutation (prereg 6.1). Labels permuted across the hand's
    comparison bifolios, keeping the number per section fixed. M-2 keeps only its cell lines."""
    hc, nc = COMPARISONS[hand]
    herb = sorted({b for (c, b) in pb if c == hc} | set(cell_recs_by_bif[hc]))
    non = sorted({b for (c, b) in pb if c == nc} | set(cell_recs_by_bif[nc]))
    units = [(hc, b) for b in herb] + [(nc, b) for b in non]
    bif_ids = [b for _, b in units]
    assert len(set(bif_ids)) == len(bif_ids), 'a bifolio appears in both cells of a hand'
    k = len(non)

    def value(cell_label_units):
        if measure in ('M1', 'M2'):
            st = [pb[u] for u in cell_label_units]
            return m1_value(st) if measure == 'M1' else m2_value(st)
        recs = [r for (c, b) in cell_label_units for r in cell_recs_by_bif[c].get(b, [])]
        return t4_values(recs)[measure]

    def delta(assign_non_idx):
        non_units = [units[i] for i in assign_non_idx]
        herb_units = [units[i] for i in range(len(units)) if i not in assign_non_idx]
        a, b = value(non_units), value(herb_units)
        return None if a is None or b is None else a - b

    obs_idx = frozenset(range(len(herb), len(units)))
    obs = delta(obs_idx)
    deltas = []
    for comb in combinations(range(len(units)), k):
        deltas.append((comb, delta(frozenset(comb))))
    valid = [d for _, d in deltas if d is not None]
    n_all = len(deltas)
    extreme = sum(1 for d in valid if abs(d) >= abs(obs) - EPS)
    p = extreme / n_all
    m = max(abs(d) for d in valid)
    n_at_max = sum(1 for d in valid if abs(d) >= m - EPS)
    unique_extreme = abs(obs) >= m - EPS and n_at_max == 1
    return {'observed_delta': obs, 'assignments': n_all, 'undefined': n_all - len(valid),
            'n_extreme': extreme, 'p_two_sided': p, 'unique_most_extreme': unique_extreme,
            'bifolios': len(units), 'non_herbal_bifolios': k}


def holm(pvals):
    """Holm step-down adjusted p-values (monotone), same order as input."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * pvals[i]))
        adj[i] = run
    return adj


def _pct(vals, q):
    vals = sorted(v for v in vals if v is not None and v == v)
    if not vals:
        return None
    pos = q * (len(vals) - 1)
    lo = int(pos); hi = min(lo + 1, len(vals) - 1)
    return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)


def boot_draws_counts(clusters, stat_fn, reps=BOOT_REPS, seed=SEED_BOOT):
    """Same resampling as s2_bootstrap.cluster_bootstrap (sorted keys, random.Random(seed),
    randrange), returning the draws so the two cells' draws can be combined for Delta."""
    keys = sorted(clusters)
    n = len(keys)
    rng = random.Random(seed)
    draws = []
    for _ in range(reps):
        pick = [keys[rng.randrange(n)] for _ in range(n)]
        s = [sum(clusters[k][i] for k in pick) for i in range(len(clusters[keys[0]]))]
        draws.append(stat_fn(s))
    return draws


def boot_draws_generic(clusters, stat_fn, reps=BOOT_REPS, seed=SEED_BOOT):
    keys = sorted(clusters)
    n = len(keys)
    rng = random.Random(seed)
    return [stat_fn([clusters[keys[rng.randrange(n)]] for _ in range(n)]) for _ in range(reps)]


def _m1_adv(s):
    import s2_target1_swap as T1
    w, f = T1.t1_from_counts(s)
    return None if w is None else f - w


def _m2_drop(s):
    import s2_target2_twojoin as T2
    o, t = T2.t2_from_counts(s[:2]), T2.t2_from_counts(s[2:])
    return None if o is None or t is None else o - t


def bootstrap_delta(hand, measure, pb, cell_recs_by_bif, reps=BOOT_REPS, seed=SEED_BOOT):
    hc, nc = COMPARISONS[hand]
    if measure == 'M1':
        cn = {b: pb[(nc, b)]['t1'] for b in cell_recs_by_bif[nc]}
        ch = {b: pb[(hc, b)]['t1'] for b in cell_recs_by_bif[hc]}
        dn, dh = boot_draws_counts(cn, _m1_adv, reps, seed), boot_draws_counts(ch, _m1_adv, reps, seed)
    elif measure == 'M2':
        cn = {b: pb[(nc, b)]['t2_space'] + pb[(nc, b)]['t2_turn'] for b in cell_recs_by_bif[nc]}
        ch = {b: pb[(hc, b)]['t2_space'] + pb[(hc, b)]['t2_turn'] for b in cell_recs_by_bif[hc]}
        dn, dh = boot_draws_counts(cn, _m2_drop, reps, seed), boot_draws_counts(ch, _m2_drop, reps, seed)
    else:
        cn = {b: cell_recs_by_bif[nc][b] for b in cell_recs_by_bif[nc]}
        ch = {b: cell_recs_by_bif[hc][b] for b in cell_recs_by_bif[hc]}
        dn = boot_draws_generic(cn, lambda parts: t4_values([r for p in parts for r in p])[measure], reps, seed)
        dh = boot_draws_generic(ch, lambda parts: t4_values([r for p in parts for r in p])[measure], reps, seed)
    dd = [a - b for a, b in zip(dn, dh) if a is not None and b is not None]
    return {'ci95': (_pct(dd, 0.025), _pct(dd, 0.975)), 'reps': reps, 'seed': seed,
            'valid_draws': len(dd), 'bifolios_non_herbal': len(cn), 'bifolios_herbal': len(ch)}


def bootstrap_cell_descriptive(cell, pb, cell_recs_by_bif, reps=BOOT_REPS, seed=SEED_BOOT):
    out = {}
    c1 = {b: pb[(cell, b)]['t1'] for b in cell_recs_by_bif[cell]}
    d = boot_draws_counts(c1, _m1_adv, reps, seed)
    out['M1'] = {'ci95': (_pct(d, 0.025), _pct(d, 0.975))}
    c2 = {b: pb[(cell, b)]['t2_space'] + pb[(cell, b)]['t2_turn'] for b in cell_recs_by_bif[cell]}
    d = boot_draws_counts(c2, _m2_drop, reps, seed)
    out['M2'] = {'ci95': (_pct(d, 0.025), _pct(d, 0.975))}
    cg = {b: cell_recs_by_bif[cell][b] for b in cell_recs_by_bif[cell]}
    for m in ('M3', 'M4'):
        d = boot_draws_generic(cg, lambda parts, m=m: t4_values([r for p in parts for r in p])[m], reps, seed)
        out[m] = {'ci95': (_pct(d, 0.025), _pct(d, 0.975))}
    return out


def equivalent(ci, thr):
    """95% CI lies entirely inside (-thr, +thr) (open interval, prereg 0.1)."""
    lo, hi = ci
    if lo is None or hi is None:
        return False
    return lo > -thr and hi < thr


def sgn(x):
    return (x > 0) - (x < 0)


# ============================================================================ decisions
def classify_test(t, thr, hand=None):
    """t: dict with keys delta_primary, holm_primary, ci_primary (lo, hi),
    delta_pooled, holm_pooled, and (for Hand 2) unique_most_extreme_primary,
    unique_most_extreme_pooled. Returns flags for one primary comparison x primary measure.

    v2 (Checker blocker): for Hand 2, a meaningful section change ALSO requires that the observed
    labelling is the single most extreme of the 126 assignments under BOTH the same-hand (primary)
    and the pooled scheme (prereg 0.2, 7.2). A missing unique flag counts as not unique.
    The pooled-only section signal (NO block, prereg 0.1, 0.2) keeps the Holm and threshold
    conditions as written; it does not require unique-most-extreme (see addendum v2, flag F1)."""
    dp, dq = t['delta_primary'], t['delta_pooled']
    prim_meets = (t['holm_primary'] is not None and t['holm_primary'] <= ALPHA + EPS
                  and dp is not None and abs(dp) >= thr - EPS)
    pool_meets = (t['holm_pooled'] is not None and t['holm_pooled'] <= ALPHA + EPS
                  and dq is not None and abs(dq) >= thr - EPS)
    same_dir = dp is not None and dq is not None and sgn(dp) == sgn(dq) and sgn(dp) != 0
    h2_rule = hand == 'H2'
    uq_p = bool(t.get('unique_most_extreme_primary', False))
    uq_q = bool(t.get('unique_most_extreme_pooled', False))
    unique_both = (uq_p and uq_q) if h2_rule else True
    meaningful = prim_meets and pool_meets and same_dir and unique_both
    pooled_only = pool_meets and not meaningful
    primary_only = prim_meets and not meaningful
    eq = equivalent(t['ci_primary'], thr)
    return {'primary_meets_holm_and_threshold': prim_meets,
            'pooled_meets_holm_and_threshold': pool_meets,
            'same_direction': same_dir,
            'hand2_unique_most_extreme_rule_applies': h2_rule,
            'unique_most_extreme_primary': uq_p,
            'unique_most_extreme_pooled': uq_q,
            'hand2_unique_most_extreme_both_schemes': (uq_p and uq_q) if h2_rule else None,
            'meaningful_section_change': meaningful,
            'pooled_only_section_signal': pooled_only,
            'primary_change_without_pooled_agreement': primary_only,
            'equivalent_within_threshold_primary': eq,
            'detectable_but_not_meaningful_primary': bool(
                t['holm_primary'] is not None and t['holm_primary'] <= ALPHA + EPS and not prim_meets)}


def hand_outcome(flags_two, ramp_fires, volume_fail=False, stopped=False):
    """Per-hand outcome (prereg 0.2). flags_two: classified flags of the hand's M1 and M2."""
    if stopped:
        return 'STOPPED'
    if any(f['meaningful_section_change'] for f in flags_two):
        return 'YES'
    if volume_fail or ramp_fires:
        return 'UNANSWERED'
    no = all(f['equivalent_within_threshold_primary'] for f in flags_two) \
        and not any(f['meaningful_section_change'] for f in flags_two) \
        and not any(f['pooled_only_section_signal'] for f in flags_two) \
        and not any(f['primary_change_without_pooled_agreement'] for f in flags_two)
    return 'NO' if no else 'UNANSWERED'


MAPPING_0_3 = {
    ('YES', 'YES'): ('YES', ''),
    ('YES', 'NO'): ('YES', 'MIXED note (change in Hand 1; Hand 2 equivalent within threshold)'),
    ('YES', 'UNANSWERED'): ('YES', 'MIXED note (change in Hand 1; Hand 2 unanswered)'),
    ('NO', 'YES'): ('YES', 'MIXED note (change in Hand 2; Hand 1 equivalent within threshold). '
                           "Possible only in Hand 2's single-most-extreme case (0.2)."),
    ('UNANSWERED', 'YES'): ('YES', 'MIXED note (change in Hand 2; Hand 1 unanswered). '
                                  "Possible only in Hand 2's single-most-extreme case (0.2)."),
    ('NO', 'NO'): ('NO', ''),
    ('NO', 'UNANSWERED'): ('UNANSWERED', '"closed for now"; Hand 1 equivalent, Hand 2 not decided'),
    ('UNANSWERED', 'NO'): ('UNANSWERED', '"closed for now"; Hand 2 equivalent, Hand 1 not decided'),
    ('UNANSWERED', 'UNANSWERED'): ('UNANSWERED', '"closed for now"'),
}


def overall_from_hands(h1, h2, stopped=False):
    if stopped or 'STOPPED' in (h1, h2):
        return {'overall': 'STOPPED', 'note': 'exit ramp stopped the whole study; no per-hand outcome'}
    o, note = MAPPING_0_3[(h1, h2)]
    mixed = h1 != h2
    return {'overall': o, 'note': note, 'mixed_split_hand': mixed,
            'question_answered': o}


def overall_from_tests(flags_four, ramp_any, volume_fail_any=False, stopped=False):
    """Overall outcome directly from 0.1 (cross-check of the 0.3 mapping)."""
    if stopped:
        return 'STOPPED'
    if any(f['meaningful_section_change'] for f in flags_four):
        return 'YES'
    if volume_fail_any or ramp_any:
        return 'UNANSWERED'
    no = all(f['equivalent_within_threshold_primary'] for f in flags_four) \
        and not any(f['pooled_only_section_signal'] for f in flags_four) \
        and not any(f['primary_change_without_pooled_agreement'] for f in flags_four)
    return 'NO' if no else 'UNANSWERED'


def floor_limited(hand, holm_p, p_exact):
    """Prereg 7.2: Hand 2 primary test not Holm-significant and exact p <= 2/126."""
    return hand == 'H2' and holm_p is not None and holm_p > ALPHA and p_exact <= 2 / 126 + EPS


# ============================================================================ full analysis
def analyse_reading(records_all, schemes=SCHEMES, reps=BOOT_REPS, seed=SEED_BOOT):
    """Score all cells under each scheme and compute tests. Only called from --score."""
    records_all = attach_lip(records_all)
    ex = apply_exclusions(records_all)
    cell_recs = {c: cell_records(ex, c) for c in CELLS}
    by_bif = {c: defaultdict(list) for c in CELLS}
    for c in CELLS:
        for r in cell_recs[c]:
            by_bif[c][r['bifolio']].append(r)
    res = {'cells': {c: cell_counts(cell_recs[c]) for c in CELLS}, 'schemes': {}}
    for scheme in schemes:
        pb = per_bifolio_stats(ex, scheme, route=1)
        S = {'tests': {}, 'cell_values': {}}
        for c in CELLS:
            bs = sorted(by_bif[c])
            st = [pb[(c, b)] for b in bs]
            S['cell_values'][c] = {'M1': m1_components(st), 'M2': m2_components(st),
                                   'T4': t4_values(cell_recs[c])}
        for hand in ('H1', 'H2'):
            hc, nc = COMPARISONS[hand]
            for m in MEASURES:
                perm = exact_permutation(hand, m, pb, by_bif)
                boot = bootstrap_delta(hand, m, pb, by_bif, reps, seed)
                S['tests'][f'{hand}_{m}'] = {'permutation': perm, 'bootstrap': boot}
        res['schemes'][scheme] = S
    # Holm families (ZL decision uses same_hand and pooled; section_excluded reported only)
    fam = {}
    for scheme in schemes:
        if scheme not in res['schemes']:
            continue
        T = res['schemes'][scheme]['tests']
        keys = [f'{h}_{m}' for h in ('H1', 'H2') for m in PRIMARY_MEASURES]
        adj = holm([T[k]['permutation']['p_two_sided'] for k in keys])
        for k, a in zip(keys, adj):
            T[k]['holm_adjusted_p'] = a
        fam[scheme] = dict(zip(keys, adj))
    if 'same_hand' in res['schemes']:
        T = res['schemes']['same_hand']['tests']
        keys = [f'{h}_{m}' for h in ('H1', 'H2') for m in SECONDARY_MEASURES]
        adj = holm([T[k]['permutation']['p_two_sided'] for k in keys])
        for k, a in zip(keys, adj):
            T[k]['holm_adjusted_p_secondary_family'] = a
        fam['secondary'] = dict(zip(keys, adj))
    res['holm_families'] = fam
    # descriptive Hand 2 text-only (primary scheme), not tested
    if 'same_hand' in schemes:
        pb = per_bifolio_stats(ex, 'same_hand', route=1, units=[u for u in scored_units(ex) if u[0] == 'H2_text'])
        res['H2_text_descriptive'] = {'bootstrap': bootstrap_cell_descriptive('H2_text', pb, by_bif, reps, seed),
                                      'note': 'descriptive only, not tested (prereg 4.3)'}
    # TTR length-matched, descriptive
    import s2_target4_entropy as T4
    ttr = {}
    for hand, (hc, nc) in COMPARISONS.items():
        th, tn = T4.tokens_in_order(cell_recs[hc]), T4.tokens_in_order(cell_recs[nc])
        N = min(len(th), len(tn))
        ttr[hand] = {'N_smaller_cell': N,
                     hc: {'length_matched': T4.ttr_at(th, N), 'full_unmatched': T4.ttr_at(th, len(th))},
                     nc: {'length_matched': T4.ttr_at(tn, N), 'full_unmatched': T4.ttr_at(tn, len(tn))}}
    tt = T4.tokens_in_order(cell_recs['H2_text'])
    ttr['H2_text_descriptive'] = {'full_unmatched': T4.ttr_at(tt, len(tt))}
    res['ttr_descriptive'] = ttr
    return res


def decide(zl):
    """Apply ramps and decision tables to the ZL analysis."""
    P = zl['schemes']['same_hand']
    Q = zl['schemes']['pooled']
    # volume ramp 8.3
    vol = {}
    for c in PRIMARY_CELLS:
        cc = zl['cells'][c]
        vol[c] = not (cc['lines'] >= VOLUME_FLOOR['lines'] and cc['line_joins_volume_def'] >= VOLUME_FLOOR['joins']
                      and cc['bifolios'] >= VOLUME_FLOOR['bifolios'])
    # baseline-presence ramp 8.4, primary scheme, both cells of each hand
    ramp = {}
    for c in PRIMARY_CELLS:
        m1 = P['cell_values'][c]['M1']['facing_advantage_pp']
        m2 = P['cell_values'][c]['M2']['boundary_drop_pp']
        ramp[c] = {'M1_facing_advantage_pp': m1, 'M2_boundary_drop_pp': m2,
                   'fires': (m1 is None or m1 < RAMP_MIN['M1']) or (m2 is None or m2 < RAMP_MIN['M2'])}
    flags = {}
    detail = {}
    for hand in ('H1', 'H2'):
        for m in PRIMARY_MEASURES:
            k = f'{hand}_{m}'
            t = {'delta_primary': P['tests'][k]['permutation']['observed_delta'],
                 'holm_primary': P['tests'][k]['holm_adjusted_p'],
                 'ci_primary': P['tests'][k]['bootstrap']['ci95'],
                 'delta_pooled': Q['tests'][k]['permutation']['observed_delta'],
                 'holm_pooled': Q['tests'][k]['holm_adjusted_p'],
                 'unique_most_extreme_primary': P['tests'][k]['permutation']['unique_most_extreme'],
                 'unique_most_extreme_pooled': Q['tests'][k]['permutation']['unique_most_extreme']}
            flags[k] = classify_test(t, THRESHOLD[m], hand=hand)
            detail[k] = dict(t, floor_limited=floor_limited(hand, t['holm_primary'],
                                                            P['tests'][k]['permutation']['p_two_sided']))
    hands = {}
    for hand, (hc, nc) in COMPARISONS.items():
        rf = ramp[hc]['fires'] or ramp[nc]['fires']
        vf = vol[hc] or vol[nc]
        hands[hand] = hand_outcome([flags[f'{hand}_M1'], flags[f'{hand}_M2']], rf, vf)
    ov = overall_from_hands(hands['H1'], hands['H2'])
    ov_direct = overall_from_tests(list(flags.values()), any(v['fires'] for v in ramp.values()), any(vol.values()))
    return {'volume_floor_fail': vol, 'baseline_presence_ramp': ramp, 'tests': detail, 'flags': flags,
            'per_hand': hands, 'overall': ov, 'overall_direct_0_1_crosscheck': ov_direct,
            'consistent': ov['overall'] == ov_direct,
            'hand2_wording': ("Hand 2 can effectively support only NO or UNANSWERED, with YES possible "
                              "only if its observed labelling is the single most extreme of the 126.")}


# Published constants for exit ramp 8.2 (addendum v2, A8).
# Sources:
#  * Study #2 Phase A results /workspace/voynich-study2-prep/run_phaseA_2026-12-25/results_phaseA.json
#    (SHA-256 1562a34d...7d5a), strata <pool>['evaluation'] (ZL, evaluation scope).
#  * Study #2 results summary run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md
#    (SHA-256 edf04774...a55e), published rounding: 2 dp for percentages, 3 dp for h2, SD, TTR.
#  * Locked baseline: prereg v3 section 1; integer counts from Study #2 addendum v2 section II.4
#    and scoring_tests/reproduction_results.json.
PUBLISHED_POOL_ARMS = {
    'currierB_primary': {
        'rounded': {'whole': 54.76, 'facing': 69.59, 'ordinary': 62.13, 'turn': 51.11,
                    'h2': 1.934, 'sd': 1.812, 'ttr': 0.347},
        'counts': {'n_eval_lines': 568, 'n_calibration_lines': 582, 'swaps': 2134,
                   'facing_wins': 1213, 'facing_ties': 544, 'facing_losses': 377,
                   'whole_wins': 495, 'whole_ties': 1347, 'whole_losses': 292,
                   'space_available': 4221, 'space_eligible': 4221, 'space_choices': 171143,
                   'turn_available': 490, 'turn_eligible': 474, 'turn_choices': 1810,
                   'tokens': 4903, 'V': 21}},
    'currierB_strict_holdout': {
        'rounded': {'whole': 51.86, 'facing': 64.77, 'ordinary': 61.14, 'turn': 48.78,
                    'h2': 2.045, 'sd': 1.835, 'ttr': 0.454},
        'counts': {'n_eval_lines': 283, 'n_calibration_lines': 257, 'swaps': 1293,
                   'facing_wins': 673, 'facing_ties': 329, 'facing_losses': 291,
                   'whole_wins': 143, 'whole_ties': 1055, 'whole_losses': 95,
                   'space_available': 2318, 'space_eligible': 2318, 'space_choices': 61871,
                   'turn_available': 234, 'turn_eligible': 212, 'turn_choices': 475,
                   'tokens': 2669, 'V': 21}},
    'currierA_secondary': {
        'rounded': {'whole': 53.82, 'facing': 64.14, 'ordinary': 58.62, 'turn': 53.15,
                    'h2': 2.126, 'sd': 1.865, 'ttr': 0.411},
        'counts': {'n_eval_lines': 709, 'n_calibration_lines': 773, 'swaps': 1740,
                   'facing_wins': 967, 'facing_ties': 298, 'facing_losses': 475,
                   'whole_wins': 338, 'whole_ties': 1197, 'whole_losses': 205,
                   'space_available': 3940, 'space_eligible': 3940, 'space_choices': 73291,
                   'turn_available': 577, 'turn_eligible': 522, 'turn_choices': 1593,
                   'tokens': 4821, 'V': 24}},
}
LOCKED_BASELINE = {
    'q20_swap': {'swaps': 4901, 'facing_pct': 71.88, 'facing': [3015, 1016, 870],
                 'whole_pct': 54.94, 'whole': [1142, 3101, 658]},
    'manuscript_twojoin': {'ordinary': 62.29, 'turn': 51.07,
                           'counts': {'space': {'available': 27314, 'eligible': 27314, 'choices': 714960},
                                      'turn': {'available': 3240, 'eligible': 2720, 'choices': 8669}}},
}
THREE_DP = ('h2', 'sd', 'ttr')


def arm_values(a):
    """Pool-level values and integer counts from a score_voynich_arm() result."""
    t1 = a['T1']['pooled']
    rounded = {'whole': t1['whole']['pct'], 'facing': t1['facing']['pct'],
               'ordinary': a['T2']['kinds']['space']['score_pct'],
               'turn': a['T2']['kinds']['turn']['score_pct'],
               'h2': a['T4']['h2_within_word'], 'sd': a['T4']['word_length_sd'], 'ttr': a['T4']['ttr']}
    counts = {'n_eval_lines': a['n_eval_lines'], 'n_calibration_lines': a['n_calibration_lines'],
              'swaps': t1['swaps'], 'tokens': a['T4']['tokens'], 'V': a['T4']['V']}
    for k in ('facing', 'whole'):
        for c in ('wins', 'ties', 'losses'):
            counts[f'{k}_{c}'] = t1[k][c]
    for kind, pre in (('space', 'space'), ('turn', 'turn')):
        for c in ('available', 'eligible', 'choices'):
            counts[f'{pre}_{c}'] = a['T2']['kinds'][kind][f'{c}_joins' if c != 'choices' else 'choices']
    return rounded, counts


def compare_arm(a, pub):
    got_r, got_c = arm_values(a)
    rounded_ok = {k: round(got_r[k], 3 if k in THREE_DP else 2) == v for k, v in pub['rounded'].items()}
    counts_ok = {k: got_c.get(k) == v for k, v in pub['counts'].items()}
    return {'published': pub, 'got_rounded_raw': got_r, 'got_counts': got_c,
            'rounded_match': rounded_ok, 'counts_match': counts_ok,
            'reproduced': all(rounded_ok.values()) and all(counts_ok.values())}


def compare_baseline(q20, twojoin, pub=LOCKED_BASELINE):
    """q20, twojoin: results of s2_reproduce_published.q20_swap() / manuscript_twojoin()."""
    gq, gt = q20['reproduced'], twojoin['reproduced']
    pq, pt = pub['q20_swap'], pub['manuscript_twojoin']
    q_ok = {k: gq.get(k) == v for k, v in pq.items()}
    t_ok = {k: gt.get(k) == pt[k] for k in ('ordinary', 'turn')}
    tc_ok = {f'{kind}_{c}': (gt.get('counts') or {}).get(kind, {}).get(c) == v
             for kind in ('space', 'turn') for c, v in pt['counts'][kind].items()}
    return {'published': pub, 'got_q20_swap': gq, 'got_manuscript_twojoin': gt,
            'q20_match': q_ok, 'twojoin_match': t_ok, 'twojoin_counts_match': tc_ok,
            'reproduced': all(q_ok.values()) and all(t_ok.values()) and all(tc_ok.values())}


def integrity_ramp(arm_scorer=None, baseline_fns=None):
    """Exit ramp 8.2: reproduce Study #2's published pool-level values (primary Currier B,
    strict-holdout Currier B, Currier A evaluation arms, ZL) and the locked baseline values quoted
    in prereg section 1 (Q20 swap; manuscript-wide two-join), with the reused v4.1 functions, at the
    published rounding and with exact integer counts. Runs only inside --score.
    arm_scorer / baseline_fns exist only so toy tests can pass mocked values."""
    if arm_scorer is None:
        import s2_run_study02 as R
        arm_scorer = lambda pool: R.score_voynich_arm(pool, 'evaluation', n_null=0, run_nulls=False, boot=False)
    if baseline_fns is None:
        import s2_reproduce_published as RP
        baseline_fns = (RP.q20_swap, RP.manuscript_twojoin)
    out = {}
    for pool, pub in PUBLISHED_POOL_ARMS.items():
        out[pool] = compare_arm(arm_scorer(pool), pub)
    out['locked_baseline'] = compare_baseline(baseline_fns[0](), baseline_fns[1]())
    return out


# ============================================================================ dry run (counts)
def attach_lip(records):
    lip = {}
    for l in STEP4A.read_text().splitlines():
        if l.strip():
            r = json.loads(l)
            lip[r['locus_id']] = r['line_in_paragraph']
    for r in records:
        r['_lip'] = lip.get(r.get('locus_id'))
    return records


def dry_run_counts(records_all, label='ZL'):
    records_all = attach_lip(records_all) if label != 'toy' else records_all
    ex = apply_exclusions(records_all)
    out = {'reading': label, 'loaded_lines_single_token_dropped': len(records_all),
           'after_exclusions_lines': len(ex),
           'after_exclusions_bifolios': len({r['bifolio'] for r in ex}),
           'excluded_lines_by_bifolio': dict(Counter(r['bifolio'] for r in records_all
                                                     if r['bifolio'] in EXCLUDED_BIFOLIOS)),
           'frozen_site_lines_remaining_after_bifolio_exclusion': sum(
               1 for r in records_all if r['page'] in FROZEN_SITE_PAGES and r['bifolio'] not in EXCLUDED_BIFOLIOS),
           'cells': {}, 'training_sets': {}}
    for c in CELLS:
        cc = cell_counts(cell_records(ex, c))
        cc['expected_4_4'] = EXPECTED_VOLUMES[c]
        got = (cc['pages'], cc['bifolios'], cc['lines'], cc['tokens'], cc['within_line_pairs'],
               cc['line_joins_volume_def'])
        cc['matches_4_4'] = (tuple(got) == EXPECTED_VOLUMES[c]) if label == 'ZL' else None
        cc['bifolio_list_matches_4_2'] = (cc['bifolio_list'] == EXPECTED_BIFOLIOS[c]) if label == 'ZL' else None
        out['cells'][c] = cc
    pools = {'same_hand_H1': [r for r in ex if str(r['hand']) == '1'],
             'same_hand_H2': [r for r in ex if str(r['hand']) == '2'],
             'pooled': ex}
    out['pools'] = {k: {'lines': len(v), 'bifolios': len({r['bifolio'] for r in v}),
                        'sections_lines': dict(Counter(r['section'] for r in v)),
                        'expected': EXPECTED_POOLS[k],
                        'matches': (len(v), len({r['bifolio'] for r in v})) == EXPECTED_POOLS[k]}
                    for k, v in pools.items()}
    h1 = pools['same_hand_H1']
    out['pools']['same_hand_H1']['herbal_share'] = sum(r['section'] == 'H' for r in h1) / len(h1)
    for scheme in SCHEMES:
        rows = []
        for cell, b in scored_units(ex):
            held = [r for r in ex if r['bifolio'] == b]
            tr = training_records(ex, b, scheme, HAND_OF_CELL[cell], SECTION_OF_CELL[cell])
            rows.append({'cell': cell, 'held_out_bifolio': b, 'lines_held_out_whole_bifolio': len(held),
                         'cell_lines_scored': sum(1 for r in held if in_cell(r, cell)),
                         'training_lines': len(tr), 'training_bifolios': len({r['bifolio'] for r in tr}),
                         'training_sections': dict(Counter(r['section'] for r in tr)),
                         'training_ordinary_within_line_joins': sum(
                             len(r['tokens']) - 1 - len(r.get('marked') or []) for r in tr),
                         'training_line_joins_volume_def': line_joins_volume(tr),
                         'scored_bifolio_in_training': any(r['bifolio'] == b for r in tr)})
        out['training_sets'][scheme] = rows
    return out


# ============================================================================ main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--dry-run-counts', action='store_true')
    g.add_argument('--score', action='store_true')
    g.add_argument('--toy', action='store_true', help='reserved; toy tests live in hands_toy_tests.py')
    ap.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    if a.toy:
        print('Toy tests are run with hands_toy_tests.py (synthetic records only).')
        return 0
    require_hands_authorization()
    check_pins()
    if a.dry_run_counts:
        res = {rd: dry_run_counts(load_real(rd), rd) for rd in ('ZL', 'IT2a', 'comma')}
        res['note'] = 'COUNTS ONLY. No scoring function was called.'
        txt = json.dumps(res, indent=1, sort_keys=True, default=str)
        if a.out:
            Path(a.out).write_text(txt + '\n')
        print(txt)
        return 0
    if a.score:
        if os.environ.get(SCORE_ENV) != '1':
            raise Refused(f'REFUSED: --score needs {SCORE_ENV}=1, set only after Kim\'s separate '
                          'written go-ahead for the single scoring run.')
        integ = integrity_ramp()
        if not all(v['reproduced'] for v in integ.values()):
            print(json.dumps({'stopped': 'integrity ramp 8.2 failed', 'integrity': integ}, indent=1, default=str))
            return 2
        zl = analyse_reading(load_real('ZL'))
        verdict = decide(zl)
        sens = {}
        for rd in ('IT2a', 'comma'):
            sens[rd] = analyse_reading(load_real(rd), schemes=['same_hand'])
        res = {'integrity_ramp_8_2': integ, 'ZL': zl, 'verdict': verdict, 'sensitivity_reported_only': sens}
        txt = json.dumps(res, indent=1, sort_keys=True, default=str)
        if a.out:
            Path(a.out).write_text(txt + '\n')
        print(txt)
        return 0
    return 1


if __name__ == '__main__':
    sys.exit(main())
