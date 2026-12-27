"""Check the published f116r arithmetic on *saved* rows. No candidate search or rank recomputation."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from math import exp, isclose, log
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit('Run python3 check_bench.py <directory of five aliased JSON files>')
root = Path(sys.argv[1])


def get(name, digest):
    raw = (root / (name + '.json')).read_bytes()
    assert sha256(raw).hexdigest() == digest, name
    return json.loads(raw)


c = get('concord', '06f1f3a7446db7f188c5cae8ac32549c3be076a047eb43c42cc953f06f6bd5c3')
b = get('bench', 'eb70f757ace4a20460dc120ddd5ffd53f982fe92536d46e1fe652effaf1e5735')
d = get('diffusion', 'b10e413c4fa8086beebe5250baa66195db5e57042722a1fe4c51024935b9b3db')
s = get('specific', '68963f717c8ca745c5c9b6e1c39ccc9ff2cebbf091b404677774dfbdcf5225b4')
m = get('mix', 'dea3fc1c3e38529077b8ac489de896d27a123ba14bbf15b898a1e468f2c6b31c')

# v8.8.49 positional_step4a_v0_6.inventory.primary.within_line_adjacent_pairs
pairs = 28066
bridges = d['f116r_exact_diffusion']['shared_exact_bigrams']
assert len(bridges) == 8
assert {r['bigram']: r['global_count'] for r in bridges} == {
    r['bigram']: r['corpus_count'] for r in c['upper_vs_lower']['L1_shared_bigrams_with_upper']}
assert max(x['global_count'] for x in bridges) <= 15
for row in m['leave_one_entry_out']['table']:
    links = Counter()
    targets = defaultdict(set)
    weight, types = 0.0, 0
    for item in bridges:
        entries = set(item['source_entries'].split(',')) - {row['dropped_entry']}
        if not entries:
            continue
        # Split each target occurrence equally between its remaining matching entries.
        occurrences = len(item['lower_occurrences_f116r_L1'].split(';'))
        links.update({entry: occurrences / len(entries) for entry in entries})
        types += 1
        weight += log((pairs + 1) / (item['global_count'] + 1))
        for pos in item['lower_occurrences_f116r_L1'].split(';'):
            targets[int(pos.split('.')[1].split(':')[0])].update(entries)
    prob = [n / sum(links.values()) for n in links.values()]
    eff = exp(-sum(p * log(p) for p in prob))
    multi = sorted(line for line in targets if len(targets[line]) > 1)
    assert types == row['L1_rare_bigrams']
    assert isclose(weight, row['L1_rarity_weight'], rel_tol=1e-12)
    assert len(links) == row['L1_entries_represented']
    assert isclose(eff, row['L1_effective_entries'], rel_tol=1e-12)
    assert len(targets) == row['L1_lines_hit']
    assert len(multi) == row['L1_multi_source_lines']
    if row['dropped_entry'] == 'none':
        assert multi == [35, 39, 40]
        assert sorted(links.values()) == [1]*6 + [3]
        print('Allocated target hits', dict(sorted(links.items())), 'multi-entry lines', multi)

bench = b['adjacent_30x15_window_benchmark_summary']
assert all(x['n_other_windows'] == 82 for x in bench.values())
for field in ('shared_types', 'B_type_coverage', 'shared_bigram_types', 'B_bigram_coverage',
              'rare_shared_bigrams_le15', 'rarity_weighted_bigram_overlap', 'rarity_weighted_type_overlap'):
    assert bench[field]['target'] > bench[field]['max']
for x, field, nt, nb in [(d['comparison']['f116r_exact_metrics'], 'target', 107, 138),
                         (d['f111v_adversarial_comparator']['exact_metrics'], 'max', 108, 127)]:
    assert x['shared_types']/nt == x['B_type_coverage']
    assert x['shared_bigrams']/nb == x['B_bigram_coverage']
    assert isclose(x['rarity_bi'] * log(2), bench['rarity_weighted_bigram_overlap'][field], rel_tol=1e-12)
assert c['upper_vs_lower']['L2_shared_bigrams_with_upper'] == []
assert b['starless_paragraph_comparators'][-1]['shared_bigram_types'] == 1
early = s['reciprocal_competition']
assert early['n_candidates'] == m['enumeration_audit']['prior_reciprocal_candidate_count'] == 709
assert early['n_candidates'] + 23 == m['enumeration_audit']['corrected_candidate_count_after_excluding_f116r_source_overlaps']
assert early['exact_L1']['rank_composite'] == 24
assert m['distributed_diffusion']['L1_metrics']['composite_rank_of_732'] == 1
print('Verified benchmark summaries, units and all 11 saved entry-omission rows including baseline.')
