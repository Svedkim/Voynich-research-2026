# Voynich Manuscript · Current synthesis

**27 December 2026 · Senior working assessment · Updated through [PR 39](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/README.md)**  
[Approved corpus v9.3](../../01_CANONICAL_CORPUS/CURRENT/README.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Pre-exploration baseline](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-1566a9a3cc)

**What can we already say about how the manuscript was written?** The order of groups within a line is unusually predictable from the signs that face each other across a space, including on exchanges that never use a `y` ending or a `q` beginning. Much of that information disappears when the writing moves to the next line. Some patterns of spelling persist across several lines, and the two leaves of a physical sheet resemble each other more than matched neighbours, especially in Hand 1. The physical line and the physical sheet both matter. Different patterns extend over different distances.

**Does the writing carry a message?** We cannot yet tell. Meaningful writing with extensive abbreviation or variable spelling and a structured process that produces text without a message both remain viable. A specialised notation could also carry information without following ordinary prose conventions. Writing sessions and reading order are likewise unresolved. The evidence gives us no reliable way to rank those possibilities.

**Confidence.** High in the local ordering, line-break and Hand 1 sheet measurements. Moderate that a simple nesting-depth account fails to replace the sheet association on average. Low that any of these patterns identifies a writing mechanism, a session or a message. The strongest competing accounts remain a meaningful specialised notation and a structured generator without a message. Independent evidence of reading order, of text crossing a disputed opening, or of a transferable rule that survives length and context matching would change the judgment.

This synthesis distinguishes registered results from the exploratory comparisons added in [PR 28](../../EXPLORATORY/2026-12-26/README.md) and in PRs 30–39. Senior v9.3, the recorded study verdicts, all holds and the overlap freeze remain unchanged. [PR 27](../../WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_edge_crop_2026-12-26/RESULTS.md) was merged. The [26 December closeout](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) ended the experimental backlog. Kim later commissioned the exploratory reviews and follow-ups in PRs 33–39. The investigation is now paused. Meaning, writing sessions and reading order remain unresolved.

## Later work after the 26 December closeout

[PR 30](../../EXPLORATORY/2026-12-26_HERBAL_98/README.md) registered the 98-entry herbal comparison. The surviving drawings do not sustain the proposed intact order. [PR 31](../../EXPLORATORY/2026-12-26_HERBAL_98/Follow_up/README.md) published the Spigonarda and dragon follow-up and corrected the atlas. Six named Spigonarda illustrations share a three-plus-three design resembling f101r fragment 148. The 47–48 sequence is weak. [PR 32](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) closed the Senior investigations and kept five open questions. [PR 33](../../06_EXTERNAL_LITERATURE/PAPERS_2026-12-26/README.md) archived Kummervold v2, Jefftopia Draft 2 and Layfield and Davis. Greshko’s Malta contribution remains a programme record only.

PRs 34–39 then reviewed those papers and ran the commissioned follow-ups. The earlier line, generator and spacing results follow. A later section records what those checks added.

## What the signs on either side of a space tell us

Imagine exchanging two groups inside a line and asking which order the manuscript actually records. One method looks up how often complete groups appear next to one another. A second method looks only at the last sign of one group and the first of the next. A tie earns half credit. We call the strings *groups* because the written spaces may serve several purposes.

| Recorded order identified | Facing signs | Whole groups |
|---|---:|---:|
| Quire 20 star pages, 4,901 exchanges | 71.88% | 54.94% |
| Study 2, Currier B evaluation | 69.59% | 54.76% |
| Study 2, stricter Currier B holdout | 64.77% | 51.86% |
| Study 2, Currier A evaluation | 64.14% | 53.82% |

**High confidence in the advantage of facing signs.** The advantage recurs outside the star pages. The two Currier B evaluation sets overlap, so these rows cannot be counted as four independent replications. In Quire 20 the whole-group method tied on 3,101 of 4,901 choices. Rare spellings can leave it with very little evidence to use. The numbers tell us what predicts the recorded order. They cannot establish which signs a writer used to choose the next group.

All 14 unaltered reference texts in the original comparison favoured whole groups. When researchers gave ordinary words alternative spellings while retaining their order and visible edges, the ranking reversed in two recipe texts under one allocation. This makes variable spelling a serious alternative explanation for the Voynich result.

