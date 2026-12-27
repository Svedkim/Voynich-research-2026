"""Validate fixed s4_prescoring.check_built against existing run_2026-12-24b outputs (read-only). No scoring."""
import sys, json, importlib.util, resource, shutil, copy
from pathlib import Path
sys.dont_write_bytecode = True
PREP = Path('/workspace/voynich-study4-prep'); SCR = PREP/'addendum/scripts'
RUN = PREP/'run_2026-12-24b'; CD = RUN/'control_corpora'
sys.path.insert(0, str(SCR))
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m
import s4_common as S, s4_control_corpora as CC, s4_layout_chunks as L, s4_fitting_scope as FS
OLD = load('ps_old', SCR/'_superseded/s4_prescoring.py')
NEW = load('ps_new', SCR/'s4_prescoring.py')

def corpora_from_files(name, st, info):
    out = []
    for ci in range(info['K_eff'] if name in CC.GENERATORS else len(list(CD.glob('%s__%s__c*.jsonl' % (name, st))))):
        recs = OLD.read_jsonl(CD / ('%s__%s__c%02d.jsonl' % (name, st, ci)))
        blocks = {}
        for r in recs:
            blocks.setdefault(r['block'], []).append(dict(paragraph_start=r['paragraph_start'], tokens=r['tokens']))
        out.append([blocks[b] for b in sorted(blocks)])
    return out

built = {}
for f in sorted(CD.glob('*__info.json')):
    info = json.loads(f.read_text(encoding='utf-8'))
    name, st = info['control'], info['stratum']
    built[(name, st)] = (corpora_from_files(name, st, info), info, info['blocks_per_corpus'])
print('controls loaded from run_2026-12-24b:', len(built), '| corpora files:', sum(len(v[0]) for v in built.values()))

# repeat callable exactly as the runner builds it
zl = S.load_inputs()[1]
rem = FS.remaining_bifolios()
jobs = [(st, L.layout_template(zl, st), L.FROZEN_M[st], L.FROZEN_B[st]) for st in ('included_all','L_A','L_B','B_strict9','S_H','S_NONH')]
jobs.append(('remaining_not_fitting', None, L.FROZEN_M['remaining_not_fitting'], L.FROZEN_B['remaining_not_fitting']))
budgets = {st: 6*B*(M+40)+2000 for st, _, M, B in jobs}
big = max(budgets.values())
for (n, st), (_, _, B) in built.items():
    assert B == dict((j[0], j[3]) for j in jobs)[st]
repeat = lambda n, seed: CC.generator_stream(n, seed, big)

orig = json.loads((RUN/'prescoring_check.json').read_text())
res_old = OLD.check_built(built, CD, repeat=repeat)
res_new = NEW.check_built(built, CD, repeat=repeat)
print('\n[A] OLD check on reconstructed built: ok=%s failures=%d' % (res_old['ok'], len(res_old['failures'])))
print('    identical to recorded prescoring_check.json (failures, checks, ok):', res_old['failures']==orig['failures'] and res_old['checks']==orig['checks'] and res_old['ok']==orig['ok'])
print('\n[B] NEW (fixed) check on same built: ok=%s failures=%d' % (res_new['ok'], len(res_new['failures'])))
for f in res_new['failures']: print('    ', f)
print('    checks list identical old vs new:', res_old['checks']==res_new['checks'], '| n checks:', len(res_new['checks']))
print('    old failures minus new failures =', len(set(res_old['failures'])-set(res_new['failures'])), '; new failures not in old =', sorted(set(res_new['failures'])-set(res_old['failures'])))
print('    old failures all "empty stream":', all(f.endswith(': empty stream') for f in res_old['failures']))
# generator per-corpus stream_len summary
for (n, st), (_, info, _) in sorted(built.items()):
    if n in CC.GENERATORS:
        sl = [p['stream_len'] for p in info['per_corpus']]
        print('    %-28s %-22s per_corpus=%d min stream_len=%d all complete=%s' % (n, st, len(sl), min(sl), all(p['complete'] for p in info['per_corpus'])))

# ---------- negative cases on temp copies in /tmp ----------
TMP = Path('/tmp/s4fix/neg'); shutil.rmtree(TMP, ignore_errors=True)
def case(label, mutate):
    d = TMP/label; shutil.copytree(CD, d)
    b = copy.deepcopy(built); mutate(b, d)
    ro = OLD.check_built(b, d, repeat=None); rn = NEW.check_built(b, d, repeat=None)
    print('\n[NEG] %s\n    old: ok=%s failures=%r\n    new: ok=%s failures=%r' % (label, ro['ok'], ro['failures'], rn['ok'], rn['failures']))
    return rn
def set_all_zero(b, d):
    c, info, B = b[('timm','L_A')]; info['per_corpus'] = [dict(p, stream_len=0) for p in info['per_corpus']]
    (d/'timm__L_A__info.json').write_text(json.dumps(info, ensure_ascii=False))
def set_one_zero(b, d):
    c, info, B = b[('naibbe','S_H')]; info['per_corpus'][7]['stream_len'] = 0
    (d/'timm__L_A__info.json')  # noop
    (d/'naibbe__S_H__info.json').write_text(json.dumps(info, ensure_ascii=False))
def drop_per(b, d):
    c, info, B = b[('markov_char3','remaining_not_fitting')]; info['per_corpus'] = []
    (d/'markov_char3__remaining_not_fitting__info.json').write_text(json.dumps(info, ensure_ascii=False))
def nat_zero(b, d):
    c, info, B = b[('caesar','L_B')]; info['stream_len'] = 0
    (d/'caesar__L_B__info.json').write_text(json.dumps(info, ensure_ascii=False))
def del_per_key(b, d):
    c, info, B = b[('cardan_rugg','remaining_not_fitting')]
    for p in info['per_corpus']: p.pop('stream_len')
    (d/'cardan_rugg__remaining_not_fitting__info.json').write_text(json.dumps(info, ensure_ascii=False))
case('generator_timm_L_A_all_per_corpus_stream_len_0', set_all_zero)
case('generator_naibbe_S_H_one_per_corpus_stream_len_0', set_one_zero)
case('generator_markov_char3_per_corpus_empty_list', drop_per)
case('generator_cardan_rugg_per_corpus_stream_len_missing', del_per_key)
case('natural_caesar_L_B_top_level_stream_len_0', nat_zero)
print('\nmax RSS MB: %.0f' % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
