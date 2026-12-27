# Priority 1 · Measurement fixed before calibration and target scoring

14 December 2026 · v8.8.50 · [Accepted priorities](../2026-12-14_v8.8.50/ACCEPTED_PRIORITIES.md) · [Section 17](../2026-12-14_v8.8.50/README.md#17-does-a-change-survive-the-opening-line)

**Question.** In continuous ordinary prose, do interior groups on two rows three row steps apart share exact forms less often across an editorial paragraph break than within its two flanking paragraphs? A special last or initial row alone should leave this comparison unchanged. This is an observational contrast at one lag.

The authors of this design have seen the counts, layout metadata, existing project results and the published overall middle-position frequency histogram. They have reasoned about sensitivity using synthetic examples. No pairwise target outcomes informed selection or design. This is a prospective decision for this score on previously studied pages. The current commission authorizes execution only upon adequate support.

## Units and inclusion

- Reconstruct pairs on a logical page from native ZL3b-n paragraph starts and ends, folding attached right titles into their parent rows. Require both lengths ≥6. Follow the last five and first five actual rows including the two omitted rows. Verify native order, sequential locus numbers, downward locators, P0, Step 4A coverage and no drawing split or attached title. Check the full flanking spans for row continuity. Check corresponding addresses and absence of recorded interruptions in IT2a-n, GC2a-n and reduced RF. Require both full paragraph spans to agree in IT and GC. RF has no corresponding division flags here. This establishes the editorial layout only.
- Define A, B as old n−4, n−1 and C, D as new 2, 5. The ten native offsets are 0 through 9. Only 0, 3, 6, 9 contribute. Use native period-delimited groups after removing comments and tags. A comma joins its two sides. Remove the first and last groups before excluding whole groups containing an unknown, alternative or extended code. Keep ligature components in order without braces. Ignore no intervening row. Require ≥3 usable interior groups in each of A–D and range ≤2 across the four, adapting the illustrative screen to the opportunities actually compared.
- Match the second and penultimate roles and their distances from both paragraph ends. This requires six rows on both sides. Use both controls at every break. Compare same-page distances using Step 5B vertical box centres, sums of counts in the two intervening rows and availability of other disjoint interior pseudo-cuts of the same geometry. A pseudo-cut needs ten ordinary clean retained rows with a further row on both sides in one paragraph, and the same usable length rule. These checks can expose differences. They do not independently validate photographic spacing. No box-based selection or claimed matching in physical units.
- Keep five additional, overlapping **synthetic** comparisons only. Use all three six-by-six windows without the length limit, all agreed length-compatible windows regardless of roles, their subset with both paragraphs longer than six, the preliminary 21 and the 44 before length and role checks. No substitution for primary cases.

## Score and interpretation

For each row pair, count all exact matches of occurrences and divide by the product of the usable counts. Multiple occurrences have multiple opportunities. The contrast is (AB + CD)/2 − BC, where each term is a match fraction. Average breaks within each physical bifolio and give bifolios equal weight. Keep repeated rows and pairs linked. Use the mean plus or minus the two-sided 95% Student critical value times the between-sheet sample standard deviation divided by the square root of the sheet count. This working interval requires calibration. It is undefined for fewer than two sheets. Zero observed dispersion supplies no decision.

**Practical reference δ = 0.005**, or one additional match per 200 possible cross-row pairs. It represents a conspicuous local concentration, about one extra match per four pairs of seven-group interiors. Switching 10% of the inventory draws between two disjoint two-form sets gives 0.10²/2 under independent sampling. A more diffuse ten-form switch gives 0.001. The larger reference is deliberately favorable to detection. Neither is a historical constant or a threshold borrowed from another test.

If supported, an interval wholly above zero favors a directional difference at this lag. Distinguish a point reaching δ from a lower bound exceeding δ. An upper bound below δ constrains this particular magnitude even if there is a smaller positive association. An interval below zero challenges the predicted direction. Otherwise leave the relevant question open. A weak score can miss uncommon forms. No outcome fixes topic, copying, causality or historical units. If reached, check IT on identical addresses and masks defined by the same rules in its own reading, reporting losses and a common-support ZL result. No new independent sheets arise from retranscription.

## Known answers and decision to proceed

Use the frozen comparison tables and independent synthetic integer labels only. Draw 20,000 replicates per scenario, NumPy PCG64 with scenario seeds 202612140 through 202612145 in the order below. Reuse each row in every window in which it occurs. All rosters use the same generated rows. The retained slot counts and nesting are real. The labels and mechanisms are invented for calibration.

In the archived Step 4B marginal counts, the sum of squared relative middle-position frequencies is 2,042,669 / 24,085². Use a common component of mass 0.8 uniform on 182 values so that 0.8²/182 approximates this scale. Residual private draws never match outside their row. Let V and W denote disjoint sets of two values, separate from this pool. Selection inside each set is uniform.

1. Training null for a permissive reference cutoff. Only the omitted final and initial rows are exceptional. Scored rows use 80% common and 20% private draws.
2. Independent boundary-only evaluation null. Also check invariance to replacing the two omitted rows.
3. Role-only challenge. Every paragraph uses the same rule. Second rows have 10% W, penultimate rows 10% V, each with 10% private. Other interior rows have 10% each of V and W. All retain the 80% common component.
4. Sustained δ. Within a paragraph all interior rows have the same 10% local branch and 10% private. Alternate branches at successive paragraphs, maintaining identity of shared rows.
5. Diffuse change. As above, ten values per branch.
6. Heterogeneous change. Two values per branch. Multiply the 10% mass by the square root of 0.5 or 1.5 with equal probability once per sheet per replicate, adjusting private mass. Mean planted contrast remains δ.

Require a positive lower bound on at least 80% of sustained-δ trials, an upper bound below δ on at least 80% of boundary-only trials, and at most 5% positive calls under each of boundary-only and role-only trials. Use one-sided 95% Wilson limits in the conservative direction on these Monte Carlo rates. The 80% criterion asks for dependable detection and exclusion of even this large change. The 5% criterion guards against attributing ordinary role effects to a passage shift. Neither diffuse nor heterogeneous diagnostics alter the decision.

Also show how often the mean beats the independent simulated null's 95th percentile (strictly greater, order statistic rounded up), an illustrative one-sided rule that knows the null. It has no role in eligibility or inference. A zero-dispersion replicate may exceed this diagnostic cutoff, but never earns an interval decision. Report a separate analytic bound on positive detection from independent within pairs when those rows are disjoint. These calculations diagnose sensitivity under declared examples, without claiming to know the distribution of historical writing.

**Stop before manuscript scores if the primary comparison fails.** Do not change distance, pool in longer paragraphs, change masks or switch to a different score. No new photographic readings, previous experiment replays or changes to the active corpus.
