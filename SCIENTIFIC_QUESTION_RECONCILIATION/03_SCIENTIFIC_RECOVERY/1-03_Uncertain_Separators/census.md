# One changed separator · saved passage census

The 24 November Roles and Layout study compared the same spelling under two divisions. Its [original results and checks](sources.md) survive separately from the study summary about contextual roles in the corpus. All numbers below come from the saved passage records.

## What counted

- Compare contiguous ordinary prose (P0) on **different physical bifolia**. Exclude all of M-1 (f75v) and M-5 (f80v) from both sides of the generalization count. Keep the all-sheet results separate.
- Use literal lowercase groups separated by clear dots. An uncertain field, other disallowed markup, drawing interruption or paragraph break stops a passage. ZL3b supplied 28,455 clear groups, 26,076 after sheet exclusions.
- Join exactly two adjacent nonempty groups on the longer side. Every character and every other boundary must agree. At an internal join at least one unchanged whole group must flank each side. An edge join splits the first or last intact group.
- **Primary** comparison uses four versus five groups, internal join, both within rows. Seven sensitivities vary width (also three versus four), flanking and layout. A turn means exactly one passage crosses one ordinary line ending, on consecutive numbered P0 rows in the same paragraph and page, with a normal continuation and unobstructed end and start. The changed gap itself must be within a row.
- Count overlapping windows first. Extend common flanks and collapse repeated matches at the same physical correspondence for examples. The post-ZL sensitivity was specified after seeing the ZL results and inspecting the first two examples, before the IT search. It retained the same rules but used native IT2a readings, rows and paragraph flags (33,381 clear groups in 3,884 P0 rows). No IT shuffle series was run.

## What was found

Each observed cell gives **internal / edge** window pairs. The last column counts the saved ZL draws with at least one hit of each kind after exclusions. It uses the same 199 draws throughout.

| Groups | Layout | ZL excluded sheets removed | IT excluded sheets removed | ZL all | IT all | ZL draws with hits, internal / edge |
|---|---|---:|---:|---:|---:|---:|
| 4 vs 5 | Within lines | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 4 vs 5 | One turn | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 1 | 0 / 0 |
| 3 vs 4 | Within lines | 0 / 0 | 0 / 1 | 0 / 1 | 0 / 3 | 5 / 18 |
| 3 vs 4 | One turn | 0 / 0 | 0 / 1 | 0 / 1 | 0 / 2 | 4 / 5 |

The within-line four/five comparison after exclusions had 11,827 intact and 8,676 split ZL windows, 97,842,173 oriented pairs and 195,684,346 legal internal join comparisons. IT had 18,219 and 14,680 windows, 255,489,797 pairs and 510,979,594 internal comparisons. These windows share writing extensively. Their large counts cannot serve as independent trials.

The three full-ZL window hits reduce to two correspondences. IT has six hits and five correspondences. The short discovery window is nested in the longer one in each source. In addition to the [four requested witnesses](witnesses.md), IT had an excluded three/four edge pair at f79r.2 and f75v.41, both discovery sheets, `olshey.ol.shey` versus `ol.shey.ol.shey`. ZL has `olshee` at f79r and `ol,shey` at f75v. It cannot enter the ZL count.

## Why the controls matter

The saved PCG64 draws (seed 752431) permuted whole identities within page, exact transcribed length and line band (single, first, last, early or late interior). Eligibility, turns, page repertoire and each slot’s length stayed fixed. There were 24,341 positions where different forms could exchange. These controls disrupt order while retaining many constraints. They do not simulate rival historical mechanisms.

The primary count was zero in the manuscript and in every draw. Its plus-one upper-tail rank was 1.0 because every draw tied. **There is no evidence here against alternative grouping.** The controls were sometimes positive at shorter widths. Extending the all-zero description to those checks would be incorrect.

The post-census ZL opportunity diagnostic retained cross-sheet matching without whole neighbors. The 11,963 physical pairings represented 509 fused spellings and 1,015 written split pairs on 48 sheets. The spelling `saiin` alone contributed 2,380 pairings across divisions. These are opportunities for literal matching and can arise from common forms. They supply no independent equivalence labels.

[CSV](census.csv) · Each row is a saved width/layout/join cell. Oriented pairs count the same windows before testing either join type. Legal offsets count possible joins. Do not sum the pair denominators across join types. Blank control fields mean no corresponding series. [Extraction script](check_census.py) reads stored counts and counts nonzero draws without repeating the search.
