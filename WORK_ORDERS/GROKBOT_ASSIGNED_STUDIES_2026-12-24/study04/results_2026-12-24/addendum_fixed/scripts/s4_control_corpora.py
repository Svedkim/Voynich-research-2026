"""Study #4 addendum - control streams and control-corpus writer (prereg v2 section 11).

DRAFT ADDENDUM code. new_test_authorized: false.
Reuses byte-identical COPIES of Study #2 addendum scripts in ../reused_s2/ (hashes pinned below).
Those copies are imported read-only; the originals in /workspace/voynich-study2-prep/ are untouched.
Importing s2_common runs no scoring; it only provides loaders, normalization and pins.

Controls:
  natural fixed texts (gating): cremma (diplomatic), forme_of_cury, viandier, kalevala,
      faust (trimmed play text), caesar (De bello Gallico I-III)
  message-free generators (gating): timm, cardan_rugg, markov_char2, markov_char3, markov_word2
  cipher (gating, prereg v2): naibbe
Alphabet for the generic family: EVA for timm, cardan_rugg, markov_*, naibbe; LATIN otherwise.

Fitting scope (prereg v2): Cardan/Rugg and Markov fitted on Study #4 fitting bifolios only
(s4_fitting_scope). Timm starts from Voynich line f103v.P.9 (Quire 20, excluded/frozen) and its
vocabulary is largely Voynich-derived: disclosed, labelled 'seed line in frozen Quire 20'.
"""
import importlib.util, json, random, sys
from pathlib import Path
import s4_common as S
import s4_layout_chunks as L
import s4_fitting_scope as FS
import s4_caesar as CAE
import s4_generic_family as G

RS = S.ADD / 'reused_s2'
REUSED_PINS = {
    's2_common.py': '944dc4d6db4caf47a1c7aae4043ceab55ce957e778b53c4ddae8d6d5bd821c15',
    's2_comparators_f1.py': 'dd5ea906f4ae4783da8b9e75ea165e2b52e819696c501f060a72153d84d54a2d',
    's2_timm_wrapper.py': '913f074e85b1b6df2d5470866d0ebf24c4856ff107382b43cc3c4f49b63f7b1b',
    's2_cardan_rugg.py': '377e1bca3f688becedb717baf825775a13f8156f533b31dcf48506726656dec8',
    's2_markov_baselines.py': '8baf1c78484150c54c827e0513e505c74aea8ba6334d008f70d3529b640b96c1',
    's2_naibbe_wrapper.py': 'd5f68aa320be941594383dd44cafad7c5f8b91122656516ac2a3f82712cbccdf',
    's2_voynich_calibration.py': '1fbdbe0ef532396c51849096e63ac11a1b6226182c11e46c316b5dc2de0fd684',
}
FAUST_TRIMMED = Path('/workspace/voynich-study2-prep/addendum/inputs/faust_pg2229_play_text_trimmed.txt')
FAUST_TRIMMED_SHA = 'af91be4628552774f97fa707807c6d1b78c5986c4a4daa9a85ff73f66abcece0'
CREMMA_MAP = Path('/workspace/voynich-study2-prep/addendum/inputs/cremma_diplomatic_mapping_table.json')
CREMMA_MAP_SHA = '2c21dc729bdc08f60b84beaea402bc7415d131d3f316855391563e7ccc5e597c'

NATURAL = ['cremma', 'forme_of_cury', 'viandier', 'kalevala', 'faust', 'caesar']
GENERATORS = ['timm', 'cardan_rugg', 'markov_char2', 'markov_char3', 'markov_word2', 'naibbe']
FITTED = {'cardan_rugg', 'markov_char2', 'markov_char3', 'markov_word2'}
GATING = NATURAL + GENERATORS
TIMM_LINES = 12000   # enough tokens for the largest template budget; output beyond need is unused
ALPHABET = {c: 'LATIN' for c in NATURAL}; ALPHABET.update({c: 'EVA' for c in GENERATORS})

_mods = {}
def s2mod(name):
    if name not in _mods:
        p = RS / (name + '.py')
        if S.sha256(p) != REUSED_PINS[p.name]:
            raise SystemExit('PIN MISMATCH reused %s' % p)
        if str(RS) not in sys.path:
            sys.path.insert(0, str(RS))
        spec = importlib.util.spec_from_file_location(name, p)
        m = importlib.util.module_from_spec(spec); sys.modules[name] = m
        spec.loader.exec_module(m)
        _mods[name] = m
    return _mods[name]

def natural_stream(name):
    F1 = s2mod('s2_comparators_f1')
    if name == 'cremma':
        if S.sha256(CREMMA_MAP) != CREMMA_MAP_SHA:
            raise SystemExit('PIN MISMATCH cremma mapping table')
        return F1.cremma_diplomatic_stream()
    if name in ('forme_of_cury', 'viandier', 'kalevala'):
        return F1.gutenberg_stream(name)
    if name == 'faust':
        C2 = s2mod('s2_common')
        if S.sha256(FAUST_TRIMMED) != FAUST_TRIMMED_SHA:
            raise SystemExit('PIN MISMATCH faust trimmed')
        return C2.tokenize_normalized(FAUST_TRIMMED.read_text(encoding='utf-8'))
    if name == 'caesar':
        return CAE.caesar_stream()
    raise ValueError(name)