[Grey Mass and the spelling controls](../../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/README.md) · [Study 2 evaluation tables](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md)

## What changes at the end of a line

A second test takes two endings and two beginnings from the same paragraph. Can the facing signs tell us which beginning belongs with which ending? Chance is 50%. This test compares two joins. The exchange above can change three or four, so the percentages answer different questions.

| Kind of join | Correct pairing | Central 95% of sheet resamples |
|---|---:|---:|
| Ordinary space within a line | 62.29% | 61.01–63.25% |
| Interruption marked by a drawing | 51.78% | 48.78–54.62% |
| Next line in the same paragraph | 51.07% | 49.50–52.59% |

**High confidence that immediate pairing weakens at a line turn.** Drawings show a similar drop with greater uncertainty. A small association could remain at either interruption. These figures cannot tell us whether the subject changed, the writer paused or a sentence ended.

Other findings help distinguish what stops at the line edge from what continues.

- In comparisons on the same face and in the same hand, initial `d` favoured line starts in 1,051 of 1,088 comparisons. Final `m` rather than `r` favoured line ends in 340 of 347. Both preferences survived removal of reused examples.
- In an exploratory star-page comparison, groups matched for length and outer signs had identical spellings more often than expected one to three rows apart, even across marked entry starts. The planned test of a distinct entry effect was inconclusive.

**Best interpretation, moderate confidence.** Line layout influences the way neighbouring groups fit together. Treating each line as a self-contained message would go further than the evidence permits.

[Two-join boundary test](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md) · [Line positions](../../SCIENTIFIC_REASSESSMENT/PASSAGE_LOCAL_PLACEMENT/README.md) · [Nearby spelling recurrence](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/context/Context.md)

## Why a simple generator matters

One character-based Markov generator in Study 2 produced an even larger advantage for facing signs than the manuscript. The revealing comparison is what happened when the line ended.

| Study 2, primary Currier B comparison | Voynich | Character generator |
|---|---:|---:|
| Exchange test using facing signs | 69.59% | 75.11% |
| Exchange test using whole groups | 54.76% | 51.78% |
| Pairing at an ordinary space | 62.13% | 66.75% |
| Pairing at a line turn | 51.11% | 66.90% |

The manuscript lost **11.02 percentage points** at the turn. The generator’s score barely changed. The generator values are medians across 20 outputs of `markov_char3`. It overshot the permitted range on the first test and failed the second.

**The joint pattern is more informative than either score alone.** Local character dependence can arise in generated text. An account of the Voynich writing also has to explain why that dependence weakens so sharply at a physical break. A writer adapting to available space or a process that restarts at a line boundary could each produce such an effect. The present comparison cannot distinguish them.

Across Study 2, **none of 14 tested comparison families matched all three adequately supported targets**. The families included medieval Latin, cookery texts and several generators. One further target, the `ch`/`sh` comparison, lacked sufficient evidence for a decision. These 14 families are a different set from the original 14 reference texts. The result applies to the versions tested.

[Study 2 verdict](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/RESULTS_README.md) · [Generator and manuscript scores](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md)

## What a fresh start explains, and what it misses

**Exploratory update · 26 December.** What happens if the same character generator starts afresh on every line? It retains a strong advantage for facing signs. Now its pairing score falls sharply at line turns, too.

| Primary Currier B comparison | Ordinary space | Line turn | Drop in percentage points |
|---|---:|---:|---:|
| Voynich | 62.13% | 51.11% | 11.02 |
| Original generator | 66.75% | 66.90% | −0.15 |
| Generator restarted each line | 66.71% | 49.25% | 17.46 |

The model learned how lines begin from the Voynich calibration sheets. Restarting it deliberately severs dependence on the previous line. It generates a drop in the right direction but exaggerates it, and it still fails all three scored Study 2 targets.

### The last sign of the line

**The model gets the overall frequency of final `m` almost exactly right and misses where it occurs.** In the full primary Currier B pool, about one in seven lines ends in `m`. The reset model produces about one in 45.

| Share ending in `m` | Voynich | Reset generator |
|---|---:|---:|
| All groups, including the last group on each line | 2.1% | 2.2% |
| Last group on each line | **14.0%** | **2.2%** |

