#!/usr/bin/env python3
"""Voynich Scientific Recovery 1-01 | retrospective analysis of BND6 v0.1
Run in a new folder with the native ZIP. Python 3.10+.
  python -m pip install reportlab pymupdf
  python BND6_1-01_recovery.py voynich_BND6_complete_execution_bundle_v0.1.zip -o results
Use --tables-only for standard-library CSVs and console summaries without graphics.
Outputs include a target CSV, supporting mapping and bifolio CSVs, report and plot.
The input is pinned. No scorer or other archived code is executed. The PDF narrative
is specific to these exact bytes. Percentages are descriptive, with no testing.
"""
import argparse, csv, hashlib, io, json, math, zipfile
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

ZIP = 'voynich_BND6_complete_execution_bundle_v0.1.zip'
DIGEST = '340a8337ffb85e6d16145f979eb3a1a6b3a0c152352adbf18b5bc346d2bb1fd6'
DBHASH = '37f17f1da71f563edda1ced25ed92a497edd32417aed87f3748b7e51c8c1057e'
ROOT = 'BND6_execution_v0.1/'
PRE = 'BND6_collision_prereg/'
V = 'voynich_BND6_'
VERDICT = 'NO_PROMOTABLE_COLLISION_PRECEDENCE_UNDER_BND6'
OUT = 'BND6_1-01_'
O,S = 'open_superiority','stop_superiority'
B,T = 'physical_bifolio','target_id'
# OPEN is the first letter in the two-letter codes. Retain the full 3 by 3.
CODES = dict(WW='both', WL='open_only', LW='stop_only', LL='neither',
             WT='open_win_stop_tie', TW='open_tie_stop_win', TT='both_tie',
             TL='open_tie_stop_loss', LT='open_loss_stop_tie')
CATS = list(CODES.values())
COLS = [O,S]+CATS
def check(condition, msg):
    if not condition:
        raise ValueError(msg)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def avg(xs):
    xs=list(xs)
    return sum(xs,F(0))/len(xs)
def by(rows, key):
    d=defaultdict(list)
    for r in rows: d[r[key]].append(r)
    return d
def index(rows, *keys):
    d={tuple(r[k] for k in keys):r for r in rows}
    check(len(d)==len(rows),f'Duplicate key {keys}')
    return d
def verify(n,x):
    check(abs(float(n)-float(x))<1e-12, f'Saved value mismatch {n} vs {x}')
def write(path, rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k:float(v) if isinstance(v,F) else v for k,v in r.items()})

