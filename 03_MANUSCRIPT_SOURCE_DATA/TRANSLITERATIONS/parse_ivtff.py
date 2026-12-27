#!/usr/bin/env python3
"""Minimal IVTFF 2.0 parser and marker inventory tool.

Usage:
    python parse_ivtff.py ZL3b-n.txt --page f1r --output f1r.json

This preserves raw text and computes diagnostic inventories. It does not
claim to decode Voynichese or identify linguistic characters.
"""
from __future__ import annotations
import argparse, json, re
from collections import Counter
from pathlib import Path

HEADER = re.compile(r'^#=IVTFF\s+(\S{4})\s+(\d+\.\d+)\s+([MDA])(?:\s+(.*))?$')
PAGE = re.compile(r'^<([^>.,]+)>\s*(?:<!\s*(.*?)\s*>)?\s*$')
LOCUS = re.compile(r'^<([^>]+)>\s*(.*)$')
LOCUS_ID = re.compile(r'^(?P<page>[^.]+)\.(?P<num>\d+),(?P<code>.{3})(?:;(?P<transcriber>.))?$')
INLINE_FREE = re.compile(r'<!.*?>')
TEXT_TAG = re.compile(r'<@.*?>')
ALT = re.compile(r'\[[^\]]*\]')
LIG = re.compile(r'\{[^}]*\}')
RARE = re.compile(r'@\d{3};')
UNKNOWN = re.compile(r'\?{3}|\?')
PAGE_VAR = re.compile(r'\$(?P<key>[A-Z])=(?P<value>[^\s>]+)')


def logical_lines(path: Path):
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if line.endswith('/'):
            line = line[:-1].rstrip(); i += 1
            while i < len(lines):
                cont = lines[i]
                if not cont.startswith('/'):
                    raise ValueError(f'Expected continuation at physical line {i+1}')
                part = cont[1:].lstrip()
                if part.endswith('/'):
                    line += part[:-1].rstrip(); i += 1; continue
                line += part; break
        out.append(line); i += 1
    return out


def parse(path: Path):
    lines = logical_lines(path)
    m = HEADER.match(lines[0])
    if not m: raise ValueError('Unrecognised IVTFF header')
    alphabet, version, mode, tail = m.groups()
    doc = {'file': path.name, 'alphabet_code': alphabet, 'format_version': version,
           'generation_mode': mode, 'header_tail': tail, 'pages': {}}
    current = None
    for n, line in enumerate(lines[1:], 2):
        if not line or line.startswith('#'): continue
        pm = PAGE.match(line)
        if pm:
            current, vars_text = pm.groups()
            doc['pages'][current] = {'page_id': current,
                'page_variables': {x.group('key'): x.group('value') for x in PAGE_VAR.finditer(vars_text or '')},
                'loci': []}
            continue
        lm = LOCUS.match(line)
        if not lm: raise ValueError(f'Unrecognised line {n}: {line[:80]}')
        raw_id, text = lm.groups(); im = LOCUS_ID.match(raw_id)
        if not im: raise ValueError(f'Bad locus ID at line {n}: {raw_id}')
        d = im.groupdict(); code = d['code']
        doc['pages'][d['page']]['loci'].append({'locus_id': raw_id,
            'sequence_number': int(d['num']), 'locator': code[0], 'locus_type': code[1:],
            'transcriber_id': d['transcriber'], 'raw_text': text})
    return doc


def word_count(text, permissive=False):
    text = INLINE_FREE.sub('', text); text = TEXT_TAG.sub('', text)
    text = text.replace('<%>', '').replace('<$>', '').replace('<->', '.').replace('<~>', '.')
    if permissive: text = text.replace(',', '.')
    return sum(bool(x) for x in text.split('.'))


def inventory(page):
    loci = page['loci']; text = '\n'.join(x['raw_text'] for x in loci)
    return {'loci_total': len(loci),
        'locus_type_counts': dict(Counter(x['locus_type'] for x in loci)),
        'apparent_word_spaces': text.count('.'), 'uncertain_word_spaces': text.count(','),
        'drawing_interruptions': text.count('<->'), 'drawing_misaligned_interruptions': text.count('<~>'),
        'paragraph_starts': text.count('<%>'), 'paragraph_ends': text.count('<$>'),
        'alternative_reading_groups': len(ALT.findall(text)), 'ligature_groups': len(LIG.findall(text)),
        'unreadable_events': len(UNKNOWN.findall(text)), 'rare_code_occurrences': len(RARE.findall(text)),
        'strict_word_count': sum(word_count(x['raw_text']) for x in loci),
        'permissive_word_count': sum(word_count(x['raw_text'], True) for x in loci)}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('file', type=Path)
    ap.add_argument('--page'); ap.add_argument('--output', type=Path)
    args = ap.parse_args(); doc = parse(args.file)
    if args.page:
        page = doc['pages'][args.page]; result = {**page, 'inventory': inventory(page)}
    else:
        result = {'file': doc['file'], 'alphabet_code': doc['alphabet_code'],
                  'format_version': doc['format_version'],
                  'pages': {k: inventory(v) for k, v in doc['pages'].items()}}
    text = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output: args.output.write_text(text + '\n', encoding='utf-8')
    else: print(text)

if __name__ == '__main__': main()

