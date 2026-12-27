from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
target=root/'Voynich_Photo_Evidence_10.zip'
data=b''.join((root/(target.name+s)).read_bytes() for s in ('.001','.002'))
if hashlib.sha256(data).hexdigest()!='42caea91bcd01e2af14f41a1ff54c79c03c7e5688265594f1e5659a4af4a9dc4':
 raise SystemExit('Archive does not match Study 10')
if target.exists() and target.read_bytes()!=data:
 raise SystemExit('Existing archive differs. Keep it and assemble in a fresh directory.')
if not target.exists():target.write_bytes(data)
print('Original Study 10 ZIP verified.')
