import re, json
LOC = re.compile(r'^<(f\d+[rv]\d*)\.(\d+[a-z]?),([@+*=&~])([A-Za-z]\w*)>\s*(.*)$')
def clean_tokens(text):
    t = re.sub(r'<!.*?>', '', text)                  # comments / inline notes
    t = t.replace('<->', '.').replace('<~>', '.')      # drawing interruption / gap = word break
    t = re.sub(r'<[^>]*>', '', t)                      # <%> <$> and any other tag
    t = re.sub(r'\[([^:\]]*):[^\]]*\]', r'\1', t)      # [a:b] -> first alternative
    t = t.replace('{', '').replace('}', '')            # ligature braces
    t = t.replace(',', '')                             # uncertain space -> no break
    t = re.sub(r'@\d+;', 'x', t)                      # rare-glyph code -> x (uncertain glyph)
    t = t.replace('?', 'x').replace("'", '')           # unreadable glyph -> x; ligature apostrophe dropped
    return [w for w in re.split(r'[.\s]+', t) if w]
def parse(path):
    """-> list of dicts: page_id, locus_id ('f1r.1'), pos_code, locus_type ('P0'...), tokens, para_marker (line text starts with <%>)"""
    out = []
    for raw in open(path, encoding='latin-1'):
        line = raw.rstrip('\n')
        if line.startswith('#'): continue
        m = LOC.match(line)
        if not m: continue
        page, ln, pos, typ, text = m.groups()
        body = re.sub(r'^(<![^>]*>)*', '', text)
        out.append(dict(page_id=page, locus=f'{page}.{ln}', pos_code=pos, locus_type=typ,
                        para_marker=body.startswith('<%>') or text.startswith('<%>'), tokens=clean_tokens(text)))
    return out
