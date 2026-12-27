#!/usr/bin/env python3
"""Study #2 addendum v3 - comparator corpus writer (Phase B input corpora).

DRAFT ADDENDUM code. new_test_authorized: false.
Computes NO Study #2 target: it only generates comparator corpora and writes them in the
addendum corpus format that s2_run_study02.py --phase B reads:
  <out>/<family_label>/<pool>/<k>.jsonl      k = 0..K_eff-1
  <out>/<family_label>/kind.txt              locked Target 4 classification
  <out>/corpus_manifest.json                 seeds, K_eff, per-file SHA-256, generator info

Family labels are exactly the keys of s2_target4_entropy.FAMILY_TEXT_KIND.
Layout: every family is generated on the pool's FULL layout (scope 'full', Kim amendment 3), so
the imposed calibration part exists for the Target 1/2 tables and the section 5.5 full-pool
descriptive scoring of zero-shot families is possible from the same files.
K: stochastic generators (Naibbe, Timm, Cardan/Rugg, F3, Markov x3) -> K = 20, seed 20261224 + k.
   fixed prose (CREMMA diplomatic, CREMMA a-z stripped, Cury, Viandier, Kalevala, Faust) ->
   disjoint chunks, K_eff = floor(len / need).
   perturbed CREMMA -> K = 20 perturbation seeds 20261224 + k; corpus k = disjoint chunk k of the
   stream perturbed with seed 20261224 + k (s2_comparators_f1.prose_corpus). If k >= K_eff of that
   perturbed stream the corpus does not exist and is logged as unavailable.
Never overwrites: refuses if <out> already exists.
"""
import sys
sys.dont_write_bytecode = True
import argparse, json, hashlib, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_common as C
import s2_comparators_f1 as F1
import s2_cardan_rugg as RG
import s2_markov_baselines as MK
import s2_naibbe_wrapper as NB
import s2_timm_wrapper as TM
import s2_slot_grammar_f3 as F3
import s2_target4_entropy as T4

POOLS = ('currierB_primary', 'currierB_strict_holdout', 'currierA_secondary')
ZERO_SHOT = ('cremma_diplomatic', 'cremma_perturbed', 'cremma_stripped_az', 'forme_of_cury',
             'viandier', 'kalevala', 'faust', 'naibbe')
FITTED = ('timm', 'cardan_rugg', 'slot_grammar_f3', 'markov_char2', 'markov_char3', 'markov_word2')
FAMILIES = ZERO_SHOT + FITTED
assert set(FAMILIES) == set(T4.FAMILY_TEXT_KIND), 'family labels must match the locked T4 classification'

PROSE = {'cremma_diplomatic': ('cremma', 'diplomatic', False),
         'cremma_stripped_az': ('cremma', 'stripped', False),
         'forme_of_cury': ('forme_of_cury', None, False),
         'viandier': ('viandier', None, False),
         'kalevala': ('kalevala', None, False),
         'faust': ('faust', None, False)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def gen(fam, pool, k, timm_raw_dir=None):
    """Return (recs or None, info)."""
    seed = C.BASE_SEED + k
    if fam in PROSE:
        name, variant, _ = PROSE[fam]
        kw = {'cremma_variant': variant} if variant else {}
        recs, info = F1.prose_corpus(name, pool, k, scope='full', **kw)
        return recs, info
    if fam == 'cremma_perturbed':
        recs, info = F1.prose_corpus('cremma', pool, k, scope='full', perturb_cremma=True,
                                     cremma_variant='diplomatic')
        info['seed'] = seed
        return recs, info
    if fam == 'naibbe':
        recs, info = NB.generate_for_pool(pool, seed, scope='full')
    elif fam == 'timm':
        recs, info = TM.generate_for_pool(pool, seed, scope='full', keep_raw_dir=timm_raw_dir)
    elif fam == 'cardan_rugg':
        recs = RG.generate_for_pool(pool, seed, scope='full'); info = {}
    elif fam == 'slot_grammar_f3':
        recs = F3.generate_for_pool(pool, seed, scope='full'); info = {'f3_model': F3.MODEL}
    elif fam.startswith('markov_'):
        recs = MK.generate_for_pool(pool, fam.split('_', 1)[1], seed, scope='full'); info = {}
    else:
        raise ValueError(fam)
    info = dict(info or {}); info['seed'] = seed
    return recs, info


def k_candidates(fam):
    if fam in PROSE:
        return range(0, 10_000)          # stop at first unavailable chunk
    return range(C.K)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--families', default=','.join(FAMILIES))
    ap.add_argument('--pools', default=','.join(POOLS))
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f'{out} exists; corpora are written to a new directory only')
    fams = [f for f in a.families.split(',') if f]
    pools = [p for p in a.pools.split(',') if p]
    for f in fams:
        T4.family_text_kind(f)
    for p in pools:
        if p not in POOLS:
            raise SystemExit(f'unknown pool {p}')
    C.check_pins()
    out.mkdir(parents=True)
    man = {'note': 'comparator corpora only; no Study #2 target computed', 'scope': 'full',
           'families': {}}
    for fam in fams:
        fd = out / fam
        fd.mkdir()
        kind = T4.family_text_kind(fam)
        (fd / 'kind.txt').write_text(kind + '\n')
        man['families'][fam] = {'text_kind': kind, 'zero_shot': fam in ZERO_SHOT, 'pools': {}}
        for pool in pools:
            t0 = time.time()
            files, unavailable = [], []
            for k in k_candidates(fam):
                recs, info = gen(fam, pool, k, timm_raw_dir=(fd / 'timm_raw' / pool) if fam == 'timm' else None)
                if recs is None:
                    unavailable.append({'k': k, 'info': info})
                    if fam in PROSE:
                        break
                    continue
                path = fd / pool / f'{k}.jsonl'
                h = C.write_corpus(path, recs)
                files.append({'k': k, 'path': str(path.relative_to(out)), 'sha256': h,
                              'counts': C.corpus_counts(recs), 'info': info})
                print(fam, pool, k, 'written', flush=True)
            man['families'][fam]['pools'][pool] = {'K_eff': len(files), 'files': files,
                                                   'unavailable': unavailable,
                                                   'seconds': round(time.time() - t0, 1)}
    (out / 'corpus_manifest.json').write_text(json.dumps(man, indent=1, ensure_ascii=False, default=str) + '\n')
    print('manifest written', out / 'corpus_manifest.json')


if __name__ == '__main__':
    main()
