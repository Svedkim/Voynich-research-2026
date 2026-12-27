"""Study #4 addendum - generic family classifier (prereg v2 section 10, Kim decision 5).

DRAFT ADDENDUM code. new_test_authorized: false.

family(token) = length_bin x first_class x last_class
  length_bin: 1-2, 3-4, 5-6, 7+  (number of symbols; each character is one symbol; composites
              such as EVA 'ch' are not merged; CREMMA U+E000 counts as one symbol)
  classes: frozen PRIMARY table, prereg section 10.
Every token has a generic family, so under the generic rule every event-position token is eligible.

SENSITIVITY table (prereg v2, descriptive only, never gates): EVA 'u' moves from X to V;
CREMMA reserved abbreviation symbol U+E000 moves from X to K. Everything else unchanged.
"""

RESERVED = '\ue000'

TABLES = {
    ('primary', 'EVA'): {'V': set('aeioy'), 'K': set('bcdfghjklmnpqrst')},
    ('primary', 'LATIN'): {'V': set('aeiouy'), 'K': set('bcdfghjklmnpqrstvwxz')},
    # X = any other symbol (EVA: u, v, x, z and others; LATIN: U+E000 and others)
    ('sensitivity', 'EVA'): {'V': set('aeiouy'), 'K': set('bcdfghjklmnpqrst')},
    ('sensitivity', 'LATIN'): {'V': set('aeiouy'), 'K': set('bcdfghjklmnpqrstvwxz') | {RESERVED}},
}

def char_class(ch, alphabet, table='primary'):
    t = TABLES[(table, alphabet)]
    if ch in t['V']:
        return 'V'
    if ch in t['K']:
        return 'K'
    return 'X'

def length_bin(n):
    if n <= 0:
        raise ValueError('empty token')
    if n <= 2: return 'L12'
    if n <= 4: return 'L34'
    if n <= 6: return 'L56'
    return 'L7p'

def generic_family(token, alphabet, table='primary'):
    if (table, alphabet) not in TABLES:
        raise ValueError((table, alphabet))
    return 'LB=%s|F=%s|L=%s' % (length_bin(len(token)), char_class(token[0], alphabet, table),
                                char_class(token[-1], alphabet, table))

class GenericFamilies(dict):
    """dict-like mapping token -> generic family for every non-empty token
    (car_core.events() keeps a token iff 'T[i] in fam')."""
    def __init__(self, alphabet, table='primary'):
        super().__init__()
        if (table, alphabet) not in TABLES:
            raise ValueError((table, alphabet))
        self.alphabet = alphabet; self.table = table
    def __contains__(self, tok):
        return isinstance(tok, str) and len(tok) > 0
    def __getitem__(self, tok):
        return generic_family(tok, self.alphabet, self.table)
    def get(self, tok, default=None):
        return generic_family(tok, self.alphabet, self.table) if tok in self else default

def all_families():
    return ['LB=%s|F=%s|L=%s' % (lb, f, l) for lb in ('L12', 'L34', 'L56', 'L7p')
            for f in 'VKX' for l in 'VKX']

def family_counts(events):
    """Descriptive: number of distinct generic families among events (event tuples as car_core)."""
    return len({e[2] for e in events})
