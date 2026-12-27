"""Run with python structural.py /path/to/voynich_transliteration_corpus_pack_v1.txt"""
import csv, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations, product

out=Path(__file__).resolve().parent
pack=Path(sys.argv[1]).read_text(encoding='utf-8')
def parse(src,split,hard):
    section=pack.split('===== BEGIN SOURCE: '+src+'.txt =====')[1].split('===== END SOURCE:')[0]
    prev=None
    for row in section.splitlines():
        if re.match(r'^<f[^.>]+>',row):
            tag=dict(re.findall(r'\$(\w)=([^ >]+)',row))
            sheet=tag.get('Q','?')+tag.get('B','?')
            hand=tag.get('H','?')
            prev=None
        m=re.match(r'^<(f[^.]+)\.(\d+),.P[^>]*>\s+(.*)',row)
        if not m: continue
        leaf,i,raw=m.groups()
        if change:=re.search(r'<@H=(\d)>',raw):
            hand=change.group(1)
            prev=None
            raw=raw.replace(change.group(0),'')
        start='<%>' in raw or (prev and prev[1])
        transition=prev is not None and prev[0]+1==int(i)
        prev=(int(i),'<$>' in raw)
        z=re.sub(r'<![^>]*>|<[%$]>', '',raw)
        z=(z.replace('<->','.#.').replace('<~>','.#.') if hard else z.replace('<->','.'))
        words=[w for w in re.split('[.,]' if split else r'\.',z) if w]
        yield (leaf+'.'+i,hand,sheet,words,transition,bool(start))
def unit(w):
    m=re.fullmatch(r'([a-z]*?)(e{1,3}dy|ai{1,3}n)',w)
    if m:
        base,end=m.groups()
        if end.endswith('dy') and base.endswith('e'): return
        return (base+('E' if end.endswith('dy') else 'I'),len(end)-2)
def form(w):
    if re.fullmatch('[cs]he{1,2}d?y',w):return w.replace('d','')

def save(name,heads,rows):
    with (out/(name+'.tsv')).open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(heads.split())
        wr.writerows(rows)
