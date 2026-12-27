"""Run after other scripts. python audit.py project_sources output_folder"""
import csv,json,sys,re
from pathlib import Path
from collections import Counter,defaultdict
S,O=map(Path,sys.argv[1:])
def read(name):
    with (O/name).open() as f:return list(csv.DictReader(f))
zl=(S/'04-voynich_transliteration_corpus_pack_v1.txt').read_text().split('===== END SOURCE: ZL')[0]
raw=dict(re.findall(r'^<([^> ]+\.[^> ]+)>[ \t]+(.*)$',zl,re.M))
lines={r['locus_id']:r for r in map(json.loads,(S/'01-voynich_step4a_line_records_v0.6.jsonl').open())}
clean={k for k,r in lines.items() if raw[k].strip()=='.'.join(r['tokens'])}
v=read('Variable.csv')
a=read('Interiors.csv')
z=read('Order.csv')
for d in a:
    if d['group']!='all':continue
    r,=[t for t in z if t['rule']==d['rule'] and t['lag']==d['lag'] and t['feature']==d['measure']]
    assert d['observed']==r['observed'] and abs(float(d['expected'])-float(r['mean']))<2e-6
for t in read('Returns.csv'):
    if t['sample']=='plain' and t['group']=='all' and t['lag'] in ('1','2'):
        r,=[d for d in z if d['rule']=='length' and d['lag']==t['lag'] and d['feature']=='same_'+t['edge']]
        assert t['observed']==r['observed'] and abs(float(t['expected'])-float(r['mean']))<2e-6
for mode in ['length_first','length_both']:
    for h in '12':
        r=[d for d in v if d['lag']==h and d['rule']==mode]
        ref,=[t for t in z if t['rule']==mode and t['lag']==h and t['feature']=='one']
        for label,g in [('all',r),('literal', [d for d in r if d['locus'] in clean]),('outside_C',[d for d in r if not d['sheet'].startswith('C-')]),('A',[d for d in r if d['currier']=='A']),('B',[d for d in r if d['currier']=='B'])]:
            o=sum(int(d['one']) for d in g)
            e=sum(float(d['expected']) for d in g)
            if label=='all': assert abs((o-e)-(int(ref['observed'])-float(ref['mean'])))<.001
            print(mode,h,label,len(g),len({d['locus'] for d in g}),len(set(d['sheet'] for d in g)),o,round(e,3))
print('Passed independent counts and expectations.')