def load(path):
    raw=path.read_bytes()
    check(sha(raw)==DIGEST and sha(hashlib.sha256(raw).digest())==DBHASH and
          len(raw)==51482, 'Unexpected source ZIP or Dropbox content hash')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        check(len(set(z.namelist()))==len(z.namelist()) and z.testzip() is None,'ZIP integrity')
        data={p:z.read(p) for p in z.namelist() if not p.endswith('/')}
    def obj(p): return json.loads(data[p])
    def table(p): return list(csv.DictReader(io.StringIO(data[p].decode('utf-8-sig'))))
    exe=obj(ROOT+V+'execution_manifest_v0.1.json')
    freeze=PRE+V+'preregistration_freeze_manifest_v0.1.json'
    val=obj(ROOT+V+'execution_validation_v0.1.json')
    audit=obj(ROOT+V+'preexecution_audit_v0.1.json')
    check(sha(data[freeze])==audit['hash_checks']['freeze_manifest']['expected'],'freeze')
    def validate(base,files,allow=()):
        missing=set()
        for p,h in files.items():
            if base+p not in data: missing.add(p)
            else: check(sha(data[base+p])==h,'SHA-256 mismatch '+p)
        check(missing==set(allow),f'Unexpected manifest coverage {missing}')
        return len(files)-len(missing)
    check(validate(ROOT,exe['files'])==17, 'execution manifest')
    validate(ROOT,val['source_output_hashes'])
    cal=[V+'collision_'+i+'_calibration_roster_v0.1_DISPOSABLE_HASHED.csv' for i in ('TC1','common')]
    cal.append(V+'final_implementation_calibration_validation_v0.1.json')
    check(validate(PRE,obj(freeze)['files'],cal)==6,'freeze manifest')
    reg=obj(PRE+V+'one_token_collision_precedence_preregistration_v0.1_FROZEN.json')
    res=obj(ROOT+'joint/'+V+'results_v0.1.json')
    check(exe['formal_decision']==res['formal_decision']==val['primary_recomputed']['formal_decision']==VERDICT,'decision')
    print('ZIP and Dropbox hashes OK. 17 execution, 6 included freeze files verified.')
    print('Three calibration-only freeze entries absent. Joint files verified against validation too.')
    def joint(kind):
        p='joint/'+V+kind+'_precedence_scores_v0.1.csv'
        check(p in exe['files'] and p in val['source_output_hashes'],p)
        return table(ROOT+p)
    keys=(T,B,'control_page_id','control_locus_id')
    m=index(joint('mapping'),*keys)
    roster=index(table(PRE+V+'collision_primary_roster_v0.1_FROZEN.csv'),*keys)
    tc=index(table(PRE+V+'collision_TC1_primary_roster_v0.1_FROZEN.csv'),*keys)
    lo=index(table(ROOT+'lo1/'+V+'LO1_mapping_scores_v0.1.csv'),*keys)
    st=index(table(ROOT+'tc1/voynich_BND4S_mapping_scores_v0.1.csv'),*keys)
    check(len(m)==68 and m.keys()==roster.keys()==tc.keys()==lo.keys()==st.keys(),'mapping set')
    pairs=[]
    for k,r in roster.items():
        z=int(r['control_collision_ordinal_zero_based'])+1
        pos=int(r['collision_token_ordinal_one_based'])
        check(z==pos==int(tc[k]['control_token_ordinal'])==int(tc[k]['target_token_ordinal']),'ordinals')
        for q in (tc[k],lo[k],st[k]):
            for field in q.keys() & r.keys(): check(q[field]==r[field],field)
        code=''
        for d,name,measure,field in [(lo[k],'open',O,O),(st[k],'stop',S,'target_superiority')]:
            a,b=[float(d[side+'_'+name+'_score']) for side in ('target','control')]
            check(math.isfinite(a) and math.isfinite(b),'nonfinite component')
            result='W' if a>b else 'L' if a<b else 'T'
            code+=result
            check(F(m[k][measure])==F(d[field])=={'W':1,'L':0,'T':F(1,2)}[result],'component disagreement')
        pairs.append({**{x:r[x] for x in keys},'target_locus_id':r['target_locus_id'],
                      'token_ordinal_1based':pos,'control_ordinal_1based':z,
                      'controls':int(r['control_pool_size']),O:F(m[k][O]),S:F(m[k][S]),
                      'outcome':CODES[code]})
    return pairs,index(joint('target'),T),index(joint('bifolio'),B),reg['primary_scope'],res

def reference(x):
    return '>=0.60' if x>=F(3,5) else '<=0.40' if x<=F(2,5) else 'interior'
def calc(pairs,st,sb,scope,res):
    groups=by(pairs,T)
    check(len(groups)==len(st)==22 and len(sb)==10, 'roster scope')
    targets=[]
    for t,g in groups.items():
        n=len(g)
        a=st[t,]
        q=g[0]
        check(n==int(a['controls']) and all(x['controls']==n and x[B]==a[B] for x in g),t)
        cnt=Counter(x['outcome'] for x in g)
        o,s=[avg(x[k] for x in g) for k in (O,S)]
        verify(o,a['mean_'+O]); verify(s,a['mean_'+S])
        ow=sum(x[O]==1 for x in g)
        sw=sum(x[S]==1 for x in g)
        low,high=max(0,ow+sw-n),min(ow,sw)
        check(low<=cnt['both']<=high,'overlap bounds')
        targets.append({T:t,B:q[B],'locus':q['target_locus_id'].split(',')[0],
            'token_ordinal_1based':q['token_ordinal_1based'],'controls':n,O:o,S:s,
            'open_wins':ow,'stop_wins':sw,**{k:cnt[k] for k in CATS},
            'any_tie':sum(cnt[k] for k in CATS[4:]),'both_rate':F(cnt['both'],n),
            'both_min_given_win_counts':low,'both_max_given_win_counts':high,
            'open_reference':reference(o),'stop_reference':reference(s),
            'each_wins_somewhere':int(ow>0 and sw>0),'same_control_co_win':int(cnt['both']>0),
            'same_control_all':int(cnt['both']==n),
            'control_outcomes_1based':' | '.join(f"{x['control_locus_id'].split(',')[0]}#{x['control_ordinal_1based']}={x['outcome']}" for x in g)})
    coords=sorted({(t[O],t[S]) for t in targets},key=lambda p:(-p[1],p[0]))
    for t in targets: t['plot_key']=chr(65+coords.index((t[O],t[S])))
    targets.sort(key=lambda x:x[B])
    def mean_row(g):
        return {k:avg(t[k] if k in (O,S) else F(t[k],t['controls']) for t in g) for k in COLS}
    sheets=[]
    check(set(by(targets,B))==set(scope['bifolios']), 'bifolio roster')
    for b,g in by(targets,B).items():
        row=mean_row(g)
        for k in (O,S): verify(row[k],sb[b,]['mean_'+k])
        check(len(g)==int(sb[b,]['targets']),b)
        sheets.append({B:b,'targets':len(g),'mappings':sum(t['controls'] for t in g),**row})
    weights={k:avg(b[k] for b in sheets) for k in COLS}
    for k in (O,S): verify(weights[k],res['secondary_non_promotional']['equal_bifolio_'+k])
    raw={k:avg(p[k] if k in (O,S) else int(p['outcome']==k) for p in pairs) for k in COLS}
    return targets,sheets,[raw,mean_row(targets),weights]

