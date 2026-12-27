"""Study #2 addendum - sanity baselines: character 2-gram, character 3-gram, word-bigram Markov.

DRAFT ADDENDUM code. new_test_authorized: false. Computes NO Study #2 target.

Fitted on the CALIBRATION bifolios of the pool only (prereg 5.2, 8, 11.1).
Character models: symbols = raw characters of calibration tokens plus one space symbol ' '
between tokens and at every line end (documented). Add-one (Laplace) smoothing over the observed
calibration alphabet + space. Generation is free-running from the start state; the character
stream is split at spaces into tokens; empty tokens (consecutive spaces) are dropped; tokens are
laid onto the stratum layout in generation order.
Word-bigram model: tokens of calibration lines, with line starts and line ends marked by <s>
and </s>; add-one smoothing over the calibration vocabulary + </s>. Generation produces ONE FLAT
token stream: when </s> is drawn, generation restarts from <s> (no line break is emitted and
nothing is padded). The flat stream is then laid onto the stratum layout, so line and paragraph
breaks come only from the imposed layout.
Free scalar parameters fitted: none beyond the count tables themselves (the baselines are the
count tables; disclosed). Seeds 20261224 + k.
"""
import random
from collections import Counter, defaultdict
import s2_common as C
import s2_voynich_calibration as V

SPACE = ' '
START = '<s>'
END = '</s>'

def fit_char(lines, order):
    alpha = sorted({c for ln in lines for t in ln for c in t} | {SPACE})
    counts = defaultdict(Counter)
    for ln in lines:
        seq = SPACE.join(ln) + SPACE
        hist = (START,) * (order - 1)
        for ch in seq:
            counts[hist][ch] += 1
            hist = (hist + (ch,))[-(order - 1):]
    return {'order': order, 'alphabet': alpha, 'counts': counts}

def gen_char_tokens(model, rng, n_tokens):
    order = model['order']; alpha = model['alphabet']; counts = model['counts']
    hist = (START,) * (order - 1)
    out = []; cur = ''
    while len(out) < n_tokens:
        c = counts.get(hist)
        w = [((c[a] if c else 0) + 1) for a in alpha]
        ch = rng.choices(alpha, weights=w)[0]
        if ch == SPACE:
            if cur:
                out.append(cur); cur = ''
        else:
            cur += ch
        hist = (hist + (ch,))[-(order - 1):]
    return out

def fit_word(lines):
    vocab = sorted({t for ln in lines for t in ln})
    counts = defaultdict(Counter)
    for ln in lines:
        prev = START
        for t in ln:
            counts[prev][t] += 1; prev = t
        counts[prev][END] += 1
    return {'vocab': vocab, 'counts': counts}

def gen_word_tokens(model, rng, n_tokens):
    vocab = model['vocab']; counts = model['counts']
    choices = vocab + [END]
    out = []; prev = START
    while len(out) < n_tokens:
        c = counts.get(prev)
        w = [((c[a] if c else 0) + 1) for a in choices]
        t = rng.choices(choices, weights=w)[0]
        if t == END:
            prev = START; continue
        out.append(t); prev = t
    return out

def generate_for_pool(pool, kind, seed, scope=C.DEFAULT_SCOPE):
    lines = V.calibration_tokens(pool)
    template = C.layout_template(pool, scope)
    need = C.template_stats(template)['tokens']
    rng = random.Random(seed)
    if kind == 'char2':
        toks = gen_char_tokens(fit_char(lines, 2), rng, need)
    elif kind == 'char3':
        toks = gen_char_tokens(fit_char(lines, 3), rng, need)
    elif kind == 'word2':
        toks = gen_word_tokens(fit_word(lines), rng, need)
    else:
        raise ValueError(kind)
    recs, info = C.layout_stream(toks, template, wrap=False)
    return recs
