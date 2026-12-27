# Voynich grouping study v1: what the result tells us

**Independent result review — 12 December 2026**

## Judgment

**The tested fixed grouping schemes do not earn preference over the adjacent-transition control. The study nevertheless provides useful evidence for retaining common recorded breaks and for modeling structure inside uninterrupted stretches. It has not identified the manuscript's historical signs, words or meaningful units.**

The strongest result is a distinction between a useful predictive relationship and a recovered unit. A code can help predict its neighbor without both belonging to one indivisible sign. A recorded break can remain useful while relationships extend around it.

For the original concern about transcription, this narrows one proposed remedy: the tested changes to the grouping of existing ZL codes do not reveal a superior fixed partition. The study does not evaluate the additional geometry or native variants identified by Stage 5A.

## Sources and review scope

I reviewed the supplied five-page results PDF and interactive inventory, the current GitHub repository, the original study brief, and the saved evidence package containing the specification, code and tables. Three independent reviewers examined the model methodology, inventory consistency and interpretation.

The attachments' Git blob identifiers match the files at graphical repository commit **0470413b8e427e48ab0f52a0f6968e953b8a5e4d**. The evidence archive's inventory is byte-identical to the attached inventory. Its differently rendered results PDF has the same text after whitespace normalization.

The main counts and examples reconcile. The reviewers inspected the program and saved outputs; this review did not refit the models, rerun the manuscript experiment or independently validate photographic sign boundaries.

Sources: [GitHub results][github_results], [GitHub inventory][github_inventory], [evidence package][evidence].

## 1. What was actually compared

The study uses native ZL3b-n prose on a fixed retrospective split of 50 physical sheets: 30 training, five development and 15 evaluation. The six-code evaluation contains 36,917 overlapping windows. Both sides of a physical sheet remain together. Each evaluation sheet receives equal weight. [Results, p. 5][results]; evidence specification.

The alternatives are:

| Model | Empirical component being tested |
|---|---|
| A — written groups | Cut at each recorded period or uncertain comma, with no additional cuts |
| C — internal cuts | Retain those breaks and allow additional subdivisions |
| D — free cuts | Allow any contiguous partition, including joins across recorded breaks |
| Pairs | Use overlapping adjacent-code transitions |
| Singles | Separate every code |
| Whole | Treat the whole window as one block |
| B | Shared variable-order character-context predictor |

A crucial detail: every competitor other than B is **80% B plus 20% its own empirical window distribution**. Pairs is therefore a supplement to the shared context model, rather than a pure bigram account. All models know the complete spacing pattern. Their probability tables also depend on position within the window and that pattern. [Results, p. 2][results]; evidence, STUDY.md and units.py.

C and D select one partition for each window width and spacing layout. That partition then applies to every spelling with that layout. The study does not choose different units according to the actual letters in each spelling.

This is a well-defined comparison of conditional prediction models. The experimental object is an existing transcription window, not a newly identified physical sign.

### The method could find one kind of hidden grouping

The setup included an invented example with planted pieces AB|CDE|F and a written space after C. Free cuts recovered the planted grouping even though it crossed the space. The split models also differed in the number of new combinations they allowed. This checks an actual capability of the search; it does not establish exhaustive sensitivity to the structures the manuscript might contain. [Brief, p. 2][github_brief]; evidence specification and setup checks.

## 2. Recorded breaks are useful under this comparison

For all five layouts containing one recorded period, every evaluation sheet favors retaining the cut at that position when the other selected cuts stay fixed:

| Layout | Evaluation windows | Cost of joining, bits/window | Sheets favoring the break |
|---|---:|---:|---:|
| A.BCDEF | 4,445 | 0.10119 | 15/15 |
| AB.CDEF | 5,576 | 0.27380 | 15/15 |
| ABC.DEF | 5,906 | 0.39246 | 15/15 |
| ABCD.EF | 5,757 | 0.42830 | 15/15 |
| ABCDE.F | 4,739 | 0.24709 | 15/15 |

The middle example selects ABC|DEF on development. For that layout, removing the middle cut harms the evaluation score; adding any of the other four cuts also harms the average in the reported single-cut comparisons. [Results, p. 1][results]; inventory and one_period.csv.

This gives a reason to keep these recorded breaks in the tested representation. It supplies no affirmative case for globally erasing them.

### The qualification is central

Every model was already given the spacing pattern. The study therefore compares how best to factor code probabilities **conditional on knowing the breaks**. It does not test prediction with versus without spacing information, discover the breaks independently, or establish that they are linguistic word boundaries.

