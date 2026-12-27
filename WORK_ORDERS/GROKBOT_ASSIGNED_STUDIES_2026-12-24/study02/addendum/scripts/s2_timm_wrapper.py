"""Study #2 addendum - F2 Timm & Schinner self-citation generator wrapper (official jar).

DRAFT ADDENDUM code. new_test_authorized: false. Computes NO Study #2 target.

Official generator: https://github.com/TorstenTimm/SelfCitationTextgenerator, commit
a6ede2202dd7ad6285ce2c007bf22c2a0e7709b7 (master HEAD), executable/text-generator.jar.
The jar reads ./conf.properties from the working directory. The jar has a seed option
(method.random=pseudo, method.random.pseudo.seed=N), so runs are deterministic given the seed.

Per corpus k (k = 0..19): seed = 20261224 + k; all other settings = shipped conf.properties
except text.lines_to_create, which is raised from 1200 to LINES_TO_CREATE so the token stream
covers the largest layout (full Currier A pool, 10,017 tokens) without cyclic repetition.
The generator's own line layout is discarded (prereg 11.2): tokens are concatenated in
generation order, the initial seed line included, and re-laid onto the stratum layout.
"""
import os, re, shutil, subprocess, tempfile
from pathlib import Path
import s2_common as C

ADD = Path(__file__).resolve().parent.parent
JAR = ADD / 'timm' / 'text-generator.jar'
CONF = ADD / 'timm' / 'conf.properties'
JAVA = ADD / 'timm' / 'jre' / 'jdk-17.0.20.1+1-jre' / 'bin' / 'java'
PINS = {
    JAR: 'dc9b2f3cd4e930e45f093fc096bdf0aef54bbe760f558858af1cdf09ad18fef8',
    CONF: '308af498cd5da6957e7f9d06e01efff0273856d7f59d5e15205edae86f9061ee',
}
LINES_TO_CREATE = 1500

def check_pins():
    for p, want in PINS.items():
        got = C.sha256(p)
        if got != want:
            raise SystemExit(f'PIN MISMATCH {p}: {got} != {want}')
    if not JAVA.exists():
        raise SystemExit(f'Java runtime missing: {JAVA}')

def run_jar(seed, lines_to_create=LINES_TO_CREATE, workdir=None):
    """Run the official jar once. Returns (raw_output_text, sha256_of_output)."""
    check_pins()
    tmp = Path(workdir) if workdir else Path(tempfile.mkdtemp(prefix='s2_timm_'))
    (tmp / 'generate').mkdir(parents=True, exist_ok=True)
    shutil.copyfile(JAR, tmp / 'text-generator.jar')
    conf = CONF.read_text()
    conf, n1 = re.subn(r'(?m)^method\.random\.pseudo\.seed=.*$', f'method.random.pseudo.seed={seed}', conf)
    conf, n2 = re.subn(r'(?m)^text\.lines_to_create=.*$', f'text.lines_to_create={lines_to_create}', conf)
    assert n1 == 1 and n2 == 1
    (tmp / 'conf.properties').write_text(conf)
    r = subprocess.run([str(JAVA), '-jar', 'text-generator.jar'], cwd=tmp, capture_output=True, text=True, timeout=600)
    out = tmp / 'generate' / 'generated_text.txt'
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(f'Timm jar failed: rc={r.returncode} stdout={r.stdout} stderr={r.stderr}')
    return out.read_text(), C.sha256(out), tmp

def token_stream(raw):
    toks = []
    for ln in raw.splitlines():
        if ln.startswith('#'):
            continue
        toks += ln.split()
    return toks

def generate_for_pool(pool, seed, scope=C.DEFAULT_SCOPE, keep_raw_dir=None):
    raw, h, tmp = run_jar(seed)
    if keep_raw_dir:
        Path(keep_raw_dir).mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tmp / 'generate' / 'generated_text.txt', Path(keep_raw_dir) / f'timm_seed{seed}_raw.txt')
        shutil.copyfile(tmp / 'conf.properties', Path(keep_raw_dir) / f'timm_seed{seed}_conf.properties')
    recs, info = C.layout_stream(token_stream(raw), C.layout_template(pool, scope))
    info['raw_output_sha256'] = h
    return recs, info
