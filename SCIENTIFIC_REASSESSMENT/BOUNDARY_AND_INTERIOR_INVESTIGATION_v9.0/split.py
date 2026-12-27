"""Split long line-oriented CSV outputs into browser-sized tables. Run after all analyses."""
from pathlib import Path
root=Path(__file__).resolve().parent
for fname in ('masked/Predictions','detail/BoundaryPairs'):
    path=root/(fname+'.csv')
    header,*rows=path.read_bytes().splitlines(keepends=True)
    n=len(rows)//2
    for suffix,parts in (('1',rows[:n]),('2',rows[n:])):
        b=header+b''.join(parts)
        assert len(b)<1000000
        (root/(fname+suffix+'.csv')).write_bytes(b)
    path.unlink()