There is also a finite-data explanation for a useful cut. Separating pieces lets their frequencies be estimated from more reusable observations. Joining creates a larger, potentially sparse table. A cut can improve prediction through that pooling even if the joined expression was historically one unit.

The five rows reuse the same 15 sheets and overlapping windows. They are consistent checks, not 75 independent replications. Nor did the evaluation compare every one of the 32 partitions as a newly selectable rival: the development choices and specified cut interventions define the reported comparison.

## 3. Internal structure helps, but the winning model is different

The principal evaluation losses are:

| Model | Loss, bits/code |
|---|---:|
| Pairs | **2.09733** |
| C — internal cuts | 2.11030 |
| D — free cuts | 2.11092 |
| A — written groups | 2.11823 |
| B — context alone | 2.15642 |
| Singles | 2.16027 |
| Whole window | 2.17133 |

Lower is better. These are scores over overlapping windows, with equal sheet weights; they are not whole-manuscript compression rates. [Results, p. 2][results]; STUDY.md.

### The positive internal-cut result is real and small

C improves on A by **0.00793 bits/code**, winning on **14/15 sheets**. Its adjusted interval is **+0.00305 to +0.01307**. This supports a modest predictive gain from the selected internal cuts under this estimator and split. C also beats Singles, so separating every code is not the best tested explanation. [Results, p. 5][results]

Approximately **80.7%** of C's total gain over A comes from the 5,648 windows with no internal separator. C and D both choose ABCD|EF there. Their gain over preserving the whole six-code window is 0.04216 bits/code, but Pairs improves on that split by a further 0.03161, on all 15 sheets. [Results, p. 2][results]; layout_summary.csv.

That locates most of the benefit inside uninterrupted stretches rather than in deleting recorded boundaries.

### The full grouping criterion was not passed

C loses to Pairs by **0.01298 bits/code**, with adjusted interval **−0.02234 to −0.00516**. D loses to Pairs by **0.01360**, with adjusted interval **−0.02268 to −0.00578**. The saved primary verdict consequently describes both grouping options as disfavored against at least one control. [Results, p. 5][results]; results/summary.json.

The correct conclusion is therefore not that a superior set of reusable blocks has been recovered. Some cuts improve one comparison, but the proposed fixed partitions do not beat the stronger local-dependence control.

### What the Pairs win means

The pair chain uses overlapping relationships AB, BC, CD, DE and EF. This differs from dividing a window into the three disjoint blocks AB|CD|EF.

Moreover, its score comes from the 80% context-model/20% pair-model mixture. B itself already uses variable-length context. The result compares finite-data probability estimators, not the existence of long-range relationships in the manuscript.

The defensible statement is:

> Adding adjacent-transition probabilities worked better than adding these fixed partitions.

The result does not show that Voynich is generated by a purely first-order process, that its alphabet consists of two-code units, or that longer structure is absent.

## 4. Permission to cross breaks did not demonstrate an overall benefit

D differs from C in only **971 windows**, or **2.63%** of the main evaluation set. All have multiple separators.

Its mean gain over C is **−0.00062 bits/code**, and it wins on **4/15 sheets**. The adjusted interval is **−0.00137 to +0.00010**. The point estimate is slightly adverse, while the prespecified adjusted comparison remains unresolved. [Results, pp. 2, 5][results]

This is no demonstrated overall advantage for the selected crossing model. It is also not an equivalence result, and it cannot reject every possible crossing unit or context-sensitive segmentation. The choices are shared across all spellings with a given layout, which is a substantial restriction.

The small fraction of differing windows explains why the overall comparison has limited reach for rarer crossing possibilities. It does not rescue D from its loss to Pairs, but it defines the claim one can make about crossing itself.

### The 16 additional new spellings are weaker evidence than they may sound

D admits 16 novel types that C misses, while C admits 106 that D misses. Each of the 16 D-only gains is a singleton. Every one occurs in a layout where D crosses an uncertain comma and adds internal cuts elsewhere. None requires crossing a recorded period. [Results, p. 3][results]; coverage_differences.csv.

These admissions cannot be attributed solely to joining. If a joined piece occurred in a training slot, both its halves also occurred there. Joining alone can only narrow the empirical set of allowed recombinations. The changed partition can admit something new because its other cuts changed too.

A join could still improve the allocation of probability. That is a separate claim, addressed by likelihood rather than coverage alone.

