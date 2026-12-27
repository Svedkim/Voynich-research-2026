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



# ------------------------------------------------------------------ sensitivity transcriptions
# Prereg section 3 / section 8: IT2a and RF1b are sensitivity readings only; a JOINT PASS must hold
# on ZL and sensitivity cannot rescue a ZL failure.
READINGS = {
    'ZL':       {'path': None, 'encoding': 'EVA', 'role': 'primary'},
    'IT2a':     {'path': Path('/workspace/rb/IT2a-n.txt'),
                 'sha256': '7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5',
                 'encoding': 'EVA', 'role': 'sensitivity'},
    # RF1b in the repo archive is STA1 (81c331b7...). The prereg names the Grey Mass
    # critical/challenge.py reconstruction "RF expanded / RF reduced": RF1b-e and RF1b-er, both
    # extracted from voynich_transliteration_corpus_pack_v1.txt (8f29fb61...). They are EVA-letter
    # renderings of the STA1 source; RF1b-e keeps STA detail as @nnn; codes and {ligature} braces.
    'RF1b_expanded': {'path': HERE.parent / 'inputs' / 'RF1b-e.txt',
                      'sha256': 'e7d3238e35743e06c63367a933909ec37b1e2de7ada3a1b449447eafa1918782',
                      'encoding': 'RF expanded (Grey Mass RF1b-e)', 'role': 'sensitivity'},
    'RF1b_reduced':  {'path': HERE.parent / 'inputs' / 'RF1b-er.txt',
                      'sha256': 'eb857a1f353b18983fbc25b954e1bbce227a26d99cefabfda9206ff9b57644d2',
                      'encoding': 'RF reduced (Grey Mass RF1b-er)', 'role': 'sensitivity'},
    # Raw STA1 source, optional extra reading: each character = one 2-symbol STA unit.
    'RF1b_STA1': {'path': C.PREP / 'RF1b.txt',
                  'sha256': '81c331b7d8e76761e27d350c3b37ccfbe192848e6c8a227bcb5d40fb29259b17',
                  'encoding': 'STA1', 'role': 'sensitivity (raw STA1, optional)'},
}


STA_UNITS = {}


def sta_unit_symbol(u):
    """Map one 2-symbol STA1 unit to one private-use character (deterministic, sorted by first
    appearance is NOT used; the mapping is by sorted unit strings, fixed once per process from the
    pinned STA1 file) so that Target 4 'characters' are STA units."""
    if not STA_UNITS:
        import hashlib as _h
        path = READINGS['RF1b_STA1']['path']
        units = set()
        for line in Path(path).read_text(encoding='latin-1').splitlines():
            m = re.match(r'^<([^,>]+),([^>]+)>(.*)$', line)
            if not m:
                continue
            body = re.sub(r'<[^>]*>', ' ', m.group(3))
            for w in re.split(r'[.,\s]+', body):
                if w and len(w) % 2 == 0:
                    units.update(w[i:i + 2] for i in range(0, len(w), 2))
        for k, unit in enumerate(sorted(units)):
            STA_UNITS[unit] = chr(0xE100 + k)
    if u not in STA_UNITS:                       # unit unseen in the pinned file: deterministic extension
        STA_UNITS[u] = chr(0xE100 + len(STA_UNITS))
    return STA_UNITS[u]


