"""Study #2 Target 1 - Grey Mass within-line swap test (whole-pair and facing-character rules).

Source formula: GREY_MASS_INVESTIGATION_v9.0/panel/edges.py
(SHA-256 455f5a26f859a89dbca5c345336f598d5bf4a9bdf68fa79ae70a56a33a45ba9e), prereg section 7.1.

* Within each retained line, both end groups are held fixed. Every pair of distinct interior
  groups (indices 1 .. len-2) of equal character length is swapped; identical spellings are skipped
  (edges.py: 'if x==y or len(x)!=len(y): continue').
* Each order is scored by the product, over the changed adjacent transitions
  (cuts = sorted({i-1, i, j-1, j})), of 1 + training count.
* Facing-character rule: key = (last character of left group, first character of right group).
  Whole-pair rule: key = (left group, right group).
* Win if recorded > swapped, loss if recorded < swapped, tie = half.
  Score = 100 * (wins + 0.5 * ties) / swaps.

Training schemes:
  'calibration'            Study #2 (prereg 7.1): tables trained on the calibration arm of the same
                           pool (Voynich) or the imposed calibration part (comparator).
  'published_leave_one_sheet_out'  reproduction only: for every sheet, tables trained on all other
                           sheets of the same input, and that sheet's lines are scored (edges.py).

Products are evaluated in natural logarithms with a 1e-9 relative tolerance for ties, so that a
swap of two identical keys (which gives mathematically equal products) is always a tie.
"""
import math
from collections import Counter, defaultdict
from itertools import combinations, pairwise

TIE_TOL = 1e-9


def train_tables(lines):
    facing, whole = Counter(), Counter()
    for t in lines:
        for x, y in pairwise(t):
            facing[(x[-1], y[0])] += 1
            whole[(x, y)] += 1
    return {'facing': facing, 'whole': whole}


def line_swaps(t, tables):
    """Yield (facing_sign, whole_sign) for every eligible swap of line t."""
    for i, j in combinations(range(1, len(t) - 1), 2):
        x, y = t[i], t[j]
        if x == y or len(x) != len(y):
            continue
        b = list(t); b[i], b[j] = y, x
        cuts = sorted({i - 1, i, j - 1, j})
        signs = []
        for rule, keyf in (('facing', lambda u, v: (u[-1], v[0])), ('whole', lambda u, v: (u, v))):
            D = tables[rule]
            la = sum(math.log1p(D[keyf(t[k], t[k + 1])]) for k in cuts)
            lb = sum(math.log1p(D[keyf(b[k], b[k + 1])]) for k in cuts)
            if abs(la - lb) <= TIE_TOL * max(1.0, abs(la), abs(lb)):
                signs.append(0)
            else:
                signs.append(1 if la > lb else -1)
        yield signs[0], signs[1]


def _new():
    return {'swaps': 0, 'facing': Counter(), 'whole': Counter()}


def _add(acc, fs, ws):
    acc['swaps'] += 1
    acc['facing'][fs] += 1
    acc['whole'][ws] += 1


def summarize(acc):
    n = acc['swaps']
    out = {'swaps': n}
    for rule in ('facing', 'whole'):
        d = acc[rule]
        out[rule] = {'wins': d[1], 'ties': d[0], 'losses': d[-1],
                     'pct': (100.0 * (d[1] + 0.5 * d[0]) / n) if n else None}
    if n:
        out['facing_minus_whole_pp'] = out['facing']['pct'] - out['whole']['pct']
    else:
        out['facing_minus_whole_pp'] = None
    return out


def score_target1(records, training_lines=None, training='calibration'):
    """records: unified line records of the scored text (evaluation arm).
    training_lines: list of token lists of the calibration arm (required for 'calibration').
    Returns dict with pooled summary and per-bifolio sufficient statistics (for the bootstrap)."""
    per_bif = defaultdict(_new)
    pooled = _new()
    if training == 'calibration':
        if training_lines is None:
            raise ValueError('calibration training requires training_lines')
        tables = train_tables(training_lines)
        for r in records:
            for fs, ws in line_swaps(r['tokens'], tables):
                _add(per_bif[r['bifolio']], fs, ws); _add(pooled, fs, ws)
    elif training == 'published_leave_one_sheet_out':
        sheets = sorted({r['bifolio'] for r in records})
        for sheet in sheets:
            tables = train_tables([r['tokens'] for r in records if r['bifolio'] != sheet])
            for r in records:
                if r['bifolio'] != sheet:
                    continue
                for fs, ws in line_swaps(r['tokens'], tables):
                    _add(per_bif[sheet], fs, ws); _add(pooled, fs, ws)
    else:
        raise ValueError(training)
    return {'training': training, 'pooled': summarize(pooled),
            'per_bifolio': {b: {'swaps': a['swaps'],
                                'facing': {str(k): v for k, v in a['facing'].items()},
                                'whole': {str(k): v for k, v in a['whole'].items()}}
                            for b, a in sorted(per_bif.items())},
            '_per_bifolio_raw': dict(per_bif)}


def cluster_stats_t1(result):
    """Per-bifolio [swaps, facing_wins, facing_ties, whole_wins, whole_ties] for bootstrap."""
    out = {}
    for b, a in result['_per_bifolio_raw'].items():
        out[b] = [a['swaps'], a['facing'][1], a['facing'][0], a['whole'][1], a['whole'][0]]
    return out


def t1_from_counts(c):
    swaps, fw, ft, ww, wt = c
    if swaps == 0:
        return None, None
    return 100.0 * (ww + 0.5 * wt) / swaps, 100.0 * (fw + 0.5 * ft) / swaps


def exit_ramp_t1(whole_pct, facing_pct):
    """Prereg section 6: stop if whole-pair >= 65% or whole-pair >= facing on the same swaps."""
    if whole_pct is None:
        return {'abort': True, 'reason': 'no eligible swaps'}
    reasons = []
    if whole_pct >= 65.0:
        reasons.append('whole-pair >= 65%')
    if whole_pct >= facing_pct:
        reasons.append('whole-pair >= facing-character')
    return {'abort': bool(reasons), 'reasons': reasons,
            'whole_pct': whole_pct, 'facing_pct': facing_pct}


def band_t1(Wc, Fc, Wv, Fv):
    c = {'abs_whole_diff_pp': abs(Wc - Wv), 'abs_facing_diff_pp': abs(Fc - Fv),
         'facing_minus_whole_pp': Fc - Wc}
    c['clause1_whole_within_3pp'] = c['abs_whole_diff_pp'] <= 3.0 + 1e-12
    c['clause2_facing_within_4pp'] = c['abs_facing_diff_pp'] <= 4.0 + 1e-12
    c['clause3_gap_at_least_10pp'] = c['facing_minus_whole_pp'] >= 10.0 - 1e-12
    c['pass'] = all(c[k] for k in ('clause1_whole_within_3pp', 'clause2_facing_within_4pp',
                                  'clause3_gap_at_least_10pp'))
    return c
