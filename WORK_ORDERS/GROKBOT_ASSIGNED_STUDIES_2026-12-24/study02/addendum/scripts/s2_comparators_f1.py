"""Study #2 addendum - F1 prose comparators: pinned loaders + CREMMA fixed scribal perturbation.

DRAFT ADDENDUM code. new_test_authorized: false. Computes NO Study #2 target.

Loaders follow prereg section 3 normalization (NFKD, strip Mn, ss/ae/oe/d/th/o replacements,
lowercase, tokens = runs a-z) and the Grey Mass Replay.md text boundaries for Gutenberg texts.
Output of each loader: token stream in reading order (list of str). Source line breaks are not
kept because every comparator is re-laid onto the stratum layout (prereg section 7).

CREMMA perturbation (prereg section 11.4, locked):
  * p_space drawn once per corpus uniformly from [0.10, 0.25] with the corpus seed;
  * each inter-token space changed independently with probability p_space;
  * of the changed spaces, half (rounded half up) are deletions = merge with next token, the
    rest are splits = insertion inside a token of length >= 4 at a uniform interior position;
  * orthographic variants: each token occurrence changed with probability 0.15; one applicable
    rule from the fixed map chosen uniformly per affected token.
  Seeds 20261224 + k, k = 0..19.
"""
import html, random, re, zipfile
from pathlib import Path
import s2_common as C

CD = Path('/workspace/voynich_cal4/controls_data')
PINS = {
    'cremma': (CD / 'CREMMA-Medieval-LAT_292525969ad98380b398e6606a9c2a36d51913ae.zip', '4ddc8c18449af77b589388f31081f2d770b00ec2cb7d14dec3132c1a4f7879c5'),
    'forme_of_cury': (CD / 'pg8102.txt', '87d1a2819214526a7410c8b864f39a217e9bf93816a26736e01e8df25447c7eb'),
    'viandier': (CD / 'pg26567.txt', 'a4d7ee13a38b0c17118e04ba8277baa77ff0b80530b36626f998ad5be88b67df'),
    'kalevala': (CD / 'pg7000.txt', '23e57fdc123b738f49e31a68ceef2b74b77a83baa0359ffd820f682905283631'),
    'faust': (CD / 'pg2229.txt', 'fed2a58edd6910ee96d27ada614d34bcc41f03750d86541c41246bb74c564ff7'),
}

def _pin(name):
    p, want = PINS[name]
    got = C.sha256(p)
    if got != want:
        raise SystemExit(f'PIN MISMATCH {p}: {got} != {want}')
    return p

def cremma_lines():
    """CREMMA Medieval Latin: ALTO XML page files data/<ms>/<page>.xml (the *.chocomufin.xml
    duplicates are skipped), one TextLine = one line, files in sorted path order, lines in file
    order. Returns raw (un-normalized) lines."""
    z = zipfile.ZipFile(_pin('cremma'))
    names = sorted(n for n in z.namelist() if '/data/' in n and n.endswith('.xml')
                   and not n.endswith('.chocomufin.xml'))
    out = []
    for n in names:
        x = z.read(n).decode('utf-8', 'replace')
        for m in re.finditer(r'<TextLine\b.*?</TextLine>', x, re.S):
            out.append(' '.join(html.unescape(c) for c in re.findall(r'CONTENT="([^"]*)"', m.group(0))))
    return out

def cremma_stream():
    toks = []
    for ln in cremma_lines():
        toks += C.tokenize_normalized(ln)
    return toks

def _between(text, first, end):
    return text.split(first, 1)[1].split(end, 1)[0]

def gutenberg_stream(name):
    p = _pin(name)
    t = p.read_text(encoding='utf-8')
    if name == 'kalevala':          # Replay.md: beginning with the first rune
        body = _between(t, 'Ensimmäinen runo', '*** END')
    elif name == 'forme_of_cury':   # Replay.md: principal recipe roll, headings/notes removed
        body = _between(t, 'FOR TO MAKE GRONDEN BENES [1]. I.', '[1]XPLICIT.')
        paras = [re.sub(r'\[[^\]]*\]', ' ', q) for q in re.split(r'\n\s*\n', body.strip())
                 if not re.match(r'^\s*\[\d+\]', q) and not q.isupper()]
        body = '\n'.join(paras)
    elif name == 'viandier':        # Replay.md: after the table through end of treatise, no page tags
        body = re.sub(r'\(Page \d+\)', ' ', _between(t, 'commence le traictie de ce liure', 'Cy finist le liure de cuysine'))
    elif name == 'faust':           # addendum v2 (checker fix 8): play text only, see faust_play_text
        body = faust_play_text(p)
    else:
        raise ValueError(name)
    return C.tokenize_normalized(body)