def interval(sheets):
    # Descriptive percentile range of the mean co-win share under whole-bifolio
    # resampling. Integer convolution counts all 10^10 ordered resamples exactly.
    n=len(sheets)
    freq=Counter(b['both'] for b in sheets)
    dist=Counter({F(0):1})
    for _ in range(n):
        nxt=Counter()
        for x,i in dist.items():
            for y,j in freq.items(): nxt[x+y]+=i*j
        dist=nxt
    check(sum(dist.values())==n**n,'resampling mass')
    def quantile(p):
        c=0
        for x in sorted(dist):
            c+=dist[x]
            if c>=p*n**n: return x/n
    return quantile(F(1,40)),quantile(F(39,40))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('archive',type=Path,nargs='?',default=Path(ZIP))
    ap.add_argument('-o','--output',type=Path,default=Path('recovery_1-01'))
    ap.add_argument('--tables-only',action='store_true')
    args=ap.parse_args()
    src=load(args.archive)
    pairs=src[0]
    tar,bif,means=calc(*src)
    dest=args.output
    dest.mkdir(parents=True,exist_ok=True)
    for file,rows in [('targets',tar),('bifolio_rates',bif),('mappings',pairs)]:
        write(dest/(OUT+file+'.csv'),rows)
    print('Outcomes',Counter(p['outcome'] for p in pairs))
    print('Number of controls per target',Counter(t['controls'] for t in tar))
    print('Distinct control positions',len({(p['control_locus_id'],p['control_ordinal_1based']) for p in pairs}))
    print('Each somewhere, same at least once, same always:',
          [sum(t[k] for t in tar) for k in ('each_wins_somewhere','same_control_co_win','same_control_all')])
    print('Bifolios with a co-win',sum(b['both']>0 for b in bif))
    print('Joint counts forced',sum(t['both_min_given_win_counts']==t['both_max_given_win_counts'] for t in tar))
    print('Sum of feasible co-win bounds',*[sum(t[k] for t in tar) for k in ('both_min_given_win_counts','both_max_given_win_counts')])
    print('Reference grid',Counter((t['open_reference'],t['stop_reference']) for t in tar))
    for label,row in zip(('mapping','target','bifolio'),means):
        print(label,{k:round(float(v),7) for k,v in row.items()})
    limits=interval(bif)
    print('Descriptive whole-bifolio 2.5%, 97.5%',list(map(float,limits)))
    print('Preserved:',VERDICT)
    if not args.tables_only: render(dest,tar,bif,means,limits)

