"""Study #4 addendum - pre-scoring integrity check of the first authorized run (prereg v3).

DRAFT ADDENDUM code. new_test_authorized: false.
Builds every control corpus (no scoring) and checks, BEFORE any arm, stratum or control is scored
or interpreted:
  1. generator lengths: every generator (Timm, Cardan/Rugg, the three Markov baselines, Naibbe),
     for every stratum job, returns a non-empty token stream and produces all K = 20 requested
     corpora, each complete with exactly B_s blocks; every natural fixed text returns a non-empty
     stream and at least one corpus with at least one block;
  2. corpus files: every corpus jsonl and every info json written by build_control exists, the
     jsonl re-reads to exactly the in-memory corpus (block ids, paragraph_start flags, tokens),
     and no unexpected file is present in the corpus folder;
  3. Timm / Naibbe output: every Timm corpus carries a 64-hex raw-output SHA-256 and the same seed
     gives the same raw hash on a repeat run; every Naibbe stream is deterministic in its seed on a
     repeat run; all generator tokens are non-empty strings.
Any failure stops the run (the caller exits) before scoring. Toy-tested on hand-built inputs only.
"""
import json, re
from pathlib import Path
import s4_common as S
import s4_layout_chunks as L
import s4_control_corpora as CC

HEX64 = re.compile(r'^[0-9a-f]{64}$')

def corpus_records(corp):
    return [dict(block=bi, paragraph_start=ln['paragraph_start'], tokens=list(ln['tokens']))
            for bi, blk in enumerate(corp) for ln in blk]

def read_jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding='utf-8').splitlines() if l.strip()]

def check_built(built, cdir, repeat=None):
    """built: {(name, stratum): (corpora, info, B_s)}. repeat: optional callable(name, seed) ->
    (stream, info) used to test Timm/Naibbe determinism. Returns dict(ok, failures, checks)."""
    failures = []; checks = []
    cdir = Path(cdir)
    expected = set()
    def fail(msg):
        failures.append(msg)
    for (name, st), (corpora, info, B_s) in sorted(built.items()):
        tag = '%s/%s' % (name, st)
        # ---- 1. lengths
        if name in CC.GENERATORS:
            # generators record stream_len per corpus (per_corpus), not at top level (fix 2026-12-24, see DEVIATIONS_LOG)
            _per = info.get('per_corpus') or []
            if not _per or not all(pc.get('stream_len') for pc in _per):
                fail('%s: empty stream' % tag)
        elif not info.get('stream_len'):
            fail('%s: empty stream' % tag)
        if name in CC.GENERATORS:
            per = info.get('per_corpus', [])
            if len(per) != L.K_GEN:
                fail('%s: %d generator runs, expected %d' % (tag, len(per), L.K_GEN))
            for pc in per:
                if not pc.get('stream_len'):
                    fail('%s seed %s: empty generator stream' % (tag, pc.get('seed')))
                if not pc.get('complete') or pc.get('blocks_available', 0) < B_s:
                    fail('%s seed %s: generator too short (%s blocks available, %d needed)'
                         % (tag, pc.get('seed'), pc.get('blocks_available'), B_s))
            if info.get('K_eff') != L.K_GEN or len(corpora) != L.K_GEN:
                fail('%s: K_eff %s (%d corpora), expected %d' % (tag, info.get('K_eff'), len(corpora), L.K_GEN))
            for ci, corp in enumerate(corpora):
                if len(corp) != B_s:
                    fail('%s corpus %d: %d blocks, expected exactly %d' % (tag, ci, len(corp), B_s))
                for blk in corp:
                    for ln in blk:
                        if not all(isinstance(t, str) and t for t in ln['tokens']):
                            fail('%s corpus %d: empty or non-string token' % (tag, ci)); break
        else:
            if not corpora or sum(len(c) for c in corpora) < 1:
                fail('%s: natural text gave no complete block' % tag)
        checks.append(dict(control=name, stratum=st, stream_len=info.get('stream_len'),
                           K_eff=info.get('K_eff'), corpora=len(corpora),
                           blocks_in_corpora=info.get('blocks_in_corpora'), blocks_per_corpus=B_s))
        # ---- 2. corpus files
        for ci, corp in enumerate(corpora):
            fn = '%s__%s__c%02d.jsonl' % (name, st, ci)
            expected.add(fn)
            fp = cdir / fn
            if not fp.exists():
                fail('%s: corpus file missing %s' % (tag, fn)); continue
            try:
                got = read_jsonl(fp)
            except Exception as e:
                fail('%s: corpus file unreadable %s (%s)' % (tag, fn, e)); continue
            if got != corpus_records(corp):
                fail('%s: corpus file %s differs from the in-memory corpus' % (tag, fn))
        ifn = '%s__%s__info.json' % (name, st)
        expected.add(ifn)
        fp = cdir / ifn
        if not fp.exists():
            fail('%s: info file missing %s' % (tag, ifn))
        else:
            try:
                if json.loads(fp.read_text(encoding='utf-8')) != json.loads(json.dumps(info, ensure_ascii=False)):
                    fail('%s: info file %s differs from the in-memory info' % (tag, ifn))
            except Exception as e:
                fail('%s: info file unreadable %s (%s)' % (tag, ifn, e))
        # ---- 3. Timm / Naibbe output
        if name in ('timm', 'naibbe'):
            for pc in info.get('per_corpus', []):
                if name == 'timm' and not HEX64.match(str(pc.get('raw_output_sha256', ''))):
                    fail('%s seed %s: Timm raw output hash missing or malformed' % (tag, pc.get('seed')))
                if repeat is not None:
                    try:
                        s2, gi2 = repeat(name, pc['seed'])
                    except Exception as e:
                        fail('%s seed %s: repeat generation failed (%s)' % (tag, pc.get('seed'), e)); continue
                    if len(s2) != pc.get('stream_len'):
                        fail('%s seed %s: repeat stream length %d != %d' % (tag, pc.get('seed'), len(s2), pc.get('stream_len')))
                    if name == 'naibbe':
                        try:
                            s3, _ = repeat(name, pc['seed'])
                        except Exception as e:
                            fail('%s seed %s: second Naibbe run failed (%s)' % (tag, pc.get('seed'), e)); s3 = None
                        if s3 is not None and list(s3) != list(s2):
                            fail('%s seed %s: Naibbe output not deterministic in seed' % (tag, pc.get('seed')))
                    if name == 'timm' and gi2.get('raw_output_sha256') != pc.get('raw_output_sha256'):
                        fail('%s seed %s: Timm raw output not reproducible' % (tag, pc.get('seed')))
                    if not s2 or not all(isinstance(t, str) and t for t in s2):
                        fail('%s seed %s: repeat stream empty or has empty tokens' % (tag, pc.get('seed')))
    if cdir.exists():
        extra = sorted(p.name for p in cdir.iterdir() if p.name not in expected)
        if extra:
            fail('unexpected files in corpus folder: %r' % extra[:20])
    else:
        fail('corpus folder missing: %s' % cdir)
    return dict(ok=not failures, failures=failures, checks=checks,
                note='pre-scoring check: generator lengths, corpus files, Timm/Naibbe output; no scoring')
