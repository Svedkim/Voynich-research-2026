"""Study #2 Target 4 - low conditional character entropy h2, alphabet size, word-length SD, TTR.
Prereg section 7.4.

* Primary tokenization: raw single characters (comparators after prereg section 3 normalization).
* V: number of distinct raw characters.
* h2 within-word (primary): plug-in H(next | current) over character pairs inside tokens only,
  log2: h2 = H(pairs) - H(first members).
* h2 with-space (reported): prereg says 'one space symbol between tokens and at line ends, as in
  vcc.py W1_h2_with_boundaries'. vcc.py in fact uses a start symbol '^' before and an end symbol '$'
  after every token (pairs of '^'+w and w+'$'). Both readings are computed:
    - h2_with_space_line_stream (literal prereg text): each line -> ' '.join(tokens) + ' ', pairs
      within that string;
    - h2_with_boundaries_vcc (vcc.py W1): '^' + token + '$' per token.
  The reported 'with-space' value is the literal line-stream reading; the vcc reading is reported
  beside it. Logged for review (D-T4-1).
* Word-length SD: sample standard deviation of token length in raw characters, divisor n - 1.
* TTR: types / tokens on the first N tokens in reading order, N = min(tokens of the evaluation arm,
  tokens of the comparator corpus). For Voynich Phase A, N = its own token count.
"""
import math
from collections import Counter


def H(counter):
    n = sum(counter.values())
    if not n:
        return float('nan')
    return -sum(c / n * math.log2(c / n) for c in counter.values() if c)


def cond_H(pairs):
    joint = Counter(pairs); ctx = Counter(a for a, _ in pairs)
    return H(joint) - H(ctx)


def tokens_in_order(records):
    return [t for r in sorted(records, key=lambda r: r['order']) for t in r['tokens']]


def h2_within_word(tokens):
    pairs = [(a, b) for w in tokens for a, b in zip(w, w[1:])]
    return cond_H(pairs) if pairs else float('nan')


def h2_line_stream(records):
    pairs = []
    for r in sorted(records, key=lambda r: r['order']):
        s = ' '.join(r['tokens']) + ' '
        pairs.extend(zip(s, s[1:]))
    return cond_H(pairs) if pairs else float('nan')


def h2_vcc_boundaries(tokens):
    pairs = [(a, b) for w in tokens for a, b in zip('^' + w, w + '$')]
    return cond_H(pairs) if pairs else float('nan')


def sample_sd(xs):
    n = len(xs)
    if n < 2:
        return float('nan')
    mu = sum(xs) / n
    return math.sqrt(sum((x - mu) ** 2 for x in xs) / (n - 1))


def ttr_at(tokens, N):
    first = tokens[:N]
    return len(set(first)) / len(first) if first else float('nan')


def score_target4(records, N_ttr=None):
    toks = tokens_in_order(records)
    N = len(toks) if N_ttr is None else min(N_ttr, len(toks))
    return {'tokens': len(toks), 'V': len({c for t in toks for c in t}),
            'alphabet': ''.join(sorted({c for t in toks for c in t})),
            'h2_within_word': h2_within_word(toks),
            'h2_with_space_line_stream': h2_line_stream(records),
            'h2_with_boundaries_vcc': h2_vcc_boundaries(toks),
            'word_length_sd': sample_sd([len(t) for t in toks]),
            'ttr_N': N, 'ttr': ttr_at(toks, N)}


def band_t4(c, v, text_kind):
    """c, v: Target 4 dicts of comparator and Voynich (same evaluation arm).
    Kim-approved amendment 2 (24 December 2026, 18:42 Oslo, message t3538u): the alphabet clause
    V in [20, 30] is KEPT for generators; for fixed natural texts it is NOT APPLICABLE and Target 4
    is judged on h2, word-length SD and TTR.
    text_kind: 'generator' (incl. cipher and perturbed/derived generators) or 'fixed_natural_text'.
    """
    if text_kind not in ('generator', 'fixed_natural_text'):
        raise ValueError(text_kind)
    out = {'abs_h2_diff_bits': abs(c['h2_within_word'] - v['h2_within_word']),
           'abs_sd_diff': abs(c['word_length_sd'] - v['word_length_sd']),
           'rel_ttr_diff': abs(c['ttr'] - v['ttr']) / v['ttr'] if v['ttr'] else float('nan'),
           'V_C': c['V'], 'V_V': v['V'], 'text_kind': text_kind}
    h2_ok = out['abs_h2_diff_bits'] <= 0.15 + 1e-12
    if text_kind == 'generator':
        v_ok = 20 <= c['V'] <= 30
        out['v_clause'] = 'applied: V_C in [20, 30]'
    else:
        v_ok = True
        out['v_clause'] = 'NOT APPLICABLE (fixed natural text; Kim-approved amendment 2)'
    out['v_clause_ok'] = v_ok
    out['clause1_h2_and_V'] = h2_ok and v_ok
    out['clause2_sd_within_0.20'] = out['abs_sd_diff'] <= 0.20 + 1e-12
    out['clause3_ttr_within_25pct'] = out['rel_ttr_diff'] <= 0.25 + 1e-12
    out['pass'] = out['clause1_h2_and_V'] and out['clause2_sd_within_0.20'] and out['clause3_ttr_within_25pct']
    return out


# Target 4 alphabet-clause classification, locked as an implementation decision under
# Kim-approved amendment 2 (24 December 2026, 18:42 Oslo, message t3538u).
# Generators: the V in [20, 30] clause applies. Fixed natural texts: the clause is NOT APPLICABLE
# (their alphabet comes from the real text) and Target 4 is judged on h2, word-length SD and TTR.
FAMILY_TEXT_KIND = {
    'naibbe': 'generator',
    'timm': 'generator',
    'cardan_rugg': 'generator',
    'slot_grammar_f3': 'generator',
    'markov_char2': 'generator',
    'markov_char3': 'generator',
    'markov_word2': 'generator',
    'cremma_diplomatic': 'fixed_natural_text',
    'cremma_perturbed': 'fixed_natural_text',
    'cremma_stripped_az': 'fixed_natural_text',
    'forme_of_cury': 'fixed_natural_text',
    'viandier': 'fixed_natural_text',
    'kalevala': 'fixed_natural_text',
    'faust': 'fixed_natural_text',
}


def family_text_kind(family_label):
    """Locked classification; unknown family labels are refused rather than guessed."""
    if family_label not in FAMILY_TEXT_KIND:
        raise SystemExit(f'Unknown comparator family {family_label!r}: not in the locked Target 4 '
                         'classification (s2_target4_entropy.FAMILY_TEXT_KIND).')
    return FAMILY_TEXT_KIND[family_label]
