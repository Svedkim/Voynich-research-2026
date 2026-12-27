"""Study #2 addendum - shared helpers (layout templates, corpus format, pinned-input checks).

DRAFT ADDENDUM code. new_test_authorized: false.
This module computes NO Study #2 target. It reads Step 4A metadata (bifolio, page, paragraph,
line order, token COUNT per line) to build layout templates; it never inspects token spellings.

Corpus format (one JSON object per line, UTF-8, '\n' line ends):
  {"bifolio": "E-1", "arm": "evaluation", "page": "E-1.p0", "paragraph": 3,
   "line_in_paragraph": 1, "tokens": ["...", "..."]}
`page` + `paragraph` identify a paragraph; consecutive lines of one paragraph on one page are
the 'same-paragraph line turns' of Target 2. Comparators carry no drawing markers.
"""
import hashlib, json, os, random, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREP = HERE.parent.parent                      # /workspace/voynich-study2-prep
STEP4A = Path('/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl')
STEP4A_SHA = '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
SPLIT = PREP / 'STUDY_02_BIFOLIO_SPLIT_2026-12-24.json'
SPLIT_SHA = '7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4'
PREREG_SHA = '56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892'
BASE_SEED = 20261224
K = 20
POOLS = {
    'currierB_primary': 'currierB_primary_with_nonfocal_quireM',
    'currierB_strict_holdout': 'currierB_strict_holdout_sensitivity_without_quireM',
    'currierA_secondary': 'currierA_secondary',
}

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def check_pins():
    for p, want in ((STEP4A, STEP4A_SHA), (SPLIT, SPLIT_SHA)):
        got = sha256(p)
        if got != want:
            raise SystemExit(f'PIN MISMATCH {p}: {got} != {want}')

def seeds():
    return [BASE_SEED + k for k in range(K)]

def load_split():
    check_pins()
    return json.loads(SPLIT.read_text())

def load_step4a_metadata():
    """Return eligible Step 4A lines with token counts only (spellings discarded)."""
    check_pins()
    out = []
    for raw in STEP4A.read_text().splitlines():
        if not raw.strip():
            continue
        r = json.loads(raw)
        if not str(r['locus_type']).startswith('P'):
            continue
        n = int(r['token_count'])
        if n < 2:                                   # single-token lines dropped (prereg section 4)
            continue
        m = re.match(r'^(f\w+?)\.(\d+),', r['locus_id'])
        out.append({'bifolio': r['physical_bifolio'], 'page_id': r['page_id'],
                    'locus_no': int(m.group(2)), 'line_index_on_page': r['line_index_on_page'],
                    'paragraph_index': r['paragraph_index'], 'n_tokens': n, 'locus_type': r['locus_type'],
                    'currier': r.get('currier_language'), 'rz_group': r.get('rz_group')})
    return out

def _reading_order(lines):
    return sorted(lines, key=lambda x: (x['page_id_sort'], x['line_index_on_page']))

def _page_sort_key(pid):
    m = re.match(r'^f(\d+)([rv])(\d*)$', pid)
    if not m:
        return (10**6, pid)
    return (int(m.group(1)), 0 if m.group(2) == 'r' else 1, int(m.group(3) or 0), pid)

def arm_lines(pool, arm):
    """Eligible lines of one arm ('calibration'/'evaluation') or 'full' pool, grouped by bifolio
    (bifolio code order), pages in reading order, lines in page order."""
    sp = load_split()
    s = sp['splits'][POOLS[pool]]
    if arm == 'full':
        bifs = s['pool_counts']['bifolios']
    else:
        bifs = s[arm]['bifolios']
    meta = load_step4a_metadata()
    res = []
    for b in sorted(bifs):
        ls = [dict(x, page_id_sort=_page_sort_key(x['page_id'])) for x in meta if x['bifolio'] == b]
        res.append((b, _reading_order(ls)))
    return res

DEFAULT_SCOPE = 'full'   # Kim-approved amendment 3 (24 Dec 2026 18:42 Oslo): prereg section 7 governs;
                        # generated/comparator texts follow the compared stratum's OWN layout,
                        # including its calibration bifolios (needed for the imposed calibration part,
                        # section 7 'comparator arms'). Every wrapper uses this default.