def generator_stream(name, seed, n_tokens):
    """Token stream of at least n_tokens tokens (generation order). Cardan/Rugg is generated onto a
    flat scaffold (no line edges) because its own line layout is discarded and re-imposed."""
    if name == 'timm':
        T = s2mod('s2_timm_wrapper')
        raw, h, tmp = T.run_jar(seed, lines_to_create=TIMM_LINES)
        return T.token_stream(raw), dict(raw_output_sha256=h)
    if name == 'naibbe':
        N = s2mod('s2_naibbe_wrapper')
        return list(N.ciphertext_stream(seed)), {}
    lines = FS.fitting_lines()
    if name in ('markov_char2', 'markov_char3', 'markov_word2'):
        M = s2mod('s2_markov_baselines')
        toks = [list(r['tokens']) for r in lines]
        rng = random.Random(seed)
        if name == 'markov_char2':
            out = M.gen_char_tokens(M.fit_char(toks, 2), rng, n_tokens)
        elif name == 'markov_char3':
            out = M.gen_char_tokens(M.fit_char(toks, 3), rng, n_tokens)
        else:
            out = M.gen_word_tokens(M.fit_word(toks), rng, n_tokens)
        return out, dict(fitting_lines=len(lines))
    if name == 'cardan_rugg':
        # Study #4 version of the Study #2 sliding three-hole window: same table, inventories,
        # parameters and refill rule (copied logic from s2_cardan_rugg.generate), but it emits a
        # FLAT token stream with no line-edge slot rules, because Study #4 discards the generator's
        # own lines and imposes the stratum layout afterwards. Documented implementation choice.
        C = s2mod('s2_cardan_rugg')
        rng = random.Random(seed)
        inv = C.inventories(lines)
        prm = C.PARAMS
        rows, off, blank = prm['rows'], prm['offsets'], prm['blank']
        T = C._table(rng, inv, rows, blank)
        r = 0; out = []; blanks = 0
        while len(out) < n_tokens:
            w = [T[0][(r + off[0]) % rows], T[1][(r + off[1]) % rows], T[2][(r + off[2]) % rows]]
            r = (r + 1) % rows
            if r == 0 and rng.random() < prm['refill_after_pass']:
                T = C._table(rng, inv, rows, blank)
            tok = ''.join(w)
            if tok:
                out.append(tok); blanks = 0
            else:
                blanks += 1
                if blanks > 10000:
                    raise RuntimeError('grille produced only blanks')
        return out, dict(fitting_lines=len(lines), cardan='flat stream, no line-edge slot rules (layout imposed afterwards)')
    raise ValueError(name)

def build_control(name, stratum, template, M, B_s, out_dir=None):
    """Build all corpora of one control for one compared stratum. Returns (corpora_lines, info).
    corpora_lines: list of lists of blocks; blocks: list of imposed lines."""
    info = dict(control=name, stratum=stratum, M=M, blocks_per_corpus=B_s, alphabet=ALPHABET[name])
    if name in NATURAL:
        stream = natural_stream(name)
        lines, used = L.lay_stream(stream, template)
        blocks, rem = L.cut_blocks(lines, M)
        corpora, ci = L.fixed_text_corpora(blocks, B_s)
        info.update(ci, stream_len=len(stream), tokens_laid=used, remainder_lines_discarded=rem,
                    kind='natural fixed text')
    else:
        corpora = []; per = []
        # generous token budget: one block needs >= M events, a line of n tokens has <= n-2 events
        # for n >= 4 and the template repeats; budget = 4 * B_s * M * (template tokens / template events) ...
        budget = 6 * B_s * (M + 40) + 2000
        for k in range(L.K_GEN):
            seed = L.BASE_SEED + k
            stream, gi = generator_stream(name, seed, budget)
            lines, used = L.lay_stream(stream, template)
            blocks, rem = L.cut_blocks(lines, M)
            c = L.generator_corpus(blocks, B_s)
            per.append(dict(k=k, seed=seed, stream_len=len(stream), blocks_available=len(blocks),
                            complete=c is not None, **gi))
            if c is not None:
                corpora.append(c)
        total = sum(len(c) for c in corpora)
        info.update(K_eff=len(corpora), K_requested=L.K_GEN, per_corpus=per, blocks_in_corpora=total,
                    gating_eligible=total >= L.MIN_BLOCKS_GATE, kind='generator')
    info['fitted_on'] = ('Study #2 calibration-half included bifolios' if name in FITTED else
                         'n/a' + ('; Timm seed line f103v.P.9 is in Quire 20 (disclosed)' if name == 'timm' else ''))
    if out_dir is not None:
        out_dir = Path(out_dir)
        for ci_, corp in enumerate(corpora):
            recs = [dict(block=bi, paragraph_start=ln['paragraph_start'], tokens=ln['tokens'])
                    for bi, blk in enumerate(corp) for ln in blk]
            S.write_new(out_dir / ('%s__%s__c%02d.jsonl' % (name, stratum, ci_)),
                        ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in recs))
        S.write_new(out_dir / ('%s__%s__info.json' % (name, stratum)), info)
    return corpora, info
