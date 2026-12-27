"""Study #2 addendum - F3 positional slot-grammar wrapper around the pinned Step 4D script.

DRAFT ADDENDUM code. new_test_authorized: false. Computes NO Study #2 target.

Prereg 11.1 pins F3 ('4-6 slot positional grammar with line-level state reset') to
/workspace/voynich_cal4/controls_data/reproduce_voynich_step4d_v0.9.py. The pinned script is not
modified. Fitting uses CALIBRATION bifolios of the pool only.

Kim-approved amendment 1 (24 December 2026, 18:42 Oslo, message t3538u): PRIMARY F3 candidate =
Tournament.generate('dependent_slot'); 'independent_slot' is available as an alternative;
'boundary_kernel' (the 'step4d_kernel' of cal3/generators.py, the addendum v1 choice) is kept only
as a labelled BOUNDARY-AWARE CONTROL.

Scaffold built from the stratum layout (default scope C.DEFAULT_SCOPE = 'full', Kim-approved
amendment 3): one scaffold line per template line, token slots = template token count (scaffold
slot contents are placeholders and are overwritten). rz_group: each scaffold line keeps the
rz_group of the template line it copies (Step 4A metadata: 'A', 'B' or 'C-other'); it is no longer
forced to 'B'/'A' per pool. paragraph_start / paragraph_last from the template. Each imposed
bifolio is one scaffold page, so page-level state resets at bifolio boundaries; paragraph state
resets at paragraph starts.
Disclosure: Step 4D slot models use 12 slots (SLOT_ITEMS has 12 positions), whereas prereg 11.1
describes F3 as a '4-6 slot positional grammar'. Step 4D constants were designed manuscript-wide,
including Q20.
Seeds 20261224 + k (numpy default_rng inside the pinned script).
"""
import importlib.util, sys
from pathlib import Path
import s2_common as C
import s2_voynich_calibration as V

SCRIPT = Path('/workspace/voynich_cal4/controls_data/reproduce_voynich_step4d_v0.9.py')
SCRIPT_SHA = 'cd0c72b88e9f2bc89f598e99833762576a2133c9ca5ac87d58d2a400b8d68876'
MODEL = 'dependent_slot'                       # primary (Kim-approved amendment 1)
MODELS = {'dependent_slot': 'primary', 'independent_slot': 'alternative',
          'boundary_kernel': 'boundary-aware control (labelled)'}
_MOD = None

def load_module():
    global _MOD
    if _MOD is None:
        if C.sha256(SCRIPT) != SCRIPT_SHA:
            raise SystemExit('PIN MISMATCH step4d script')
        spec = importlib.util.spec_from_file_location('step4d_pinned', SCRIPT)
        m = importlib.util.module_from_spec(spec); sys.modules['step4d_pinned'] = m
        spec.loader.exec_module(m)
        _MOD = m
    return _MOD

def scaffold(template):
    lines = []
    for b in template['bifolios']:
        idx = 0
        pages = b['pages']
        flat = [(pi, li, l) for pi, p in enumerate(pages) for li, l in enumerate(p)]
        for j, (pi, li, l) in enumerate(flat):
            idx += 1
            nxt = flat[j + 1][2] if j + 1 < len(flat) else None
            last = (nxt is None) or (nxt['paragraph'] != l['paragraph']) or (nxt['page'] != l['page'])
            lines.append({'page_id': b['bifolio'], 'line_index_on_page': idx,
                          'paragraph_index': l['paragraph'], 'paragraph_start': l['line_in_paragraph'] == 0,
                          'paragraph_last': last, 'rz_group': l.get('rz_group'),
                          'tokens': ['x'] * l['n_tokens'],
                          '_meta': (b['bifolio'], b['arm'], l)})
    return lines

def generate_for_pool(pool, seed, scope=C.DEFAULT_SCOPE, model=MODEL):
    if model not in MODELS:
        raise ValueError(model)
    m = load_module()
    train = V.calibration_lines(pool)
    train = sorted(train, key=lambda x: (x['page_id'], x['line_index_on_page']))
    template = C.layout_template(pool, scope)
    scaf = scaffold(template)
    t = m.Tournament(train, seed=seed)
    # generate on the scaffold but with models fitted on calibration lines: fit first, then swap lines
    t.lines = [{k: v for k, v in s.items() if k != '_meta'} for s in scaf]
    gen = t.generate(model)
    by_key = {(g['page_id'], g['line_index_on_page']): g['tokens'] for g in gen}
    recs = []
    for s in scaf:
        b, arm, l = s['_meta']
        toks = by_key[(s['page_id'], s['line_index_on_page'])]
        recs.append({'bifolio': b, 'arm': arm, 'page': l['page'], 'paragraph': l['paragraph'],
                     'line_in_paragraph': l['line_in_paragraph'], 'turn_ok': l['turn_ok'], 'tokens': list(toks),
                     'rz_group': s['rz_group'], 'f3_model': model, 'f3_role': MODELS[model]})
    return recs

def table_sizes(pool):
    """Disclosure of fitted table sizes (calibration bifolios only). Counts entries; no score."""
    m = load_module()
    train = V.calibration_lines(pool)
    t = m.Tournament(sorted(train, key=lambda x: (x['page_id'], x['line_index_on_page'])), seed=C.BASE_SEED)
    out = {'global_vocabulary': len(t.global_counts), 'slot_model_keys': len(t.slot_models)}
    n = 0
    for key, (ur, indep, chains) in t.slot_models.items():
        n += sum(len(v) for v, _ in indep) + sum(len(vals) for tab in chains for vals, _ in tab.values())
    out['slot_model_probability_entries'] = n
    out['n_slots'] = len(m.SLOT_ITEMS) if hasattr(m, 'SLOT_ITEMS') else None
    out['boundary_counts_entries'] = sum(len(v) for v in t.boundary_counts.values())
    out['bigram_entries'] = sum(len(v) for v in t.bigram.values())
    return out