def faust_play_text(p):
    """Faust (pg2229): from the line 'Zueignung' that opens the play (the second occurrence; the
    first is in the table of contents) through the last verse 'Heinrich! Heinrich!' before the
    Gutenberg END marker. Removes title page, contents and licence."""
    t = p.read_text(encoding='utf-8')
    body = C.gutenberg_body(p)
    occ = [m.start() for m in re.finditer(r'(?m)^\s*Zueignung\s*$', body)]
    assert len(occ) == 2, occ
    start = occ[1]
    end = body.rindex('Heinrich! Heinrich!') + len('Heinrich! Heinrich!')
    return body[start:end]

# ---------------- CREMMA diplomatic (PRIMARY F1 CREMMA stream, addendum v2, checker fix 1) ------
RESERVED = '\ue000'   # ONE reserved symbol standing for every abbreviation mark (private-use U+E000)

def _is_spacing_abbreviation(ch):
    """Spacing abbreviation letters/signs: Latin Extended-D abbreviation letters (U+A740-U+A7FF:
    p with stroke, p with flourish, q with diagonal stroke, q with stroke, con, us, rum, is, ...),
    modifier letters (Lm: superscript letters, modifier us), private-use glyphs (Co), tironian et,
    ampersand, ounce sign, reversed c."""
    return (0xA740 <= ord(ch) <= 0xA7FF) or unicodedata.category(ch) in ('Lm', 'Co') \
        or ch in '\u204a&\u2125\u2184'

_STROKE = {'\u0142': 'l', '\u0127': 'h', '\u0111': 'd', '\u0141': 'l', '\u0126': 'h', '\u0110': 'd'}

def diplomatic_token(word):
    """Whitespace-delimited word -> diplomatic token: combining marks (Mn) and spacing abbreviation
    signs are kept ATTACHED to the word and each mapped to RESERVED; base letters follow prereg
    section 3 (NFKD, drop combining marks, ss/ae/oe/d/th/o replacements, lowercase, a-z only);
    stroked letters l/h/d map to l/h/d. Punctuation is a separator (handled by the caller)."""
    out = []
    for ch in word:
        if unicodedata.category(ch) == 'Mn' or _is_spacing_abbreviation(ch):
            out.append(RESERVED); continue
        if ch in _STROKE:
            out.append(_STROKE[ch]); continue
        d = C.normalize_text(ch)
        out += [c for c in d if 'a' <= c <= 'z']
    return ''.join(out)

def cremma_diplomatic_stream():
    toks = []
    for ln in cremma_lines():
        for w in ln.split():
            # split only at punctuation/digits; combining marks stay attached to their base letter
            pieces, cur = [], ''
            for ch in w:
                if unicodedata.category(ch) == 'Mn' or ch == '_' or ch.isalnum():
                    cur += ch
                else:
                    if cur:
                        pieces.append(cur)
                    cur = ''
            if cur:
                pieces.append(cur)
            for piece in pieces:
                if not any(c != '_' for c in piece):
                    continue
                t = diplomatic_token(piece)
                if t:
                    toks.append(t)
    return toks

def cremma_mapping_table():
    """Frozen mapping table: every non a-z character observed in CREMMA -> its diplomatic output."""
    import unicodedata as u
    chars = sorted({ch for ln in cremma_lines() for ch in ln})
    rows = []
    for ch in chars:
        if ch == ' ':
            role, outp = 'separator (space)', ''
        elif u.category(ch) == 'Mn':
            role, outp = 'combining mark (attached)', RESERVED
        elif _is_spacing_abbreviation(ch):
            role, outp = 'spacing abbreviation sign (attached)', RESERVED
        elif ch in _STROKE:
            role, outp = 'stroked letter', _STROKE[ch]
        elif not any(c.isalnum() for c in ch) or ch.isdigit():
            role, outp = 'separator (punctuation/digit)', ''
        else:
            role, outp = 'letter', diplomatic_token(ch)
        rows.append({'char': ch, 'codepoint': 'U+%04X' % ord(ch), 'name': u.name(ch, 'unnamed'),
                     'category': u.category(ch), 'role': role,
                     'diplomatic': outp.replace(RESERVED, '<ABB>')})
    return rows

import unicodedata

# ---------------- CREMMA perturbation ----------------
P_SPACE_RANGE = (0.10, 0.25)
P_SPELL = 0.15
# Fixed explicit variant map (prereg 11.4). Each rule = (pattern, replacement); a rule is
# applicable to a token if its pattern occurs in the token.
VARIANT_RULES = [
    ('ch', 'sh'), ('sh', 'ch'),
    ('k', 't'), ('t', 'k'),
    ('o', 'a'), ('a', 'o'),
    ('ee', 'e'), ('e', 'ee'),
    ('ii', 'i'), ('i', 'ii'),
    ('d', 'l'), ('l', 'd'),
]

def _applicable(tok):
    rules = []
    for a, b in VARIANT_RULES:
        if a == 'e' and b == 'ee':
            # 'e' -> 'ee' only where an 'e' is not already part of 'ee' (documented choice)
            if re.search(r'(?<!e)e(?!e)', tok):
                rules.append((a, b))
        elif a == 'i' and b == 'ii':
            if re.search(r'(?<!i)i(?!i)', tok):
                rules.append((a, b))
        elif a in tok:
            rules.append((a, b))
    return rules

