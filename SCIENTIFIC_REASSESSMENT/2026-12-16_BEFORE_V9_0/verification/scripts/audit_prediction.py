"""Independent bounded reimplementation of C10 T09, pinned native pack.

No repository implementation is imported. Reconstruct every eligible ZL quartet,
the original selected roster, and each published model's 192 decisions across
standard, all-target-row purge, and masked-position purge conditions.
"""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PACK = ROOT / 'project_sources/04-voynich_transliteration_corpus_pack_v1.txt'
BASE = ROOT / 'v9_reassessment/source/repo/SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE'
OUT = Path(__file__).resolve().parent
blob = PACK.read_bytes()
assert hashlib.sha256(blob).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
zl = blob.decode().split('===== BEGIN SOURCE: ZL3b-n.txt =====', 1)[1].split('===== END SOURCE:', 1)[0]
sheet = {}
records = []
for line in zl.splitlines():
    header = re.match(r'^<(f[^>]+)>\s+<! (.+)>', line)
    if header:
        attributes = dict(re.findall(r'\$(\w)=(\w)', header[2]))
        if 'Q' in attributes and 'B' in attributes:
            sheet[header[1]] = attributes['Q'] + attributes['B']
    row = re.match(r'^<(f[^,]+),.P0>\s+(.+)', line)
    if row:
        text = row[2].replace('<%>', '').replace('<$>', '')
        for segment, segment_text in enumerate(text.split('<->'), 1):
            records.append((row[1], segment, segment_text.split('.')))

windows = {}
for n in range(1, 5):
    windows[n] = []
    for row, segment, groups in records:
        for j in range(len(groups) - n + 1):
            seq = tuple(groups[j:j+n])
            if all(re.fullmatch('[A-Za-z0-9]+', s) for s in seq):
                windows[n].append((row, segment, j + 1, seq))

def sheetof(row):
    return sheet[row.split('.')[0]]

L, R = defaultdict(lambda: defaultdict(set)), defaultdict(lambda: defaultdict(set))
for row, _, _, (a, b, c) in windows[3]:
    L[a, c][b].add(row)
    R[b, c][a].add(row)

def intersect_support(left, right, hold):
    possible = {}
    for x in left.keys() & right.keys():
        pairs = [(l, r) for l in left[x] for r in right[x]
                 if len({sheetof(l), sheetof(r), hold}) == 3]
        if pairs:
            possible[x] = pairs
    return possible

roster, candidate_counts, supported_actual = [], Counter(), 0
for ordinal, (row, segment, start, (a, x, c, d)) in enumerate(windows[4], 1):
    options = intersect_support(L[a, c], R[c, d], sheetof(row))
    candidate_counts[len(options)] += 1
    supported_actual += x in options
    if len(options) == 1:
        choice = next(iter(options))
        roster.append(dict(ordinal=ordinal, row=row, segment=segment, start=start,
                           A=a, answer=x, C=c, D=d, choice=choice,
                           left=' '.join(sorted({p[0] for p in options[choice]})),
                           right=' '.join(sorted({p[1] for p in options[choice]}))))

historical = list(csv.reader((BASE / 'CONTINUATION_05/predictions.csv').open()))
historical = [r for r in historical if r[0] == 'ZL3b-n.txt']
reconstructed = [['ZL3b-n.txt', r['row'], str(r['ordinal']),
                  '.'.join(r[k] for k in ('A','answer','C','D')), r['choice'],
                  str(int(r['choice'] == r['answer'])), r['left'], r['right']]
                 for r in roster]
assert historical == reconstructed
target_rows = {r['row'] for r in roster}
masked_positions = defaultdict(set)
for r in roster:
    masked_positions[r['row'], r['segment']].add(r['start'] + 1)

def score(*channels):
    votes = defaultdict(Fraction)
    for channel in channels:
        total = sum(channel.values())
        for x, count in channel.items():
            votes[x] += Fraction(count, total)
    best = max(votes.values(), default=None)
    return sorted(x for x, value in votes.items() if value == best)

published = {(r['run'], int(r['ordinal'])): r for r in
             csv.DictReader((BASE / 'CONTINUATION_10/T09/masks.csv').open())}
models = ['overlap', 'neighbours', 'adjacent', 'triples', 'frequency']
results, summary = [], []
for mode in ['standard', 'purged', 'positions']:
    predictions = {}
    for held in sorted({sheetof(r['row']) for r in roster}):
        def eligible(n):
            for row, segment, start, seq in windows[n]:
                if sheetof(row) == held:
                    continue
                if mode == 'purged' and row in target_rows:
                    continue
                if mode == 'positions' and any(start <= p < start+n for p in masked_positions[row, segment]):
                    continue
                yield row, seq
        freq = Counter(seq[0] for _, seq in eligible(1))
        before, after, further = [defaultdict(Counter) for _ in range(3)]
        conditional_left, conditional_right = defaultdict(Counter), defaultdict(Counter)
        left_rows, right_rows = defaultdict(lambda: defaultdict(set)), defaultdict(lambda: defaultdict(set))
        for _, (a, b) in eligible(2):
            before[a][b] += 1
            after[b][a] += 1
        for row, (a, b, c) in eligible(3):
            further[c][a] += 1
            conditional_left[a, c][b] += 1
            conditional_right[b, c][a] += 1
            left_rows[a, c][b].add(row)
            right_rows[b, c][a].add(row)
        for r in roster:
            if sheetof(r['row']) != held:
                continue
            a,c,d = r['A'],r['C'],r['D']
            choices = dict(
                overlap=sorted(intersect_support(left_rows[a,c], right_rows[c,d], held)),
                neighbours=score(before[a], after[c], further[d]),
                adjacent=score(before[a], after[c]),
                triples=score(conditional_left[a,c], conditional_right[c,d]),
                frequency=score(freq))
            pub = published[mode,r['ordinal']]
            for model in models:
                assert choices[model] == pub[model].split(), (mode,r['ordinal'],model,choices[model],pub[model])
            predictions[r['ordinal']] = choices
            results.append(dict(run=mode,ordinal=r['ordinal'],row=r['row'],answer=r['answer'],
                                **{model:' '.join(choices[model]) for model in models}))
    for model in models:
        all_choices = [predictions[r['ordinal']][model] for r in roster]
        summary.append(dict(run=mode,model=model,n=len(roster),
            abstain=sum(not ch for ch in all_choices), ties=sum(len(ch)>1 for ch in all_choices),
            sole_correct=sum(ch == [r['answer']] for r,ch in zip(roster,all_choices)),
            upper_correct=sum(r['answer'] in ch for r,ch in zip(roster,all_choices))))

with (OUT/'prediction_verified_decisions.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(results[0]));writer.writeheader();writer.writerows(results)
finding = dict(native_pack_sha256=hashlib.sha256(blob).hexdigest(),
    eligible_quartets=len(windows[4]), unique_roster=len(roster),
    candidate_count_distribution=dict(candidate_counts), actual_quartets_supported=supported_actual,
    target_rows=len(target_rows),target_sheets=len({sheetof(r['row']) for r in roster}),
    historical_roster_and_supports_exact=True,published_model_decisions_exact=len(results)*len(models),
    summaries=summary)
(OUT/'prediction_audit.json').write_text(json.dumps(finding,indent=2)+'\n')
print(json.dumps(finding,indent=2))
