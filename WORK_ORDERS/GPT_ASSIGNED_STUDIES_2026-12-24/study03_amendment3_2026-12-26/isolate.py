"""Linux x86-64 closed-file worker. No host data mounts, network or subprocesses."""
import os,struct,subprocess,tempfile
from pathlib import Path
def worker(root,program,inputs,out):
    def ins(op,t,f,n): return struct.pack('HBBI',op,t,f,n)
    # Linux classic BPF, native ABI only. Deny sockets, process creation and io_uring.
    filt=ins(32,0,0,4)+ins(21,1,0,0xc000003e)+ins(6,0,0,0)+ins(32,0,0,0)
    filt+=ins(53,0,1,0x40000000)+ins(6,0,0,0)
    for nr in [*range(41,59),101,288,299,307,310,311,425,426,427,435]:
        filt+=ins(21,0,1,nr)+ins(6,0,0,0x50001)
    filt+=ins(6,0,0,0x7fff0000)
    out.mkdir()
    with tempfile.TemporaryFile() as fd:
        fd.write(filt); fd.seek(0)
        cmd=['/usr/bin/bwrap','--die-with-parent','--unshare-pid','--unshare-ipc',
             '--new-session','--ro-bind',str(root.resolve()/'py'),'/py','--ro-bind',str(root.resolve()/'lib'),'/lib','--ro-bind',str(root.resolve()/'lib64'),'/lib64','--dev','/dev',
             '--ro-bind',str(program.resolve()),'/worker.py','--bind',str(out.resolve()),'/out']
        for dest,p in sorted(inputs.items()):
            cmd+=['--ro-bind',str(p.resolve()),'/'+dest]
        cmd+=['--seccomp',str(fd.fileno()),'--chdir','/','/py/bin/python3.12','-B','-s','-S','/worker.py']
        env={'LC_ALL':'C','PYTHONHASHSEED':'0','PYTHONNOUSERSITE':'1',
             'PYTHONPATH':'/py/lib/python3.12/site-packages','PYTHONHOME':'/py',
             'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1'}
        subprocess.run(cmd,env=env,stdin=subprocess.DEVNULL,pass_fds=(fd.fileno(),),check=True)
    for p in out.iterdir(): p.chmod(0o444)
    out.chmod(0o555)