summary=[]; anchors=[]; repeated=[]; paragraphs=[];signs=[];cross=[]; reversals=[]; continuations=[]
for mode,src,split in [('ZL','ZL3b-n',False),('IT','IT2a-n',False),('ZLsplit','ZL3b-n',True),('ZLhard','ZL3b-n',False),('IThard','IT2a-n',False)]:
    def record(stage,scope,outcome,k,n):
        summary.append([mode,stage,scope,outcome,k,n])
    hard=mode.endswith('hard')
    data=list(parse(src,split,hard))
    eligible=[]; alt=defaultdict(list);tr=defaultdict(list)
    for line,h,b,t,linked,opening in data:
        d=defaultdict(list)
        for i,w in enumerate(t):
            if form(w):d[form(w)].append(i)
            if i+1<len(t) and w in ('otedy','oteedy') and t[i+1] in ('qokedy','qokeedy'):
                anchors.append([mode,542,line,h,b,i+1,' '.join(t[i:i+2])])
            if i+2>=len(t):continue
            a,y,z=t[i:i+3]
            if not all(re.fullmatch('[a-z]+',v) for v in (a,y,z)): continue
            if h=='2' and unit(a) and unit(z) and unit(a)[0].endswith('I') and unit(z)[0].endswith('I') and form(y) and unit(a)[1]!=unit(z)[1]:
                alt[a,z,y.replace('ee','e')].append((line,i+1,y))
            if (a=='qol' and z=='qol' and form(y)) or (a=='qokaiin' and z=='qokeedy' and form(y)) or (a,y)==('chedy','qokain') and form(z):
                anchors.append([mode,546,line,h,b,i+1,' '.join([a,y,z])])
            if (a,y,z) in [('okeedy','otedy','qokedy'),('okeedy','oteedy','qokeedy')] or t[i:i+4] in [['qokedy',v,'shedy','qokedy'] for v in ['otedy','oteedy']]:
                anchors.append([mode,542,line,h,b,i+1,' '.join(t[i:i+(3 if a=='okeedy' else 4)])])
            u,v=unit(a),unit(y)
            if not u or not v or u[0]==v[0]:continue
            gap=abs(u[1]-v[1])
            eligible.append((line,h,b,i+1,a,y,z,gap,max(u[1],v[1])))
            if max(u[1],v[1])<=2:
                tr[u[0],v[0]].append((line,h,b,i+1,a,y,z,u[1],v[1]))
                if (u[0],v[0])==('qotE','qokI'):anchors.append([mode,543,line,h,b,i+1,' '.join((a,y,z))])
        for stem,idx in d.items():
            if len(idx)>1:
                a,y=t[idx[0]],t[idx[-1]]
                repeated.append([mode,line,h,b,stem,a,y,len(y)-len(a),int('#' in t[idx[0]:idx[-1]]) if hard else 'NA',int(opening)])
            if linked and ((h=='3' and b[0]=='T') or (h=='2' and b[0]=='M')):
                paragraphs.append([mode,line,h,b,stem,t[idx[0]],int(opening),int('d' in t[idx[0]])])
    for (a,z,stem),rows in alt.items():
        if unit(a)[1]>unit(z)[1]:continue
        for (l,i,y),(m,j,w) in product(rows,alt.get((z,a,stem),[])):
            if w!=y:
                reversals.append([mode,l,i,' '.join((a,y,z)),m,j,' '.join((z,w,a)),int(y.count('e')==unit(z)[1] and w.count('e')==unit(a)[1])])
    for scope,cut in [('all',set()),('omit M2 T6',{'M2','T6'})]:
        pairs=[row[-1].split() for row in anchors if row[0]==mode and row[1]==542 and row[4] not in cut and len(row[-1].split())==2]
        record(542,scope,'equal e length',sum(a.count('e')==b.count('e') for a,b in pairs),len(pairs))
    for s,group in tr.items():
        for one,two in combinations(group,2):
            l,h,b,i,a,y,z,p,q=one
            ll,hh,bb,j,aa,yy,zz,r,u=two
            if b==bb or (p,q)==(r,u):continue
            kind='one' if p==r or q==u else ('parallel' if p==q else 'opposed')
            cross.append([mode,kind,l,i,h,b,' '.join((a,y,z)),ll,j,hh,bb,' '.join((aa,yy,zz)),int(z==zz)])
    for cut in ('all','omit M3'):
        for kind in ('one','parallel','opposed'):
            rs=[r for r in cross if r[0]==mode and r[1]==kind and (cut=='all' or 'M3' not in [r[5],r[10]])]
            record(543,cut+' '+kind,'same third',sum(r[-1] for r in rs),len(rs))
    for scope,cut in [('omit M1 M3 T1',{'M1','M3','T1'}),('all',set())]:
        sub=[x for x in eligible if x[2] not in cut and x[-1]<=(2 if cut else 3)]
        if cut:
            for z,g in [('shedy',0),('cheedy',1)]:
                rs=[x for x in sub if x[6]==z]
                record(544,scope+' '+z,'length gap '+str(g),sum(x[7]==g for x in rs),len(rs))
            record(544,scope,'equal length',sum(x[7]==0 for x in sub),len(sub))
        else:
            for h,g in product(('2','3'),range(3)):
                rs=[x for x in sub if x[1]==h and x[7]==g]
                count=Counter(x[6] for x in rs)
                continuations.append([mode,h,g,len(rs)]+[count[w] for w in 'chedy cheedy shedy sheedy chey shey'.split()])
    for h in ('2','3'):
        for spec in (['all','without crossing gaps','nonopeners'] if hard else ['all','nonopeners']):
            rs=[x for x in repeated if x[0]==mode and x[2]==h and (spec=='all' or (spec=='without crossing gaps' and not x[8]) or (spec=='nonopeners' and not x[9]))]
            record(547,'H'+h+' '+spec,'d gain among changed',sum(x[7]==1 for x in rs),sum(x[7]!=0 for x in rs))
            record(547,'H'+h+' '+spec,'same',sum(x[7]==0 for x in rs),len(rs))
            bysheet=Counter()
            for x in rs:
                bysheet[x[3]]+=x[7]
            n=sum(v!=0 for v in bysheet.values())
            balance=abs(sum(bysheet.values()))
            if n<=15:
                vec=[abs(v) for v in bysheet.values() if v]
                tail=sum(abs(sum(x*y for x,y in zip(vec,s)))>=balance for s in product((-1,1),repeat=n))
                signs.append([mode,h,spec,n,tail,2**n,tail/(2**n),' '.join(f'{k}={v:+d}' for k,v in sorted(bysheet.items()))])
        for start in (1,0):
            rs=[x for x in paragraphs if x[0]==mode and x[2]==h and x[6]==start]
            record(548,('M H2' if h=='2' else 'T H3')+(' opening' if start else ' other'),'first with d',sum(x[-1] for x in rs),len(rs))
save('sheet_signs','mode hand scope nonzero_sheets extremes flips two_sided_fraction gain_minus_loss',signs)
save('summary','mode study scope observation count eligible',summary)
save('anchors','mode study locus hand sheet slot fragment',anchors)
save('reversals','mode locus1 slot1 triple1 locus2 slot2 triple2 e_matches_right_i',reversals)
head='mode change locus1 slot1 hand1 sheet1 triple1 locus2 slot2 hand2 sheet2 triple2 same_third'
save('paired_changes',head,[x for x in cross if x[0] in ('ZL','IT')])
save('paired_sensitivity',head,[x for x in cross if x[0] not in ('ZL','IT')])
save('continuations','mode hand length_gap eligible chedy cheedy shedy sheedy chey shey',continuations)
save('within_line','mode locus hand sheet stem first last d_change crosses_gap opener',repeated)
save('first_per_line','mode locus hand sheet stem first opener has_d',paragraphs)