These descriptive counts use the full primary pool and 20 generated outputs. The pairing scores above use the evaluation arm. The comparison adds detail to the earlier finding that `m` is favoured over `r` at line ends. Both observations draw on the same manuscript.

**Starting a new line and finishing the current one are different problems.** This generator restarts with a learned opening and stops at a prescribed group count. It makes no special choice of final sign as the line runs out. A writer adapting to the remaining space, an abbreviation practice or a closing convention could each help explain the concentration of `m`. We cannot tell which applies, or whether the writer consciously anticipated the ending.

### Does the drop tell us whether the text is meaningful?

**No.** In a separate comparison, meaningful recipe prose also lost pairing strength when sentence boundaries coincided with line turns. The drop was 17.27 points in *The Forme of Cury* and 9.72 in *Le Viandier*. Whole groups still beat facing signs in both. These small samples used a different page grid. The continuous and sentence layouts also differed in filtering and text coverage, so the comparison cannot isolate layout as the sole cause.

Across the five transcription variants examined, facing signs beat whole groups by about 12–13 points overall. This is stable across readings of the same ink. It is stronger in Currier B than A. The reset model learned from that ink, and the prose exercise did not test heavy abbreviation or variable spelling. **Neither explanation of meaning gains a reliable advantage from these checks.**

[Exploratory package](../../EXPLORATORY/2026-12-26/README.md) · [Corrected report](../../EXPLORATORY/2026-12-26/exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md) · [Line-edge profiles](../../EXPLORATORY/2026-12-26/exploratory_checks/results/check1_edge_profiles.json) · [Checker’s review](../../EXPLORATORY/2026-12-26/exploratory_checks/CHECKER_VERIFY_EXPLORATORY_2026-12-26.md)

## What the spaces mean

**High confidence that the two separator classes behave differently after erasure.** After spaces were erased, the tested segmentation method crossed 21.41% of uncertain separators and 2.62% of certain ones, a ratio of 8.17 to 1. This is a comparison of segmentation decisions. It gives no physical width or translation of a word.

There is direct photographic evidence of variable spacing. On f75v.44 the same sequence transcribed as `olchedy` has openings of 25, 25 and 4 pixels after `ol`. Across twelve selected examples, five recorded divisions measured 18–27 pixels and seven joins measured 4–9. Transcriptions guided selection. We can say the ink varies at these sites. We cannot infer two universal gap sizes from them.

**Study 3 closed unanswered.** The final finder recovered all ten synthetic rows, then retained no usable column from 127 original Yale scans. Neither class had an eligible turn against the floor of 40. No scientific scoring took place. Whether boundaries determined from the ink alone retain the ordering effect remains open.

[Space erasure](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md) · [Study 13 photographs and measurements](../PASSAGE_NETWORKS_13/README.md) · [Study 3 final record in PR 27](../../WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_edge_crop_2026-12-26/RESULTS.md)

## What else we can say

**Both Hands comparisons closed unanswered.** The herbal and biological sections differed by 8.91 and 9.69 percentage points on the two primary measures. Both adjusted p-values were 0.0635. With only nine bifolios and 126 possible assignments, the limited ability to distinguish sections was declared in advance. Different layouts could contribute to the observed contrast. We cannot conclude either a section effect or equivalence. [Original design](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study_hands/STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md) · [Hands study result](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study_hands/RESULTS_README.md)

**Passages recur across pages. Reliable distant prediction has eluded the tested methods.** When the defining match was hidden, the network method placed 1 of 76 partner locations in its first 100 choices, compared with 4 for the simpler method. The comparisons shared sheets and failed the independence requirement. Recurrence is well documented. These searches give little reason to rely on a predictive network of literal passages and leave more abstract relationships open. [IPR-1](../../SCIENTIFIC_REASSESSMENT/PASSAGE_IPR_1/README.md) · [Senior v9.3 synthesis](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.3.md)

**Gregorian chant and psalmody are poor explanations of the tested features.** Literal repetition was roughly 12–16 times rarer than in the Latin Psalms sample across three measures. The proposed clef effect for gallows signs disappeared after accounting for hand, section and Currier class. The tested zodiac cycle and neume comparisons supplied no positive support. The separate chant transfer test failed its controls before Voynich scoring. The evidence warrants setting these proposals aside while leaving the broader possibility of specialised notation open. [Historical evidence](../../SCIENTIFIC_REASSESSMENT/GREGORIAN_COMPOSITION_HYPOTHESIS/01_RESEARCH_HISTORY.md) · [Critical review](../../SCIENTIFIC_REASSESSMENT/GREGORIAN_COMPOSITION_HYPOTHESIS/08_HOSTILE_REVIEW.md)

