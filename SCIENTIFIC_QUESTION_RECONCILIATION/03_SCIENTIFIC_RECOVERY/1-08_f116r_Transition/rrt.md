# What the analogue comparisons tested

**Both decisions remain exploratory.** RRT1 examined literal label repetition below a visually similar layout. RRT2 asked how much of f116r's overlap also occurred within ordinary starred sequences. Neither supplied a second example of the same multi-line register followed by unstarred prose.

## RRT1 · Isolated labels on f80r

RRT0 found no clean independent exact analogue. It selected f80r by visual arrangement and retained f86v3 as a nonsequential alternative. A search excerpt exposed f80r label identities before the protocol was fixed, although the overlap score was still unseen. The initial execution confused raw IVTFF locus numbers with Step 4A running-line indices. All initial results were invalidated. The corrected run used the numeric part of `locus_id` after repeating disposable f84r calibration. Both the identities and a wrong-window score had already been seen. There was no formal promotion gate.

Ten distinct normalized ZL labels at f80r.1–10 were compared with ordinary prose at .11–27 and every later 17-line window starting at .28 through .37. Controls overlap one another. Each label had weight `log2((N + 1)/(f + 1))`, using total Step 4A running tokens and that label's running-text frequency. Coverage divided the weight of unique labels present at least once by total label weight, retaining zero-frequency labels in the denominator.

| Corrected comparison | Exact hits | Weighted coverage |
|---|---|---:|
| Immediate .11–27 | `olky` alone, 1/10 | 10.798247 / 121.888083 = 0.088591 |
| Four later windows starting .28–31 | `okaly` and `olky`, 2/10 | 0.177860 |
| Six later windows starting .32–37 | `olky` alone, 1/10 | 0.088591 |

The target tied for fifth of eleven. Zero wins and six ties against ten controls give superiority **0.30** with half credit for ties. The archived exact-hit check found `olky` in ZL3b-n and IT2a-n and zero hits in RF1b-er. This check did not rank alternate-transcription controls. The result weakens generic immediate repetition of isolated labels. It does not test transfer of phrases from multi-line records.

`NO_PREFERENTIAL_IMMEDIATE_F80R_LABEL_TO_PROSE_EXACT_TRANSFER_UNDER_CORRECTED_EXPLORATORY_RRT1`

## RRT2 · Ordinary local continuity

The strict set took ten consecutive STAR entries on f103r–f115v with an eleventh entry immediately following and 15 same-page lines available from its start. The permissive set allowed any later 15-line block disjoint from its source. Its **109 comparisons include all 22 strict rows**, using the same 22 source windows on nine page sides. Windows overlap. These comparisons concern ordinary continuity, distinct from the three final-star transitions in r157.

The inherited phrase measure counts distinct exact within-line bigrams with at most 15 occurrences corpus-wide. Spread counts source entries and later lines touched by such pairs. Comparator cells are separate maxima, potentially from different rows.

| Measure | f116r | Strict maximum | Permissive maximum |
|---|---:|---:|---:|
| All shared bigram types | 8 | 6 | 7 |
| Rare shared bigram types | 8 | 5 | 6 |
| Source entries represented | 7 | 4 | 5 |
| Target lines hit | 7 | 4 | 5 |
| Lines linked to multiple entries | 3 | 2 | 2 |
| Rarity-weighted overlap, RRT2 scale | 67.159808 | 41.259471 | 49.710062 |
| Shared token types | 46 | 43 | 43 |
| Fraction of target token types shared | 0.429907 | 0.390909 | 0.400000 |

**No ordinary comparison matched the joint profile.** Yet 18/22 strict and 102/109 permissive rows had rare overlap. At least one line linked to multiple entries in 9/22 and 57/109. On f116r only .35 combines **distinct** bridge types from different entries. Lines .39 and .40 each match the same `shey qokain` present in S1 and S10. Three multi-entry lines therefore give one example of combining distinct fragments. In the separate 92-window source census, three windows exceeded f116r's four bigram types repeated across entries, reaching five.

Fifteen target lines yield 140 within-line pair positions on f116r, versus 102–141 strict and 99–141 permissive. RRT2's strongest permissive f111v rows link .1–25 or .4–28 to .35–49. The earlier f111v comparison used .5–34, a different source. For f116r, the diffusion record's 96.891122 multiplied by ln(2) equals RRT2's 67.159808 to displayed precision. Keep the recorded scales separate.

### Saved sensitivity limits

Each tuple gives rare types / entries / target lines / lines linked to multiple entries. The ordinary columns give componentwise maxima.

| Target lines at ceiling 15 | Ordinary windows | f116r | Ordinary |
|---|---:|---|---|
| 8 | 59 | 5 / 4 / 3 / 1 | 5 / 3 / 4 / 1 |
| 10 | 48 | 6 / 6 / 5 / 3 | 5 / 4 / 4 / 2 |
| 12 | 37 | 8 / 7 / 7 / 3 | 6 / 4 / 3 / 2 |
| 15 | 22 | 8 / 7 / 7 / 3 | 5 / 4 / 4 / 2 |

| Corpus frequency ceiling at 15 lines | f116r | Ordinary |
|---|---|---|
| 5 | 4 / 2 / 3 / 0 | 2 / 2 / 2 / 1 |
| 10 | 6 / 4 / 5 / 0 | 4 / 3 / 4 / 2 |
| 15 | 8 / 7 / 7 / 3 | 5 / 4 / 4 / 2 |
| 20, 30, 50 or 100 | 8 / 7 / 7 / 3 | 6 / 5 / 5 / 2 |

The corpus synthesis's general sensitivity statement needs qualification. At eight lines the rare count ties, source spread leads and line spread trails. At ceiling five source spread ties. The multi-entry count is zero at ceilings five and ten. The dimensions were chosen after inspection of f116r. These are historical sensitivities, with no independent significance or change-point inference.

`ORDINARY_LOCAL_COHESION_DOES_NOT_REPRODUCE_F116R_DISTRIBUTED_PHRASE_CONVERGENCE_UNDER_EXPLORATORY_RRT2`

## Interpretation and verification

The RRT1/RRT2 synthesis ranked concluding or integrative discourse as a leading exploratory hypothesis. Its status remains conjectural. The comparisons weaken specific sufficient explanations. They leave open other forms of local continuity and cannot identify a source, direction, cause, summary, translation or semantic relation.

Sources are the RRT1 v0.2 frozen protocol, incident, corrected f80r windows, cross-transcription check and closeout, the RRT2 v0.1 closeout and three CSV rosters, and the v8.8.49 RRT1, RRT2 and joint synthesis roots (r158–159). [check_rrt.py](check_rrt.py) verifies retrospective counts, ties, overlapping rosters and the three multi-entry lines from saved records only.

```sh
python3 check_rrt.py RRT1.zip RRT2.zip diffusion.json
```
