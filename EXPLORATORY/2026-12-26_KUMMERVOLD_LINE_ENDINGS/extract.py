"""Build the eligible analytic table from project metadata and the Voynichese XML.
Derived coordinates, modified from Copyright (C) 2014 The Voynichese Project, Apache-2.0.
"""
import csv,hashlib,sys,zipfile,re,statistics as st,xml.etree.ElementTree as ET
from collections import defaultdict,Counter
from difflib import SequenceMatcher
from pathlib import Path
lines=Path('lines.csv')
assert hashlib.sha256(lines.read_bytes()).hexdigest()=='28873008c2d20976576ff321071b9e16736f14270e0483686aeb24f66c08211c'
source=Path(sys.argv[1])
assert hashlib.sha256(source.read_bytes()).hexdigest()=='402d99ca8191ae53a4f25912ee0af0a7e6b6d9a3714b2beaf86404a27d5b7ad5'
z=zipfile.ZipFile(source)
rows=list(csv.DictReader(lines.open()))
candidates=defaultdict(list)
for i,r in enumerate(rows):
    if r['status']=='wrap': candidates[r['page']].append(i)
def dump(name,data):
    with open(name+'.csv','w',newline='') as f:
        fields=list(dict.fromkeys(k for d in data for k in d))
        w=csv.DictWriter(f,fields,lineterminator='\n')
        w.writeheader();w.writerows(data)
def q95(vals):
    x=sorted(vals);u=(len(x)-1)*.95;j=int(u);return x[j]+(u-j)*(x[min(j+1,len(x)-1)]-x[j])
allrows=[];reference=[]
for page,idx in candidates.items():
    assert page not in ('f75v','f84r') and not any(rows[i]['sheet'].startswith('T-') for i in idx)
    name='data/'+page+'.xml'
    if name not in z.namelist():
        for i in idx: rows[i]['status']='no_xml'
        continue
    root=ET.fromstring(z.read(name))
    assert root.get('name')==page
    groups=[]
    for b in root.findall('word'):
        x,y,w,h,k=[int(b.get(a)) for a in ['x','y','width','height','index']]
        if not groups or x<groups[-1][-1]['x']:groups.append([])
        groups[-1].append(dict(x=x,y=y,w=w,h=h,k=k,R=x+w,C=y+h/2,t=b.text or ''))
    wall=q95([g['R'] for row in groups for g in row])
    streams=[''.join(g['t'] for g in row) for row in groups]
    matches={}
    for i in idx:
        r=rows[i]; a=r['tokens'].replace(' ','')
        hits=[(SequenceMatcher(None,a,s,autojunk=False).ratio(),j) for j,s in enumerate(streams)
              if len(s)*1.5>=len(a) and len(a)*1.5>=len(s)]
        hits=sorted([(v,j) for v,j in hits if v>=.80],reverse=True)
        if len(hits)!=1: r['status']='no_match' if not hits else 'ambiguous';continue
        v,j=hits[0];matches[i]=j
        r.update(similarity=round(v,4),segment=j)
    counts=Counter(matches.values())
    for i,j in matches.items():
        r=rows[i];a=r['tokens'].split(); group=groups[j];tokens=[b['t'] for b in group]
        if counts[j]>1:r['status']='reused';continue
        if len(group)<3 or j+1==len(groups):r['status']='no_turn';continue
        p,b=group[-2:]; nxt=groups[j+1][0]
        if (min(p['w'],b['w'],p['h'],b['h'])<=0 or p['R']>b['x'] or
            abs(p['C']-b['C'])>max(p['h'],b['h']) or b['x']-nxt['x']<100 or
            not re.fullmatch('[a-z]+',b['t']) or not re.fullmatch('[a-z]+',p['t'])):
            r['status']='geometry_or_unclear';continue
        exact=int(a[-2:]==tokens[-2:])
        r['status']='exact' if exact else 'other_reading'
        # Interior-only width reference. No final boxes or labels.
        for g in group[1:-1]:
            if g['w']>0 and re.fullmatch('[a-z]+',g['t']):
                reference.append(dict(sheet=r['sheet'],page=page,locus=r['locus'],word=g['t'],width=g['w']))
        spans=[g['w'] for g in group[:-1]]
        ymid=st.median([g['C'] for g in group])
        allrows.append(dict(**{k:r[k] for k in 'page sheet hand language locus top draw similarity'.split()},
          xml_first=group[0]['k'],xml_last=b['k'],n=len(group),zl_n=len(a),pair_agree=exact,
          final_agree=int(a[-1]==tokens[-1]),curl_agree=int(a[-1].endswith(('m','g'))==b['t'].endswith(('m','g'))),
          zl_last=a[-1],prev=p['t'],word=b['t'],stem=b['t'][:-1],end=b['t'][-1],curl=int(b['t'][-1] in 'mg'),
          wall=round(wall,2),prev_left=p['x'],prev_right=p['R'],room=round(wall-p['R'],2),last_left=b['x'],
          gap=b['x']-p['R'],width=b['w'],right=b['R'],y=ymid,prev_med_width=st.median(spans),
          reset=b['x']-nxt['x'],following_y=st.median(g['C'] for g in groups[j+1])-ymid))
dump('audit',rows);dump('eligible',allrows);dump('interiors',reference)
print(Counter(r['status'] for r in rows),len(allrows))

# Negative control for specificity. Use remaining room *before* the penultimate.
offsets=[]
for page in dict.fromkeys(t['page'] for t in allrows):
    xml=ET.fromstring(z.read('data/'+page+'.xml'))
    boxes={int(e.get('index')):e for e in xml.findall('word')}
    for t in allrows:
        if t['page']!=page:continue
        b=boxes[t['xml_last']-2]
        offsets.append(dict(locus=t['locus'],prev_room=round(t['wall']-int(b.get('x'))-int(b.get('width')),2)))
dump('offsets',offsets)