def layout_template(pool, stratum_scope=DEFAULT_SCOPE):
    """Layout template of a stratum: list of imposed bifolios, each a list of pages, each page a
    list of lines {'n_tokens', 'paragraph', 'turn_ok'}; plus the arm label of each imposed bifolio.

    stratum_scope 'evaluation' -> evaluation-arm bifolios only (fitted comparators, prereg 5.5).
    stratum_scope 'full'       -> all pool bifolios (descriptive full-pool scoring of zero-shot
                                  comparators, prereg 5.5).
    Template source (documented choice, prereg silent): the stratum's OWN line/paragraph layout,
    which is layout metadata (token counts per line, paragraph and page boundaries), not a target.
    """
    sp = load_split()
    s = sp['splits'][POOLS[pool]]
    cal = set(s['calibration']['bifolios']); ev = set(s['evaluation']['bifolios'])
    groups = arm_lines(pool, 'full' if stratum_scope == 'full' else 'evaluation')
    bifolios = []
    pcount = 0
    for b, ls in groups:
        pages = []
        cur_page = None; cur_par = None; prev = None
        for x in ls:
            if x['page_id'] != cur_page:
                pages.append([]); cur_page = x['page_id']; cur_par = None; prev = None
            new_par = (cur_par is None) or (x['paragraph_index'] != prev['paragraph_index'])
            if new_par:
                pcount += 1; cur_par = pcount; lip = 0
            # turn_ok: same paragraph and the raw locus number is exactly the previous + 1. The
            # previous locus is the previous RETAINED Step 4A line; Step 4A keeps only P loci, so a
            # non-P locus between two retained lines is not visible here. boundaries.py compares
            # positions in the raw ZL locus list, which includes non-P loci (see addendum v2).
            turn_ok = (not new_par) and (x['locus_no'] == prev['locus_no'] + 1)
            pages[-1].append({'n_tokens': x['n_tokens'], 'paragraph': cur_par,
                              'line_in_paragraph': lip, 'turn_ok': turn_ok,
                              'page': f'{b}.{x["page_id"]}', 'rz_group': x.get('rz_group')})
            lip += 1; prev = x
        arm = 'calibration' if b in cal else ('evaluation' if b in ev else 'none')
        bifolios.append({'bifolio': b, 'arm': arm, 'pages': pages})
    return {'pool': pool, 'scope': stratum_scope, 'bifolios': bifolios}

def template_stats(t):
    lines = [l for b in t['bifolios'] for p in b['pages'] for l in p]
    return {'bifolios': len(t['bifolios']), 'pages': sum(len(b['pages']) for b in t['bifolios']),
            'lines': len(lines), 'tokens': sum(l['n_tokens'] for l in lines),
            'paragraphs': len({l['paragraph'] for l in lines})}

def window_start(stream_len, need, k, K=K):
    """Deterministic prose comparators (prereg silent on how K = 20 corpora arise from one text):
    corpus k starts at token offset floor(k * stream_len / K); if fewer than `need` tokens remain,
    the stream continues cyclically from its start (documented choice)."""
    return (k * stream_len) // K

def rotate(tokens, start):
    return list(tokens[start:]) + list(tokens[:start])

def layout_stream(tokens, template, wrap=True):
    """Lay a token stream (list of str, generation order preserved) onto the template.
    If the stream is shorter than the template and wrap=True, it is repeated cyclically
    (documented); returns (records, info)."""
    need = template_stats(template)['tokens']
    tokens = list(tokens)
    if not tokens:
        raise ValueError('empty token stream')
    reps = 0
    if len(tokens) < need:
        if not wrap:
            raise ValueError(f'stream too short: {len(tokens)} < {need}')
        reps = -(-need // len(tokens)) - 1
        tokens = (tokens * (reps + 1))
    recs = []; i = 0
    for b in template['bifolios']:
        for p in b['pages']:
            for l in p:
                recs.append({'bifolio': b['bifolio'], 'arm': b['arm'], 'page': l['page'],
                             'paragraph': l['paragraph'], 'line_in_paragraph': l['line_in_paragraph'],
                             'turn_ok': l['turn_ok'], 'tokens': tokens[i:i + l['n_tokens']],
                             'rz_group': l.get('rz_group')})
                i += l['n_tokens']
    return recs, {'template_tokens': need, 'stream_tokens_used': need, 'cyclic_repeats': reps,
                  'stream_tokens_available': len(tokens) - reps * (len(tokens) // (reps + 1)) if reps else len(tokens)}

def write_corpus(path, recs):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n')
    return sha256(path)

def read_corpus(path):
    return [json.loads(l) for l in Path(path).read_text(encoding='utf-8').splitlines() if l.strip()]

def corpus_counts(recs):
    return {'lines': len(recs), 'tokens': sum(len(r['tokens']) for r in recs),
            'types': len({t for r in recs for t in r['tokens']}),
            'paragraphs': len({(r['page'], r['paragraph']) for r in recs}),
            'bifolios': len({r['bifolio'] for r in recs})}

# ---------------- comparator normalization, prereg section 3 ----------------
import unicodedata
_SPECIAL = {'\u00df': 'ss', '\u00e6': 'ae', '\u00c6': 'ae', '\u0153': 'oe', '\u0152': 'oe',
            '\u00f0': 'd', '\u00d0': 'd', '\u00fe': 'th', '\u00de': 'th', '\u00f8': 'o', '\u00d8': 'o'}

def normalize_text(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = ''.join(_SPECIAL.get(c, c) for c in s)
    return s.lower()

def tokenize_normalized(s):
    return re.findall(r'[a-z]+', normalize_text(s))

def gutenberg_body(path):
    t = Path(path).read_text(encoding='utf-8')
    t = t.split('*** START', 1)[1].split('\n', 1)[1]
    return t.split('*** END', 1)[0]
