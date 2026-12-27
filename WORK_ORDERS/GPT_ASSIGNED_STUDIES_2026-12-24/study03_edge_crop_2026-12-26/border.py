"""Known-answer fixture. Run inside the same isolated image with only locate.py mounted."""
import runpy,json,hashlib
import numpy as np
worker=runpy.run_path('/locate.py')
y=np.full((1200,900),230,dtype=np.uint8)
y[:40]=0
y[-68:]=0
y[:,:20]=0
y[:,-90:]=0
y[:,-114:-90]=35
truth=[]
for i in range(10):
    top=140+96*i
    for x in range(105,705,20):
        y[top:top+24,x:x+13]=48
    truth.append([105,top,698,top+24])
got=worker['locate'](y,{'ncol':None})
old=[worker['boxes'](worker['dark'](y,got['P'],k)) for k in (45,65)]
out=dict(shape=list(y.shape),u8_sha256=hashlib.sha256(y.tobytes()).hexdigest(),
         expected=len(truth),expected_boxes=truth,unmasked_boxes=old,
         cropped_counts=got['raw_counts'],cropped_boxes=got.get('bounds'),
         joint_count=len(got['frame'][1]),columns=got['ncol'],
         exact=(got.get('bounds')==[truth,truth] and got['ncol']==1 and
                [v[0] for v in got['frame'][1]]==truth))
with open('/out/border.json','x') as f:
    f.write(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
