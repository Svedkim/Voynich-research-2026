# What changes as a Voynich line fills up?

**29 December 2026 · Review of RemoteFox (Bystroushaak) · External evidence**

**Update · 30 December 2026.** A closer examination of RemoteFox’s published experimental results led us to qualify our original assessment of I680. The [earlier assessment](https://github.com/Svedkim/Voynich-research-2026/blob/d3e384e17c109f549a04ba8fa1c8cf4fb0754f1b/06_EXTERNAL_LITERATURE/REMOTEFOX_2026-12-29/README.md) remains available for comparison. Our team ran no new experiments.

[External research register](../EXTERNAL_RESEARCH_REGISTER.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Final synthesis](../../SCIENTIFIC_REASSESSMENT/FINAL_SYNTHESIS/README.md) · [Home](../../README.md)

**[Reviewer verdict · 30 December 2026](#reviewer-verdict-on-i680)** · RemoteFox’s team revised I680. The share of `t` relative to `k` rises along the line in both Currier A and B. In B the extra association with earlier tall signs is clearest for the preceding group. For `ee` it reaches further back.

**Confidence and alternatives.** We have moderate confidence in the reported trend along the line and in the descriptive `ee` contrast. Confidence is low that counting earlier tall signs explains the choice of `t` over `k`. The preceding group, writing conventions and available room could all contribute. The published comparisons leave the physical position of the pen unresolved.

**Disposition.** Review completed using existing reports, numerical output and code. We ran no new manuscript analysis. The function of f57v and the meaning of the text remain unanswered. The investigation stays closed with no active experiments, parked assignments or scheduled watch.

## Reviewer verdict on I680

**30 December 2026 · External recount.** RemoteFox’s team went back to the transcription after [our revised assessment](https://github.com/Svedkim/Voynich-research-2026/blob/9df8609c612f88b4f0d36ff8cd3fba602ef04288/06_EXTERNAL_LITERATURE/REMOTEFOX_2026-12-29/README.md). Their [reply in issue #21](https://github.com/Bystroushaak/lets_crack_voynich/issues/21#issuecomment-8203583419) accepts the objection about position and retains the `ee` finding in Currier B. The [amended register](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/docs/fakta/fakta.toml#L7474-L7479) credits Kim Svedberg with the words “Narrowed on 30 Dec 2026 after issue #21 (Svedberg)”. The team’s [report and replay instructions](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/README.md) also credit their earlier internal review of PR #20 with identifying the same limitation. The reply reports related updates to B2, I96, I388 and the reading pages.

**What changed?** Each earlier group either contains a tall sign (a *gallows*) or lacks one. Those two **counts** add up to the number of preceding groups. At a given position, exchanging one kind for the other tests the **difference between their slopes**. The earlier estimates still describe the fitted data. They gave insufficient grounds to dismiss position.

- Among groups whose first gallows is `k` or `t`, the share of `t` rose by an estimated **2.06 percentage points per group in Currier B and 1.74 in A**. The recount corrects the earlier exclusion of A. In B, a gallows in the immediately preceding group adds information beyond position. A simple rule using position and that neighbour fitted the reported comparisons better than a running count alone.
- Among groups containing a gallows in B, the fitted probability of `ee` at a fixed position fell by **3.73 points** per earlier gallows group replacing one without a gallows (IT reading **3.89 points**). Our estimates from M62 were 3.68 and 3.91 points lower. The agreement is close despite different selection rules. Both teams used evidence from the same manuscript.

### How far back does the association reach?

The reviewer’s [headline comparison](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/place_or_gallows_run.txt#L352-L370) gives **+3.64** points for `t` and **−4.32** for `ee` when the preceding group contains a gallows, adjusting for a linear trend in position. To compare near and distant groups on equal terms, the table below uses the [model that fits both together](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/place_or_gallows.py#L98-L119), allowing each position its own baseline.

| Currier B, RemoteFox’s reading | Share of `t` | Probability of `ee` |
| --- | ---: | ---: |
| Immediately preceding group contains a gallows | +3.97 points | −5.74 points |
| Per additional gallows group two or more positions back | +0.60 points | −2.80 points |

The [`t` output](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/place_or_gallows_run.txt#L22-L32) shows little evidence of a more distant association (z = +0.5). The [`ee` output](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/place_or_gallows_run.txt#L62-L72) retains one (z = −3.1). The IT reading gives the same pattern for the more distant groups ([+0.54](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/place_or_gallows_run.txt#L186-L196) and [−3.04](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/place_or_gallows_run.txt#L226-L236) points). In A, the reviewer found evidence for the immediate `ee` association only.

**Our interpretation.** The two patterns may have different explanations. A link to more distant groups does not establish that a scribe kept a count. Local writing habits could carry information across several groups, and the recount did not separate B by hand or section.

**Space remains an open question.** In B the reviewer could not separate group position from the number of signs already written. In the issue reply, the reviewer reported that all eight comparisons across drawings pointed in the same direction, but none exceeded z = 1.9. The team measured signs, leaving physical distance in millimetres and usable room before a margin or drawing unresolved. No follow-up was commissioned.

<a id="i680--earlier-tall-signs-matter-in-currier-b"></a>

## I680 · How far along the line, or what came before?

**Our assessment before the recount.** In Currier B, the share of `t` among groups with `k` or `t` tends to rise as the line progresses. Our first assessment gave too much weight to the number of earlier groups containing tall signs. At the same group position, the extra association with those signs weakens and changes direction in stricter comparisons. The sequence `ee` shows a more consistent contrast.

Currier A and B are statistical varieties of the writing. The letters are transcription labels. A *gallows* is a tall sign represented by `k`, `t`, `p` or `f`. Each earlier group counts once, according to whether it contains any gallows. The [M61](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-24_lab_m61_gallows_clock_within_line_audit/machine.py#L118-L133) and [M62](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-24_lab_m62_gallows_clock_mechanism/machine.py#L258-L324) comparisons below examine later groups whose only gallows type is `k` or `t`.

Consider the seventh group on two lines. Six groups precede it in each case. If one more of those six contains a gallows, one fewer lacks one. **At a fixed group position, the comparison is the difference between the two slopes.** A positive slope for the gallows count alone can also reflect ordinary progress along a line.

The [29 December recount](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-29_wheel_agent_recounts/README.md) estimates +2.80 percentage points per earlier group with a gallows and +0.79 per other group. The implied difference is +2.01 points. The recount classifies groups by their first gallows. The laboratory tables use narrower selection rules, so we compare models within each report.

### The choice between t and k

In [M61, table 2](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-24_lab_m61_gallows_clock_within_line_audit/run.txt#L14-L22), the authors shuffled outcomes within each line 300 times. For the gallows slope alone, no shuffle reached the observed magnitude in either transcription under either edge rule. For the **difference** between slopes, the result was more sensitive to which groups were retained.

| Groups excluded as outcomes at each end | ZL shuffles matching or exceeding the absolute difference | IT shuffles matching or exceeding the absolute difference |
| --- | ---: | ---: |
| One | 4 of 300 | 19 of 300 |
| Two | 34 of 300 | 59 of 300 |

[The shuffle code](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-24_lab_m61_gallows_clock_within_line_audit/machine.py#L172-L221) tests both quantities separately. Shuffling removes ordinary progression too. It cannot by itself distinguish every positional explanation. The stricter comparison also has fewer observations.

[M62, tables 1 and 2](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-24_lab_m62_gallows_clock_mechanism/run.txt#L10-L41) and [table 2B](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/data/results/2026-12-24_lab_m62_gallows_clock_mechanism/run.txt#L54-L71) let us compare the estimates directly. Entries are percentage points per earlier group. A contrast is the first slope minus the second, calculated from the displayed values.

| Currier B sample and model | ZL with gallows | ZL without | ZL contrast | IT contrast |
| --- | ---: | ---: | ---: | ---: |
| Exclude one at each end, counts only | +2.76 | +0.67 | +2.09 | +1.75 |
| Same edges, additional controls | +2.45 | +1.68 | +0.77 | +0.51 |
| Exclude two at each end, additional controls | +1.66 | +1.94 | −0.28 | −0.54 |
| Also omit paragraph-opening lines | +1.08 | +1.71 | −0.63 | −1.45 |

The fuller model accounts for features of the immediately preceding group and whether the current group is the first or last with a gallows. Both slopes generally stay positive. Their ordering reverses in the stricter interior samples. That makes a special advantage for earlier gallows fragile. The tables do not establish a statistically reliable effect in the opposite direction. Changing the sample also changes which lines can contribute.

### The ee finding

Here the outcome is whether the eligible group contains `ee` anywhere. In M61, none of the 300 shuffles matched the absolute difference between the two slopes in either transcription under either edge rule. In M62 the slopes still point in opposite directions after adjustment.

| M62, exclude two at each end | ZL with gallows | ZL without | IT with gallows | IT without |
| --- | ---: | ---: | ---: | ---: |
| All qualifying lines | −1.99 | +1.69 | −2.02 | +1.89 |
| Omit paragraph-opening lines | −1.86 | +1.83 | −1.72 | +1.87 |

At the same group position, the first row implies a **3.68-point lower fitted probability of `ee` in ZL** when one earlier group with a gallows replaces one without. IT gives 3.91 points lower. The two transcriptions describe the same manuscript.

[RemoteFox’s earlier I680 record](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/docs/fakta/fakta.toml#L7473-L7479) adds an important limit. Models drawing each group from the one just before it reproduce much of the positive `ee` slope and part of the negative slope in a related recount. The recount includes a broader set of gallows groups. The contrast survives the specific M62 checks above, but local relationships could explain part of it. The evidence does not establish a running count, a conscious scribal rule or a device. The present judgment concerns Currier B.

### Does the space remaining on the parchment matter?

Six short groups and narrow gaps can leave much more room than six long groups and wide gaps. A drawing can bring the next obstacle closer still. Group number, earlier gallows count, distance travelled from the start and usable space remaining before the next obstacle can therefore differ.

Our [earlier study of 1,177 continuing lines](../../EXPLORATORY/2026-12-26_KUMMERVOLD_LINE_ENDINGS/README.md) found shorter final groups where less room remained. Curled endings peaked in the middle third of available room. That comparison concerned **final groups**. It did not measure `t`, `k` or `ee` in the line interior.

The physical explanation remains open. Evidence that the contrast persisted at comparable group positions, distances from the start and remaining widths measured before the current group would make a simple space explanation less persuasive. The published I680 tables do not supply that comparison. This is a limit on interpretation, with no follow-up assigned.

## What agrees with our work, and what needs qualification?

- **Groups and their edges.** Exact neighbouring spellings offer little predictive help in RemoteFox’s tests. Their facing signs carry a stronger signal. Our [order comparisons](../../SCIENTIFIC_REASSESSMENT/FINAL_SYNTHESIS/README.md) show a similar contrast. Rare whole spellings often leave too few examples for comparison. A weak score for whole groups does not establish an absence of syntax.
- **Drawings and line breaks.** In our two-join comparison, the correct pairings scored 62.29% at ordinary spaces, 51.78% across drawings and 51.07% across lines, with chance at 50%. [RemoteFox’s information measures](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/PROPERTIES.md#L55-L66) show the same ordering in different units. His I679 recount also distinguishes two kinds of stop. In B, `-ry` and `-ly` together occur before drawings about as often as at line ends within paragraphs (8.6% and 8.4%). The corresponding figures for `-m` are 2.3% and 20.3%. Some effects therefore depend on the right margin.
- **A partial reset.** Losing the link between one ending and the next beginning can coexist with a relationship between successive beginnings, as discussed in our [Handmer review](../../SCIENTIFIC_REASSESSMENT/HANDMER_2026-12-29/README.md). Question 11 in the article assumes added signs on most lines. [I589](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/docs/fakta/fakta.toml#L6746-L6751) estimates them at 34% of ordinary openings in A and 29% in B, rising to 70% and 66% at paragraph openings. These are model estimates, not marks identified individually on parchment.
- **Spacing.** The article’s question 26 includes both splits and joins in its estimate of one third to one half of groups occurring only once. Recognisable pieces alone cannot establish which divisions a scribe intended. Our photographic examples show why the distinction matters.

The projects share manuscript evidence and some transcription sources. RemoteFox [credits our synthesis](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/docs/reserse/LITERATURA.md#L125) and our [sheet comparison](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md) followed his question about position within the gathering. This is useful corroboration with acknowledged overlap.

## What connects f57v and f66r?

The two pages occupy the same face of a sheet when unfolded. [Lisa Fagin Davis](https://ceur-ws.org/Vol-3313/keynote2.pdf#page=6) attributes f57v to Scribe 1 and the other three sides to Scribe 5. The pages could have been planned together. Other leaves separate them in the bound gathering.

A sequence of 17 positions occurs four times on f57v, with a variation between `f` and `p`. The [rare signs numbered 169 and 172](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/remotefox/remotefox_analyza_kola.md#L1517-L1523) also appear in the f66r margin. One proposed match in the adjacent signs depends on reading a transcribed `c` as `e`. The coloured lines in article figure 13 include approximate as well as exact matches. The shared signs make a relationship plausible. They leave its purpose open.

RemoteFox treats Alberti as a historical analogy and explicitly distinguishes his proposal from Alberti’s own cipher. He presents f66r as a possible teaching example and rejects his illustrated procedure, partly because an intended reader would face too much ambiguity. That is an important practical constraint. A reader consulting a single entry would need to know where to begin.

The article compares diameter ratios of 0.74 and 0.75. His [detailed measurements](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/remotefox/remotefox_analyza_kola.md#L1369) give 51 and 72 scan units (about 0.71) against a possible range of 0.66–0.74. We could not reconcile the measurement conventions. The apparent agreement to a hundredth bears little weight. The proposed wooden base is also conjectural. [Penn’s Codex 1881](https://penntoday.upenn.edu/news/astronomical-find) preserves six working astronomical wheels from 1481 attached with wax and string.

## Grokbot’s two objections

**Entropy.** Grokbot argues that changing alphabets on a conventional [Alberti disk](https://www.telsy.com/il-disco-cifrante-di-leon-battista-alberti/) would generally tend to make familiar letter frequencies more even and disrupt familiar sequences. Voynich writing has unusually predictable sequences and strong restrictions on where signs occur. The direction of that contrast is a reasonable objection to a close analogy with ordinary alphabetic prose.

Two measurements need separating. Single-character entropy describes the distribution of signs considered individually. Conditional character entropy measures how uncertain the next sign remains once the previous sign is known. A more even distribution alone cannot establish how predictable neighbours are. [Lindemann and Bowern](https://arxiv.org/abs/2010.14697) document the exceptional conditional predictability of Voynich writing across transcriptions. Their comparison does not test RemoteFox’s device. We give this objection limited weight beyond the specific analogy. A drawing’s circular form by itself predicts neither statistic.

**The work of writing.** Grokbot also asks how a scribe could repeatedly consult a device letter by letter while producing such fluent-looking pages with so few obvious corrections. Across [roughly 38,000 written groups](https://voynich.nu/papers/Grilles_RZ_2021.pdf#page=5), repeated consultation could be slow and introduce opportunities for error. The count depends on how spaces are read. It gives neither the number of underlying letters nor the number of manual operations.

[René Zandbergen documents possible corrections](https://www.voynich.nu/writing.html), including examples on f16r, f39r and f112r. Visible corrections are scarce, but a clean page cannot tell us how many errors went unnoticed or how long the scribe paused between groups. Practised production fits the appearance of the writing. So could copying a prepared draft. That would move the labour to an earlier stage and leave another question. How did the copy come to reflect the exact places where drawings interrupt the surviving lines? A draft with matching layout could do so, though we have no evidence for such a draft. The objection weighs most heavily against continuous consultation during final inscription.

## How much should failures count?

RemoteFox reports 1,033 experiments across several approaches. That total cannot serve as the number of independent tests of one wheel. Of roughly 195 recent laboratory runs, 11 entered his register. Only one of ten author-rated successes survived review. These figures describe different selections. We value the separation between proposing a result and deciding its status. His published recount also preserves discrepancies in subsidiary numbers and sample definitions.

The same standard should apply to competing explanations. One [generator without a message](https://github.com/Bystroushaak/lets_crack_voynich/blob/5c630b8cee8dccd508fd168df6de18a02e2a2119/docs/FACTS.md#L97) met 19–21 of 21 criteria after tuning but missed features outside that set, including line endings. That failure limits the particular generator. Likewise, the absence of a reproducible reading limits the proposed devices. Neither result settles an entire family of explanations. Comparisons with ordinary language also leave specialised notation, abbreviation, classification and image-dependent instructions open.

**Three claims deserve separate judgments.** Surviving medieval instruments establish that people used rotating wheels. The arrangement on f57v makes comparison with one reasonable. Establishing that such a device produced the manuscript for concealment would require evidence of its use. A reference chart or a conventional way of forming groups remains plausible. We cannot choose reliably between those functions. I680 remains useful whatever the diagram meant. The strongest surviving distinction in these comparisons concerns `ee`.

## Sources and scope

- RemoteFox (Bystroushaak), [Notes on AI-assisted Voynich research 2026-12](https://x.com/bystroushaak/status/2138015951190921461), 29 December 2026. We read an archived copy with the illustrations. Its archival note records two minor textual variants. The article and images remain with their sources.
- [RemoteFox’s repository at the time of our initial review](https://github.com/Bystroushaak/lets_crack_voynich/tree/5c630b8cee8dccd508fd168df6de18a02e2a2119). The linked measurements are external reports. This review supplements the December 13 archive entry and leaves its original revision intact.
- Assessment by Kim Svedberg’s Voynich project with ChatGPT and Grokbot (xAI Grok). The objections above are our commentary. [Investigation status](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md).
