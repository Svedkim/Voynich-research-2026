"""Study #2 addendum - F4 Naibbe seeding wrapper around /workspace/rb/naibbe_v2.py.

DRAFT ADDENDUM code. new_test_authorized: false. Computes NO Study #2 target.

Locked (prereg 11.3): naibbe_v2.py (primary), naibbe_tables.csv, plaintext nathist_book16.txt
(Pliny, Natural History book 16), clean_line as shipped, settings as shipped (RESPACING = 17,
USE_78_CARD_DECK = True, UNAMBIGUOUS = True). The unrespaced ciphertext is primary.
naibbe_v2.py is not modified: it is imported (its table path 'references/naibbe_tables.csv' is
resolved by importing from a private working directory that holds a copy of the pinned tables),
and Python's `random` is seeded with 20261224 + k before each run. Line-by-line encryption as in
the script's __main__ block; ciphertext tokens are concatenated in reading order and laid onto
the stratum layout.
Deviation of plaintext segmentation (documented): Naibbe respaces across the whole input line,
so ciphertext token boundaries do not correspond to plaintext words; the stratum layout then
sets line and paragraph breaks.
"""
import importlib.util, os, random, shutil, sys, tempfile
from pathlib import Path
import s2_common as C

RB = Path('/workspace/rb')
PINS = {
    'script': (RB / 'naibbe_v2.py', '8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7'),
    'tables': (RB / 'naibbe_tables.csv', '4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec'),
    'plaintext': (RB / 'nathist_book16.txt', '957909f4982f7ff723dfaaf456678f0a131b844a5c2a8130d8ec75a8740397db'),
}
_MOD = None

def _check():
    for k, (p, want) in PINS.items():
        got = C.sha256(p)
        if got != want:
            raise SystemExit(f'PIN MISMATCH {p}: {got} != {want}')

def load_module():
    global _MOD
    if _MOD is not None:
        return _MOD
    _check()
    work = Path(tempfile.mkdtemp(prefix='s2_naibbe_'))
    (work / 'references').mkdir()
    shutil.copyfile(PINS['tables'][0], work / 'references' / 'naibbe_tables.csv')
    old = os.getcwd()
    try:
        os.chdir(work)
        spec = importlib.util.spec_from_file_location('naibbe_v2_pinned', PINS['script'][0])
        m = importlib.util.module_from_spec(spec); sys.modules['naibbe_v2_pinned'] = m
        spec.loader.exec_module(m)
    finally:
        os.chdir(old)
    assert m.RESPACING == 17 and m.USE_78_CARD_DECK is True and m.UNAMBIGUOUS is True
    _MOD = m
    return m

def ciphertext_stream(seed):
    m = load_module()
    random.seed(seed)
    m.ambiguity_retries = 0
    out = []
    with open(PINS['plaintext'][0], 'r', encoding='utf-8') as fin:
        for line in fin:
            cleaned = m.clean_line(line)
            if cleaned:
                out += m.encrypt_naibbe(cleaned, m.naibbe_tables, m.placeholder_to_glyph,
                                        use_78=m.USE_78_CARD_DECK, pre_plaintext_file=None)
    return out

def generate_for_pool(pool, seed, scope=C.DEFAULT_SCOPE):
    stream = ciphertext_stream(seed)
    return C.layout_stream(stream, C.layout_template(pool, scope))
