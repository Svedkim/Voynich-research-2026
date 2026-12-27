"""Python 3.10+. Rebuild from the exact source tables in Sources.zip or use
python build.py --archives /path/to/reassembled/archives to verify and restage.
Archive names are in Sources.csv. The upstream repositories remain untouched.
"""
import argparse,csv,hashlib,io,itertools,json,re,zipfile
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parent
def digest(x):return hashlib.sha256(x).hexdigest()
args=argparse.ArgumentParser()
args.add_argument('--archives',type=Path)
args.add_argument('--output',type=Path,default=root)
args=args.parse_args();out=args.output;out.mkdir(parents=True,exist_ok=True)
catalog=list(csv.DictReader((root/'Sources.csv').open(encoding='utf-8')))
source={r['source_member']:r for r in catalog}
if args.archives:
 for archive,group in itertools.groupby(sorted(catalog,key=lambda q:q['archive']),key=lambda q:q['archive']):
  j=list(group);p=args.archives/archive
  assert digest(p.read_bytes())==j[0]['archive_sha256'],archive
 with zipfile.ZipFile(out/'Sources.zip','w') as z:
  for r in catalog:
   m=r['source_member']
   with zipfile.ZipFile(args.archives/r['archive'])as a:b=a.read(m)
   assert digest(b)==r['sha256'],m
   z.writestr(zipfile.ZipInfo(m),b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
z=zipfile.ZipFile((out if args.archives else root)/'Sources.zip')
@lru_cache(None)
def load(m):
 b=z.read(m);assert digest(b)==source[m]['sha256'],m
 t=list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t' if m.endswith('.tsv') else ','))
 assert len(t)==int(source[m]['records'])
 for j,r in enumerate(t,1):r['_m']=m;r['_r']=j
 return t
def choose(m,**kwargs):
 return [r for r in load(m)if all(r[k]==str(v) for k,v in kwargs.items())]
def one(m,**kwargs):
 rows=choose(m,**kwargs)
 assert len(rows)==1,(m,kwargs,len(rows))
 return rows[0]
def key(r):return r['_m']+'#'+str(r['_r'])
def related(rows):return ' '.join(key(r)for r in rows)
def write(name,rows):
 with (out/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def pack(numbers):
 t=sorted(set(numbers));a=[]
 for k,g in itertools.groupby(enumerate(t),lambda p:p[1]-p[0]):
  v=[x[1]for x in g];a.append(str(v[0])if len(v)==1 else f'{v[0]}-{v[-1]}')
 return ','.join(a)
def fields(r,cols):return ' • '.join(k+'='+r[k]for k in cols.split() if r.get(k,'')!='')
def mid(r,k='y'):return '%g'%((int(r[k+'0'])+int(r[k+'1']))/2)
def scanid(filename):return re.search(r'(\d{7})\.tif',filename)[1]
photos=[];digests={};counter=Counter()
def add(r,scan,kind,site,detail,limit,*,line=None,x=None,y=None,width=None,lo=None,hi=None,rels=(),anchor=True):
 m=r['_m'];s=source[m]['study_id'];lin=line or r['line']
 file=next(scan[k]for k in ('filename','source','scan','yale_file')if scan.get(k))
 sha=next(scan[k]for k in ('extracted_sha256','sha256','source_sha256','tiff_sha256')if scan.get(k))
 yi=scanid(file);assert len(sha)==64 and digests.setdefault(yi,sha)==sha
 x=r.get('x','')if x is None else x;y=r.get('y','')if y is None else y
 if width is not None and lo is not None and hi is not None and str(width)!='':
  assert float(lo)<=float(width)<=float(hi),(key(r),width,lo,hi)
 counter[m]+=1
 ob='ph-'+m.split('/')[0]+'-'+m.split('/')[1]+'-'+Path(m).stem+'-'+str(r['_r']).zfill(4)
 photos.append(dict(observation_id=ob,study_id=s,kind=kind,line=lin,site=site,x=x,y=y,width_px=width,low_px=lo,high_px=hi,detail=detail,limitation=limit,yale_id=yi,tiff_sha256=sha,source_member=m,source_row=r['_r'],related_sources=related([t for t in [scan,*rels]if t is not r]),coordinate_key=f'{yi}@{x},{y}'if anchor and x!=''and y!=''else '',line_key=lin))
def face(r):return r['line'].split('.')[0]
for r in load('Quire_M/photo/locations.csv'):
 lin=r['site'].split(':')[0];sc=one('Quire_M/photo/source.tsv',folio_hints=lin.split('.')[0])
 reads=[a for k in 'ABC'for a in choose('Quire_M/photo/reader'+k+'.csv',tile=r['tile'])]
 add(r,sc,'blind crop',r['tile']+' '+r['site'],' • '.join(a['_m'][-5]+'='+a['call']for a in reads)+' • '+fields(r,'x1 y1'),'Shared model and scans. K04 has two reader C entries.',line=lin,x=r['x0'],y=r['y0'],rels=reads,anchor=False)
def scan13(r):return one('Study13/sources/provenance.csv',page=face(r))
for r in load('Study13/records/lines.csv'):
 add(r,scan13(r),'located row',r['reader'],fields(r,'x1 y1 confidence observation'),'Guided by transcription.',x=r['x0'],y=r['y0'],anchor=False)
for r in load('Study13/analysis/comparison.csv'):
 kw={k:r[k]for k in 'id side end line'.split()};p=one('Study13/records/probes.csv',**kw)
 t=choose('Study13/analysis/sensitivity.csv',**kw,min_dark=2,radius=8);assert len(t)==27
 w=[int(a['clip'])for a in t]
 add(r,scan13(r),'internal endpoint',r['line']+'@'+r['offset'],fields(r,'id side end nearby reference shorter tied')+' • '+fields(p,'control_x control_y0 control_y1'),'Selected pair. Width capped at 17 px. Centre y is the band midpoint.',x=p['x'],y=mid(p),width=r['clip'],lo=min(w),hi=max(w),rels=[p,*t])
for name in ['local_olchedy','variable_divisions']:
 for r in load('Study13/analysis/'+name+'.csv'):
  pos=r.get('offset')or str(int(r['start'])+2)
  add(r,scan13(r),name,r['line']+'@'+pos,fields(r,'main_groups main_division nearby position main IT RF ZL_split'),'Selected photographs. Nine settings. No reading adjudication.',width=r['width'],lo=r['low'],hi=r['high'])
for r in load('Study13/readers/focal/gaps.csv'):
 add(r,scan13(r),'focal gap',r['site'],fields(r,'x0 x1'),'Guided nine-setting measurement. Sites overlap other series.',x=r['x_anchor'],y=r['y_centre'],width=r['width'],lo=r['min'],hi=r['max'])
for r in load('Study13/readers/second/measurements.csv'):
 t=[int(r['width_'+a])for a in ['110','130','150']]
 add(r,scan13(r),'reader check',r['locus'],r['class'],'Same image. Threshold 130 and range over three thresholds. Centre y is the band midpoint.',x=r['anchor_x'],y=mid(r),width=t[1],lo=min(t),hi=max(t))
for r in load('Study15/analysis/openings.csv'):
 p=one('Study15/records/placements.csv',id=r['id'],side=r['side'],line=r['line']); sc=one('Study15/records/scans.csv',filename=p['scan'])
 add(r,sc,'probe '+r['id'][0],r['location'],fields(r,'id side probe main marked flag local local_flag R1 R2'),'Raw standard width. Flagged runs may miss ink. Repeated probes and readers share a site.',width=r['raw'],lo=r['low'],hi=r['high'],rels=[p])
for r in load('Study15/analysis/adjacent.csv'):
 p=one('Study15/records/placements.csv',id=r['id'],side=r['side'],line=r['line'])
 add(r,one('Study15/records/scans.csv',filename=p['scan']),'adjacent check',r['line']+'@'+r['previous_offset'],fields(r,'id side target recorded positive27'),'Selected U placements. Width is the preceding internal opening.',width=r['previous'],rels=[p])
def scan16(r):return one('Study16/witness/index.tsv',folio_hints=face(r))
for name in ['openings','reference_openings','reference_spaces','reference_continuations']:
 for r in load('Study16/photo/'+name+'.csv'):
  refs=choose('Study16/masked/grades.csv',line=r['line'],i=r['i'])if name=='openings'else []
  add(r,scan16(r),name,fields(r,'i contact name form copy'),fields(r,'space zeros27')+(' • '+fields(refs[0],'A B')if refs else ''),'Guided band. Stroke interference can reverse comparisons. 27 settings.',width=r['px'],lo=r['min27'],hi=r['max27'],rels=refs)
for r in load('Study16/photo/bands.csv'):
 add(r,scan16(r),'narrow bands',fields(r,'name i'),fields(r,'middle12 lower12'),'Same sites revisited at two other heights. Standard width shown.',width=r['standard'])
for r in load('Study16/photo/forms.csv'):
 add(r,scan16(r),'character envelope',fields(r,'character i'),fields(r,'x1 span observation envelope body_height dark_fraction'),'Approximate boundaries on selected forms.',x=r['x0'],y=r['min_y'],anchor=False)
for r in load('Study16/layout/adjacent.csv'):
 add(r,scan16(r),'layout gap',r['line']+'@'+r['offset'],fields(r,'transition main IT RF ZL_split'),'Guided. Range over 27 settings.',width=r['width'],lo=r['low27'],hi=r['high27'])
for r in load('Study16/layout/position.csv'):
 add(r,scan16(r),'line geometry',fields(r,'band row'),fields(r,'last_x row_span core_start_percent core_end_percent'),'Band selected after seeing the manuscript.',x=r['first_x'],y=r['body_y'],anchor=False)
for file in ['sources_context','sources_layout']:
 for r in load('Study16/witness/'+file+'.csv'):
  add(r,r,'witness crop',r['crop'],fields(r,'x1 y1 note'),'Guided contextual image, not an independent reading.',x=r['x0'],y=r['y0'],anchor=False)
def scan108(r):return one('F108/layout/sources.csv',side=face(r))
for name in ['openings','reference_spaces','supplement']:
 for r in load('F108/ink/'+name+'.csv'):
  refs=choose('F108/masked/results.csv',line=r['line'],group=r['group'],i=r['i'])if name=='openings'else []
  add(r,scan108(r),name,r['line']+'@'+r['offset'],fields(r,'group i space before after main IT RF ZL_split zeros27')+(' • '+fields(refs[0],'A B')if refs else ''),'Guided. Repeated leaf. Width range over 27 settings.',width=r['px'],lo=r['min27'],hi=r['max27'],rels=refs)
for r in load('F108/layout/probes.csv'):
 add(r,scan108(r),'line geometry',r['line'],fields(r,'x_left y_left x_right y_right'),'Guided centre and outer probes.',x=r['x_mid'],y=r['y_mid'],anchor=False)
for r in load('F108/layout/stars.csv'):
 add(r,scan108(r),'star location',r['line'],fields(r,'appearance other_plausible_row'),'Potential row association only.',x=r['x_star'],y=r['y_star'],anchor=False)
for r in load('Combo/ink/openings.csv'):
 lin=r['row'];s=one('Combo/ink/sites.csv',row=lin)
 add(r,one('Combo/ink/sources.csv',side=lin.split('.')[0]),'pair gap',fields(r,'cell division'),fields(s,'anchor middle last'),'Selected f108 examples. A–D label the last two groups only.',line=lin,width=r['px'],lo=r['min27'],hi=r['max27'],rels=[s])
for r in load('Combo/neighbours/crops.csv'):
 add(r,r,'neighbour crop',r['locus'],fields(r,'first triple x1 y1'),'Guided comparisons.',line=r['locus'].split(',')[0],x=r['x0'],y=r['y0'],anchor=False)
for mod,k in [('photo','line'),('five','site')]:
 base='Place/'+mod+'/'
 for r in choose(base+'gaps.csv',height=24,threshold=130,dy=0,dx=0):
  lin=r[k].split(':')[0];p=one(base+'sites.csv',**{k:r[k]});ss=choose(base+'gaps.csv',tag=r['tag'],**{k:r[k]})
  vals=[int(x['gap'])for x in ss];assert len(vals)==81
  add(r,one(base+'sources.csv',side=lin.split('.')[0]),mod+' gap',r[k]+' '+r['tag'],fields(p,'case first text'),'Same f108 images. Standard 24 px band and range over 81 settings.',line=lin,width=r['gap'],lo=min(vals),hi=max(vals),rels=[p])
for name in ['gaps','clips']:
 for r in load('Bridge/ink/'+name+'.csv'):
  s=one('Bridge/ink/sites.csv',line=r['line'])
  add(r,one('Bridge/ink/sources.csv',folio_hints=face(r)),'regional '+('clip'if name=='clips'else 'gap'if r['gap']else 'edge'),fields(r,'after_group edge contact'),fields(r,'preceding next blocked'),'Guided. Start and stop locate edges with no gap. Settings may intercept ink.',width=r['gap'],lo=r['minimum'],hi=r['maximum'],rels=[s],anchor=bool(r['gap']))
assert len(set(x['observation_id']for x in photos))==len(photos)
write('Photographic_Observations.csv',photos)
neg=[]
def finding(id,typ,q,res,limit,rows,other=()):
 m=rows[0]['_m'];assert all(r['_m']==m for r in rows)
 neg.append(dict(finding_id='N-'+id,study_id=source[m]['study_id'],kind=typ,question=q,result=res,limitation=limit,source_member=m,source_rows=pack(r['_r'] for r in rows),related_sources=related(other)))
a=choose('Quire_M/controls/coverage.csv',panel='combined050')
assert len(a)==5 and all(t['full']=='0' for t in a)
finding('QM','coverage','Do the combined controls cover the assigned sheets?','Zero of five sheets met full combined050 coverage.','The physical effect remains confounded by volume, vocabulary and proximity.',a)
kw=dict(scope='distinct_lines',rule='qualifying',minimum=30)
finding('12','control','Do long matches separate from pair-preserving rearrangements?','92 line pairs fall inside the range 63–116 of 12 constrained draws. Simpler rearrangements gave 5–23.','Low movement and retained endpoints limit this control. No claim of full explanation.',choose('Study12/control/euler_summary.csv',**kw),choose('Study12/control/summary.csv',**kw))
a=load('Study13/analysis/comparison.csv')
assert sum(r['shorter']=='27' for r in a)==38
finding('13','sensitivity','Are all internal endpoints tighter than a nearby separation?','38 of 40 retain the ordering over all 27 settings. Exceptions at f83v.14 and f112v.34.','The 14 shortlisted pairs and reference gaps were selected.',a)
finding('14','control','Do adjacent unmatched cuts exceed a local reference?','216 of 283 are one character apart. The eight-character context model predicts 215.5012.','Conditioned on a unique substitution-only alignment and one exclusive break per side.',[load('Study14/control_edited/references.csv')[j]for j in [0,1,6]])
a=[r for r in load('Study15/analysis/pairs.csv') if r['id'].startswith('X')]
assert sum(r['standard']=='+' for r in a)==17 and sum(r['positive27']=='27'for r in a)==11
finding('15','sensitivity','Is the standard contrast invariant for the exact pairs?','17 of 19 agree at standard settings. Eleven agree at every setting. X11 ties and X12 is uncertain.','Low contrast can hide ink. Reused probes and selected pairs limit inference.',a,choose('Study15/analysis/openings.csv',line='f8v.7'))
a=choose('Study16/sheets/effects.csv',reference='opposite')
finding('16','sensitivity','Is M-1 always the highest ranked leaf pair?','First of 45 on the primary rule, third on the stricter rule, eleventh on strict removal of target lines.','The same leaves and focal overlaps recur. Selection and matching limits remain.',[a[0],a[1],a[9]])
finding('16b','measurement','Does the 9 px gap settle the f84r.22 division?','At the same anchor each narrower band gives 18 px.','Stroke interference from above. No transcription correction.',choose('Study16/photo/bands.csv',line='f84r.22',i=2))
a=choose('F108/census/rectangles.csv',version='main',minimum=30)
finding('108','sensitivity','Does the focal rectangle survive whole endpoints?','One of four focal edges remains at the 30-character threshold.','Repeated leaf and outcome-sensitive endpoint rule.',[a[0],a[1]])
a=one('Combo/support/missing.csv',reading='main',missing='qokeedy chedy qokeedy')
finding('D','structural zero','Can face-preserving pair controls test the absence of D?','The two required pairs occur on 7 and 9 faces with no face shared. D is forced absent.','Applies to the focal triple. The final two groups do occur together.',[a],choose('Combo/direct/totals.csv',version='main',scope='within',target='D'))
for k,letter in enumerate('de'):
 a=one('Place/predict/contrasts.csv',reading='main',letter=letter,baseline='B',candidate='PN')
 finding('LP'+letter,'transfer','Does masked placement improve prediction for '+letter+'?',f"Gain {float(a['gain']):.5f}, interval {float(a['lo']):.5f} to {float(a['hi']):.5f}. Improved on {a['positive']} of 16 sheets.",'The interval crosses zero. Later exploratory features answer a different question.',[a])
finding('M1','control','Is a four-line cover unique to the observed arrangement?','454 of 999 fixed-length adjacent-pair draws produced a cover somewhere.','Occurrence anywhere and recovery at a supplied address have different denominators.',choose('Bridge/cover/summary.csv',model='pairs_fixed',metric='any_cover'))
a=load('Bridge/recovery/facewide.csv');b=[r for r in a if r['clean']=='1']
assert len(b)==11008 and sum(r['contains']=='1'for r in b)==1 and sum(r['n']=='1'for r in b)==731
finding('M1b','failed recovery','Does a singleton identify the hidden four?','0 of 731 singleton lists succeeded. One inclusion among 11,008 eligible blanks, the motivating f108v.52 case.','Blanks on a line share a list. The supplied-donor example assumes the order and adjacent-pair restriction.',b,choose('Bridge/recovery/conditional.csv',reading='main',donors='33_then_38'))
finding('M1c','failed transfer','Did whole-sheet withholding recover complete windows?','No complete top prediction from four procedures across 13,962 triples and 11,011 fours.','Overlapping windows share material. Separate exclusions from the facewide exercise.',choose('Bridge/recovery/summary.csv',subset='clean'))
a=[one('IPR-1/results/summary.csv',cohort='strict',aggregation='directed',arm=k)for k in ['ABCDE','Z']]
finding('IPR','inconclusive','Can the combined method retrieve documented addresses?','One top-100 target of 76 against four for the comparator. No top-ten target for either.','Only 38 pairs and one cluster under sheet merging. This does not rule out retrieval.',a)
finding('IPRb','inconclusive','Do page paths outperform controlled networks?','Top five within a panel reached 11.81% against 11.31% for degree, frequency, section and proximity controls. Tail .551.','Only 16 of 38 pairs eligible. Five merged clusters. Ties split credit.',choose('IPR-1/network/tests.csv',cohort='primary'),choose('IPR-1/network/counts.csv',cohort='primary'))
finding('IPRc','control','Does arrangement help within a supplied face and mask list?','The combined method beat 52.0% of rivals against 53.8% in visible pair shuffles.','This conditional diagnostic excludes six singleton lists.',choose('IPR-1/struct/test_summary.csv',subset='strict',arm='ABCDE'))
assert len(set(r['study_id']for r in neg))==11
write('Negative_Results.csv',neg)
