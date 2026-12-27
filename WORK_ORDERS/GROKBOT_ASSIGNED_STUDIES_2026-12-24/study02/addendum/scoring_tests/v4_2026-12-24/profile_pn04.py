import sys, cProfile, pstats, io
sys.dont_write_bytecode = True
sys.argv = ['x', '/workspace/voynich-study2-prep/addendum/scripts_v4']
exec(open('/workspace/s2v4_work/pn04_v4.py').read().split('mode = sys.argv[2]')[0])
frags = load()
d = next(iter(T3.null_documents(frags, 'variable', 1, 'page')))
pr = cProfile.Profile(); pr.enable(); T3.analyze(d); pr.disable()
s = io.StringIO(); pstats.Stats(pr, stream=s).sort_stats('cumulative').print_stats(18); print(s.getvalue())
