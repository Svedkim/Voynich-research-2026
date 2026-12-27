"""Custody sees ordered IDs and sealed slot lists. No pixels, truth or text."""
import json
def read(path):
    d={}
    with open(path) as f:
        for line in f:
            uid,x=json.loads(line)
            assert uid not in d
            d[uid]=x
    return d
def assign(frame,ids):
    state,slots=frame
    if state!='mapped': return [state,len(slots),[]]
    if len(slots)!=len(ids): return ['count',len(slots),[]]
    slots=sorted(slots,key=lambda x:x[0][1])
    if not slots or any(a[0][3]>b[0][1] for a,b in zip(slots,slots[1:])):
        return ['order',len(slots),[]]
    # Keep all physical indices. Unsupported slots never enter usable matches.
    return ['equal',len(slots),[[k,*s] for k,s in zip(ids,slots)]]
ids=read('/keys')
frames=read('/bands')
for key,boxes in read('/mock').items():
    assert key not in frames
    frames[key]=['mapped',[[box,[],True] for box in boxes]]
assert set(ids)==set(frames)
with open('/out/predictions','x') as f:
    for key in sorted(frames):
        f.write(json.dumps([key,assign(frames[key],ids[key])],separators=(',',':'))+'\n')