## 5. Recombination demonstrates reusable material, with a large tradeoff

The coverage table is internally consistent:

| Grouping | Possible new combinations | Novel evaluation types covered |
|---|---:|---:|
| A — written groups | 1,023,081 | 5,003/8,353 — 59.9% |
| C — internal cuts | 8,137,781 | 6,232/8,353 — 74.6% |
| D — free cuts | 7,721,959 | 6,142/8,353 — 73.5% |

Source: [Results, p. 3][results]; recombination tables.

C covers more observed novel types, while allowing almost eight times as many new possibilities as A. More coverage therefore does not, on its own, identify a better historical decomposition. This is why the probability score is the principal predictive comparison.

An allowed string that has not been observed is not automatically an error. The surviving manuscript is not an exhaustive list of everything its system could produce.

### “New spelling” does not necessarily mean a new word

The objects counted here are spelling-plus-layout windows. The example dor.cho occurs within hol.dor.chod.qo. Thus its right edge can end inside a longer written group. The study demonstrates recombination of recorded snippets in their assigned positions; it has not generated or identified thousands of previously unknown Voynich words. [Results, p. 3][results]

### The four-plus-two split is not a discovered suffix

For the same reason, ABCD|EF in the no-break layout does not identify a two-code suffix. Sliding-window edges are imposed by the analysis, and a window may begin and end inside a longer group.

That result is useful for model construction. Assigning a morphological role would require additional evidence about actual group boundaries and specific forms.

## 6. The local examples discourage simple unit claims

After daii, the continuation is n in **304 of 330** trials. Keeping the corresponding block intact beats splitting at that prefix in the illustrated comparison, yet B predicts slightly better.

After kaii, n occurs in **223 of 240** trials, but the analogous intact-versus-split comparison favors splitting. Again, B performs better than the intact estimate. [Results, p. 4][results]

Both endings are frequent. Their predictive decomposition results differ.

This illustrates why frequent completion, visual familiarity or recurrence alone cannot establish indivisibility. A unit hypothesis must explain alternatives and missed predictions as well as successful completions.

The report correctly uses all endings after each prefix. Candidate cards that share a prefix and layout can consequently share a forecast score; they are not additional independent confirmations of separate units.

## 7. What this adds to Stage 5A

Stage 5A addressed whether selected coarse graphical configurations had counterparts in existing native readings. Most did. It also localized particular conversion losses and additional numerical geometry, without establishing their functional consequences. [Stage 5A audit, pp. 1, 6–10][stage5a]

The grouping study takes a different step: it asks how to partition existing native ZL strings for a particular predictive comparison.

Together they support the following bounded view:

| Question | Current assessment |
|---|---|
| Were the selected coarse arrangements generally missing from native readings? | Stage 5A weakened that explanation |
| Does the tested regrouping of existing codes produce a superior fixed set of blocks? | No; both grouping schemes lose to Pairs |
| Are common recorded breaks useful under the selected factorization? | Yes |
| Is there predictive structure within uninterrupted stretches? | Yes, with stronger local-transition modeling than the tested partitions |
| Did graphical geometry or fuller native variants improve prediction? | Not tested here |
| Did transcription cause the earlier computational plateau? | Still unresolved |

The grouping parser admits uninterrupted literal runs. It treats alternatives, uncertain codes, ligatures, drawing marks and other nonliteral material as opaque exclusions and does not span them. The study uses ZL rather than the full comparative native-variant inventory and adds no metric geometry. [Results, p. 5][results]; STUDY.md and readings.py.

Consequently, it does not directly test Stage 5A's remaining graphical candidates. A result within the current transcription cannot certify that no consequential information was omitted from that transcription.

## 8. The conceptual lead I would retain

**Boundaries and dependence can coexist.**

A useful working representation can retain recorded groups while also representing overlapping local relationships. There need not be one exclusive partition that explains every useful association.

This is an interpretation of the model comparison, not a recovered historical writing system. The Pairs model allows across-break transitions, but the experiment does not remove only those transitions to isolate their contribution. Its overall win cannot show that crossing breaks caused the improvement.

I would therefore keep native readings and their boundaries as the baseline. Graphical measurements, alternative readings and uncertain joins can remain linked to them. A proposed new unit should add something beyond those existing distinctions and the stronger local-transition explanation.

For the original computational-plateau question, the most direct unresolved links are still the actual historical model inputs and whether an independently observable omitted feature changes performance. The present result does not supply a reason for a wholesale alphabet replacement.

## 9. Confidence and limitations

