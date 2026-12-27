"""Study #4 addendum - control layout templates, block cutting and corpora (prereg v2 sections 11.2-11.3).

DRAFT ADDENDUM code. new_test_authorized: false.
Templates use Step 4A metadata only (bifolio, locus type, paragraph_start, token COUNT per line,
line-level Currier and illustration codes). Token spellings are never inspected.

Layout (11.2): the compared stratum's own P0 lines of included bifolios, in Step 4A file order
(= manuscript reading order), each with its token count and its paragraph_start flag.
L_A / L_B templates use the runbook's LINE-level Currier definition (currier_language == 'A'/'B'),
so H-2's unlabelled f65v lines are not in the L_A template. The strict-holdout stratum uses its own
layout (Currier B lines of the 9 strict bifolios).
The template is repeated cyclically as a layout pattern so that the control stream can be laid out
as far as it goes; the TOKEN stream itself is never repeated or wrapped.

Blocks (11.3): imposed paragraph-start lines are dropped (as CAR drops them). A block is a
contiguous run of imposed lines that is closed as soon as it holds at least M eligible events
(generic rule: every event-position token is eligible); block sizes therefore vary slightly above M.
Blocks are disjoint, sequential, never wrap; a trailing remainder with < M events is discarded.

Corpora:
  * fixed natural texts: consecutive disjoint stretches, each of exactly B_s blocks (B_s = bifolio
    count of the compared stratum); K_eff = number of complete stretches. If fewer than B_s blocks
    exist, the single corpus uses all complete blocks (fallback, labelled).
  * generators (incl. Naibbe): K = 20 corpora, seeds 20261224 + k; each corpus is exactly B_s blocks.
"""
import json, math
from collections import Counter
import s4_common as S

FROZEN_M = {'remaining_not_fitting': 220, 'included_all': 225, 'L_A': 171, 'L_B': 312, 'B_strict9': 281, 'S_H': 176, 'S_NONH': 515}
FROZEN_B = {'remaining_not_fitting': 21, 'included_all': 42, 'L_A': 27, 'L_B': 13, 'B_strict9': 9, 'S_H': 32, 'S_NONH': 12}
MIN_BLOCKS_GATE = 20
BASE_SEED = 20261224
K_GEN = 20

def positions(n):
    if n == 0: return []
    return [0] + list(range(1, n - 3)) + ([n - 1] if n >= 2 else [])

def round_half_up(x):
    return int(math.floor(x + 0.5))

def stratum_line_filter(stratum):
    st = S.strata()
    b9 = set(st['B_strict_9'])
    f = {
        'included_all': lambda d: True,
        'L_A': lambda d: d['currier_language'] == 'A',
        'L_B': lambda d: d['currier_language'] == 'B',
        'B_strict9': lambda d: d['physical_bifolio'] in b9 and d['currier_language'] == 'B',
        'S_H': lambda d: d['illustration_code'] == 'H',
        'S_NONH': lambda d: d['illustration_code'] != 'H',
        'remaining_not_fitting': lambda d: True,
    }
    return f[stratum]

def layout_template(recs, stratum, bifolio_set=None):
    """List of lines dict(n, paragraph_start, bifolio) for the stratum."""
    flt = stratum_line_filter(stratum) if stratum in FROZEN_M else (lambda d: True)
    out = []
    for d in recs:
        b = d['physical_bifolio']
        if b in S.EXCLUDED or d['locus_type'] != 'P0' or not flt(d):
            continue
        if bifolio_set is not None and b not in bifolio_set:
            continue
        out.append(dict(n=len(d['tokens']), paragraph_start=bool(d['paragraph_start']), bifolio=b))
    return out

def median_events_per_bifolio(template):
    """Metadata-only: median over bifolios of eligible events (generic rule) on template lines."""
    import statistics
    per = Counter()
    bifs = set()
    for l in template:
        bifs.add(l['bifolio'])
        if not l['paragraph_start']:
            per[l['bifolio']] += len(positions(l['n']))
    vals = [per[b] for b in sorted(bifs) if per[b] > 0]
    return statistics.median(vals), len(vals)

def lay_stream(stream, template, max_tokens=None):
    """Lay tokens onto the cyclically repeated template. Returns imposed lines
    [dict(tokens, paragraph_start)] and tokens used. Stops when the stream is exhausted; a final
    partial line is discarded (no wraparound)."""
    lines = []; i = 0; j = 0; L = len(stream)
    if not template:
        raise ValueError('empty template')
    while i + template[j % len(template)]['n'] <= L:
        t = template[j % len(template)]
        lines.append(dict(tokens=list(stream[i:i + t['n']]), paragraph_start=t['paragraph_start']))
        i += t['n']; j += 1
    return lines, i

def line_events(line):
    """Number of eligible events (generic rule) of an imposed line."""
    if line['paragraph_start']:
        return 0
    return len(positions(len(line['tokens'])))

def cut_blocks(lines, M):
    """Cut blocks: close a block as soon as it holds >= M eligible events. Returns list of blocks
    (each a list of imposed lines) and the discarded remainder line count."""
    blocks = []; cur = []; c = 0
    for ln in lines:
        cur.append(ln); c += line_events(ln)
        if c >= M:
            blocks.append(cur); cur = []; c = 0
    return blocks, len(cur)

def block_events(block, fam_lookup):
    """car_core-style events of one block; block id is filled by the caller."""
    ev = []
    for d in block:
        if d['paragraph_start']:
            continue
        T = d['tokens']; n = len(T)
        if n == 0: continue
        lab = [(0, 0)] + [(i, 1) for i in range(1, n - 3)] + ([(n - 1, 2)] if n >= 2 else [])
        for i, s in lab:
            if T[i] in fam_lookup:
                ev.append([T[i], fam_lookup[T[i]], s])
    return ev

def corpus_events(blocks, fam_lookup):
    ev = []
    for bi, blk in enumerate(blocks):
        for t, f, s in block_events(blk, fam_lookup):
            ev.append(('blk%04d' % bi, t, f, s, (None, None, None)))
    return ev

def fixed_text_corpora(blocks, B_s):
    """Consecutive disjoint stretches of B_s blocks. Returns (list of corpora, info)."""
    n = len(blocks)
    if n >= B_s:
        k = n // B_s
        corpora = [blocks[i * B_s:(i + 1) * B_s] for i in range(k)]
        fallback = False
    else:
        corpora = [blocks] if n else []
        k = len(corpora); fallback = True
    total = sum(len(c) for c in corpora)
    return corpora, dict(K_eff=k, blocks_total=n, blocks_in_corpora=total, blocks_unused_tail=n - total,
                         fallback_single_corpus_all_blocks=fallback,
                         gating_eligible=total >= MIN_BLOCKS_GATE,
                         gate_note=('' if total >= MIN_BLOCKS_GATE else
                                    'fewer than %d complete blocks: NOT_EVALUABLE for gating, descriptive only (fallback)' % MIN_BLOCKS_GATE))

def generator_corpus(blocks, B_s):
    """Exactly B_s blocks; None if the generator produced fewer."""
    if len(blocks) < B_s:
        return None
    return blocks[:B_s]

def upper_median(values):
    """Median; for an even count the UPPER of the two middle values (prereg v2, conservative
    against a Voynich-specific claim)."""
    v = sorted(values)
    if not v:
        return None
    return v[len(v) // 2]
