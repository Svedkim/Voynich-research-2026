"""Study #2 addendum - smoke tests on toy settings and structural checks only.

DRAFT ADDENDUM code. new_test_authorized: false.
NO Study #2 target is computed here: no swap scores, no two-join scores, no passage network,
no h2, no word-length SD, no TTR. Checks are: pinned hashes, determinism for a fixed seed,
different output for a different seed, layout token/line/paragraph counts equal to the template,
layout token counts per line equal to the template, perturbation bookkeeping on toy input.
"""
import json, random, sys, hashlib
from pathlib import Path
import s2_common as C
import s2_comparators_f1 as F1
import s2_cardan_rugg as RG
import s2_markov_baselines as MK
import s2_naibbe_wrapper as NB
import s2_timm_wrapper as TM
import s2_slot_grammar_f3 as F3
import s2_voynich_calibration as V

OUT = Path(__file__).resolve().parent.parent / 'smoke'
results = []

def check(name, cond, detail=''):
    results.append({'test': name, 'pass': bool(cond), 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (f' :: {detail}' if detail else ''))

def digest(recs):
    return hashlib.sha256(json.dumps(recs, sort_keys=True).encode()).hexdigest()

def layout_ok(recs, template):
    flat = [l for b in template['bifolios'] for p in b['pages'] for l in p]
    tl = [l['n_tokens'] for l in flat]
    return len(recs) == len(tl) and all(len(r['tokens']) == n for r, n in zip(recs, tl)) and \
        all(r['bifolio'] == b['bifolio'] for r, b in zip(recs, [b for b in template['bifolios'] for p in b['pages'] for l in p]))

def main():
    OUT.mkdir(exist_ok=True)
    C.check_pins(); check('pinned Step 4A and split hashes match', True)
    expect = {('currierB_primary', 'evaluation'): (6, 568, 4903, 69), ('currierB_primary', 'full'): (13, 1150, 9762, 161),
              ('currierB_strict_holdout', 'evaluation'): (4, 283, 2669, 48), ('currierB_strict_holdout', 'full'): (9, 540, 4763, 92),
              ('currierA_secondary', 'evaluation'): (13, 709, 4821, 108), ('currierA_secondary', 'full'): (27, 1482, 10017, 225)}
    for (pool, sc), (nb, nl, nt, npar) in expect.items():
        st = C.template_stats(C.layout_template(pool, sc))
        check(f'layout template {pool}/{sc} matches prereg counts', (st['bifolios'], st['lines'], st['tokens'], st['paragraphs']) == (nb, nl, nt, npar), str(st))
    try:
        V.calibration_lines('currierB_primary', scope='evaluation'); check('evaluation scope refused for fitting', False)
    except PermissionError:
        check('evaluation scope refused for fitting', True)
    cal = V.calibration_lines('currierB_primary')
    check('calibration loader returns only primary-B calibration bifolios',
          sorted({r['physical_bifolio'] for r in cal}) == ['D-2', 'F-3', 'G-2', 'H-1', 'M-3', 'M-5', 'Q-2'],
          f"{len(cal)} lines")

    streams = {'cremma': F1.cremma_stream()}
    for n in ('forme_of_cury', 'viandier', 'kalevala', 'faust'):
        streams[n] = F1.gutenberg_stream(n)
    for n, s in streams.items():
        check(f'F1 loader {n} emits tokens, alphabet within a-z', len(s) > 0 and set(''.join(s)) <= set('abcdefghijklmnopqrstuvwxyz'),
              f'{len(s)} tokens, alphabet size {len(set("".join(s)))}')
    tmpl = C.layout_template('currierB_primary', 'full')
    for n, s in streams.items():
        recs, info = C.layout_stream(s, tmpl)
        check(f'F1 {n} laid out to primary-B full template', layout_ok(recs, tmpl), json.dumps(info))

    toy = (['dolor', 'sit', 'amet', 'consectetur', 'charta', 'sh', 'eke', 'ille', 'octo', 'kalendas'] * 40)
    a, la = F1.perturb(toy, 20261224); b, lb = F1.perturb(toy, 20261224); c, lc = F1.perturb(toy, 20261225)
    check('CREMMA perturbation deterministic for fixed seed', a == b and la == lb)
    check('CREMMA perturbation differs for different seed', a != c)
    logs = [F1.perturb(toy, 20261224 + k)[1] for k in range(20)]
    check('CREMMA perturbation p_space within [0.10, 0.25]', all(0.10 <= x['p_space'] <= 0.25 for x in logs))
    check('CREMMA perturbation merges/splits balanced (merges - splits in {0, 1}, half rounded up)',
          all(x['merges'] - x['splits_requested'] in (0, 1) for x in logs), f"example {logs[0]}")
    check('variant rule applicability: single e -> ee not offered inside ee', ('ee', 'e') in F1._applicable('ee') and ('e', 'ee') not in F1._applicable('ee'))
    check('variant map has the 12 directed rules of prereg 11.4', len(F1.VARIANT_RULES) == 12)
    p, lp = F1.cremma_perturbed_stream(20261224)
    recs, info = C.layout_stream(p, tmpl)
    check('perturbed CREMMA laid out to primary-B full template', layout_ok(recs, tmpl), json.dumps(lp))

    gens = {
        'rugg_cardan': lambda pool, s: RG.generate_for_pool(pool, s),
        'markov_char2': lambda pool, s: MK.generate_for_pool(pool, 'char2', s),
        'markov_char3': lambda pool, s: MK.generate_for_pool(pool, 'char3', s),
        'markov_word2': lambda pool, s: MK.generate_for_pool(pool, 'word2', s),
        'slot_grammar_f3': lambda pool, s: F3.generate_for_pool(pool, s),
    }
    for pool in ('currierB_primary', 'currierB_strict_holdout', 'currierA_secondary'):
        t = C.layout_template(pool, 'full')
        for g, fn in gens.items():
            r1 = fn(pool, 20261224); r2 = fn(pool, 20261224); r3 = fn(pool, 20261225)
            check(f'{g} {pool}: deterministic for fixed seed', digest(r1) == digest(r2), digest(r1)[:16])
            check(f'{g} {pool}: different seed gives different corpus', digest(r1) != digest(r3))
            check(f'{g} {pool}: layout matches template line by line', layout_ok(r1, t), json.dumps(C.corpus_counts(r1)))
            check(f'{g} {pool}: tokens non-empty strings', all(isinstance(x, str) and x for r in r1 for x in r['tokens']))
    for pool in ('currierB_primary', 'currierA_secondary'):
        t = C.layout_template(pool, 'full')
        r1, i1 = NB.generate_for_pool(pool, 20261224); r2, _ = NB.generate_for_pool(pool, 20261224); r3, _ = NB.generate_for_pool(pool, 20261225)
        check(f'naibbe {pool}: deterministic', digest(r1) == digest(r2), digest(r1)[:16])
        check(f'naibbe {pool}: different seed differs', digest(r1) != digest(r3))
        check(f'naibbe {pool}: layout matches template; no cyclic repeat', layout_ok(r1, t) and i1['cyclic_repeats'] == 0, json.dumps(i1))
        r1, i1 = TM.generate_for_pool(pool, 20261224); r2, i2 = TM.generate_for_pool(pool, 20261224); r3, _ = TM.generate_for_pool(pool, 20261225)
        check(f'timm {pool}: deterministic', digest(r1) == digest(r2) and i1['raw_output_sha256'] == i2['raw_output_sha256'], i1['raw_output_sha256'])
        check(f'timm {pool}: different seed differs', digest(r1) != digest(r3))
        check(f'timm {pool}: layout matches template; no cyclic repeat', layout_ok(r1, t) and i1['cyclic_repeats'] == 0, json.dumps(i1))
    raw, h, _ = TM.run_jar(19, 1200)
    check('timm jar reproduces frozen seed-19 output byte for byte', h == '1e954a17b157e83f04ea21353ba877f70084b828b812fab3944347ac2888dc11', h)

    rawdir = OUT / 'timm_raw_k20'
    man = []
    for k, s in enumerate(C.seeds()):
        raw, h, tmp = TM.run_jar(s)
        rawdir.mkdir(exist_ok=True)
        (rawdir / f'timm_seed{s}_raw.txt').write_text(raw)
        (rawdir / f'timm_seed{s}_conf.properties').write_text((tmp / 'conf.properties').read_text())
        raw2, h2, _ = TM.run_jar(s)
        man.append({'k': k, 'seed': s, 'raw_sha256': h, 'repeat_identical': h == h2,
                    'lines': sum(1 for l in raw.splitlines() if not l.startswith('#')),
                    'tokens': len(TM.token_stream(raw))})
    check('timm K=20 fresh seeds generated, all reproducible on rerun, all distinct',
          all(m['repeat_identical'] for m in man) and len({m['raw_sha256'] for m in man}) == 20,
          f"min tokens {min(m['tokens'] for m in man)}")
    (OUT / 'timm_k20_manifest.json').write_text(json.dumps({'lines_to_create': TM.LINES_TO_CREATE, 'runs': man}, indent=1) + '\n')

    n_fail = sum(1 for r in results if not r['pass'])
    (OUT / 'smoke_results.json').write_text(json.dumps({'note': 'structural smoke tests only; no Study #2 target computed', 'tests': results,
                                                        'passed': len(results) - n_fail, 'failed': n_fail}, indent=1) + '\n')
    print(f'{len(results) - n_fail} passed, {n_fail} failed')
    return n_fail

if __name__ == '__main__':
    sys.exit(1 if main() else 0)
