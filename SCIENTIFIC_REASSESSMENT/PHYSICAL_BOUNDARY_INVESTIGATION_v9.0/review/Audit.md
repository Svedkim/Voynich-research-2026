# Independent check of the stopping decisions

**16 December 2026.** I reviewed [the design](../PROPOSED_DESIGN.md) before the counts and proposed planning scales. I subsequently inspected [the lock](../LOCK.md), the custody code and tables, the calibration key, all seven masked and seven visible calibration packets, and the three readings. This is an audit after the key was available. I did not serve as a blinded reader, examine evaluation photographs or score any choices or writing outcomes.

## Form choice

I independently recomputed the primary [support count](../custody/support.csv) from Step 4A with the SHA-256 in [bounds.py](../custody/bounds.py). I pooled each eligible spelling immediately by a hash of its common remainder. On the 976 herbal interior rows outside quire A, grouping by that hash, previous final character, hand and position gives 1,696 sites in 1,451 strata. Just 21 strata reach four rows, with 96 incidences on 87 rows. None contains four rows on one bifolio.

An independent check used bipartite matching. Each stratum of size 4–7 can supply at most one quartet. Give it four slots each linked to all its row IDs. For each subset of 21, 20 and 19 strata, seek a distinct row per slot by augmenting paths. Respectively 0 of 1, 0 of 21 and 4 of 210 subsets admit full assignment. Two separate pairs of strata have only six and seven distinct rows respectively. This independently explains the loss of two sets.

**Nineteen is an optimistic ceiling under the frozen readings and matching variables.** No spatial or room allocation has been demonstrated. Under the lock's independent-set approximation, a +25 percentage point change at 19 sets would require a set SD of at most 0.3535. The 39-set screen depends on the assumed SD of 0.5. It is a planning decision made with the ceiling known. Neither the SD nor the attainable effect was measured.

## Calibration

The [key](../calibration/key.csv) matches the packet key. The [construction](../calibration/panels.py) conceals the projected band across all views of the nominated heights beyond 120 px from the field origin. In all 28 panels I checked the retained left strip and masked band against the visible crops. Both C15 and C25 end at ruler position 340 with no readable obstacle. C16 and C24 intersect projecting strokes between main text bodies at the left. These are genuine, conspicuous defects. All three readers rejected all four. This check gives little information on subtle registration errors.

| Check on 24 nominations | [Pine](../calibration/Pine.csv) | [Cedar](../calibration/Cedar.csv) |
|---|---:|---:|
| Accepted by masked reader | 16 | 16 |
| Also accepted by [visible reader](../calibration/Reference.csv) | 15 | 15 |
| Same feature within 22 px of visible estimate | 15 | 14 |

Both readers accepted 15 in common and agreed within 22 px on all 15. Their joint successes number 14. C27 has an ambiguous spur in the visible reference. Cedar's C20 differs by 27 px, though its plausible interval overlaps the reference interval. Neither adjudication can lift either reader to the required 20. Excluding uncertain rows from the denominator would change the question.

## Limits

- The nominations are purposeful, clustered on four bifolios and selected with some overview exposure. The count describes these packets. It cannot estimate a manuscript-wide success rate.
- The common 22 px tolerance is a working scale. The records do not establish local body height, baseline slope or field origin independently for every row. The left origin on f2v differs by 50 px between C04 and C17. These rows cannot be assumed to share one field without further evidence.
- I count 12 visible-reference notes describing departure above or below the band, including six joint successes (C01, C02, C11, C14, C21, C23). C12 is marginal in addition. An accurate horizontal intersection can thus miss the path of the writing. The fixed mask leaves parts of drifting rows, tall strokes and the entry strip visible. This calibration does not validate concealment of future target identities. Readers share model lineage, and a single visible estimate remains fallible.
- The geometry stop is decisive for this implementation. No spacing variance, usable matched spacing roster or behavioural effect has been established. The form-choice ceiling is a separate limitation. Neither result tests whether writers adapted to available space.
