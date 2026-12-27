# How much could the ZL search detect?

**Zero changes in 88 repeated keys gives little evidence that matching neighbors preserve a division.** Keep the [strict search](../recurrence/README.md) intact, then pool every eligible window by its middle string with dots removed. Include singletons and allow the identities of both flanking groups to vary. Only **11 of 88** repeated keys have a second division anywhere in that pool. For the four-group match, all 17 eligible examples of `shedyqokedy` read `shedy.qokedy` even with the flank identities free.

| Middle as one group | Instances | Split form | Instances | Repeated keys |
|---|---:|---|---:|---:|
| `ockhey` | 6 | `o.ckhey` | 1 | 1 |
| `olshey` | 7 | `ol.shey` | 1 | 1 |
| `lchedy` | 74 | `l.chedy` | 3 | 1 |
| `ol` | 244 | `o.l` | 3 | 1 |
| `qokaiin` | 186 | `qo.kaiin` | 1 | 3 |
| `daiin` | 351 | `d.aiin` | 1 | 4 |

As a sensitivity check, randomly reassign the observed divisions without replacement among windows sharing the same middle string. For a key occurring `k` times, with `N` pooled instances and `nᵢ` in each division, the chance of seeing two or more divisions is `1 − Σᵢ C(nᵢ,k)/C(N,k)`. Summing over all 88 keys gives **0.6905 expected mixed keys**. The first two rows alone contribute 0.5357.

This benchmark treats divisions as exchangeable across pages, hands and contexts. It conditions on the observed transcription and excludes uncertain comma divisions. Windows can overlap. The expectation needs no independence between keys and gives no test of historical reading practice.

Run `python check.py PACK > opportunities.tsv` here with Python 3.8+ and the v1 transliteration pack. The [script](check.py) checks the pack hash and matches all [182 repeated windows](../recurrence/zl.tsv) before reporting [per-key counts](opportunities.tsv).
