# Option B v0.3 · Does edit position or edit size change what we can detect?

**20 December 2026 · Proposed design only · Awaiting author review**

No books have been generated for this proposal. No pilot, fitting, scoring, historical analysis or Option A work is authorised by this document. The [completed v0.2 study](../OPTION_B_v0.2/README.md) stands as recorded. Senior v9.0 remains unchanged.

## What the previous experiment left unresolved

With ordinary spelling, the combined detector identified 40 of 200 books in the outer suite and none of 200 in the inner suite. Both suites had enough visible examples. They also differed in vocabulary, background writing, edit position and edit size. One vocabulary excluded every single-sign neighbour. The old contrast cannot tell us which differences mattered.

This follow-up asks whether moving the change or changing its size affects **how well the same detector separates edited reuse from equally edited local writing** under one fixed writing system. The answer applies to this producer, this vocabulary, this reuse rate and this detector. Even a clear effect could not assign the old 40-to-zero gap to a single cause.

## Four comparisons on the same writing

Every entry is four groups long. Each repeated occurrence has exactly one changed group. Its position is counted within the entry. Size counts sign substitutions inside that one group.

| Condition | Which group changes | How much changes |
| --- | --- | --- |
| O1 | First or fourth | One sign |
| O2 | First or fourth | Two signs |
| I1 | Second or third | One sign |
| I2 | Second or third | Two signs |

O1 versus I1 moves the edit while holding its size fixed. O1 versus O2 enlarges it in place. The complementary comparison at each level, O2 versus I2 and I1 versus I2, tells us whether the effect repeats at the other setting. We also test whether the two effects depend on one another.

Keep the balanced position mix from v0.2. For each set, choose two of four event numbers uniformly without replacement to be left-sided. At those sites change group 1 in outer versions and group 2 in inner versions. At the other two sites change 4 or 3 respectively. Keep sides fixed across size, arm and view. Draw sides independently of the split. This estimates an outer versus inner contrast. It cannot resolve a first versus last preference.

### What the detector will see

| Method | Books per background | Rule |
| --- | ---: | --- |
| R · edited retrieval | 4 | Repeat four independently drawn entries twice each. Edit the designated second occurrence under each condition. |
| L2 · local edits | 4 | Write both sites locally. Apply precisely the same edit policy to the second span without consulting the first. |
| F · unchanged formulas | 1 | Repeat the same entries at the same locations as R, without editing. |
| L1 · local writing | 1 | Write locally without retrieval, scheduled edits or persistent topic preferences. |

Plan 200 fresh independent backgrounds, ten books each, **2,000 plain books** in all. There are 200 independent sets. L1 and F are shared once per set. Each condition therefore has 200 R, 200 L2 and the same 200 L1 and 200 F books. No new training set. No extra draw to replace a difficult book.

## One producer and one vocabulary

Use a fixed version of the mixed local process. All backgrounds, methods and conditions use exactly the same mapping and transition parameters. Only random histories and the specified production interventions vary. This is a new controlled system. It need not reproduce either old suite's score distribution.

### Exactly 512 eligible forms

Let U be the ordered alphabet `abcdefghijklmnop`, indexed from zero. Use eight classes c from 0 to 7, ranks r from 0 to 15 and two independent fair bits b and d. Spell each form with five signs.

| Sign | Rule |
| --- | --- |
| 1 | U[c] |
| 2 | `q` for b = 0 or `r` for b = 1 |
| 3 | U[r] |
| 4 | `s` for d = 0 or `t` for d = 1 |
| 5 | U[(c + r) modulo 16] |

One sign flips b. Two signs flip b and d. The first difference is always at sign 2. For example, the defined form `aqasa` becomes `arasa` or `arata`. These are illustrations of the rule, with no sampled text.

Both replacements are reversible, admissible and equiprobable with the original conditional on class, rank and local state. Every form has both alternatives. Length, first sign, last sign and shared initial fraction (1/5) stay constant between edit sizes. Distances are exactly one and two under unit-cost insertion, deletion and substitution. The two-bit replacement differs at two positions and cannot be achieved by a single edit. No replacement changes class. This prevents a change of size from automatically changing the direct prefix comparison or the next transition. Realised book frequencies can still vary.

