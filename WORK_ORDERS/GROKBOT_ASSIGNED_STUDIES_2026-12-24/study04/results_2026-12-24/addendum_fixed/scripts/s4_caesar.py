"""Study #4 addendum - Caesar, De bello Gallico I-III loader (prereg 11.1).

DRAFT ADDENDUM code. new_test_authorized: false.
Source: thelatinlibrary.com HTML, gall1-3.html (pinned). Rules (documented implementation choices):
  * only <p> elements that are NOT the internal navigation and NOT inside the footer are used;
    <title>, <h1> book headings, navigation and footer are removed;
  * chapter markers '[<a name="N">N</a>]' and section numbers '<font size=2>N</font>' are removed;
  * square-bracketed editorial text is removed WITH its contents: '[et P.]' marks a deletion, and
    other bracketed spans are editorial additions/deletions; brackets are stripped either way;
  * remaining tags removed, HTML entities unescaped;
  * Study #2 normalization: NFKD, strip combining marks, ss/ae/oe/d/th/o replacements, lowercase,
    tokens = maximal runs of a-z.
Output: token stream in reading order, books I, II, III concatenated.
"""
import html, re, unicodedata
from pathlib import Path

CD = Path('/workspace/voynich_cal4/controls_data')
PINS = {
    CD / 'gall1.html': '01be6f2ca4118d552a83ad55df7e9fb77e91247166a797e534ac29ce845d4d1f',
    CD / 'gall2.html': 'b8e4aae19e0b479779c693ca8d1fa82714c7bec5325652b1ea97b5edbafe1f01',
    CD / 'gall3.html': 'c7dbe5c566c434aa6d2eb6b291d680ede3a6ccbd9cc068f78da2918566aa7558',
}
_SPECIAL = {'\u00df': 'ss', '\u00e6': 'ae', '\u0153': 'oe', '\u00f0': 'd', '\u00fe': 'th', '\u00f8': 'o'}

def _sha(p):
    import hashlib
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def check_pins():
    for p, want in PINS.items():
        if _sha(p) != want:
            raise SystemExit('PIN MISMATCH %s' % p)

def normalize_text(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = ''.join(_SPECIAL.get(c, c) for c in s)
    return s.lower()

def tokenize_normalized(s):
    return re.findall(r'[a-z]+', normalize_text(s))

def clean_html(t):
    foot = t.find('<div class="footer">')
    if foot >= 0:
        t = t[:foot]
    paras = []
    for m in re.finditer(r'<p(\s[^>]*)?>(.*?)</p>', t, re.S):
        attrs = m.group(1) or ''
        if 'internal_navigation' in attrs:
            continue
        paras.append(m.group(2))
    body = ' '.join(paras)
    body = re.sub(r'\[<a name="\d+">\s*\d+\s*</a>\]', ' ', body)
    body = re.sub(r'<font size=2>\s*\d+\s*</font>', ' ', body)
    body = re.sub(r'\[[^\]]*\]', ' ', body)
    body = re.sub(r'<[^>]*>', ' ', body)
    return html.unescape(body)

def caesar_stream(check=True):
    if check:
        check_pins()
    toks = []
    for name in ('gall1.html', 'gall2.html', 'gall3.html'):
        toks += tokenize_normalized(clean_html((CD / name).read_text(encoding='utf-8')))
    return toks