The study has several substantive strengths: physical-sheet separation, development-only choice selection, a fixed shared mixture, controls for very small pieces and local transitions, equal sheet weighting, disclosed failures, and explicit limits on historical interpretation. Code inspection agrees with the documented order in which the development choices are saved before evaluation is loaded.

The evidence also makes the restrictions visible:

- The split is retrospective and reuses known sheets.
- Windows overlap, and the 15 evaluation sheets occupy 11 quires.
- Bootstrap intervals condition on the fitted models and this split.
- Five development sheets can leave rare layout choices unstable.
- The fixed partition for an entire layout cannot represent content-dependent or noncontiguous units.
- Four- and eight-code checks are descriptive sensitivities, not independent replications.

Sources: [Results, pp. 4–5][results]; STUDY.md.

Inventory checks found 30 default layouts accounting for only 60 evaluation windows. Sixty-four evaluated layouts have fewer than ten represented evaluation sheets, accounting for 276 windows. This limits claims about those small local layouts without making them the explanation for the large pooled results.

A bookkeeping question also resolved cleanly: global recombination totals cover 141 layouts, whereas the inventory selector shows 104 evaluated layouts. The 37 without evaluation windows account for the apparent 172-combination difference in each model's totals. No numerical correction was needed.

## Bro’s Bonus Round

### Width dependence deserves attention

The descriptive C-over-A gain is −0.00045 bits/code at width four, +0.00793 at width six and +0.01531 at width eight. [Results, p. 5][results]

My inference is that growing whole-block sparsity is a plausible contributor: longer empirical blocks have more combinations to estimate, so subdivisions can help through data pooling. This does not prove that explanation, but it cautions against treating an optimal cut at one artificial window width as a natural unit boundary.

The supplied design records already acknowledge this risk. An invented independent-text check could produce apparent grouping gains through smaller tables; that motivated the Singles control. The real C model beats Singles but still loses to Pairs. The full comparison therefore appropriately prevents an unsupported grouping discovery.

### BGT-1's stop and this completed study answer different questions

GitHub's research-status page still foregrounds the earlier BGT-1 calibration stop, while the completed grouping report and inventory are present at the repository root. The grouping study is a separate textual evaluation. Its completion does not turn the stopped photographic comparison into a scientific negative, nor does the earlier stop invalidate these new textual scores. [Research status][github_status]; [Results, p. 5][results]

## Final opinion

This result gives useful reasons to retain common recorded breaks and model smaller-scale relationships. It does not reveal a preferred historical segmentation. Both tested grouping schemes fail the full comparison because the adjacent-transition control performs better.

**The most useful lesson is to distinguish a relationship that predicts from a unit that existed for the writer. The study advances the first question while leaving the second open.**

## Source links

- [Supplied results PDF][results]
- [Supplied interactive inventory][inventory]
- [Supporting evidence package][evidence]
- [GitHub results at reviewed commit][github_results]
- [GitHub inventory at reviewed commit][github_inventory]
- [GitHub study brief at reviewed commit][github_brief]
- [GitHub graphical research status at reviewed commit][github_status]

[results]: https://chatgpt.com/library?file_id=libfile_bec913f57b108191bc2f71459086f58b&account_id=personal
[inventory]: https://chatgpt.com/library?file_id=libfile_f56e6a53c2408191bbefaddb0e15b3d1&account_id=personal
[evidence]: https://chatgpt.com/library?file_id=libfile_8547791c15648191b16da53e41fa1c83&account_id=personal
[stage5a]: https://chatgpt.com/library?file_id=libfile_4739615bda9081919417580d79941c45&account_id=personal
[github_results]: https://github.com/Svedkim/Voynich-Graphical-Research/blob/0470413b8e427e48ab0f52a0f6968e953b8a5e4d/Voynich_Grouping_Results_v1.pdf
[github_inventory]: https://github.com/Svedkim/Voynich-Graphical-Research/blob/0470413b8e427e48ab0f52a0f6968e953b8a5e4d/Voynich_Grouping_Inventory_v1.html
[github_brief]: https://github.com/Svedkim/Voynich-Graphical-Research/blob/0470413b8e427e48ab0f52a0f6968e953b8a5e4d/Voynich_Grouping_Brief.pdf
[github_status]: https://github.com/Svedkim/Voynich-Graphical-Research/blob/0470413b8e427e48ab0f52a0f6968e953b8a5e4d/00_NAVIGATION/RESEARCH_STATUS.md

