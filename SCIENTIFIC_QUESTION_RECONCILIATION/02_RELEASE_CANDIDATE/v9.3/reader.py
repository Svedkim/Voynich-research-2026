"""Rebuild the standalone Senior v9.3 candidate reader with Python 3.10+, stdlib only."""
from pathlib import Path
from html import escape
import sys,json,csv,gzip,re,posixpath,collections
from urllib.parse import quote
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
def text(f):return (root/f).read_text(encoding='utf8')
def load(f):return json.loads(text(f))
def rows(name):
    op=gzip.open if name.endswith('.gz') else open
    with op(root/name,'rt',encoding='utf-8-sig',newline='') as stream:yield from csv.DictReader(stream)
def pack(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace(chr(8232),r'\u2028').replace(chr(8233),r'\u2029')
base='https://github.com/Svedkim/Voynich-Research/blob/d0c63c6713ed9441f9643a6dbae8650b55a1f6ed/'
def md(source,old=False):
    def inline(s):
        def link(m):
            name,url=m[2],m[3]
            if m[1]:name='Archived illustration · '+name
            if old and not url.startswith(('https:','#','http:')):
                url=base+quote(posixpath.normpath(posixpath.join('01_CANONICAL_CORPUS/CURRENT',url)),safe='/%#')
            if not url.startswith('https://'):return name
            return '<a rel="noopener noreferrer" target="_blank" href="'+url+'">'+name+' [online]</a>'
        s=re.sub(r'(!?)\[([^\]]+)\]\(([^)]+)\)',link,escape(s))
        s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
        s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
        return re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)',r'<i>\1</i>',s)
    html=[];tbl=False;pre=False
    for row in source.splitlines():
        row=row.strip()
        if tbl and not row.startswith('|'):html.append('</table></div>');tbl=False
        if row.startswith('```'):
            html.append('</pre>' if pre else '<pre>');pre=not pre;continue
        if pre:html.append(escape(row)+'\n');continue
        if row.startswith('|'):
            if re.fullmatch(r'[|\s:\-]+',row):continue
            if not tbl:html.append('<div class="scroll"><table>');tag='th'
            else:tag='td'
            tbl=True
            cells=re.split(r'(?<!\\)\|',row.strip('|'))
            html.append('<tr>'+''.join('<'+tag+'>'+inline(c.replace(r'\|','|').strip())+'</'+tag+'>' for c in cells)+'</tr>');continue
        if not row or row=='---':continue
        tag='h2' if row.startswith('# ') else 'h3' if row.startswith('##') else 'p'
        html.append('<'+tag+'>'+inline(re.sub('^#+ +','',re.sub('^[-*] ','• ',row)))+'</'+tag+'>')
    if tbl:html.append('</table></div>')
    return ''.join(html)
e=load('evidence/Shared_Evidence.json')
c=load('reconcile/Crosswalk.json')
folders=['QUIRE_M']+['NETWORKS_'+str(i)for i in range(12,17)]+['F108','MISSING_FOURTH','LOCAL_PLACEMENT','M1_F108','IPR_1']
for s,folder in zip(e['studies'],folders,strict=True):
    path='SCIENTIFIC_REASSESSMENT/PASSAGE_'+folder+'/'
    assert s['archive'].startswith(path),s['archive']
    s['url']=base+path+'README.md'
lines=load('evidence/Lines.json')
for g in rows('evidence/Groups.csv.gz'):
    lines[g['line']].setdefault('words',[]).append([int(g[k])for k in ['group','start','end']]+[g['reading']])
records=[]
for r,d in zip(rows('evidence/Records.csv.gz'),rows('evidence/Dependencies.csv.gz'),strict=True):
    assert d['record']==r['record']==r['series']+'-'+r['row']
    records.append([r['series'],int(r['row']),r['source_id'],r['scope'],r['spans'],d['same_locations'] if int(d['uses'])>1 else ''])