The narrow definition is intentional. Size here means an additional fourth-sign substitution after a second-sign substitution. No inference about insertions, deletions, arbitrary substitutions, or replacing a word with an unrelated one follows.

### Fixed drawing law

Write 17 sheets of 120 lines, 11 groups per line. Reset the preceding-class context at every line. Draw one uniform value u per group and use the following disjoint cases. Columns are numbered 1 to 11.

| Range | Choice when eligible |
| --- | --- |
| 0 ≤ u < 0.135 | Previous class plus 1 modulo 8, if available |
| 0.135 ≤ u < 0.190 | Class two places back plus 3 modulo 8, if available |
| 0.190 ≤ u < 0.390 | Class 2 at column 1 or class 6 at column 11 |
| All remaining or ineligible cases | Uniform class from 0 to 7 |

Draw rank 0 with probability 0.47. Otherwise draw a tail rank. L1 uses uniform ranks 1–15. For L2, F and R draw one shared topic t uniformly from 0–14 per ten consecutive lines. With probability 0.25 draw a tail rank uniformly from the four values 1 + ((t + j) modulo 15) for j = 0, 1, 2, 3. Otherwise use uniform ranks 1–15. Give all four bit combinations identical conditional probability. These fixed choices aim for sparse repeated triples, with no empirical claim that the limits will pass.

### Placement and matched histories

1. Retain the v0.2 placement law. For each of four events draw an ordered pair of distinct sheets uniformly, then a uniform unused line on each sheet and a uniform start at column 2–7 inclusive. Keep all eight lines distinct and both flanks intact. Independently select eight reference sheets uniformly, leaving nine for evaluation. Freeze the locations, reference split, side assignments and random draws within each set.
2. Generate each entry separately in a fresh synthetic line with its own uniform topic and a uniform interior start at column 2–7. Generate the preceding context locally and discard it. Keep four groups. Draw independently of the main text. Never discard coincidental repetitions. Designated second means intervention site, irrespective of reading order or reference membership.
3. Reserve a fixed vector of random draws at each absolute slot for transitions, fallback class, rank, topic selection within the tail, uniform or band rank and bits. Consume or skip the whole vector even at insertions. Keep background draws aligned across arms. In F and R, continue locally from the classes actually written. Local methods have no access to entries, stored spans or earlier lines of text.
4. F is the common pre-edit R book. Preserve one unedited local L2 history for audit. Derive the four versions of each by copying its pre-edit history and applying the designated changes. Only class enters later transitions. The bits cannot affect subsequent prose. At a fixed arm, prove by direct comparison that each variant differs from its base at exactly four groups, each by the designated signs only. No redraws or edits outside those sites. Never require R and L2 to be identical outside their entries, since inserted classes can change their surroundings.

## What stays frozen

