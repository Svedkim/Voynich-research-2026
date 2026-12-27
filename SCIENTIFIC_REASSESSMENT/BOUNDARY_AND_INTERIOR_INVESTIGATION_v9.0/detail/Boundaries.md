# Does the ordinary join survive an interruption?

**The facing characters carry much less evidence for the recorded pairing at a line turn. Drawing interruptions also show a drop, with greater uncertainty.** A small residual association is possible at both. These tests give no reliable ranking of drawings against turns and no direct measure of a pause or a change of subject.

## A choice on f13v

On f13v.6 the marked break `dy <-> oty` pairs **y** with **o**. On f13v.8 the break `okald <-> dytaiin` pairs **d** with **d**. The other sheets favour the crossed assignment **y→d, d→o** by a product of 76,538 against 28,795 for the recorded one. In the same paragraph, unmarked `otchy.daiin` on line 8 and `tchtod.otal` on line 9 do follow that preference. Step 4A joins the uncertain commas of raw `o,kald` and `d,y,taiin`. On f15r.2 and .4 the rule gets the marked pairing `oly <-> okor`, `chl <-> sol` right.

## The comparison

Take two joins of the same kind from the same paragraph on the same page, using disjoint lines. For two turns this takes four lines. Hold the two endings and the two beginnings fixed. Compare the recorded matching with the only other assignment of beginnings. This isolates **two joins**. Exchanging two interior groups in the Grey Mass test could change three or four joins and gave the classifier more evidence.

Count final-to-initial EVA character pairs at ordinary within-line spaces on all other physical bifolios. Add one per cell. If the actual pairs are ab and cd, let P be the product of their counts, and Q the product for ad and cb. Give a win for P > Q, a loss for P < Q and half for equality. Each eligible join contributes its average over its possible partners. Thus a join with many partners gets the same total weight as one with a single partner. All positions are occurrences, including repeated spellings.

| Kind | Available | Eligible | Two-join choices | Ties by weight | Recorded score and sheet range | Score implied by model |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary space | 27,314 | 27,314 | 714,960 | 41.9% | 62.29% (61.01–63.25) | 62.47% |
| Drawing marker | 752 | 720 | 2,497 | 42.3% | 51.78% (48.78–54.62) | 58.19% |
| Same-paragraph turn | 3,240 | 2,720 | 8,669 | 39.3% | 51.07% (49.50–52.59) | 60.66% |

The final column asks what score to expect **if the ordinary odds applied** to the available four characters, averaging max(P,Q)/(P+Q). This is a diagnostic assumption. The ordinary score nearly matches its prediction. Even after allowing for less distinctive alternatives at drawing markers, their observed score falls 6.41 points short. For turns the shortfall is 9.59 points. Trusting the full odds costs information at breaks. Mean log₂[2P/(P+Q)] against an even choice is +0.129 bits for ordinary spaces, −0.033 for marked joins and −0.098 for turns.

## Two direct controls

Each row compares the same eligible break choices with their matched ordinary choices. The second control excludes model ties from both sides, so compare **across** a row.

| Match | Kind | Eligible joins | Break score | Ordinary score | Ordinary advantage in percentage points and sheet range |
|---|---|---:|---:|---:|---:|
| Same lines | Drawing | 710 | 51.61% | 59.38% | 7.77 (4.16 to 11.63) |
| Same lines | Turn | 2,718 | 51.07% | 61.11% | 10.04 (8.07 to 11.90) |
| Same facing characters | Drawing | 367 | 55.13% | 62.67% | 7.54 (−0.96 to 16.60) |
| Same facing characters | Turn | 1,096 | 52.14% | 64.27% | 12.13 (4.40 to 18.86) |

* **Same lines.** Remove ordinary joins touching either break's tokens. For drawing interruptions, average every ordinary pairing across the two lines. For turns, compare the two closing lines to each other and the two opening lines to each other, then average available sides.
* **Same characters.** Find ordinary choices on two distinct lines in the same paragraph with the exact same two endings and two initials in either assignment. Again exclude the four break tokens. Average all such matches. Only 468 marked and 1,696 turn choices have this support and a non-tied prediction. The drawing contrast is now imprecise.

Both controls recompute partner weights on eligible choices. Ranges are the central 95% of 9,999 resamples of contributing physical sheets with replacement, keeping fitted tables fixed and resampling a matched difference jointly. They describe sensitivity to sheet composition. Choices reuse joins, lines and training data. Sheets share hands and sections. The ranges omit training uncertainty and multiple testing.

## How much could survive?

* Requiring the two right groups to have equal lengths gives 61.27% ordinary, 52.59% marked and **52.78% for turns** (50.14–55.45). Requiring both left and right lengths to match leaves just 71 marked and 236 turn choices. A modest residual is credible enough to investigate. Its size is uncertain.
* Requiring all four ordinary cells to have at least 20 training occurrences gives 61.61%, 50.33% and 50.52%. Learning the table from other sheets' breaks of the same kind gives 50.84% for drawings and 50.98% for turns. These smaller training sets have limited power to reveal a different rule.
* All 50 sheets exceed half on ordinary joins, 19 of 38 on drawing markers and 28 of 50 on turns. Of 752 marked joins, 654 come from herbal pages. On pages containing markers, turns give 52.45% against ordinary 60.59%. On the six Q20 sheets, ordinary joins give 64.72% (9,009) and turns 50.08% (449). No Step 4A drawing joins occur in Q20.
* Relaxing the paragraph match between choices yields 62.50%, 51.94% and 50.70%. Separately, 398 of 472 consecutive cross-paragraph joins have another such join on the page with no shared lines. They score 51.70%, with 60.18% ties.

This evidence concerns the assignment of adjacent **transcribed characters**. The two margins can each have strong positional preferences while their pairing carries little information. Segmentation conventions, local placement, a different reading path and production practices remain possible influences. Nothing here tests whether ideas continue across the break.

## Scope and replay

Step 4A defines ordinary versus marked within-line joins. The ZL section of pack 04 supplies raw locus order. The 746 `<->` and six `<~>` markers indicate intruding drawings, the latter also flag vertical misalignment. They were not independently remeasured. The turn filter requires consecutive raw loci, excluding 39 same-paragraph joins that skip a locus, as in the earlier Senior edge audit (r27, r340). This tests a broader relation than exact duplicate groups at a seam.

Run `python boundaries.py /path/to/project_sources [output_directory]` with Python 3 and NumPy. The [script](boundaries.py) verifies input 01 and 04 digests. [Scores](BoundaryScores.csv) gives all filters and sheet ranges. [Sheet summaries](BoundarySheets.csv) gives the main and controlled results. [Break pairs part 1](BoundaryPairs1.csv) and [part 2](BoundaryPairs2.csv) list every within-paragraph drawing and turn choice, with one-based positions, both products, same-line and exact-inventory control scores. Empty control fields indicate ineligibility. To recover each aggregate from its eligible pairs, weight a pair by the sum of the reciprocals of the two joins' partner counts.
