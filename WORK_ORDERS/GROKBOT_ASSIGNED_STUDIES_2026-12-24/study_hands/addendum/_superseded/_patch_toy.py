p='hands_toy_tests.py'
s=open(p).read()
old="""        # tie construction:"""
new="""        # constructed unique most extreme: observed non-herbal bifolios strongly facing-favouring /
        # turn-favouring, herbal bifolios the opposite
        pb = {}
        for (c, b) in units:
            non = c == nc
            pb[(c, b)] = {'t1': [100, 95 if non else 20, 0, 20 if non else 80, 0],
                          't2_space': [50.0, 40.0 if non else -10.0],
                          't2_turn': [40.0, -30.0 if non else 20.0], 't2_marked': [0.0, 0.0]}
        for measure in ('M1', 'M2'):
            r = HD.exact_permutation(hand, measure, pb, by_bif)
            check('c_permutation_floor', f'{hand} {measure}: constructed unique most extreme -> p = 1/N = {1 / n_assign:.6f}',
                  r['unique_most_extreme'] and abs(r['p_two_sided'] - 1 / n_assign) < 1e-15,
                  {'p': r['p_two_sided'], 'unique': r['unique_most_extreme']})
        # tie construction:"""
assert s.count(old)==1
s=s.replace(old,new,1)
open(p,'w').write(s)
