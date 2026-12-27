"""Synthetic correspondence gate only. Run from the directory above pack/."""
from pathlib import Path
import json,sys,platform
from runtime import sha,digest
from isolate import worker
pack=Path(__file__).resolve().parent
image=Path('image')
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'))+'\n'
def check(test):
    if not test: raise RuntimeError('STOP_MAP_CUSTODY')
check(__debug__ and sys.dont_write_bytecode)
lock=pack/'INPUT.json'
check(len(sys.argv)==2 and sha(lock)==sys.argv[1])
manifest=json.loads(lock.read_bytes())
for n,h in manifest['files'].items(): check(sha(pack/n)==h)
check(sha(Path(sys.executable).resolve())==manifest['python_sha256'])
check(sha(Path('/usr/bin/bwrap'))==manifest['bwrap_sha256'])
check(digest(image)==manifest['image_sha256'])
check(platform.machine()=='x86_64')
root=Path('sealed')
root.mkdir()
record={}
def stage(rep,script,inputs,expected):
    d=root/(rep+'_'+script)
    with open(root/'access.jsonl','a',encoding='utf8') as log:
        log.write(canon(dict(stage=d.name,program=script,reads={k:sha(v) for k,v in inputs.items()})))
    worker(image,pack/(script+'.py'),inputs,d)
    check(set(p.name for p in d.iterdir())==set(expected))
    hashes={p.name:sha(p) for p in sorted(d.iterdir())}
    with open(root/(d.name+'.json'),'x') as f:f.write(canon(hashes))
    if script in record: check(hashes==record[script])
    record[script]=hashes
    return d
runs=[]
for rep in ['one','two']:
    g=stage(rep,'generate',{},['keys','mock','pixels','truth'])
    b=stage(rep,'map',{'pixels':g/'pixels'},['bands'])
    m=stage(rep,'match',{'keys':g/'keys','mock':g/'mock','bands':b/'bands'},['predictions'])
    runs.append((rep,g,m))
# No answer key mounted for locator or matcher. Open truth only after matching both seals.
for rep,g,m in runs:
    stage(rep,'score',{'truth':g/'truth','predictions':m/'predictions'},
          ['result.json','examples.json','trace.json'])
with open(root/'receipt.json','x') as f:
    f.write(canon(dict(input_sha256=sha(lock),stages=record,replay_equal=True,
                       access_sha256=sha(root/'access.jsonl'))))
print(json.loads((root/'one_score/result.json').read_text())['decision'])
