# What survives when the two sides use the same interruptions?

**Terminal-looking spelling remains prominent before later drawings. The evidence that ordinary opening behaviour uniquely fades with repetition is much weaker.** These are retrospective joins of archived scores, with no change to the original decisions. All group counts below use strict ZL.

## The same lines on both sides

STOP measures how ending-like the group before an interruption looks. OPEN measures ordinary line-opening affinity immediately after it. Rank is the fraction of the original control pool beaten, with half credit for ties. The earlier 1-05 recovery found changes of −0.00534 for STOP across 45 lines and −0.10584 for OPEN across 25. Subtracting those gives a tempting 10.05 percentage point difference from **unequal populations**.

Join by full locus and number of groups preceding the marker. The 25 common lines have 25 second and nine third interruptions on 11 physical bifolios. Average later ranks within line, then lines within bifolio, then bifolios equally.

| Original ranks | First | Later | Change |
|---|---:|---:|---:|
| STOP | .83588 | .76955 | −.06632 |
| OPEN | .58478 | .47893 | −.10584 |
| STOP minus OPEN | .25110 | .29062 | +.03952 |

The gap widens on five bifolios, narrows on four and ties on two. Keeping only the 27 pairs with identical control-line sets at all four positions leaves +.02448 on 21 lines and ten bifolios. This restriction changes the sample. Even identical lines supply different control groups at successive positions. On the full 25 lines raw STOP scores **increase** by .03923 while their controls increase by .09566. Raw OPEN scores fall by .07413 and controls by .01553. A rank drop can accompany a rising target score. The two models have different scales and neither estimates whether a writer will stop. No interval supports calling the changes equal or different. MECH1-T1's separate 19-line primary remains inconclusive.

## The apparent third-break rebound

On just the nine lines supplying all three observations, equal weighting of the four bifolios gives the following profile.

| Interruption | STOP | OPEN | Resuming group starts with y |
|---|---:|---:|---:|
| First | .91667 | .56250 | 0/9 |
| Second | .80729 | .39167 | 0/9 |
| Third | .66146 | .79762 | 6/9 |

**Every scored third resumption is the first of exactly three groups at the end of the line.** Five y-initial cases come from f26r.8–9 and f33v.2, .4–5. The sixth is f90v1.3. The other three read shykol on f75r.17 and olcheey twice on f90v1.4–5. Step 4A has 30 third interruptions in total. Only three of the other 21 resumptions start with y, and 18 of 21 have fewer than three groups left. These excluded sites have different eligibility. The original controls match absolute position and line length. They cannot show whether this result generalizes to third interruptions with different remaining space or spelling. Initial y was noticed after inspection and may itself influence OPEN.

The photograph of f90v1.4–5 shows sy between the same two branches while its recorded position changes from sixth to seventh. The added leaf on the lower row and an apparently empty interval farther right leave the three break indices unchanged. IT records no break at the leaf. At f93v.2–3 daiin stays seventh but changes physical interval. Thus even matching total length and interruption indices leaves physical opportunity uncontrolled. See the prior review's `Return.md` and `history/Stem.md`. Its narrow-pocket forecast failed on f90v1.3 versus .4.

## Does the same control lose on both sides?

For each interruption align the two adjacent groups to the same cut on every control line shared by both studies. This question concerns **two groups at one edge**. Earlier recovery 1-01 studied **one group between two edges** and found 36 strict joint wins in 68 comparisons, already constrained to 36–37.

| Shared edges | Common links | Both win | Possible given each target’s margins | Mean under rearrangement | Edges allowing variation |
|---|---:|---:|---:|---:|---:|
| 178 first | 855 | 459 | 431–485 | 454.83 | 36 |
| 35 later | 124 | 52 | 46–62 | 52.67 | 8 |

For n common controls and s, o strict wins on each side, sum the target bounds max(0, s+o−n) and min(s,o). Permuting the second win list within target gives mean s×o/n. Counting ties as half instead, the average joint product less product of marginal means is −.00600 first and +.00220 later, weighting lines then bifolios equally. The small residuals give little reason to invoke a special pairing of control losses. Conditioning on each target removes between-target variation. It cannot decide whether strong STOP targets also tend to have strong OPEN neighbours. Reused controls and adjacent events preclude independent-trial interpretations.

## Limits on a shared mechanism

- LC1 shows interior drift (+.050) and a much larger final change (+.306). LC2 links prefix extent to predicting closure. MECH1-T2 slopes for ending-like form given closure (.023 finals, .013 obstacles) both admit zero. A physical trigger common to both remains unestablished.
- Original matched first OPEN ranks .634, falling to .498 on exclusion of ambiguous ZL loci. STOP survives six views. Learned groups cross 388/1,812 uncertain versus 527/20,100 certain separators. Excluding whole lines changes the available material. It cannot isolate spacing alone. Across 752 drawing edges the nearest post-break distribution shifts from all starts under pairwise pooling to interiors on full support.
- A model can exploit local continuation while writing changes near an obstacle. MECH0-T03 disfavors a hard return to the start, with continuation versus early-interior reset unresolved. Across 69,380 character targets an implementation using cross-line context lost .0383 bits per character against within-line context. A predictor penalty cannot establish an absence of carryover. The prior review counted six exact repeats at 3,240 raw-adjacent paragraph-internal turns versus about eight expected after conditioning on available spellings.

## Replay and provenance

Run `python3 checks/Replay.py` with [Edges.csv](checks/Edges.csv). To verify the extract, append the five local paths in [Sources.csv](checks/Sources.csv) order, using the unzipped Step 4A file last. [Replay.py](checks/Replay.py) checks the hashes and regenerates the extract from the original mapping and target tables, including BND3's external scores. Each outcome code gives STOP then OPEN, with W, L and T for win, loss and tie, in sorted shared control order. Blank scores identify third positions outside the paired STOP and OPEN roster. The sole later OPEN without a first OPEN, f29v.8, remains in the 35-edge comparison.

Historical pointers in GitHub Voynich-Research include `SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY` entries 1-01 and 1-05 (especially `same_line.csv`), the v9.0 roots beginning `bnd4o_`, `mech1_t1_`, `positional_step4a_`, and register r117–122, r140, r143–144, r172–175, r185–186, r200, r341 and r361. The new joins above use archived data throughout.
