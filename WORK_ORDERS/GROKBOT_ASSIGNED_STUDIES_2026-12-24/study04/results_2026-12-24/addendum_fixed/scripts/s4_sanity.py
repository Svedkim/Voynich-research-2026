"""Study #4 addendum - sanity checks S1b and S2 (prereg section 6).

Reproduction of the PUBLISHED parent result on exactly the published inputs (whole manuscript,
including frozen sites). Allowed before sign-off because it reproduces a published number only.
S1a (official executor) is optional and skipped here; reason recorded by the caller.
"""
import s4_common as S
CORE = S.CORE

def s1b(fam=None, recs=None):
    if fam is None:
        fam, recs = S.load_inputs()
    ev = CORE.events(recs, fam)
    r = CORE.car(ev)
    exact = all(r[k] == v for k, v in S.KNOWN.items())
    return dict(result={k: r[k] for k in ('N', 'B', 'delta', 'LB', 'p_boot', 'events')},
                known=S.KNOWN, exact=bool(exact),
                mismatches={k: (r[k], v) for k, v in S.KNOWN.items() if r[k] != v}), ev

def s2(fam, recs, ref):
    zl, miss = S.retokenise(recs, S.IVTFF / 'ZL3b-n.txt')
    ident_lines = sum(x['tokens'] == y['tokens'] for x, y in zip(zl, recs))
    ident = miss == 0 and len(zl) == len(recs) and ident_lines == len(recs)
    rb = CORE.car(CORE.events(zl, fam))
    same = all(rb[k] == ref[k] for k in ('N', 'B', 'delta', 'LB'))
    return dict(step4a_lines=len(recs), retokenised_lines=len(zl), missing_loci=miss,
                identical_token_lines=ident_lines, tokens_identical=bool(ident),
                rebuilt_result={k: rb[k] for k in ('N', 'B', 'delta', 'LB')},
                result_identical=bool(same), bridge=bool(ident and same))

def run(out_path=None):
    pins = S.check_pins()
    fam, recs = S.load_inputs()
    a, _ = s1b(fam, recs)
    b = s2(fam, recs, a['result'])
    res = dict(check='S1b + S2 reproduction of the published CAR-R1D1R parent result',
               S1b=a, S2=b, S1a='skipped (optional; runbook allows relying on S1b)',
               status='PASS' if (a['exact'] and b['bridge']) else 'INVALID',
               input_sha256=pins, new_test_authorized=False)
    if out_path:
        S.write_new(out_path, res)
    return res

if __name__ == '__main__':
    import json, sys
    print(json.dumps(run(sys.argv[1] if len(sys.argv) > 1 else None), indent=1))
