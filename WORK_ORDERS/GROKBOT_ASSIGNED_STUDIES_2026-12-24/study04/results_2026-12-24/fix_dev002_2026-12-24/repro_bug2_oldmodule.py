import sys, traceback
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich-study4-prep/addendum/scripts')
sys.path.insert(0, '/tmp/s4_dev002/oldarms')   # pre-fix copy of s4_arms.py (sha256 28d8bbcc...3a66)
import s4_common as S
sys.path.insert(0, '/tmp/s4_dev002/oldarms')   # s4_common puts the scripts dir first; re-prioritise the pre-fix copy
import s4_arms as AR
print('loaded', AR.__file__)
# hand-built toy records only; no real Voynich data loaded, nothing real scored
def rec(locus, bif, toks, cur='A', ill='H', ps=False):
    return dict(locus_id=locus, physical_bifolio=bif, tokens=toks, currier_language=cur,
                illustration_code=ill, lfd_hand='1', locus_type='P0', paragraph_start=ps)
toy = []
for b in range(12):
    for j in range(6):
        toy.append(rec('f%d.r%d' % (b, j), 'X-%d' % b, ['daiin', 'chedy', 'qokain', 'ol', 'shedy', 'okaiin'],
                       cur=('A' if b % 2 else 'B'), ill=('H' if b % 3 else 'S'), ps=(j == 0)))
print('ARM_LINE_FILTER keys:', sorted(S.ARM_LINE_FILTER))
print('ARM_LINE_FILTER.get("included_all") =', S.ARM_LINE_FILTER.get('included_all'))
for st in ('included_all', 'L_A', 'L_B', 'B_strict9', 'S_H', 'S_NONH', 'remaining_not_fitting'):
    try:
        r = AR.generic_voynich(toy, st, 'primary')
        print('generic_voynich(%s): OK, eligible_events=%s' % (st, r['eligible_events']))
    except Exception as e:
        tb = traceback.extract_tb(sys.exc_info()[2])[-1]
        print('generic_voynich(%s): %s: %s  at %s line %d' % (st, type(e).__name__, e, tb.filename.split('/')[-1], tb.lineno))
