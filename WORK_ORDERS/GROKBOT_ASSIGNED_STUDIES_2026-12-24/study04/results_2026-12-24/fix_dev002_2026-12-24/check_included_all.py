import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich-study4-prep/addendum/scripts')
import s4_common as S, s4_arms as AR, s4_generic_family as G, s4_layout_chunks as L, s4_fitting_scope as FS
# REAL Step 4A metadata, SYNTHETIC tokens (same generator as dry_runner) -> event membership only + synthetic scores
import random
rng = random.Random(4242)
fam = S.CORE.load_families(str(S.STEP4B)); ft = sorted(fam); EVA = [ft[i] for i in rng.sample(range(len(ft)), 400)]
real = S.CORE.load_step4a(str(S.STEP4A))
syn = [dict(d, tokens=[rng.choice(EVA) for _ in range(rng.randint(4, 11))]) for d in real]
CORE = S.CORE
res = {}
for table in ('primary', 'sensitivity'):
    fg = G.GenericFamilies('EVA', table)
    ref = CORE.events(S.included(syn), fg)                      # 'keep all included lines'
    for st in ('included_all', 'L_A', 'L_B', 'B_strict9', 'S_H', 'S_NONH', 'remaining_not_fitting'):
        # recompute what generic_voynich uses, by replicating its selection with explicit expected filters
        recs = S.included(syn)
        exp = {'included_all': lambda d: True, 'L_A': S.ARM_LINE_FILTER['L_A'], 'L_B': S.ARM_LINE_FILTER['L_B'],
               'S_H': S.ARM_LINE_FILTER['S_H'], 'S_NONH': S.ARM_LINE_FILTER['S_NONH']}.get(st)
        if st == 'B_strict9':
            b9 = set(S.strata()['B_strict_9']); exp = lambda d: d['physical_bifolio'] in b9 and d['currier_language'] == 'B'
        if st == 'remaining_not_fitting':
            rem = FS.remaining_bifolios(); recs = [d for d in recs if d['physical_bifolio'] in rem]; exp = lambda d: True
        want = CORE.events(recs, fg, keep=exp)
        got_r = AR.generic_voynich(syn, st, table)
        got = CORE.events(recs, fg, keep=(lambda d: True) if st in ('included_all','remaining_not_fitting') else exp)
        # layout filter agreement (metadata)
        res['%s/%s' % (st, table)] = dict(expected_events=len(want), generic_voynich_eligible_events=got_r['eligible_events'],
                                          match=(len(want) == got_r['eligible_events']))
    res['included_all_equals_all_included/%s' % table] = (len(ref) == res['included_all/%s' % table]['generic_voynich_eligible_events'])
# layout template filter for included_all
import inspect
res['layout_stratum_line_filter_included_all_accepts_all'] = all(L.stratum_line_filter('included_all')(d) for d in real)
print(json.dumps(res, indent=1))
