"""Study #2 addendum - F2 Cardan-grille / Rugg-style syllable-table generator.

DRAFT ADDENDUM code. new_test_authorized: false. Computes NO Study #2 target.

Implemented from the published description in G. Rugg, "An elegant hoax? A possible solution to
the Voynich manuscript", Cryptologia 28(1), 2004, 31-46 (no machine-readable tables/code exist).
Minimal documented version:
  * one table of `rows` rows x 3 columns (prefix | midfix | suffix); each cell holds a syllable
    drawn with replacement from the calibration-arm syllable inventory of the pool, or is blank
    with probability `blank`;
  * a grille with three holes, one per column, vertically offset by `offsets` (0, o1, o2) rows;
    Honest description: this is a SLIDING THREE-HOLE WINDOW variant (the window moves down one row
    per word and wraps around the table), not a historical Cardan grille with arbitrary hole
    patterns or rotation;
  * placements run down the table one row at a time, wrapping; each placement yields one word =
    prefix + midfix + suffix of the visible cells (blank = empty); an all-blank placement is skipped;
  * after a full pass through the table (wrap), the table is refilled with probability 0.5
    (as in the CAL3 rugg2004 implementation on the box);
  * line-edge slot rules (message-free scribal habits, fixed, not fitted):
      - line-initial word: with probability `edge_line_initial_prefix` the prefix is redrawn from
        the calibration line-initial prefix inventory;
      - paragraph-initial word: prefix redrawn from the calibration paragraph-initial inventory;
      - line-final word: with probability `edge_line_final_suffix` the suffix is redrawn from the
        calibration line-final suffix inventory.
  * syllable split of a calibration token (raw characters): n == 1 -> midfix; else prefix = first
    1 char if n <= 3 else 2; suffix = last 1 char if n <= 4 else 2; midfix = remainder.
Frozen parameter set (one for all targets and strata): rows 36, offsets (0, 1, 2), blank 0.25,
edge probabilities 0.5 / 0.5. Table and inventories come from calibration bifolios only.
Seeds 20261224 + k. Tokens are laid onto the stratum layout (calibration + evaluation bifolios).
"""
import random
from collections import Counter
import s2_common as C
import s2_voynich_calibration as V

PARAMS = {'rows': 36, 'offsets': (0, 1, 2), 'blank': 0.25,
          'edge_line_initial_prefix': 0.5, 'edge_line_final_suffix': 0.5,
          'refill_after_pass': 0.5}

def split_syllables(w):
    n = len(w)
    if n == 1:
        return '', w, ''
    a = 1 if n <= 3 else 2
    b = 1 if n <= 4 else 2
    return w[:a], w[a:n - b], w[n - b:]

def inventories(lines):
    P, M, S = Counter(), Counter(), Counter()
    PI, PP, SF = Counter(), Counter(), Counter()
    for k, ln in enumerate(lines):
        # paragraph-initial calibration line: first line of the calibration list, or a line whose
        # Step 4A paragraph_start flag is set (lines are calibration_lines() dicts when available;
        # plain token lists fall back to 'first line only').
        if isinstance(ln, dict):
            toks = ln['tokens']; pstart = bool(ln.get('paragraph_start')) or k == 0
        else:
            toks = ln; pstart = (k == 0)
        for i, w in enumerate(toks):
            p, m, s = split_syllables(w)
            if p: P[p] += 1
            M[m] += 1
            if s: S[s] += 1
            if i == 0 and p:
                PI[p] += 1
                if pstart: PP[p] += 1
            if i == len(toks) - 1 and s: SF[s] += 1
    return {'prefix': P, 'midfix': M, 'suffix': S, 'line_initial_prefix': PI,
            'paragraph_initial_prefix': PP, 'line_final_suffix': SF}

def _draw(rng, c):
    ks = sorted(c)
    return rng.choices(ks, weights=[c[k] for k in ks])[0] if ks else ''

def _table(rng, inv, rows, blank):
    def col(c):
        return ['' if rng.random() < blank else _draw(rng, c) for _ in range(rows)]
    return [col(inv['prefix']), col(inv['midfix']), col(inv['suffix'])]

def generate(lines_calibration, template, seed, params=PARAMS):
    rng = random.Random(seed)
    inv = inventories(lines_calibration)
    rows, off, blank = params['rows'], params['offsets'], params['blank']
    T = _table(rng, inv, rows, blank)
    r = 0
    def next_word():
        nonlocal r, T
        guard = 0
        while True:
            w = (T[0][(r + off[0]) % rows], T[1][(r + off[1]) % rows], T[2][(r + off[2]) % rows])
            r = (r + 1) % rows
            if r == 0 and rng.random() < params['refill_after_pass']:
                T = _table(rng, inv, rows, blank)
            if any(w):
                return list(w)
            guard += 1
            if guard > 10000:
                raise RuntimeError('grille produced only blanks')
    recs = []
    for b in template['bifolios']:
        for p in b['pages']:
            for l in p:
                ln = []
                for i in range(l['n_tokens']):
                    pre, mid, suf = next_word()
                    if i == 0:
                        if l['line_in_paragraph'] == 0:
                            # paragraph-initial word: prefix ALWAYS from the paragraph-initial inventory
                            if inv['paragraph_initial_prefix']:
                                pre = _draw(rng, inv['paragraph_initial_prefix'])
                            elif inv['line_initial_prefix']:
                                pre = _draw(rng, inv['line_initial_prefix'])
                        elif rng.random() < params['edge_line_initial_prefix'] and inv['line_initial_prefix']:
                            pre = _draw(rng, inv['line_initial_prefix'])
                    if i == l['n_tokens'] - 1 and rng.random() < params['edge_line_final_suffix'] and inv['line_final_suffix']:
                        suf = _draw(rng, inv['line_final_suffix'])
                    tok = pre + mid + suf
                    if not tok:
                        tok = mid or pre or suf or 'o'
                    ln.append(tok)
                recs.append({'bifolio': b['bifolio'], 'arm': b['arm'], 'page': l['page'],
                             'paragraph': l['paragraph'], 'line_in_paragraph': l['line_in_paragraph'],
                             'turn_ok': l['turn_ok'], 'tokens': ln})
    return recs

def generate_for_pool(pool, seed, scope=C.DEFAULT_SCOPE):
    lines = V.calibration_lines(pool)          # dicts with 'tokens' and 'paragraph_start'
    return generate(lines, C.layout_template(pool, scope), seed)