def reading_line_tokens(body, sta=False):
    """Grey Mass challenge.py tokenization for IT/RF readings (uncertain spaces joined):
    inline <!..>/<%$..> tags removed, <-> and <~> are drawing interruptions (separators, marked),
    [a:b] -> first alternative, {..} braces and apostrophes removed, ?/@nnn; -> x, ',' joined.
    Returns (tokens, marked indices, all_groups_alphanumeric)."""
    s = re.sub(r'<![^>]*>|<[%$]>', '', body).replace('<->', '\x00').replace('<~>', '\x00')
    s = re.sub(r'<[^>]*>', '', s)
    parts = s.split('\x00')
    toks, marked, ok = [], [], True
    for pi, part in enumerate(parts):
        t = re.sub(r'\[([^\]]*)\]', lambda mm: mm.group(1).split(':')[0], part)
        t = t.replace('{', '').replace('}', '').replace("'", '')
        t = re.sub(r'@\d+;|\?', 'x', t).replace(',', '')
        ws = [w for w in re.split(r'[.\s]+', t) if w]
        if pi > 0 and ws and toks:
            marked.append(len(toks) + 1)
        for w in ws:
            if sta:
                if len(w) % 2 or not w.isalnum():
                    ok = False
            elif not w.isalnum():
                ok = False
        toks.extend(ws)
    if sta:
        toks = [''.join(sta_unit_symbol(w[i:i + 2]) for i in range(0, len(w), 2))
                if len(w) % 2 == 0 else w for w in toks]
    return toks, sorted(marked), ok


def parse_reading(path):
    out = {}
    for line in Path(path).read_text(encoding='latin-1').splitlines():
        m = re.match(r'^<([^,>]+),([^>]+)>(.*)$', line)
        if m and m.group(2)[1:].startswith('P'):
            out[m.group(1) + ',' + m.group(2)] = m.group(3).strip()
    return out


def voynich_reading_records(bifolios, source, reading, toy_reading_path=None, toy_roster=None):
    """Sensitivity reading mapped onto the Step 4A retained-line roster (prereg section 3).
    Page, paragraph, bifolio, locus order and turn_ok come from the Step 4A roster; tokens and
    drawing-marker positions come from the reading. A roster line is dropped for this reading if it
    is absent from the reading or any of its groups is not alphanumeric (after the normalization
    above). Single-token lines (fewer than 2 tokens in the reading) are dropped. STA1 tokens are
    stored as one private-use character per 2-symbol STA unit, so that Target 4 characters are STA units."""
    require_authorization(source)
    if reading == 'ZL':
        return voynich_records(bifolios, source)
    spec = READINGS[reading]
    if toy_reading_path is not None:
        if not source.startswith('toy'):
            raise ValueError('toy_reading_path only with a toy source label')
        path = Path(toy_reading_path)
    else:
        path = spec['path']
        if C.sha256(path) != spec['sha256']:
            raise SystemExit(f'PIN MISMATCH {path}')
    sta = reading == 'RF1b_STA1'
    rd = parse_reading(path)
    bifs = set(bifolios)
    roster = toy_roster if toy_roster is not None else _step4a_rows()
    if toy_roster is not None and not source.startswith('toy'):
        raise ValueError('toy_roster only with a toy source label')
    rows = [r for r in roster if r['physical_bifolio'] in bifs
            and str(r['locus_type']).startswith('P')]
    rows.sort(key=lambda r: (C._page_sort_key(r['page_id']), r['line_index_on_page']))
    out, log = [], {'reading': reading, 'roster_lines': len(rows), 'absent': [], 'non_alphanumeric': [],
                    'single_token': []}
    prev = None
    for r in rows:
        lid = r['locus_id']
        drop = None
        if lid not in rd:
            drop = 'absent'
        else:
            toks, marked, ok = reading_line_tokens(rd[lid], sta=sta)
            if not ok:
                drop = 'non_alphanumeric'
            elif len(toks) < 2:
                drop = 'single_token'
        if drop:
            log[drop].append(lid)
            prev = r
            continue
        ln = locus_number(lid)
        turn_ok = bool(prev is not None and prev['page_id'] == r['page_id']
                       and prev['paragraph_index'] == r['paragraph_index']
                       and locus_number(prev['locus_id']) + 1 == ln)
        out.append({'bifolio': r['physical_bifolio'], 'arm': None, 'page': r['page_id'],
                    'paragraph': f"{r['page_id']}#{r['paragraph_index']}", 'locus_no': ln,
                    'turn_ok': turn_ok, 'tokens': toks, 'marked': marked, 'order': len(out),
                    'hand': r.get('lfd_hand'), 'section': r.get('illustration_code'),
                    'locus_id': lid, 'reading': reading})
        prev = r
    log['kept'] = len(out)
    return out, log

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