## What later ordering, line-ending and sheet checks added

### Order beyond `y → q`

[PR 35](../../EXPLORATORY/2026-12-26_OVERLAPPING_CONSTRAINTS/README.md) asked whether the order signal depends on the familiar `y → q` pairing. Neutralising one table entry cannot settle that, because a one-preference control keeps every decision after that deletion. When none of the affected joins has a group ending in `y` or beginning in `q`, the model still scores **63.92%** on 909 exchanges. Other pairings also correct 52 choices and overturn 18 on the 1,491 exchanges where the number of `y → q` joins differs. The mechanism remains unresolved. [Overlapping constraints](../../EXPLORATORY/2026-12-26_OVERLAPPING_CONSTRAINTS/README.md)

### Curled line endings and remaining space

[PR 34](../../EXPLORATORY/2026-12-26_KUMMERVOLD_LINE_ENDINGS/README.md) held final position fixed and asked whether curled endings (`m` or `g`) rise as room runs out. Across 1,177 continuing lines, shorter final groups cluster in tight space. The curls peak in the middle third of available space: 18.1% there, against 9.5% with the most room and 12.6% with the least. A simple account in which curls increase as space runs out is unsupported in this sample. Deliberate abbreviation remains unanswered. [Line-ending exploration](../../EXPLORATORY/2026-12-26_KUMMERVOLD_LINE_ENDINGS/README.md)

### Sheets, nesting depth and later reproductions

[PR 36](../../06_EXTERNAL_LITERATURE/LAYFIELD_DAVIS_REVIEW_2026-12-26/README.md) reviewed Layfield and Davis. The physical sheet mattered to the makers. A reconstructed reading order remains uncertain. [PR 37](../../EXPLORATORY/2026-12-26_SHEET_COMPOSITION/README.md) compared 25 sheets. On average, 6.20 spellings per sheet occur on all four pages, against 4.85 with matched alternative leaves. Pairwise counts already fix that four-page total. A distinctive fourth-page ending remains unanswered.

[PR 38](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md) reproduced Bouchard’s Hand 1 sheet result on both readings: partner-to-neighbour ratios 1.0760 in ZL and 1.0748 in IT. Matching nesting depth across gatherings gave no average four-page count advantage. Local gain stayed positive while transfer to other gatherings did not. Hand 1 sheet similarity therefore survives a simple nesting-depth explanation on average. Local symmetric patterns, writing sessions and reading order remain unresolved. [Sheet and depth](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md)

[PR 39](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/README.md) reproduced Epilectrik’s previous-word test. On 5,487 certain within-line spaces the pooled excess was **+0.01037** bits per space. Matching previous-group length reduced that to **+0.00345**. The bulk of the net excess sits in groups ending in `y`. Sheet similarity stays positive without `y`-endings, so the two effects stay separate. [Sign pairs and previous-word dependence](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/README.md) · [Epilectrik reconstruction](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/epi_review/README.md)

### Leads that collapsed under checks

- The strongest individual sheet contribution, final `m`, is driven by the sheet carrying f3 and f6. Without that sheet the contribution is negative.
- A raw `ey` versus `dy` contrast overstates the evidence. After matching length and context, seven movable observations remain on two sheets. On the 11 shared target sheets that strict comparison has none.
- Held-out sheet prediction gains only a few thousandths of a bit after post-hoc smoothing (+0.00262 and +0.00347). On the 12 focal sheets that gain vanishes.

These later results remain exploratory. They reuse previously examined manuscript material.

## Bottom line

We know more about **where the writing changes its behaviour** than about what it represents. An explanation that reproduces the manuscript’s local regularity still has to account for the line break, the concentration of `m` at line ends, the persistence of some spelling patterns beyond them, and the extra resemblance of the two leaves of a sheet. Those constraints hold whether the underlying process conveyed a message or produced structured text without one.

The investigation is paused. Meaning, writing sessions and reading order remain unresolved. We cannot tell which of those accounts is right. No further experiment or follow-up is queued.