def _apply_rule(tok, rule, rng):
    a, b = rule
    if (a, b) == ('e', 'ee'):
        pos = [m.start() for m in re.finditer(r'(?<!e)e(?!e)', tok)]
    elif (a, b) == ('i', 'ii'):
        pos = [m.start() for m in re.finditer(r'(?<!i)i(?!i)', tok)]
    else:
        pos = [m.start() for m in re.finditer(re.escape(a), tok)]
    p = rng.choice(pos)
    return tok[:p] + b + tok[p + len(a):]

def perturb(tokens, seed):
    """Apply the locked CREMMA perturbation to a token stream. Returns (new_tokens, log)."""
    rng = random.Random(seed)
    toks = list(tokens)
    p_space = rng.uniform(*P_SPACE_RANGE)
    n_spaces = len(toks) - 1
    changed = [i for i in range(n_spaces) if rng.random() < p_space]
    n_merge = (len(changed) + 1) // 2                  # half, rounded half up
    order = list(changed); rng.shuffle(order)
    merges = set(order[:n_merge]); n_split = len(changed) - n_merge
    # merges: join token i with token i+1 (space i between them)
    merged = []
    i = 0
    while i < len(toks):
        cur = toks[i]
        while i in merges and i + 1 < len(toks):
            cur = cur + toks[i + 1]; i += 1
        merged.append(cur); i += 1
    # splits: n_split insertions, each in a uniformly chosen token of length >= 4 (after merges)
    # Same draws as a full rescan each time: eligible positions ascending, choice by index.
    # A split replaces token j by two tokens, shifting later positions by +1.
    elig = sorted(j for j, t in enumerate(merged) if len(t) >= 4)
    splits_done = 0
    for _ in range(n_split):
        if not elig:
            break
        j = elig[rng.randrange(len(elig))]
        t = merged[j]
        cut = rng.randint(1, len(t) - 1)
        a, b = t[:cut], t[cut:]
        merged[j:j + 1] = [a, b]
        import bisect
        idx = bisect.bisect_left(elig, j)
        rest = [e + 1 for e in elig[idx + 1:]]
        mid = ([j] if len(a) >= 4 else []) + ([j + 1] if len(b) >= 4 else [])
        elig = elig[:idx] + mid + rest
        splits_done += 1
    # orthographic variants
    out = []; spelled = 0
    for t in merged:
        if rng.random() < P_SPELL:
            rules = _applicable(t)
            if rules:
                t = _apply_rule(t, rng.choice(rules), rng); spelled += 1
        out.append(t)
    log = {'seed': seed, 'p_space': p_space, 'spaces': n_spaces, 'changed_spaces': len(changed),
           'merges': len(merges), 'splits_requested': n_split, 'splits_done': splits_done,
           'tokens_in': len(toks), 'tokens_after_space_ops': len(merged),
           'tokens_respellable_changed': spelled}
    return out, log

def cremma_perturbed_stream(seed, diplomatic=True):
    """Perturbation applied to the PRIMARY diplomatic CREMMA stream (addendum v2); the a-z
    stripped stream is the labelled secondary."""
    return perturb(cremma_diplomatic_stream() if diplomatic else cremma_stream(), seed)

def disjoint_chunks(stream, need):
    """Fixed prose, addendum v2 (checker fix 2): K_eff = floor(len(stream) / need) DISJOINT chunks;
    chunk k = stream[k*need : (k+1)*need]. No wraparound and no overlapping windows. A chunk is
    exactly 'need' tokens, so it fills the template exactly and never cuts inside a template line."""
    return len(stream) // need

def prose_corpus(name, pool, k, scope=C.DEFAULT_SCOPE, perturb_cremma=False, cremma_variant='diplomatic'):
    """Laid-out F1 corpus k from DISJOINT chunk k. Returns (recs, info); recs is None if
    k >= K_eff (chunk not available). For perturbed CREMMA the perturbation (seed 20261224 + k) is
    applied to the full primary stream first, then chunk k is taken."""
    seed = C.BASE_SEED + k
    log = None
    if name == 'cremma':
        base = cremma_diplomatic_stream() if cremma_variant == 'diplomatic' else cremma_stream()
        if perturb_cremma:
            stream, log = perturb(base, seed)
        else:
            stream = base
    else:
        stream = gutenberg_stream(name)
    template = C.layout_template(pool, scope)
    need = C.template_stats(template)['tokens']
    keff = disjoint_chunks(stream, need)
    info = {'k': k, 'stream_len': len(stream), 'tokens_needed': need, 'K_eff': keff,
            'chunking': 'disjoint', 'perturbation': log,
            'cremma_variant': cremma_variant if name == 'cremma' else None}
    if k >= keff:
        info['available'] = False
        return None, info
    chunk = stream[k * need:(k + 1) * need]
    recs, li = C.layout_stream(chunk, template, wrap=False)
    info.update(li); info['available'] = True
    return recs, info
