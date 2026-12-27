"""Study #4 addendum - shared constants, pinned inputs, exclusions, strata, loaders, retokenisation.

DRAFT ADDENDUM code. new_test_authorized: false.
This module computes NO Study #4 statistic. It only checks hashes, loads the pinned inputs,
applies the frozen whole-bifolio exclusions and the Study #2 strata, and substitutes
alternative-transcription tokens exactly as the runbook driver car_robust.py does.
"""
import hashlib, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADD = HERE.parent
sys.path.insert(0, str(HERE))
import car_core as CORE                      # byte-identical copy of the runbook car_core.py
from ivtff_parse import parse                # byte-identical copy of the runbook ivtff_parse.py

STEP4A = Path('/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl')
STEP4B = Path('/workspace/car_verify/h/INPUTS/voynich_step4b_token_types_v0.7(1).csv')
IVTFF = Path('/workspace/voynich-study4-prep/sources/runbook_src')
SPLIT = Path('/workspace/voynich-study2-prep/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json')
PREREG = Path('/workspace/voynich-study4-prep/STUDY_04_PREREGISTRATION_v3_2026-12-24.md')   # final prereg v3
PREREG_V2 = Path('/workspace/voynich-study4-prep/_superseded/STUDY_04_PREREGISTRATION_v2_2026-12-24.md')   # superseded
PREREG_V1 = Path('/workspace/voynich-study4-prep/_superseded/STUDY_04_PREREGISTRATION_2026-12-24.md')   # superseded

PINS = {
    STEP4A: '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b',
    STEP4B: 'd36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a',
    IVTFF / 'ZL3b-n.txt': 'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc',
    IVTFF / 'IT2a-n.txt': '7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5',
    IVTFF / 'RF1b-e.txt': 'e7d3238e35743e06c63367a933909ec37b1e2de7ada3a1b449447eafa1918782',
    HERE / 'car_core.py': 'db7a489ab304d6074ef4df9a214af4fde0c29d3fe3542e3a8f230c3f71bdd01d',
    HERE / 'ivtff_parse.py': '12ca460527b3255b7b5b643198038d674abb64d08fd73b38b6304c892e3a5f4c',
    SPLIT: '7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4',
    PREREG: '08438f291f3a83c01a4d3e5c365ceca22de2ce977cdc24d6ce2aefe4eba134b8',
    PREREG_V2: 'c679c5ac9d0b44251bef9050fd57b4f75aba99bb6616074f5a58c944b45ca3c9',
    PREREG_V1: '80360085e9c2b4038520d451911329ce040ecf10029fdd141e9fd334fa99e7ad',
}

# Frozen parent result (published 14 Oct 2026) and runbook constants.
KNOWN = dict(N=18983, B=50, delta=0.014475086367733125, LB=0.008430004866682158)
DELTA_REF = 0.014475086367733125
ATTEN_BAR = 0.5 * DELTA_REF                   # = 0.0072375431838665625 (runbook frozen value)
SEED = 20260813
N_BOOT = 10000
MIN_B = 8
FWER = 0.05
FAMILY = ['T_IT', 'T_RF', 'L_A', 'L_B', 'S_H', 'S_NONH']

EXCLUDED = frozenset({'T-1', 'T-2', 'T-3', 'T-4', 'T-5', 'T-6', 'M-1', 'A-1'})

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def pin_report(extra=None):
    """Hash every pinned input. Returns (got, ok, bad); never raises on mismatch."""
    pins = dict(PINS); pins.update(extra or {})
    bad = []; got = {}
    for p, want in pins.items():
        try:
            g = sha256(p)
        except OSError as e:
            g = 'UNREADABLE: %s' % e
        got[str(p)] = g
        if want is None or g != want:
            bad.append((str(p), g, want))
    return got, (not bad), bad

def check_pins(extra=None):
    got, ok, bad = pin_report(extra)
    if not ok:
        raise SystemExit('STOP: pin mismatch %r' % bad)
    return got

def load_inputs():
    check_pins()
    fam = CORE.load_families(str(STEP4B))
    recs = CORE.load_step4a(str(STEP4A))
    return fam, recs

def locus_key(d):
    return d['locus_id'].split(',')[0]

def retokenise(recs, path):
    """Exactly car_robust.retokenise: tokens of the same locus from the IVTFF file; missing loci dropped."""
    P = {x['locus']: x['tokens'] for x in parse(str(path))}
    out = [dict(d, tokens=P[locus_key(d)]) for d in recs if locus_key(d) in P]
    return out, len(recs) - len(out)

def load_split():
    check_pins()
    return json.loads(SPLIT.read_text())

def strata():
    """Bifolio sets. Included = all Step 4A bifolios minus the 8 excluded. Currier pools from the split file."""
    sp = load_split()
    s = sp['splits']
    B13 = set(s['currierB_primary_with_nonfocal_quireM']['pool_counts']['bifolios'])
    B9 = set(s['currierB_strict_holdout_sensitivity_without_quireM']['pool_counts']['bifolios'])
    QM = set(s['nonfocal_quireM_only']['pool_counts']['bifolios'])
    A27 = set(s['currierA_secondary']['pool_counts']['bifolios'])
    return dict(B_primary_13=sorted(B13), B_strict_9=sorted(B9), quireM_4=sorted(QM), A_pool_27=sorted(A27),
                unlabelled=['I-1', 'J-1'])

def included(recs):
    return [d for d in recs if d['physical_bifolio'] not in EXCLUDED]

ARM_LINE_FILTER = {
    'REF_INCL': lambda d: True,
    'T_IT': lambda d: True,
    'T_RF': lambda d: True,
    'L_A': lambda d: d['currier_language'] == 'A',
    'L_B': lambda d: d['currier_language'] == 'B',
    'S_H': lambda d: d['illustration_code'] == 'H',
    'S_NONH': lambda d: d['illustration_code'] != 'H',
}

def sensitivity_filters():
    st = strata()
    b9 = set(st['B_strict_9']); qm = set(st['quireM_4']); un = set(st['unlabelled'])
    return {
        'L_B_strict9': lambda d: d['currier_language'] == 'B' and d['physical_bifolio'] in b9,
        'QUIRE_M_only': lambda d: d['physical_bifolio'] in qm,
        'UNLABELLED_I1_J1': lambda d: d['physical_bifolio'] in un,
    }

def write_new(path, obj):
    """New files only (prereg section 12)."""
    path = Path(path)
    if path.exists():
        raise SystemExit('REFUSE: %s exists (never overwrite)' % path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'x', encoding='utf-8') as f:
        if isinstance(obj, str):
            f.write(obj)
        else:
            json.dump(obj, f, indent=1, ensure_ascii=False, sort_keys=False)
    return sha256(path)
