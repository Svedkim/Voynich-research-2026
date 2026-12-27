"""Study #2 Target 2 - two-join boundary test (ordinary spaces, same-paragraph line turns,
drawing-marker joins reported only).

Source formula: BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/boundaries.py
(SHA-256 31497df29b5ca36d146045226b8cbe85923e599734165d3a1d6a6728299aaec9) and Boundaries.md;
prereg section 7.2.

* Ordinary joins: within-line joins without a Step 4A drawing marker. Marked joins: within-line
  joins at a drawing marker (reported, not in the band). Turns: last token of a line and first token
  of the next retained line on the same page, same paragraph, consecutive locus numbers
  (record field 'turn_ok'; loci that skip a locus excluded).
* Pairs: two joins of the same kind from the same paragraph on the same page, on disjoint lines.
  Within-line joins occupy their own line; a turn occupies its closing and opening line. The
  published disjointness test is 'right line of the earlier join < left line of the later join'
  (boundaries.py: x,y = x[K[x] < I[y]], y[K[x] < I[y]] with joins in reading order).
* Training table: final-to-initial character-pair counts at ordinary within-line spaces, +1 per cell.
  'calibration' (Study #2): ordinary spaces of the calibration arm of the same pool.
  'published_leave_one_sheet_out': all ordinary spaces except those of the scored sheet.
* P = count(a,b) * count(c,d); Q = count(a,d) * count(c,b); win / loss / half for tie.
* Weight of a pair = 1/partners(first join) + 1/partners(second join); the sum of weights equals the
  number of eligible joins. score = 50 + 50 * (weighted wins - weighted losses) / sum(weights).

Single-token lines: the published test uses all 3,986 Step 4A lines; Study #2 drops single-token
lines (prereg section 4). Dropped lines are simply absent from 'records'; turn_ok is computed on
raw locus consecutiveness by the loader.
"""
from collections import Counter, defaultdict


def _joins(records):
    """Return dict kind -> list of joins. A join: dict(page, bifolio, paragraph, left_line,
    right_line, a, b) where a = final char of ending token, b = initial char of beginning token."""
    J = {'space': [], 'marked': [], 'turn': []}
    recs = sorted(records, key=lambda r: r['order'])
    for idx, r in enumerate(recs):
        t = r['tokens']; marked = set(r.get('marked') or [])
        for j in range(1, len(t)):
            kind = 'marked' if j in marked else 'space'
            J[kind].append({'page': r['page'], 'bifolio': r['bifolio'], 'paragraph': r['paragraph'],
                            'left_line': idx, 'right_line': idx, 'a': t[j - 1][-1], 'b': t[j][0],
                            'line_order': idx})
    for idx in range(1, len(recs)):
        prev, r = recs[idx - 1], recs[idx]
        if r.get('turn_ok') and prev['page'] == r['page'] and prev['paragraph'] == r['paragraph'] \
                and prev['tokens'] and r['tokens']:
            J['turn'].append({'page': r['page'], 'bifolio': r['bifolio'], 'paragraph': r['paragraph'],
                              'left_line': idx - 1, 'right_line': idx,
                              'a': prev['tokens'][-1][-1], 'b': r['tokens'][0][0]})
    return J


def training_counts(records):
    c = Counter()
    for j in _joins(records)['space']:
        c[(j['a'], j['b'])] += 1
    return c


def _sgn(M, a, b, c, d):
    P = (M.get((a, b), 0) + 1) * (M.get((c, d), 0) + 1)
    Q = (M.get((a, d), 0) + 1) * (M.get((c, b), 0) + 1)
    return (P > Q) - (P < Q)


