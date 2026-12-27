# Boundary and Interior Investigation

**Senior programme · 16 December 2026 · Exploratory research against active corpus v9.0**

**The writing around a space tells us a good deal about which groups belong next to each other. It tells us much less about the precise spelling to put there.** Even after matching length and the two outer characters, a small ordering preference remains. Familiar spellings recur locally, including across star marks. These findings constrain a connected account of the writing. They leave the historical function of that connection open.

This follows the [Grey Mass Investigation](../GREY_MASS_INVESTIGATION_v9.0/README.md). We used 3,986 retained lines of Step 4A. Q20 denotes the star pages in quire T, with 10,093 groups on 23 page sides of six physical sheets. A character means a transcription character unless stated otherwise. A group is a transcribed string between separators. All two-choice scores count a tie as half. Comparisons reuse material.

## 1. Which joins explain the ordering result?

On f111r.41 look at five consecutive groups. The two in bold have the same length and end the same way. Exchange them.

| Version | Passage | Two joins that distinguish them |
|---|---|---|
| Recorded | raiin **cheody** qokechy **qokeey** okedy | n→c and y→q |
| Alternative | raiin **qokeey** qokechy **cheody** okedy | n→q and y→c |

**The first pairing occurs in 102 of 107 such Q20 choices across 80 lines, and 82 of 94 elsewhere.** Both orders contain the same endings and beginnings. Their pairing differs. Replace the `q` option with `o` and the corresponding preference for `n→c` weakens to 60/97 and 46/84. The example and contrasts were selected after scoring. On f114v.22 the writing goes against the first preference.

The original 4,901 Q20 exchanges reproduce exactly. Learn from the other five star sheets and use only the two characters facing each other across each affected space. This gives **71.88%**, with 3,015 wins, 1,016 ties and 870 losses.

- **A small set carries much of the result.** Select ten joins afresh on training sheets alone and those ten score 67.17%. The ten most frequently affected score 63.26%. The strongest individual contributor, `y→q`, can be removed and the rest still score 72.05%. Several joins support the same choices.
- **It travels.** Learn the full table entirely outside Q20 and it scores 72.05% on Q20. In the reverse direction it scores 67.04%. Effects vary across sections. The biological pages show the clearest replication of the example above.
- **It survives transcription checks.** On 2,312 shared comparisons, the scores are 71.93%, 71.93% and 71.58% in Step 4A, reduced RF and IT. These are readings of the same pages.

[Join counts, credit and exceptions](joins/Joins.md) · [Alternative readings and units](reading/Readings.md)

### How local is it?

A stricter test compares just two joins. It matches the groups' lengths, paragraph, row role and ordinal position across two separate rows. Facing characters score **60.61%**, outward characters 51.05%. On 202 comparisons allowing both distances, the immediate beginning gives 60.89% and skipping one group gives 49.50%.

In a separate two-join test within paragraphs the ordinary-space rule scores **62.29% at ordinary spaces, 51.07% across line turns and 51.78% at marked drawing interruptions**. With exactly the same inventory of facing characters, the drop at line turns persists. The drawing comparison becomes imprecise. Q20 alone gives 64.72% across ordinary spaces and 50.08% at line turns. No drawing joins occur in this Q20 sample. A line turn can weaken this particular relation even if the subject continues.

**A rival explanation works.** Suppose a shared condition at a space favours particular endings and beginnings independently. A statistical mixture of four such conditions scores **71.66%** on the original Q20 exchanges. A direct table scores 71.88%. We cannot infer that the writer chose one character in response to the other, or that four actual historical categories existed. When every other character on both sides is held fixed within a paragraph, only 13 trials give a decision across the manuscript.

[Position controls and shared conditions](critical/Challenge.md) · [Line turns and drawings](detail/Boundaries.md)

## 2. What survives with both ends and length fixed?

On f103r.37 exchange the middle groups of qokshy **qokeedy qokchdy** chsky. The sequence of facing pairs is `y→q, y→q, y→c` either way. Neither order has a complete adjacent pair in training and both have equal total edit distance. Looking up to three transcription characters into each side of each space picks the recorded order here.

