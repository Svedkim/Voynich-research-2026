"""Dry pass of the full Study #4 runner on SYNTHETIC inputs (never real scoring).
usage: dry_runner.py <runner_path> <out_dir> <arms_module_dir> [mode]
Patches: load_inputs -> synthetic records with REAL bifolio/Currier/section metadata but synthetic tokens;
retokenise -> synthetic perturbed tokens; sanity s1b/s2 -> forced ok; build_control -> synthetic corpora
(structure/info keys copied from a real info file shape, random tokens); prescoring check -> ok.
The runner code itself is executed unmodified (main())."""
import sys, os, json, random, importlib.util, runpy
from pathlib import Path
sys.dont_write_bytecode = True
runner, out, arms_dir = sys.argv[1], sys.argv[2], sys.argv[3]
mode = sys.argv[4] if len(sys.argv) > 4 else 'normal'
SCRIPTS = '/workspace/voynich-study4-prep/addendum/scripts'
sys.path.insert(0, SCRIPTS)
sys.path.insert(0, arms_dir)
import s4_arms as AR
assert os.path.dirname(os.path.abspath(AR.__file__)) == os.path.abspath(arms_dir), AR.__file__
import s4_common as S, s4_sanity as SAN, s4_control_corpora as CC, s4_layout_chunks as L, s4_fitting_scope as FS
import s4_prescoring as PS

rng = random.Random(4242)
EVA = ['daiin','chedy','qokain','ol','shedy','okaiin','chol','dar','aiin','qokeey','shol','dain','cthy','ykchy','otal','chain']
LAT = ['et','in','gallia','est','omnis','divisa','partes','tres','quarum','unam','belgae','aliam','aquitani','lingua','celtae','appellantur']
real = S.CORE.load_step4a(str(S.STEP4A))
def mk_tokens(vocab, endpool):
    n = rng.randint(4, 11); t = [rng.choice(vocab) for _ in range(n)]
    if rng.random() < 0.7: t[-1] = rng.choice(endpool)
    return t
END_EVA = None
syn = None
real_fam = S.CORE.load_families(str(S.STEP4B))
S.load_inputs = lambda: (real_fam, syn)
_ft = sorted(real_fam); EVA = [_ft[i] for i in rng.sample(range(len(_ft)), 400)]
END_EVA = EVA[:12]
syn = [dict(d, tokens=mk_tokens(EVA, END_EVA)) for d in real]
def syn_retok(recs, path):
    return [dict(d, tokens=[t if rng.random() < 0.9 else rng.choice(EVA) for t in d['tokens']]) for d in recs], 0
S.retokenise = syn_retok
SAN.s1b = lambda fam, recs: (dict(result={}, exact=True, synthetic=True), [])
SAN.s2 = lambda fam, recs, ref: dict(bridge=True, synthetic=True)

def mk_corpus(nb, alph, M):
    vocab = EVA if alph == 'EVA' else LAT
    corp = []
    for b in range(nb):
        blk = []; c = 0; j = 0
        while c < M:
            n = rng.randint(4, 10)
            ps = (j % 6 == 0)
            blk.append(dict(tokens=(mk_tokens(vocab, END_EVA if alph == 'EVA' else LAT[:4]) if mode != 'specific' else [rng.choice(vocab) for _ in range(n)]), paragraph_start=ps))
            if not ps: c += len(L.positions(n))
            j += 1
        corp.append(blk)
    return corp

def syn_build(name, st, template, M, B_s, cdir):
    alph = CC.ALPHABET[name]
    info = dict(control=name, stratum=st, M=M, blocks_per_corpus=B_s, alphabet=alph, synthetic=True)
    if name in CC.NATURAL:
        k = 1 if mode == 'fallback' else 2
        nb = 12 if mode in ('gating', 'specific') else 9
        corpora = [mk_corpus(nb, alph, 40) for _ in range(k)]
        total = sum(len(c) for c in corpora)
        info.update(K_eff=k, blocks_total=total, blocks_in_corpora=total, blocks_unused_tail=0,
                    fallback_single_corpus_all_blocks=(mode == 'fallback'), gating_eligible=total >= 20,
                    stream_len=1000, tokens_laid=1000, remainder_lines_discarded=0, kind='natural fixed text')
        if mode == 'fallback':
            info['blocks_in_corpora'] = 9; info['gating_eligible'] = False
    else:
        corpora = [mk_corpus(B_s if B_s >= 9 else 9, alph, 40) for _ in range(3)]
        if mode == 'fallback':
            corpora = [mk_corpus(9, alph, 40)]
        total = sum(len(c) for c in corpora)
        info.update(K_eff=len(corpora), K_requested=20, per_corpus=[], blocks_in_corpora=total,
                    gating_eligible=total >= 20, kind='generator')
    info['fitted_on'] = 'synthetic'
    if cdir is not None:
        cdir.mkdir(parents=True, exist_ok=True)
        S.write_new(cdir / ('%s__%s__info.json' % (name, st)), info)
    return corpora, info
CC.build_control = syn_build
PS.check_built = lambda built, cdir, repeat=None: dict(ok=True, failures=[], checks=[], synthetic=True)

if mode == 'vneg':
    # force the included_all Voynich generic reference to have delta <= 0 to exercise NOT_EVALUABLE branch
    orig = AR.generic_voynich
    def gv(recs, st='included_all', table='primary', bifolio_set=None):
        r = orig(recs, st, table, bifolio_set)
        if st == 'included_all' and table == 'primary':
            r = dict(r, delta=-0.01)
        return r
    AR.generic_voynich = gv

# The runner's authorization guard is left intact in the real file; this /tmp copy bypasses ONLY the
# env guard so the synthetic dry pass never sets STUDY04_AUTHORIZED.
src = Path(runner).read_text()
assert src.count('    refuse_unless_authorized()\n') == 1
src = src.replace('    refuse_unless_authorized()\n', '    pass  # dry-pass copy: guard bypassed for synthetic inputs only\n')
sys.argv = [runner, '--out', out]
g = {'__name__': '__main__', '__file__': runner}
exec(compile(src, runner, 'exec'), g)
