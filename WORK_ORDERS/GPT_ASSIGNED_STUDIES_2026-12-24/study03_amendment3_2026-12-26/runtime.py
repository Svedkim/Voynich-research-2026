"""Build the read-only worker image and print its canonical content digest."""
import hashlib,json,os,shutil,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(root):
    index=[[p.relative_to(root).as_posix(),p.stat().st_mode & 511,sha(p)]
           for p in sorted(root.rglob('*')) if p.is_file()]
    return hashlib.sha256(json.dumps(index,separators=(',',':')).encode()).hexdigest()
if __name__=='__main__':
    prefix=Path(sys.prefix)
    root=Path(sys.argv[1])
    root.mkdir()
    def copy(src,name):
        dst=root/name
        dst.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(src,dst)
        dst.chmod(0o555 if os.access(src,os.X_OK) else 0o444)
    copy(Path(sys.executable).resolve(),'py/bin/python3.12')
    lib=prefix/'lib/python3.12'
    for p in sorted(lib.rglob('*')):
        rel=p.relative_to(lib)
        if '__pycache__' in rel.parts or p.suffix=='.pyc' or not p.is_file(): continue
        if rel.parts[0]=='site-packages' and rel.parts[1] not in ('numpy','numpy.libs'): continue
        copy(p,'py/lib/python3.12/'+str(rel))
    # Runtime libraries for Python, the standard crypto digest module and NumPy.
    for libname in ('libpthread.so.0','libdl.so.2','libutil.so.1','libm.so.6','libc.so.6',
                    'libcrypto.so.3','libz.so.1','libbz2.so.1.0','liblzma.so.5',
                    'libgcc_s.so.1','libstdc++.so.6','libffi.so.8','libexpat.so.1'):
        copy('/lib/x86_64-linux-gnu/'+libname,'lib/x86_64-linux-gnu/'+libname)
    copy('/lib64/ld-linux-x86-64.so.2','lib64/ld-linux-x86-64.so.2')
    print(digest(root))
