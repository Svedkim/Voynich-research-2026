"""Stand-alone recount of the overlap exploration. Run with Step 4A JSONL as argument.

Python 3.10+, standard library only. The test rescores each complete stretch
in both orders. No stored ledger or fitted counts enter the computation.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import prod
from pathlib import Path
from string import ascii_lowercase
import json
import sys


def stretches(path):
    by_sheet = defaultdict(list)
    if sha256(path.read_bytes()).hexdigest() != '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b':
        raise ValueError("Expected the archived Step 4A v0.6 JSONL")
    with path.open(encoding="utf8") as lines:
        for raw in lines:
            row = json.loads(raw)
            if row["quire_code"] == "T" or row["physical_bifolio"] == "M-1":
                continue
            breaks = {b["token_index_after_boundary"] for b in row["drawing_boundaries"]}
            segment = []
            for index, word in enumerate(row["tokens"], 1):
                segment.append(word)
                if index in breaks or index == len(row["tokens"]):
                    if len(segment) >= 2:
                        by_sheet[row["physical_bifolio"]].append(segment)
                    segment = []
    return by_sheet


def joins(words):
    return [a[-1] + b[0] for a, b in zip(words, words[1:])]


def family(pair):
    return pair[0] == 'y' or pair[1] == 'q'


def outcomes(by_sheet):
    counts = {sheet: Counter(p for words in lines for p in joins(words))
              for sheet, lines in by_sheet.items()}
    alphabet = [a + b for a in ascii_lowercase for b in ascii_lowercase]
    for sheet, lines in by_sheet.items():
        # Build each fold directly from its training sheets.
        training = Counter(alphabet)
        for other, pairs in counts.items():
            if other != sheet:
                training.update(pairs)
        assert len(training) == 676
        grid = Counter()
        for (a, b), value in training.items():
            grid[a == 'y', b == 'q'] += value
        odds = Fraction(grid[True, True] * grid[False, False],
                        grid[True, False] * grid[False, True])
        for words in lines:
            first = joins(words)
            n = prod(training[p] for p in first)
            for j in range(2, len(words) - 1):
                for i in range(1, j):
                    if words[i] == words[j] or len(words[i]) != len(words[j]):
                        continue
                    exchanged = words[:i] + [words[j]] + words[i+1:j] + [words[i]] + words[j+1:]
                    second = joins(exchanged)
                    ratio = Fraction(n, prod(training[p] for p in second))
                    yield "all", ratio
                    delta = first.count('yq') - second.count('yq')
                    if delta:
                        yield "yq changes", ratio
                        yield "yq changes, residual", ratio / odds**delta
                        continue
                    yield "yq unchanged", ratio
                    if Counter(filter(family, first)) == Counter(filter(family, second)):
                        yield "family unchanged", ratio
                        incident = (first[i-1:i+1] + first[j-1:j+1]
                                    + second[i-1:i+1] + second[j-1:j+1])
                        if not any(map(family, incident)):
                            yield "family absent locally", ratio


def main(path):
    tally = defaultdict(Counter)
    for label, ratio in outcomes(stretches(path)):
        tally[label][(ratio > 1) - (ratio < 1)] += 1
    print("condition\tN\twins\tties\tlosses\tpercent")
    for label, result in sorted(tally.items()):
        w, t, l = (result[i] for i in (1, 0, -1))
        n = w + t + l
        print(label, n, w, t, l, f"{100 * (w + t / 2) / n:.5f}", sep="\t")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