def _score_kind(joins, table_for):
    """joins of one kind; table_for(join) -> training Counter. Returns per-bifolio stats."""
    by_page = defaultdict(list)
    for k, j in enumerate(joins):
        by_page[j['page']].append(j)
    per_bif = defaultdict(lambda: {'eligible': 0, 'choices': 0, 'wsum': 0.0, 'signed': 0.0,
                                   'tie_w': 0.0})
    for page, E in by_page.items():
        E = sorted(E, key=lambda j: (j['left_line'], j['right_line']))
        pairs = []
        for x in range(len(E)):
            for y in range(x + 1, len(E)):
                if E[x]['paragraph'] != E[y]['paragraph']:
                    continue
                if not E[x]['right_line'] < E[y]['left_line']:
                    continue
                pairs.append((x, y))
        if not pairs:
            continue
        partner = Counter()
        for x, y in pairs:
            partner[x] += 1; partner[y] += 1
        bif = E[0]['bifolio']
        st = per_bif[bif]
        st['eligible'] += len(partner)
        st['choices'] += len(pairs)
        for x, y in pairs:
            u, v = E[x], E[y]
            M = table_for(u)
            s = _sgn(M, u['a'], u['b'], v['a'], v['b'])
            W = 1.0 / partner[x] + 1.0 / partner[y]
            st['wsum'] += W
            st['signed'] += s * W
            if s == 0:
                st['tie_w'] += W
    return per_bif


def _pct(st):
    return 50.0 + 50.0 * st['signed'] / st['wsum'] if st['wsum'] else None


def score_target2(records, training_records=None, training='calibration'):
    J = _joins(records)
    if training == 'calibration':
        if training_records is None:
            raise ValueError('calibration training requires training_records')
        M = training_counts(training_records)
        table_for = lambda j: M
    elif training == 'published_leave_one_sheet_out':
        allc = training_counts(records)
        by_sheet = defaultdict(Counter)
        for j in J['space']:
            by_sheet[j['bifolio']][(j['a'], j['b'])] += 1
        cache = {}
        def table_for(j):
            s = j['bifolio']
            if s not in cache:
                cache[s] = allc - by_sheet[s]
            return cache[s]
    else:
        raise ValueError(training)
    out = {'training': training, 'kinds': {}, '_clusters': {}}
    for kind in ('space', 'turn', 'marked'):
        per_bif = _score_kind(J[kind], table_for)
        tot = {'eligible': 0, 'choices': 0, 'wsum': 0.0, 'signed': 0.0, 'tie_w': 0.0}
        for st in per_bif.values():
            for k in tot:
                tot[k] += st[k]
        out['kinds'][kind] = {'available_joins': len(J[kind]), 'eligible_joins': tot['eligible'],
                              'choices': tot['choices'], 'score_pct': _pct(tot),
                              'ties_pct': (100.0 * tot['tie_w'] / tot['wsum']) if tot['wsum'] else None,
                              'per_bifolio': {b: dict(st, score_pct=_pct(st))
                                              for b, st in sorted(per_bif.items())}}
        out['_clusters'][kind] = {b: [st['wsum'], st['signed']] for b, st in per_bif.items()}
    o = out['kinds']['space']['score_pct']; t = out['kinds']['turn']['score_pct']
    out['ordinary_minus_turn_pp'] = (o - t) if (o is not None and t is not None) else None
    return out


def t2_from_counts(c):
    w, s = c
    return 50.0 + 50.0 * s / w if w else None


def band_t2(Oc, Tc, Ov, Tv):
    Dc, Dv = Oc - Tc, Ov - Tv
    c = {'abs_ordinary_diff_pp': abs(Oc - Ov), 'abs_turn_diff_pp': abs(Tc - Tv),
         'drop_pp': Dc, 'abs_drop_diff_pp': abs(Dc - Dv)}
    c['clause1_ordinary_within_3pp'] = c['abs_ordinary_diff_pp'] <= 3.0 + 1e-12
    c['clause2_turn_within_3pp'] = c['abs_turn_diff_pp'] <= 3.0 + 1e-12
    c['clause3_drop_at_least_6pp'] = Dc >= 6.0 - 1e-12
    c['clause4_drop_within_3pp_of_voynich'] = c['abs_drop_diff_pp'] <= 3.0 + 1e-12
    c['pass'] = all(v for k, v in c.items() if k.startswith('clause'))
    return c