ph=list(rows('photoneg/Photographic_Observations.csv'));ng=list(rows('photoneg/Negative_Results.csv'))
assert len(c['questions'])==398 and len(c['claims'])==56 and len(records)==e['totals']['records'] and len(lines)==3986
docs=[['v9.3 · Candidate',md(text('SYNTHESIS.md'))],['Reassessment',md(text('science/Reassessment.md'))],['Challenges',md(text('critique/Challenges.md'))]]
docs += [[x['version']+' · Archive',md(x['markdown'],True)] for x in load('History.json')]
edge={'IPR-'+r['id']:[r[k]for k in ('first','second','kind','costs','network_size','overall','part','strict','block')]for r in rows('evidence/Edges.csv.gz')}
counts=collections.Counter(line for t in records for line in {w.split('@')[0] for w in re.split(r'[ +]',t[4])})
assert set(counts)<=lines.keys() and all(counts[line]==x['records']for line,x in lines.items())
assert len(edge)==1196 and len(docs)==6 and len(ph)>0
assert set(x['line']for x in ph)<=lines.keys()
assert ng and set(ng[0])>={'finding_id','study_id','kind','question','result','limitation','source_member','source_rows'}
assert set(x['study_id']for x in ph+ng)<=c['studies'].keys()
data=pack(dict(C=c,E=e,L=lines,R=records,P=ph,N=ng,D=docs,G=edge))
html=r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Senior v9.3 · Candidate reader</title><style>
*{box-sizing:border-box}body{margin:0;color:#173339;background:#f6f5ef;font:16px/1.58 Arial,sans-serif;overflow-wrap:anywhere}
:root{--blue:#102e34;--green:#086453;--brown:#8f3b1e;--line:#d6dfd9}
header{background:var(--blue);color:#fff;padding:23px 0;border-top:5px solid #d77a44}
.wrap,main{width:calc(100% - 48px);max-width:1160px;margin:auto}
.ss,.row,.flex{display:flex;align-items:center;flex-wrap:wrap;gap:10px}.ss{justify-content:space-between}
small,.sup,label{font:bold 12px/1.35 Arial,sans-serif;text-transform:uppercase;letter-spacing:.1em;color:var(--green)}
header small{color:#b2e9d8}header span{display:inline-block;border:1px solid #8db9b1;padding:6px 12px;border-radius:4px;font-size:14px}
h1,h2{font:normal clamp(33px,4vw,48px)/1.1 Georgia,serif;letter-spacing:-.03em;margin:14px 0}
h2{font-size:clamp(27px,3vw,38px)}h3{font:bold 21px/1.26 Georgia,serif;margin:23px 0 10px}
p{margin:8px 0 16px;max-width:81ch}header p{color:#e0eeeb;margin:8px 0 5px}
nav{background:#fff;border-bottom:1px solid var(--line)}nav .wrap{display:flex;gap:4px;flex-wrap:wrap;padding:6px 0}
button,select,input,.pill{background:white;color:#17443f;border:1px solid #94a9a1;border-radius:5px;font:inherit;font-size:15px;padding:8px 12px;line-height:1.4;max-width:100%}
button,summary,.pill{cursor:pointer}button:hover,.pill:hover,summary:hover{background:#e2f3eb}
button:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #db7d2d}
nav button{border-color:transparent;font-weight:bold}.on,.on:hover{background:#0b6553;color:white;border-color:#0b6553}
main{padding:24px 0 36px}a{color:#086453;text-underline-offset:3px}
.box,article,details{background:#fff;border:1px solid var(--line);padding:22px;border-radius:7px;margin:12px 0}
article{margin:16px auto;max-width:960px;padding:clamp(18px,4vw,52px);font:18px/1.62 Georgia,serif}
article p{max-width:none}article h3{color:var(--green);margin-top:28px}article h2{margin-top:0}
article .scroll{margin:18px 0}article code{font-size:15px;background:#edf3ee}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.grid .box{margin:0}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:#ccded7;border:1px solid #ccded7;border-radius:8px;overflow:hidden;margin:20px 0}
.stats div{padding:18px;background:#e3f0e9;font-size:14px;color:#35594e}.stats b{font:normal 34px Georgia;display:block;color:var(--blue)}
.note,.quiet,footer{font-size:14px;color:#465e60}.note{border-left:4px solid #bd5b2f;background:#faeee1;padding:14px 18px;color:#642f1d;margin:14px 0}
footer{padding:20px 0 40px;border-top:1px solid var(--line)}.accent{color:var(--brown)}
.scroll{max-width:100%;overflow:auto}table{border-spacing:0;border-collapse:collapse;width:100%;font:14px/1.45 Arial,sans-serif}
td,th{padding:9px;text-align:left;border-bottom:1px solid var(--line);min-width:76px;vertical-align:top}th{background:var(--blue);color:white}
tr:nth-child(even){background:#f4f7f4}details{padding:0}summary{padding:15px 18px;font-weight:bold}
details[open]>summary{background:#e6f1ec}.inner{padding:14px 18px}.inner p:last-child,.box p:last-child{margin-bottom:0}
code,pre{font:14px/1.6 monospace;white-space:pre-wrap}hr{border:0;border-top:1px solid var(--line);margin:23px 0}
.row{margin:15px 0}.row input{flex:1;min-width:180px;padding:10px}.mini{padding:5px 9px;margin:2px;font-size:14px}
.bar{height:8px;background:#e5ece6;margin:6px 0 16px}.bar i{display:block;height:100%;background:#14725d}
.chip{font-size:12px;display:inline-block;background:#e8efe8;color:#175445;border-radius:5px;padding:3px 6px}
.summary{border-left:3px solid #167560;padding:9px 16px;margin:10px 0 15px;background:#edf6ef}
#output{min-height:280px}.page{font-size:14px;display:flex;align-items:center;gap:10px;margin:18px 0;flex-wrap:wrap}.page button:disabled{opacity:.45;cursor:default}
@media(max-width:760px){body{font-size:15px}.wrap,main{width:calc(100% - 28px)}.stats{grid-template-columns:repeat(2,1fr)}.stats div{padding:12px}.stats b{font-size:27px}.grid{display:block}.grid .box{margin-bottom:12px}.box,article{padding:16px}article{font-size:16px}.inner{padding:12px}nav button{padding:7px 8px;font-size:14px}h3{font-size:19px}.row select{width:100%}header{padding:16px 0}main{padding-top:15px}}
@media print{header{background:white;color:#173339}header p,header small{color:#173339}nav,.row,.page{display:none}.box,article{padding:0;border:0}.wrap,main{width:100%}}
</style></head>
<body><header><div class="wrap"><div class="ss"><small>Voynich research &nbsp; / &nbsp; Senior v9.3 &nbsp; · &nbsp; 21 December 2026</small><span>Candidate only &nbsp; · &nbsp; v9.2 remains active</span></div>
<h1>Recurring passages and shared evidence</h1>
<p>Follow a finding back to the manuscript, compare interpretations and see where the evidence runs out.</p></div></header>
<nav aria-label="Reader sections"><div id="nav" class="wrap"></div></nav>
<main id="main"></main>
<footer class="wrap">Senior v9.3 · Pending author decision. No activation or new investigation. All data shown here are embedded. Links marked [online] open the repository and require access. Archived status statements retain their original dates. The photographic register gives measurements and source addresses. The original photographs remain in their evidence archives.</footer>
<script id="db" type="application/json">__DATA__</script>
<script>
"use strict";
const $=id=>document.getElementById(id),{C,E,L,R,P,N,D,G}=JSON.parse($('db').textContent),S=Object.fromEntries(E.studies.map(x=>[x.study,x])),series=Object.fromEntries(E.series.map(x=>[x.code,x]));
const esc=s=>String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;'),num=n=>Number(n).toLocaleString('en-US');
const byId={},byLine={},same={},photos={};
const key=r=>r[0]+'-'+r[1], add=(o,k,x)=>(o[k]||(o[k]=[])).push(x);
for(let r of R){byId[key(r)]=r;if(r[5])add(same,r[5],r);for(let l of new Set(r[4].split(/[+ ]/).map(z=>z.split('@')[0])))add(byLine,l,r)}
for(let x of P)add(photos,x.line,x);
const btn=(t,method,v='',cl='mini')=>'<button class="'+cl+'" onclick="'+method+'(decodeURIComponent(\''+encodeURIComponent(v).replace(/'/g,'%27')+'\'))">'+esc(t)+'</button>';
const main=$('main'),sections=['Overview','Synthesis','Studies','Questions','Claims','Manuscript','Photographs','Negative results'];
let section=0,results=[],page=0,renderRow,last='';
function label(k){return S[k]?S[k].title:k}
function study(k){return btn(label(k),'openStudy',k)}
function source(k){return '<a target="_blank" rel="noopener noreferrer" href="'+S[k].url+'">Study files [online]</a>'}
function pill(t){return '<span class="chip">'+esc(t)+'</span>'}
function go(i,arg=''){
 section=+i;$('nav').innerHTML=sections.map((x,j)=>btn(x,'go',j,j===section?'on':'')).join('');
 main.innerHTML='';[overview,reading,studies,register,register,manuscript,photo,negative][section](arg);
 window.scrollTo(0,0)
}
function openStudy(k){go(2,k)}
function jumpLine(l){go(5,l)}
function jumpPhoto(l){go(6,l)}
function jumpNeg(k){go(7,k)}
function jumpId(k){go(k[0]==='r'?3:4,k)}
function readDoc(i){go(1,+i)}
function linkIds(a){return (a||[]).map(k=>btn(k,'jumpId',k)).join('')}
function overview(){
 let biggest=E.totals;
 main.innerHTML='<small>Scientific assessment</small><h2>What can we locate without the match?</h2><p>Physical openings vary within repeated sequences. Finding the same sequence elsewhere from its surroundings remains unresolved. Several studies return to the very same ink.</p>'+
 '<div class="stats">'+[['11','Investigations'],[num(biggest.records),'Selected source records'],[num(biggest.lines),'Lines touched by those records'],['398 + 56','Questions and claim treatments']].map(([v,t])=>'<div><b>'+v+'</b>'+t+'</div>').join('')+'</div>'+
 '<div class="grid"><div class="box"><small>IPR-1 · Inconclusive</small><h3>Documented starts found in the first 100</h3>'+
 [['Combined method',1],['Simple comparator',4]].map(([t,n])=>'<div class="ss">'+t+'<b>'+n+' / 76</b></div><div class="bar"><i style="width:'+n/76*100+'%"></i></div>').join('')+
 '<p>Only 38 comparisons qualified. We tested both directions. All 38 pairs connect through shared sheets. The result cannot establish reliable transfer or exclude it.</p>'+study('passage-ipr-1')+btn('Read the synthesis','readDoc',0)+'</div>'+
 '<div class="box"><small>Explore the underlying material</small><h3>Different records, same addresses</h3>'+
 [['f75v.47','Six uses of one M-1 pair'],['f75v.44','Three openings on one line'],['f108v.52','One correct list among 11,008 blanks'],['f113v.49','The graph’s one supported pair']].map(([l,t])=>'<p>'+btn(l,l==='f75v.44'?'jumpPhoto':'jumpLine',l==='f75v.47'?'IPR-901':l)+' '+t+'</p>').join('')+
 '<p class="quiet">Choose a line to inspect recorded groups, measurements and reused locations.</p></div></div>'+
 '<div class="note">Senior v9.2 remains active. No historical verdict has changed. Study 17, reconstruction and the successive-line proposal remain on hold.</div>'+
 '<h3>What changed in this review?</h3><div class="grid">'+['question','claim'].map((x,i)=>{let a=C.summary[x+'_treatments'];return '<div class="box">'+btn(i?'56 claim treatments':'398 questions','go',i+3)+'<p>'+a.scope_update+' bounded updates · '+a.methodological_context+' methodological links · '+a.outside_scope+' outside scope</p></div>'}).join('')+'</div>'
}
function reading(i){i=Number(i)||0;main.innerHTML='<div class="flex">'+D.map(([title],j)=>btn(title,'readDoc',j,'mini '+(i===j?'on':''))).join('')+'</div>'+(i>=3?'<div class="note">Historical text. Earlier status statements belong to this release. Linked illustrations and supporting material require repository access.</div>':'')+'<article>'+D[i][1]+'</article>'}
function finding(k,expand=false){let x=C.findings[k];return '<details '+(expand?'open':'')+'><summary>'+pill(k)+' '+esc(x.title)+'</summary><div class="inner">'+study(x.study_id)+'<p>'+esc(x.finding)+'</p><p class="summary">'+esc(x.limit)+'</p><p class="quiet">'+esc(x.sources.join(' · '))+'</p>'+linkIds(x.question_ids)+linkIds(x.claim_ids)+'</div></details>'}
function studies(k){
 if(!S[k])k=E.studies[0].study;
 let y=S[k],d=C.studies[k],a=E.series.filter(x=>x.study===k);
 main.innerHTML='<small>Eleven investigations</small><h2>'+esc(y.title)+'</h2><div class="flex">'+E.studies.map(x=>btn(x.title,'openStudy',x.study,'mini '+(k===x.study?'on':''))).join('')+'</div><div class="box">'+source(k)+' &nbsp; '+btn('Reassessment','readDoc',1)+btn('Negative results','jumpNeg',k)+
 '<p>'+num(y.records)+' selected rows touch '+num(y.lines)+' lines. Of the rows, '+num(y.reused_records)+' have matching span collections in another study.</p><div class="quiet">'+esc(y.archive)+'<br>SHA-256 · '+esc(y.sha256)+'</div></div>'+
 d.finding_ids.map(f=>finding(f,true)).join('')+
 '<h3>Source tables</h3>'+a.map(x=>'<details><summary>'+pill(x.code)+' '+esc(x.source)+' · '+num(x.records)+'</summary><div class="inner"><p>'+esc(x.selection)+'</p>'+btn('Explore records','jumpLine',x.code+'-')+'</div></details>').join('')+
 '<h3>Shared material with other studies</h3><p class="quiet">Intersections count recorded material in both selections. Reuse does not establish independent confirmation.</p><div class="scroll"><table><tr><th>Study</th><th>Lines</th><th>Groups</th><th>Character positions</th><th>Span collections</th></tr>'+
 E.pairwise.filter(x=>x.left===k||x.right===k).map(x=>'<tr><td>'+study(x.left===k?x.right:x.left)+'</td>'+[x.lines,x.groups,x.characters,x.footprints].map(t=>'<td>'+num(t)+'</td>').join('')+'</tr>').join('')+'</table></div>'
}
function field(title,prompt,opts=[],defaultOption=''){
 return '<h2>'+esc(title)+'</h2><div class="row"><input id="query" type="search" placeholder="'+esc(prompt)+'" aria-label="'+esc(prompt)+'">'+(opts.length?'<select aria-label="Filter results" id="filter">'+opts.map(([v,t])=>'<option value="'+esc(v)+'" '+(v===defaultOption?'selected':'')+'>'+esc(t)+'</option>').join('')+'</select>':'')+'<button id="clear">Reset</button></div>'
}
function indexed(initial,refresh){
 $('query').value=initial||'';let timer;
 $('query').oninput=()=>{clearTimeout(timer);timer=setTimeout(()=>{if($('query')&&$('query').oninput===handler)refresh()},110)};
 let handler=$('query').oninput;
 $('query').onkeydown=e=>{if(e.key==='Enter'){clearTimeout(timer);refresh()}};
 if($('filter'))$('filter').onchange=refresh;
 $('clear').onclick=()=>{clearTimeout(timer);$('query').value='';if($('filter'))$('filter').selectedIndex=0;refresh();$('query').focus()};refresh()
}
function pages(items,fn,hdr=''){
 results=items;renderRow=fn;last=hdr;page=0;showPage(false)
}
function showPage(move){
 let n=results.length,w=24,start=page*w,bar='<div class="page"><b aria-live="polite">'+(n?num(start+1)+'–'+num(Math.min(n,start+w))+' of '+num(n):'No matching rows')+'</b>'+(n>w?'<button onclick="page--;showPage(true)" '+(!page?'disabled':'')+'>Previous</button><button onclick="page++;showPage(true)" '+(start+w>=n?'disabled':'')+'>Next</button>':'')+'</div>';
 $('output').innerHTML=last+bar+results.slice(start,start+w).map(renderRow).join('')+(n>w?bar:'');
 if(move)$('output').scrollIntoView()
}
function matches(x,q){return !q||JSON.stringify(x).toLowerCase().includes(q)}
const treatments={scope_update:'Bounded update',methodological_context:'Methodological context',outside_scope:'Outside scope'};
function register(initial){
 let arr=Object.values(section===3?C.questions:C.claims);
 main.innerHTML='<small>Reconciliation · Historical decisions retained</small>'+field(section===3?'398 scientific questions':'56 claim treatments','Search ID, wording or finding',[['','All treatments'],...Object.entries(treatments)])+
 '<p class="quiet">The recorded disposition is inherited. The candidate adds a scope note and links to the relevant findings. Open a row to inspect its sources.</p><div id="output"></div>';
 indexed(initial,()=>{
 let q=$('query').value.toLowerCase().trim(),k=$('filter').value,exact=arr.some(x=>x.id.toLowerCase()===q);
 let a=arr.filter(x=>(!k||x.treatment===k)&&(exact?x.id.toLowerCase()===q:matches(x,q)||x.finding_ids.some(i=>matches(C.findings[i],q))));
 pages(a,x=>'<details '+(a.length===1?'open':'')+'><summary>'+pill(x.id)+' '+esc(x.title)+' <span class="quiet"> · '+esc(treatments[x.treatment])+'</span></summary><div class="inner"><small>Recorded disposition</small><p><b>'+esc(x.disposition)+'</b></p><p>'+esc(x.interpretation)+'</p><div class="summary"><small>Candidate · '+esc(treatments[x.treatment])+'</small><p>'+esc(x.reason)+'</p></div>'+x.finding_ids.map(t=>finding(t)).join('')+(x.related_questions&&x.related_questions.length?'<p>Earlier question links</p>'+linkIds(x.related_questions):'')+'<p class="quiet">Original record SHA-256 · '+esc(x.source_sha256)+'</p></div></details>')
 })
}
function lineCard(l){
 let x=L[l],ps=photos[l]||[];
 return '<div class="box"><div class="ss"><h3 style="margin:0">'+esc(l)+'</h3>'+pill(x.sheet+' · Hand '+x.hand)+'</div><p class="quiet">'+num(x.records)+' indexed rows · '+x.studies.length+' studies · '+x.edges.length+' direct links</p><div class="flex">'+(x.words||[]).map(([i,start,end,w])=>btn(i+' '+w,'jumpLine',l+':'+i)).join('')+'</div><p class="quiet">Select a recorded group to restrict the rows to spans touching it. This shows locations from the main reading.</p>'+
 (ps.length?btn('Photo observations ('+ps.length+')','jumpPhoto',l):'')+x.studies.map(study).join('')+'</div>'
}
function spanMarkup(span){
 return span.split(' ').map(x=>x.split('+').map(t=>{let [l,s]=t.split('@');return btn(l,'jumpLine',l)+' <code>@'+esc(s)+'</code>'}).join(' + ')).join(' &nbsp; ↔ &nbsp; ')
}
function record(r,open){
 let id=key(r),t=series[r[0]],g=G[id],u=same[r[5]]||[];
 return '<details '+(open?'open':'')+'><summary>'+pill(id)+' '+esc(label(t.study))+' · <code>'+esc(r[4])+'</code> '+(u.length?pill(u.length+' uses'):'')+'</summary><div class="inner"><p>'+spanMarkup(r[4])+'</p><p>'+esc(r[3])+'</p><p class="quiet">'+esc(t.selection)+'</p>'+
 (u.length?'<div class="summary">Same full span collection · '+u.map(o=>btn(key(o),'jumpLine',key(o))).join('')+'</div>':'')+
 (g?'<p>Starts '+esc(g[0])+' and '+esc(g[1])+' · '+esc(g[2])+' · costs '+esc(g[3])+' · '+esc(g[4])+'-start component · '+esc(g[5])+' · partition '+esc(g[6])+' · copy screen '+(g[7]==='1'?'passed':'failed')+' · block '+esc(g[8])+'</p>':'')+
 '<p>'+study(t.study)+' '+source(t.study)+'</p><p class="quiet">'+esc(t.source)+' · row '+r[1]+(r[2]?' · source ID '+esc(r[2]):'')+'</p></div></details>'
}
function manuscript(initial){
 main.innerHTML='<small>3,986 retained lines · 58,615 selected rows</small>'+field('Manuscript locations','Line, group or record ID',[['','All selected rows'],['reuse','Repeated full span collections'],...E.series.map(x=>[x.code,x.code+' · '+label(x.study)])])+
 '<div class="flex">'+['f75v.47','f75v.44','f108v.52:3','IPR-901','TEST-39'].map(s=>btn(s,'jumpLine',s)).join('')+'</div>'+
 '<p class="quiet">Search a line such as f108v.52, add a group number with a colon, or enter a record ID. An @ interval counts transliteration characters from zero, excluding its end. A plus sign joins fragments. Rows can share material even when their endpoints differ. Membership in a comparison does not imply a match. The copy screen checks for duplicates. Only test pairs that passed the copy screen entered the primary retrieval test.</p><div id="output"></div>';
 indexed(initial||'f75v.47',()=>{
 let q=$('query').value.trim(),k=$('filter').value,l=q.split(':')[0].toLowerCase(),x=L[l],id=q.toUpperCase(),a,h='',ok=r=>!k||(k==='reuse'?!!r[5]:r[0]===k);
 if(x){
  h=lineCard(l);a=(byLine[l]||[]).filter(ok);
  if(q.includes(':')){
   let w=(x.words||[]).find(w=>w[0]===Number(q.split(':')[1]));
   if(!w){a=[];h+='<p>That group number is absent from this line.</p>'}
   else {let [i,b,e,word]=w;
    h+='<div class="summary">Touching '+esc(l)+', group '+i+' · <b>'+esc(word)+'</b> '+btn('Whole line','jumpLine',l)+'</div>';
    a=a.filter(r=>r[4].split(/[+ ]/).some(t=>{let [line,ran]=t.split('@');if(line!==l)return false;let [s,u]=ran.split('-').map(Number);return s<e&&u>b}))
   }
  }
 }else if(byId[id]){a=[byId[id]].filter(ok)}
 else if(q.toLowerCase().startsWith('f')&&!q.includes('-')){
   let arr=Object.keys(L).filter(l=>l.toLowerCase().startsWith(q.toLowerCase())&&(!k||(byLine[l]||[]).some(ok)));pages(arr,y=>'<div>'+btn(y,'jumpLine',y)+' '+L[y].records+' indexed rows</div>');return
 }else{a=R.filter(r=>ok(r)&&(!q||key(r).startsWith(id)||r[4].toUpperCase().includes(id)||r[2]===q));if(!q)h='<details><summary>All retained lines, including those outside the selections</summary><div class="inner">'+Object.keys(L).map(v=>btn(v,'jumpLine',v)).join('')+'</div></details>'}
 pages(a,r=>record(r,a.length===1),h)
 })
}
function studyOptions(){return [['','All studies'],...E.studies.map(x=>[x.study,x.title])]}
function photo(initial){
 main.innerHTML='<small>Photographic register · archived measurements</small>'+field(num(P.length)+' observations','Line, site, scan ID or reading',studyOptions())+
 '<p class="quiet">These are measurements and reader notes from selected photographs. Nearby and repeated sites can share pixels. Ranges describe settings in each source. Open the study files for the corresponding images and protocols.</p><div id="output"></div>';
 indexed(initial,()=>{let q=$('query').value.toLowerCase().trim(),k=$('filter').value,exact=P.some(x=>x.line.toLowerCase()===q);
 let a=P.filter(x=>(!k||k===x.study_id)&&(exact?x.line.toLowerCase()===q:matches(x,q)));
 pages(a,x=>'<details '+(a.length===1?'open':'')+'><summary>'+pill(x.line)+' '+esc(x.site)+' · '+esc(x.kind)+(x.width_px?' · '+esc(x.width_px)+' px':'')+' <span class="quiet"> · '+esc(label(x.study_id))+'</span></summary><div class="inner">'+
 '<p>'+esc(x.detail)+'</p><p>'+(x.low_px&&x.high_px?'Range '+esc(x.low_px)+'–'+esc(x.high_px)+' px · ':'')+'Yale '+esc(x.yale_id)+' · x '+esc(x.x||'—')+' · y '+esc(x.y||'—')+'</p><p class="summary">'+esc(x.limitation)+'</p>'+
 (L[x.line]?btn(x.line,'jumpLine',x.line):'')+study(x.study_id)+' '+source(x.study_id)+'<p class="quiet">'+esc(x.observation_id)+' · '+esc(x.source_member)+' · row '+esc(x.source_row)+'<br>'+esc(x.related_sources)+'<br>TIFF SHA-256 · '+esc(x.tiff_sha256)+'</p></div></details>')
 })
}
function negative(k){
 main.innerHTML='<small>Null results, limitations and failed comparisons</small>'+field(num(N.length)+' recorded contrasts','Search method, address or result',studyOptions(),k)+'<p class="quiet">Each entry has its own scope. A failed test can reflect limited information, weak controls or a lack of independent cases.</p><div id="output"></div>';
 indexed('',()=>{let q=$('query').value.toLowerCase().trim(),filter=$('filter').value;
 pages(N.filter(x=>(!filter||x.study_id===filter)&&matches(x,q)),x=>'<details><summary>'+pill(x.finding_id)+' '+esc(x.question)+' <span class="quiet"> · '+esc(label(x.study_id))+'</span></summary><div class="inner"><b>'+esc(x.kind)+'</b><p>'+esc(x.result)+'</p><p class="summary">'+esc(x.limitation)+'</p>'+study(x.study_id)+' '+source(x.study_id)+'<p class="quiet">'+esc(x.source_member)+' · '+esc(x.source_rows)+'<br>'+esc(x.related_sources)+'</p></div></details>')
 })
}
go(0);
</script></body></html>"""
out=root/'Voynich_Index_v9.3_CANDIDATE.html'
out.write_bytes(html.replace('__DATA__',data).encode('utf8'))
print(out.name,out.stat().st_size,'bytes')