Use the archived v0.2 measurement program, model coefficients, development scales, constant-feature handling and 0.50 alert cutoff. No fitting, normalization to the new books, recalibration, new detector or choice of a favourable threshold. The [v0.2 evidence package](../OPTION_B_v0.2/README.md#files) contains the following controlling inputs.

| Path inside FullB | SHA-256 |
| --- | --- |
| results/model.json | `8bf7abcd0480345748159bef2897549a118c955ae1883b6c33643f4aa007f3d4` |
| code/measure.cpp | `e495ff0cbffdba2429dc08d30a2c89d38e70c2f2c0fa7b7292b3a4ed844cb71c` |
| code/fit.py | `0f0b4bfb8d82ee6b6a72997e8a22a9d9152c967073bc8de49153a5d2b2c9e282` |

Use only the prediction functions in fit.py. Its development entry point must stay unused. Use every eligible window, including all 8,640 evaluation quartets per book.

- T, adapted from T09, measures the gain in hidden-group recovery from overlapping triples over pooled support.
- G, adapted from Grey Mass, counts near-matches in four classes explicitly defined by position and size. The intervention can therefore change a detector input by construction.
- D, adapted from Round 8, measures the difference in shared beginnings on either side of repeated flanked triples. Any interior edit breaks both aligned triples. An outer edit preserves one. An absent direct D opportunity for inner edits is expected.

Report the frozen joint score as primary. Report T, G, D, G+D and the simple-statistics model separately as diagnostics. Never use the known coordinates, partner, arm, other versions, set identity or view label for scoring. The question concerns the detector's response to these interventions. It does not measure a historical preference for changing a particular position.

## Primary analysis · Can the score separate unrelated books?

The earlier cutoff missed all inner retrieval books. The matched versions also shared so much prose that a tiny score change could look persuasive. This new study therefore separates **ranking across different backgrounds** from **classification at the original cutoff**. This is a new prospective endpoint motivated by the v0.2 exploratory results. It cannot turn the v0.2 miss into a pass.

For each condition c, compare the frozen joint score of R from set i with L2 from every other set j. Give one point for R higher, half for an exact tie at full precision and zero otherwise. Average over the 200 × 199 ordered comparisons to obtain A(c). A value of 0.50 gives no ranking advantage. The 39,800 comparisons reuse books. The sampling unit is the entire background, so the independent sample size is 200. If any plain R or L2 joint score is missing or nonfinite, withhold the full primary ranking claim. Never drop, impute or replace a book. Adverse counting applies to cutoff decisions only.

| Primary contrast | Definition in terms of A | Positive means |
| --- | --- | --- |
| Position | (O1 + O2 − I1 − I2) / 2 | Better separation for outer changes on average |
| Size | (O1 + I1 − O2 − I2) / 2 | Better separation for one-sign changes on average |
| Interaction | (O1 − I1) − (O2 − I2) | A larger outer advantage at one sign than at two |

Report all four estimates, all three contrasts and the four simple differences even if only one looks promising. Use percentage points for differences. If the interaction is supported, interpret averages alongside the individual cells. A difference between two scores below 0.50 is not proof of useful discrimination.

### Uncertainty and decision rules

- Use NumPy 2.3.5 PCG64 with seed 2026122003. Draw 30,000 bootstrap samples of 200 complete background IDs with replacement in ascending original ID order. Use the same draws for all cells, arms and comparisons. For multiplicities w, give every original distinct pair i ≠ j weight w[i] × w[j]. Divide by the sum of those weights. Copies of the same original background may never face one another. A zero denominator invalidates that draw and must be reported and redrawn.
- Use linear percentile interpolation. Report descriptive 95% intervals for cells, simple differences and secondary comparisons. For the three primary contrasts use two-sided Bonferroni-adjusted 98⅓% percentile intervals at quantiles 1/120 and 119/120. These give approximate familywise control. A contrast is supported only when its entire adjusted interval is strictly above or below zero and all four cells meet the support requirements. Report point masses, tied comparisons and unstable or degenerate estimates. Do not promote a zero-width bootstrap interval as decisive evidence.
- If an interval includes zero, call that contrast unresolved. Equivalence has no prespecified margin. Two hundred backgrounds preserve the v0.2 scale and bound production cost. They do not guarantee power for a small interaction.
- Compare R with different-background F and L1 separately as diagnostics. Report same-set R versus L2 wins, ties and losses alongside the different-background comparison. Never combine these estimands.

### Operational decision at the unchanged cutoff

Report counts and 95% Wilson intervals for each arm’s alert proportion. Report score distributions and balanced accuracy by condition with whole-background percentile intervals for balanced accuracy. Balanced accuracy equals half R sensitivity plus one quarter each of L1 and L2 specificity. Compare joint minus shortcut accuracy by paired resampling of whole sets, with each set's contribution counted according to its multiplicity.

For a claim of reliable operation across all four conditions require in every one of them at least 160/200 R alerts, at most 10/200 L2 alerts, at most 10/200 alerts on shared L1, adequate support and a strictly positive lower endpoint of the paired 95% interval against the shortcut. A claim about unchanged formulas additionally requires at most 10/200 shared F alerts. Report the two shared control totals once. Include invalid or missing decisions as failures for the relevant arm and investigate their cause. A confirmed implementation fault invalidates the affected comparison. No ranking result overrides an operational miss.

The shortcut model uses mean group length. Its development mean was about 4.501 with a standard deviation of only 0.0053. All plain forms in this study have length five, far outside that training range. Report the shortcut score range and alert rate in every condition. Beating this comparator alone cannot exclude other simple explanations. The joint model has no length input.

## Support, integrity and stopping

Use the same flanked triples as v0.2. Count occurrences on different sheets, within lines and with a group on either side. Count each unordered pair once. Count a distinct repeated string once for types. For each condition compare R, corresponding L2 and the shared F and L1. Compute all medians over 200 books using the mean of the two central observations.

| Requirement | Limit |
| --- | --- |
| Before the split, arm medians | 20–80 flanked pairs and 15–60 repeated types |
| Ratio of largest to smallest positive arm median | At most 1.50 each for pairs and types, 1.20 each for vocabulary size and distinct directed adjacent pairs. Zero fails. |
| Split support | At least five flanked types spanning reference and evaluation in at least 160/200 books per arm |
| Visible R opportunities | At least 300/800 designated pairs across the split matching at exactly three positions, in at least 167/200 R books |

In plain text, every scheduled R pair that crosses the split must be visible in all four cells. Counts must agree event by event and none may be dropped. A discrepancy is a fault. Keep all zero-event books. Report aligned triple survival, both T sides, T commitments and ties, total candidate counts and coincidental matches separately from classification. Preserve the entire batch if any limit fails. Withhold the matched factorial claim if any plain cell lacks support. No larger dose, selective replacement or automatic successor.

## Separate spelling challenge

Plain spelling alone decides the primary analysis. Apply both secondary rules to the exact same histories with no refitting or new positions. Use one fixed spelling table across the study. Select every class/rank family with even c + r, giving 256 eligible forms. Appending uppercase Z is reversible and cannot collide with a canonical form.

1. **Preceding sign.** Append Z to an eligible form when the preceding canonical final sign belongs to `abcdefgh`. Leave line starts unchanged.
2. **Column.** Append Z to an eligible form in an even one-based column.

Report the realised share of groups receiving Z and the trigger frequency in each arm. Half the inventory need not mean half the occurrences. Membership is constant within a four-form family. Neither edit changes the final sign. This prevents spelling changes from propagating into the next group merely because the replacement is larger. Two occurrences at different sites can still acquire different spellings. Use the rendered sign distance for G even when it differs from the planned distance. Report the planned versus visible differences, including additional mismatches, lost R opportunities, new apparent F edits, and transitions into and out of alerts for every arm. Apply the same support and operational checks independently per rule. No transfer claim unless both plain and that rule qualify across all cells. Treat variable-view contrasts as descriptive only. Do not count alternate views as new books.

## Proposed execution sequence after separate author approval

1. Freeze all code, input hashes, versions and stream assignments before drawing any book. Use a new v0.3 stream domain with independent streams for schedules, splits, sides, topics, slot draws, entry generation, controls and blinding. Verify all 512 forms and both changes exhaustively. Confirm v0.2 model identity and exact sign distances. Check the preservation of all non-target groups in the subsequent production audit. Do not use the pilot or full v0.2 books as new trials.
2. Produce a single fresh batch. Seal histories, keys and checksums separately. Use opaque identifiers, random order and isolated single-book scoring from visible text and reference membership only. Include a consistent one-to-one sign renaming of every plain book and 20 fresh identical-output control pairs constructed by the two v0.2 procedures. Controls never enter the sample. Require identical decisions and scores within 1e−10. Halt interpretation on leakage, invariant failure or unsupported intervention.
3. Seal predictions, including stress views, before opening the keys. Have an independent implementation check interventions, counts, model outputs, comparisons and uncertainty. Preserve all exceptions. Provide the full anonymous and revealed tables, source code, generation logs, replay instructions, coverage and a plain-language report. Distinguish the three primary contrasts, operational outcome and stress outcomes.
4. Stop for author review. No manuscript measurements, source genealogy, scribal attribution or examination of the 15 pairs. A result about synthetic detectability cannot identify what the manuscript's writers did.

**Current disposition · Design only. No new experiment has started.**
