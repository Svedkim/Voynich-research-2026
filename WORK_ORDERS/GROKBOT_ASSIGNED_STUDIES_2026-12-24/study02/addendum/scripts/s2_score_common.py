"""Study #2 addendum v2 - shared scoring helpers: authorization gate, corpus loading, views.

DRAFT ADDENDUM code. new_test_authorized: false.

Authorization gate
------------------
Any code path that reads Study #2 Voynich material (non-Q20 calibration or evaluation arms,
full pools, Quire M sensitivity) or any comparator corpus must call require_authorization(),
which raises unless the environment variable STUDY02_AUTHORIZED == '1'.
Only two paths bypass the gate, and both are whitelisted here:
  * toy inputs (source label starting with 'toy');
  * the two published reproduction inputs: 'repro_published_q20_swap' (Quire 20 only, Grey Mass
    swap test) and 'repro_published_manuscript_twojoin' (manuscript-wide Boundaries test).

Unified line record (dict) used by every target:
  bifolio, arm, page, paragraph, locus_no (int or None), line_in_paragraph, turn_ok (bool),
  tokens (list[str]), marked (sorted list of within-line boundary indices j, 1-based index of the
  token AFTER the drawing marker, as Step 4A 'token_index_after_boundary'), order (reading order),
  hand, section.
"""
import json, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_common as C  # noqa: E402  (addendum v1 helpers, unchanged)

BASE_SEED = 20261224
AUTH_ENV = 'STUDY02_AUTHORIZED'
REPRO_SOURCES = {'repro_published_q20_swap', 'repro_published_manuscript_twojoin'}


class NotAuthorized(SystemExit):
    pass


def is_authorized():
    return os.environ.get(AUTH_ENV) == '1'


def require_authorization(source):
    """Gate for Study #2 data. source is a label describing what is about to be read."""
    if source.startswith('toy') or source in REPRO_SOURCES:
        return True
    if is_authorized():
        return True
    raise NotAuthorized(f'REFUSED: {source} is Study #2 / comparator material and '
                        f'{AUTH_ENV}=1 is not set (new_test_authorized: false).')


def locus_number(locus_id):
    m = re.match(r'^f\w+?\.(\d+),', locus_id)
    return int(m.group(1))


# ------------------------------------------------------------------ Voynich (Step 4A, ZL)
def _step4a_rows():
    C.check_pins()
    return [json.loads(l) for l in C.STEP4A.read_text().splitlines() if l.strip()]


def voynich_records(bifolios, source, comma_split=False, keep_single_token=False):
    """Load Step 4A lines of the given bifolios as unified records. Gated by source label.
    comma_split=True is the prereg section 3 sensitivity treating raw ZL ',' as a word space."""
    require_authorization(source)
    bifs = set(bifolios)
    rows = [r for r in _step4a_rows() if r['physical_bifolio'] in bifs
            and str(r['locus_type']).startswith('P')]
    rows.sort(key=lambda r: (C._page_sort_key(r['page_id']), r['line_index_on_page']))
    comma = comma_split_map() if comma_split else None
    out = []
    prev = None
    for i, r in enumerate(rows):
        toks = list(r['tokens'])
        marked = sorted(b['token_index_after_boundary'] for b in r['drawing_boundaries'])
        if comma is not None:
            toks, marked = comma[r['locus_id']]
        if len(toks) < 2 and not keep_single_token:
            # single-token line dropped (prereg section 4); keep 'prev' so that the next line's
            # turn_ok still reflects raw locus consecutiveness
            prev = r if prev is None or prev['page_id'] == r['page_id'] else r
            continue
        ln = locus_number(r['locus_id'])
        turn_ok = False
        if prev is not None and prev['page_id'] == r['page_id'] \
                and prev['paragraph_index'] == r['paragraph_index'] \
                and locus_number(prev['locus_id']) + 1 == ln:
            turn_ok = True
        out.append({'bifolio': r['physical_bifolio'], 'arm': None, 'page': r['page_id'],
                    'paragraph': f"{r['page_id']}#{r['paragraph_index']}", 'locus_no': ln,
                    'turn_ok': turn_ok, 'tokens': toks, 'marked': marked, 'order': len(out),
                    'hand': r.get('lfd_hand'), 'section': r.get('illustration_code'),
                    'locus_id': r['locus_id']})
        prev = r
    return out


def comma_split_map():
    """Sensitivity reading: raw ZL3b-n with ',' treated as a word space (Grey Mass challenge.py
    'ZL_split' convention: first alternatives, braces and apostrophes removed, ?/@nnn; -> x,
    drawing markers as separators, ',' -> '.'). Returns locus_id -> (tokens, marked indices)."""
    zl = Path('/workspace/rb/ZL3b-n.txt')
    out = {}
    for line in zl.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^<([^,>]+),([^>]+)>(.*)$', line)
        if not m or not m.group(2)[1:].startswith('P'):
            continue
        s = m.group(3).strip()
        s = re.sub(r'<[^>]*>', '', re.sub(r'<->|<~>', '\x00', s))
        parts = s.split('\x00')
        toks, marked = [], []
        for pi, part in enumerate(parts):
            t = re.sub(r'\[([^\]]*)\]', lambda mm: mm.group(1).split(':')[0], part)
            t = t.replace('{', '').replace('}', '').replace("'", '')
            t = re.sub(r'@\d\d\d;|\?', 'x', t).replace(',', '.')
            ws = [w for w in t.split('.') if w]
            if pi > 0 and ws and toks:
                marked.append(len(toks) + 1)
            toks.extend(ws)
        out[m.group(1) + ',' + m.group(2)] = (toks, marked)
    return out


def pool_bifolios(pool, arm):
    sp = C.load_split()
    s = sp['splits'][C.POOLS[pool]]
    if arm == 'full':
        return list(s['pool_counts']['bifolios'])
    return list(s[arm]['bifolios'])


def label_arms(recs, pool):
    sp = C.load_split()
    s = sp['splits'][C.POOLS[pool]]
    cal = set(s['calibration']['bifolios']); ev = set(s['evaluation']['bifolios'])
    for r in recs:
        r['arm'] = 'calibration' if r['bifolio'] in cal else ('evaluation' if r['bifolio'] in ev else 'none')
    return recs


# ------------------------------------------------------------------ comparator corpora
def comparator_records(path, source):
    """Read an addendum-v1 corpus JSONL (s2_common corpus format). Gated."""
    require_authorization(source)
    recs = C.read_corpus(path)
    out = []
    for i, r in enumerate(recs):
        out.append({'bifolio': r['bifolio'], 'arm': r.get('arm'), 'page': r['page'],
                    'paragraph': f"{r['page']}#{r['paragraph']}", 'locus_no': None,
                    'turn_ok': bool(r.get('turn_ok', False)), 'tokens': list(r['tokens']),
                    'marked': [], 'order': i, 'hand': None, 'section': None})
    return out


def select_arm(recs, arm):
    if arm in (None, 'full', 'all'):
        return list(recs)
    return [r for r in recs if r.get('arm') == arm]
