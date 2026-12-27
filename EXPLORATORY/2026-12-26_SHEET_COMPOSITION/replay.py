"""Run in disposable directories, compare outputs, optionally rebuild from the source."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from hashlib import sha256
import sys

here=Path(__file__).resolve().parent
def execute(script,*args):
    run([sys.executable,here/script,*args],check=True)
def compare(directory,subdir=''):
    files=sorted((directory/subdir).glob('*.csv'))
    assert files
    for p in files:
        assert p.read_bytes()==(here/subdir/p.name).read_bytes(),p
    print('Identical',subdir or 'inventory','tables:',len(files))

if not __debug__:
    raise RuntimeError('Run without optimization for assertion checks')
for line in (here/'SHA256SUMS').read_text().splitlines():
    digest,p=line.split('  ',1)
    assert sha256((here/p).read_bytes()).hexdigest()==digest,p
print('Manifest verified.',flush=True)
with TemporaryDirectory() as folder:
    temp=Path(folder)
    execute('analyse.py',temp)
    execute('check_four.py',here/'inventories.csv')
    execute('endings/endings.py','--out',temp/'endings')
    compare(temp)
    compare(temp,'endings')
    if len(sys.argv)>1:
        source=Path(sys.argv[1]).resolve()
        execute('extract.py',source,temp/'rebuilt')
        execute('independent.py',source)
        execute('endings/endings.py','--source',source,'--out',temp/'rebuilt/endings')
        compare(temp/'rebuilt')
        compare(temp/'rebuilt','endings')