| Held-out placement test | Exchanges | Result |
|---|---:|---:|
| Facing characters under this restriction | 762 | 50%, every choice tied |
| Up to three characters each side, other sheets | 762 | **55.12%** |
| Remove all training joins involving either candidate | 762 | 54.99% |
| Simply prefer smaller total edit distance | 762 | 54.07% |
| Q20 tested using all other manuscript sheets | 325 | 55.38% |
| Q20 tested using only other star sheets | 325 | 51.69% |

Only four of 1,999 frame-preserving shuffles with refitting reach the pooled 55.12% (one-sided p = .0025). The gain is modest. Simple spelling resemblance performs comparably. Of 16 exchanges with **both** candidates naturally unseen, the result is eight right and eight wrong. Fixing two literal characters at each end leaves only 87 Q20 exchanges, scoring 50% with star-only training. Even which cases qualify depends on the transcription units.

**The 71.88% and 55.12% have different denominators.** Subtracting them cannot measure the fraction of information in the ends. In the second test the facing rule is forced to tie. The measured gain requires differences beyond those characters. Some of these differences are only one step farther in.

[Placement controls, refits and individual exchanges](order/Order.md)

### Hide the middle without offering two answers

On 20,323 eligible sites, with length and outer characters visible, 3,294 answers are missing from the training choices. A baseline using training frequency, section, hand, position and related controls gets **41.13%** right. Fitting full neighbours as additional features gives **40.65%**. It also worsens probability estimates on the 17,029 known answers. The primary reconstruction test fails.

In exploratory checks, averaging the models equally saves **0.0082 bits** per known answer. Replacing the real neighbours with those from other rows in the same frame on the same page erodes that advantage. Letting the baseline draw 10% of its probability from matching spellings on the preceding three rows saves **0.0129 bits**. Using all other rows of the page saves 0.0384 bits, with many more opportunities. Only 54 of the 3,294 missing answers even appear elsewhere on the page.

This fits a distinction in the earlier register. Exact identity helped predict position in r289. In r367 neighbours helped shortlists for fully hidden groups while first choices barely changed. The present mask reveals much more of the answer. Its percentages cannot be compared directly with r367, and it leaves r368's sparse repeated flanks and r373's class transfer unresolved at their original scope.

[Masked predictions and model checks](masked/Masked.md)

## The connection between the two results

**At a line turn the strong immediate pairing weakens, while a local preference for particular spellings can extend across several rows.** In Q20, among groups already identical in length and both ends, 1,141 of 2,909 pairs one to three rows apart match all the way through. Rearranging within page, frame and entry-opening status predicts 1,034. All six sheets contribute an excess. Across marked star starts alone we see **620 matches against 556 expected**. The excess persists after removing initial `q` forms.

This shorter-distance result was exploratory. In the planned comparison, the difference between staying inside an entry and crossing a star was inconclusive. At eight or more rows, evidence of a page preference is sensitive to how the control is built and to sheet T-6. We cannot use these results to identify a star's topic, assume that every star starts a new independent unit or claim that entries have no effect.

[Star comparison, alternative controls and sheet breakdown](context/Context.md)

## Decisions for Senior review

| Question | Decision at this scope |
|---|---|
| Which pairings support the star-page score? | Accounted for, with contributions shared across joins. |
| Does information survive fixed ends and length? | Yes for modest pooled placement. Strong recovery of the missing spelling remains unsupported. |
| Can one undifferentiated rule for ordinary spaces carry over to line turns? | The measured ordinary pairing loses most of its advantage there. |
| Does a star mark determine the local spelling stock? | Open. Local recurrence crosses the marks. |
| Have we identified a historical mechanism or unit of meaning? | Open. Direct dependence, a shared condition and local reuse can overlap in their predictions. |

**Next discriminating test.** Find an independently measurable third feature, such as the physical width of an ordinary gap, before looking at the facing letters. Ask whether it predicts both sides on held-out sheets and reduces the remaining association, controlling for hand, position, nearby letter shapes and writing space. Width could be a consequence of the shapes themselves. A useful result would need to survive that challenge. No photographic test was run here.

[Materials, limitations and replay](Replay.md) · [Checksums](SHA256SUMS) · [Combined scientific synthesis](../COMBINED_SCIENTIFIC_SYNTHESIS_v9.0/README.md)

Separate research record. The active v9.0 corpus, navigation and earlier verdicts remain in place.