def render(dest,tar,bif,means,limits):
    from reportlab.pdfgen import canvas
    from reportlab.lib.colors import HexColor
    from reportlab.lib.utils import simpleSplit
    from reportlab.pdfbase.pdfmetrics import stringWidth
    import pymupdf
    ink='#142F43'; teal='#006C68'; accent='#AD4B1B'; mist='#EBF5F2'
    slate='#435E70'; rule='#C7D6DC'; pale='#F2F6F8'; white='#FFFFFF'
    R='Helvetica'; H='Helvetica-Bold'; serif='Times-Bold'
    def label(x,y,msg,size=10,face=R,c=ink,align='left'):
        pdf.setFillColor(HexColor(c)); pdf.setFont(face,size)
        {'left':pdf.drawString,'mid':pdf.drawCentredString,'right':pdf.drawRightString}[align](x,y,str(msg))
    def rect(x,y,w,h,color):
        pdf.setFillColor(HexColor(color)); pdf.rect(x,y,w,h,stroke=0,fill=1)
    def line(x,y,u,v,color=rule,width=.65,dash=None):
        pdf.saveState()
        if dash: pdf.setDash(dash)
        pdf.setStrokeColor(HexColor(color)); pdf.setLineWidth(width); pdf.line(x,y,u,v)
        pdf.restoreState()
    def para(y,msg,size=11,lead=15,x=38,w=536,c=ink,face=R):
        for s in simpleSplit(msg,face,size,w):
            label(x,y,s,size,face,c); y-=lead
        return y
    def page(num,section,title):
        label(38,785,'VOYNICH    /    SCIENTIFIC RECOVERY    1-01',9,H,teal)
        label(574,785,section,9,H,slate,'right')
        line(38,773,574,773)
        label(38,739,title,25,serif)
        line(38,42,574,42)
        label(38,25,'BND6    /    v8.8.48    /    Author review    /    13 December 2026',8.5,R,slate)
        label(574,25,f'{num}   /   3',9,H,slate,'right')
    def plot():
        rect(0,0,1080,700,white)
        label(30,658,'OPEN and STOP on the same collision tokens',30,serif)
        label(30,625,'Each letter marks one exact score pair. The key lists every target, with its control count in parentheses.',18,R,slate)
        x0,y0,side=90,121,455
        def x(v): return x0+side*float(v)
        def y(v): return y0+side*float(v)
        for a in [0,.2,.4,.5,.6,.8,1]:
            clr=teal if a in (.4,.6) else slate if a in (0,1) else rule
            dash=[6,6] if a in (.4,.6) else [2,4] if a==.5 else None
            line(x(a),y(0),x(a),y(1),clr,1.2,dash)
            line(x(0),y(a),x(1),y(a),clr,1.2,dash)
            label(x(a),y0-31,f'{a:.1f}',16,R,slate,'mid')
            label(x0-23,y(a)-5,f'{a:.1f}',16,R,slate,'right')
        label(x(.5),53,'OPEN superiority',20,H,ink,'mid')
        pdf.saveState(); pdf.translate(26,y(.5)); pdf.rotate(90)
        label(0,0,'STOP superiority',20,H,ink,'mid'); pdf.restoreState()
        label(603,578,'Key',16,H,slate)
        label(676,578,'OPEN',15,H,slate,'mid')
        label(739,578,'STOP',15,H,slate,'mid')
        label(793,578,'Target locus (controls)',16,H,slate)
        yy=553
        for i,(key,g) in enumerate(sorted(by(tar,'plot_key').items())):
            a,b=g[0][O],g[0][S]
            px,py=x(a),y(b)
            color=accent if key in ('I','F') else teal
            pdf.setFillColor(HexColor(color)); pdf.circle(px,py,6,stroke=0,fill=1)
            dx,dy={'E':(-17,-34),'F':(14,-34),'I':(0,30),'J':(18,26),'K':(-17,26),
                   'H':(-28,0)}.get(key,(0,-34))
            line(px,py,px+dx,py+dy,color,1.5)
            pdf.setFillColor(HexColor(color)); pdf.circle(px+dx,py+dy,14,stroke=0,fill=1)
            label(px+dx,py+dy-5,key,15,H,white,'mid')
            labs=[f"{t['locus']} ({t['controls']})" for t in g]
            lines=['    '.join(labs[k:k+2]) for k in range(0,len(labs),2)]
            h=37+23*(len(lines)-1)
            if i%2==0: rect(596,yy-h+15,462,h,pale)
            label(618,yy-9,key,17,H,color,'mid')
            for xx,v in [(676,a),(739,b)]: label(xx,yy-9,f'{float(v):.3f}',16,R,ink,'mid')
            for j,s in enumerate(lines): label(793,yy-9-23*j,s,16,R,ink)
            yy-=h
        label(599,57,'Orange marks the two f26r targets with eight shared controls.',15,R,accent)
        line(30,36,1050,36)
        label(30,13,'BND6   /   22 targets   /   Dashed lines show the parent references at 0.40 and 0.60. They do not classify tokens.',15,R,slate)
    tmp=io.BytesIO()
    pdf=canvas.Canvas(tmp,pagesize=(1080,700),invariant=1)
    plot(); pdf.showPage(); pdf.save()
    with pymupdf.open(stream=tmp.getvalue(),filetype='pdf') as doc:
        doc[0].get_pixmap(matrix=pymupdf.Matrix(2.5,2.5)).save(str(dest/(OUT+'paired_scores.png')))
    pdf=canvas.Canvas(str(dest/(OUT+'report.pdf')),pagesize=(612,820),invariant=1)
    pdf.setTitle('BND6 | Do opening and ending characteristics coincide?')
    pdf.setAuthor('Voynich Research | Scientific Recovery 1-01')
    page(1,'FINDINGS','Do opening and ending characteristics coincide?')
    para(709,'A collision token is the only token between the first two pictorial interruptions in a continuing P0 line. It opens one stretch of writing and ends it. Does its surface form resemble an opening (LO1), an ending (TC1), both or neither?')
    rect(38,576,536,77,mist)
    label(51,625,'14 of 22 targets beat the same control on both measures.',17,serif,teal)
    para(605,'All ten bifolios contributed. Six targets won jointly against every control. Of the eight with no joint win, one won on each axis against different controls, one won only on OPEN, four only on STOP and two never won.',10.4,12,51,506)
    label(38,549,'What happened against each matched control?',15,serif)
    para(529,'A win means the target scored higher than its control. An exact tie earns half a point in the original superiority score and stays separate in the outcome counts. Neither score tied on any mapping.',10.6,14)
    xs=[48,208,270,340,415,490,562]
    def row(y,vals,bg=None,bold=False):
        if bg: rect(38,y-7,536,22,bg)
        for j,(xx,s) in enumerate(zip(xs,vals)):
            label(xx,y,s,9.7,H if bold else R,white if bg==ink else ink,'right' if j else 'left')
    row(484,['Weighting','OPEN','STOP','Both','OPEN only','STOP only','Neither'],ink,True)
    row(462,['Wins in 68 mappings','43','57','36','7','21','4'],pale)
    for i,(s,d) in enumerate(zip(['Each mapping','Each target','Each bifolio'],means)):
        row(440-i*22,[s]+[f'{100*float(d[k]):.2f}%' for k in COLS[:6]],mist if i==2 else None,i==2)
    para(372,'OPEN and STOP include joint wins. The final four columns partition the comparisons. For equal target weights, first divide by each target’s control count. For equal bifolio weights, average those rates within each physical bifolio, then average the ten bifolios equally.',10.3,13.6,c=slate)
    label(38,312,'How much does pairing add?',15,serif)
    para(290,'On 21 of 22 targets, one measure won either always or never. That fixes the number of joint wins. If OPEN wins against O controls and STOP against S out of n, the overlap runs from max(0, O + S − n) to min(O, S). Summing those bounds gives 36 to 37 joint wins. We observed 36.',10.8,14.3)
    para(235,'This establishes overlap in the scores. It gives almost no information about whether the two characteristics are linked beyond their individual win rates. There is no validated rule for deciding whether an underlying regime is present, absent or negligible on a particular token.',10.8,14.3)
    label(38,174,'How precise is the result?',15,serif)
    lo,hi=[float(x)*100 for x in limits]
    para(153,f'The 68 mappings use 49 distinct control positions. Controls range from one to eight per target (median two). Thirteen targets have at most two. Joint win rates range from 33.3% to 83.3% across bifolios. Resampling ten whole bifolios with replacement gives a central 95% range of {lo:.2f}% to {hi:.2f}% for their mean. This describes sensitivity to the observed bifolios. It cannot quantify certainty about any individual token.',10.35,12.7)
    line(38,87,574,87)
    label(38,70,'Original verdict preserved',10,H,teal)
    label(574,70,VERDICT,9,H,ink,'right')
    label(38,54,'The original +0.202 STOP-minus-OPEN difference missed the sign criterion (p = 0.0898). No retest.',9.5,R,slate)
    pdf.showPage()

    page(2,'PAIRED MEASUREMENTS','The same controls can give different answers')
    pdf.saveState(); pdf.translate(26,354); pdf.scale(560/1080,560/1080); plot(); pdf.restoreState()
    label(38,330,'Two neighboring lines on f26r',15,serif)
    para(310,'Both targets occupy position six and use exactly the same eight control positions. Each cell shows which score won against that particular control.',10.6,14)
    pair=[next(t for t in tar if t['locus']==l) for l in ('f26r.8','f26r.9')]
    results=[dict(v.split('=') for v in t['control_outcomes_1based'].split(' | ')) for t in pair]
    check(results[0].keys()==results[1].keys(),'f26r controls')
    label(38,270,'Control',9,H,slate)
    for i,k in enumerate(results[0]):
        xx=110+i*58
        label(xx+28,270,k.split('#')[0],9,H,slate,'mid')
        for j,rr in enumerate(results):
            cat=rr[k]
            color={'open_only':'#E1EBF6','stop_only':'#FCE5D8','both':mist,'neither':'#EAEBEC'}[cat]
            yy=245-j*23
            rect(xx,yy-6,56,21,color)
            label(xx+28,yy+1,{'open_only':'OPEN','stop_only':'STOP','both':'Both','neither':'Neither'}[cat],9.5,H,ink,'mid')
    for j,t in enumerate(pair): label(38,246-j*23,t['locus'],10,H,ink)
    para(196,'On f26r.8, OPEN won five times and STOP once, always against different controls. On f26r.9, both won together seven times. In all, 15 targets won at least once on each axis. Only f26r.8 had no shared win among those 15.',10.7,14)
    label(38,139,'Reading the reference lines',15,serif)
    para(118,'Eleven targets reached 0.60 on both axes. Two reached 0.60 on OPEN with STOP at or below 0.40, and six showed the reverse. Two were at or below 0.40 on both, each with one control. The last, f29v.7, scored 0.50 on OPEN and 1.00 on STOP. Its OPEN average reflects one win and one loss. The parent references describe the plot. BND6 used ±0.10 for the aggregate difference only.',10.6,13.8)
    pdf.showPage()

    page(3,'TARGET REGISTER','All 22 collision tokens')
    para(713,'Each row gives the target locus, one-based token position, number of matched controls (n), mean superiority on each axis and counts of paired outcomes. Letters match the scatterplot. All five possible tie patterns have zero counts throughout.',10.5,14)
    xx=[45,85,115,191,219,271,322,365,426,486,536,566]
    def register(y,vals,header=False):
        for j,(x,v) in enumerate(zip(xx,vals)):
            label(x,y,v,8.6 if header else 9.5,H if header or j in (1,2,7) else R,white if header else teal if j in (1,7) else ink,'left' if j<3 else 'right')
    rect(38,643,536,21,ink)
    register(650,['Sheet','Key','Locus','Pos.','n','OPEN','STOP','Both','OPEN only','STOP only','Neither','Tie'],True)
    for i,t in enumerate(tar):
        yy=631-i*17
        if i%2==0: rect(38,yy-5,536,17,pale)
        if i and tar[i-1][B]!=t[B]: line(38,yy+12,574,yy+12)
        register(yy,[t[B],t['plot_key'],t['locus'],t['token_ordinal_1based'],t['controls'],
            f'{float(t[O]):.3f}',f'{float(t[S]):.3f}',*[t[k] for k in CATS[:4]],t['any_tie']])
    line(38,266,574,266)
    para(249,'Six targets scored 1.00 on both axes and two scored 0.00 on both. All eight have the same zero difference. The zero difference conceals these opposite observations, as on E-1, where f33v.2 lost both comparisons and f33v.9 won both on every control.',10.5,13.5)
    label(38,195,'Evidence and reproducibility',14,serif)
    url='https://github.com/Svedkim/Voynich-Research/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.48/'
    for x,txt,path in [(38,'v8.8.48 recovery 1-01','Scientific_Recovery_List.json#L19-L29'),(173,'Question r122','Voynich_v8.8.48_Question_Register.html#L1001-L1010'),(275,'Reconciliation L01','Downstream_Conclusions.json#L352-L357')]:
        label(x,177,txt,9.5,H,teal)
        pdf.linkURL(url+path,(x,174,x+stringWidth(txt,H,9.5),187),relative=0)
    label(38,160,ZIP,9.3,H)
    label(38,146,'SHA-256   '+DIGEST,8.7,'Courier',slate)
    para(129,'All 17 execution hashes matched, including the three joint tables. All six included freeze entries matched, including the preregistration and both primary rosters. Three calibration files listed at freeze are outside this ZIP. The saved LO1 and TC1 comparisons agree on all mapping identities and reproduce the paired scores, target means and bifolio means.',9.4,11.8)
    para(75,'The script computes exact percentiles of the whole-bifolio bootstrap distribution by counting all ordered resamples. The 22 targets were already in both parent studies. This retrospective analysis adds no independent replication, classifier training, rematching or transcription changes.',9.4,11.8,c=slate)
    pdf.showPage(); pdf.save()

if __name__=='__main__':
    main()
