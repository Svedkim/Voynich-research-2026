"""Compare frozen judgements. No transcription data. Run beside the calibration records."""
from pathlib import Path
import csv,math,statistics
D=Path(__file__).resolve().parent
def read(n):
 with (D/(n+'.csv')).open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
 assert len(rows)==28 and len({r['ID'] for r in rows})==28
 return {r['ID']:r for r in rows}
def write(n,rows):
 with (D/(n+'.csv')).open('w',newline='')as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
K=read('key');R=read('Reference');A=read('Cedar');B=read('Pine')
assert set(K)==set(R)==set(A)==set(B)
# Post-reading coding of visible assessor notes. Only descriptive, never used to select the main sample.
drift={1,2,3,4,8,10,11,14,17,18,21,23}
# Physical objects in all jointly OK reference-reader pairs checked against the three sets of descriptions.
# No object mismatch among otherwise acceptable predictions. C20 is the same green leaf but misses in pixels.
out=[]
for i,k in sorted(K.items()):
 defect=k['kind']!='row'
 ref=R[i];a,b=A[i],B[i]
 row={**k,'ref':ref['status'],'ref_x':ref['x'],'departure_noted':int(int(i[1:]) in drift) if not defect else ''}
 for nm,r in [('cedar',a),('pine',b)]:
  err=int(r['x'])-int(ref['x']) if ref['x'] and r['x'] else ''
  result='control_rejected' if defect and r['status']=='REJECT' else 'control_missed' if defect else 'uncertain_reference' if ref['status']!='OK' else 'no_call' if r['status']!='OK' else 'outside_H' if abs(err)>22 else 'pass'
  row.update({nm:r['status'],nm+'_x':r['x'],nm+'_error':err,nm+'_result':result})
 row['both_OK']=int(not defect and a['status']==b['status']=='OK')
 row['distance_apart']=abs(int(a['x'])-int(b['x'])) if row['both_OK'] else ''
 row['both_pass']=int(row['cedar_result']==row['pine_result']=='pass' and row['distance_apart']<=22)
 out.append(row)
write('Assessment',out)
N=[r for r in out if r['kind']=='row']
F=[r for r in out if r['kind']!='row']
assert len(N)==24 and len(F)==4
T=[]
for nm in ['cedar','pine']:
 passed=[r for r in N if r[nm+'_result']=='pass']
 valid=[r for r in N if r[nm]==r['ref']=='OK']
 errors=[abs(r[nm+'_error']) for r in valid]
 controls=sum(r[nm+'_result']=='control_rejected' for r in F)
 rec=dict(reader=nm,rows=len(N),reader_ok=sum(r[nm]=='OK' for r in N),ref_ok=sum(r['ref']=='OK' for r in N),comparable=len(valid),median_abs_error=statistics.median(errors),pass_rows=len(passed),required=math.ceil(.8*len(N)),controls_rejected=controls,gate='PASS' if len(passed)>=.8*len(N) and controls==len(F) else 'STOP')
 T.append(rec)
 print(rec)
write('Gate',T)
for label,sel in [('all',N),('flagged',[r for r in N if r['departure_noted']]),('unflagged',[r for r in N if not r['departure_noted']])]:
 print(label,len(sel),'both OK',sum(r['both_OK']for r in sel),'joint success',sum(r['both_pass']for r in sel),'max delta',max(r['distance_apart']for r in sel if r['both_OK']))
for sd in (.25,.35,.5,.75,1):
 print('SD',sd,'n',math.ceil(((2.241403+.841621)*sd/.25)**2),'detectable at 19',round((2.241403+.841621)*sd/math.sqrt(19),4))
print('SD for 19',.25*math.sqrt(19)/(2.241403+.841621))
