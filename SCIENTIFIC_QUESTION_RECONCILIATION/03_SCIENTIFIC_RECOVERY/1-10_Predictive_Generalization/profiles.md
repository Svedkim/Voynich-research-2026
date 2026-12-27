# r355 · What a spelling profile represents

**The 146 profiles are one per fitting page.** They capture differences across existing classifications and differences among pages sharing those labels. The frozen comparison never isolated how much forecast gain came from either source.

## What went into the tables

The final normalized ZL fit draws on 104 training and 42 development pages across 35 bifolios. The original forensics traced their order to the two reference hashes. C used anonymous rows. Its inventory size follows from the page roster.

There were 2,649 line onsets, 17,954 later word onsets and 107,550 within-word prediction events, including 17,954 internal spaces. A supplied line break emits no space. The two onset contexts and 25 reached previous letters give **27 contexts**. Across 128,153 events there were 349 observed context–outcome combinations and 14,520 occupied page-specific count cells.

For each context, the pooled prior for outcome $x$ is $(N_x+0.5)/(N+13.5)$ over 26 letters and space. Page $j$ receives probability $(n_{jx}+10q_x)/(n_j+10)$, where $q_x$ is that prior and $n_j$ counts opportunities on the page. Dividing by the equal-page mean probability for this cell gives its multiplier $r_{jx}$. A missing local observation can still have a substantial fitted value.

## How much variation follows the classifications?

For each observed cell, take the variance of **log₂ multipliers** across equally weighted pages, using the page count as divisor. Weight that variance by the cell's share of all 128,153 fitting events. The between-group fraction is one minus the ratio of within-group to overall weighted variance. Within groups each log multiplier is centered on its group mean and each page keeps equal weight. Unknown labels remain categories. The 33-page sensitivity retains the full bank's cell weights.

| Grouping | All 146 pages, groups | Between | 33 pages with ≥1,000 fitting characters, groups | Between |
|---|---:|---:|---:|---:|
| Currier | 3 | 21.02% | 2 | 19.87% |
| Hand | 5 | 23.94% | 4 | 36.13% |
| Illustrated section | 7 | 27.54% | 4 | 42.03% |
| All three | 14 | **40.15%** | 7 | **57.13%** |
| RZ page code | 15 | 39.01% | 12 | 63.93% |
| All three plus RZ | 36 | **52.83%** | 15 | 69.55% |

The three-label fractions before rounding are 0.401545 and 0.571321. The better-supported subset also changes composition, with **70,743 events on 11 bifolios** by retrospective roster sum. Support alone cannot be credited with the increase. RZ uses spelling, including `ed` and initial `q`. Finer groupings can absorb more fitted variation. The fractions overlap and have no reported sampling intervals. They describe fitted parameters. The share of forecast gain attributable to each grouping remains unknown.

## What the averages conceal

- **Between classes.** Across 94 Currier A and 43 B pages, `e→d` occurs on 29/3,195 versus 2,404/6,806 opportunities. Median multipliers are 0.452 and 2.099. Nine unclassified pages are outside this example.
- **Within classes.** On f37v and f42r, both herbal A, hand 1, RZ A, `o→l` occurs on 10/76 and 32/94 opportunities. Both have 23 lines and three paragraph starts. Restriction to line-medial words on ordinary lines leaves 4/27 and 20/54. On f102v2 and f88r, both pharmaceutical A, hand 1, RZ Ae, the unrestricted counts are 17/142 and 47/123. These selected examples leave vocabulary, word lengths and opportunities unequal.
- **Sparse opportunities.** No fitting page contains `e→z`. Its multiplier still ranges from 0.09545 on f112v with 347 opportunities to 3.40770 on f14v with none. This illustrates smoothing. The zero pooled count explicitly **excludes** this cell from the 349-column variance calculation.
- **Position.** The line-opening `p` cell pools 205/466 paragraph starts with 29/2,183 ordinary starts. Later word onsets also pool different positions. The three-label grouping accounts for 35.56% across 36 onset cells and 41.48% across 313 continuation cells when each role's cell weights are normalized separately.
- **Remainder.** After centering within the three labels, the first one, two and ten linear axes cumulatively account for 9.9%, 17.4% and 43.3% of residual weighted variation. No held-out comparison identifies these axes as new manuscript classes or quantifies their incremental predictive value.

## Why the leading page changes

C starts with uniform weights on each page and after a gap. It accumulates both roles' log multipliers, committing at a scored space or a following uninterrupted line start. A paragraph flag alone does not reset it. For pages $j,k$ the odds are the product over committed events of $(r_j/r_k)^{1/5}$ at their respective cells. Each completed `o→l` contributes a factor of about 1.18 to f42r versus f37v. Other events also count. There is no forgetting or state-transition parameter. Equal cumulative cell counts give equal profile odds. B's order-sensitive history, position and unfinished prefix can still give different full forecasts.

The 11,449 word starts include one final word per uninterrupted segment without a subsequent commit. Across 68 segments and **11,381 updates**, the median effective profile count $1/\sum_j w_j^2$ fell from 131.7 after the first commit to 2.23 after the last. The leader changed 977 times in 11,313 successive comparisons.

At the last commit of the last segment on each evaluation page, the leading profile matched Currier on **56/58**. The two exceptions selected unclassified pages. Hand matched on 42/58, section on 48/58 and all three on 39/58. The bank had no hand 5 counterpart for seven targets, giving 39/51 where the combination was available. This is a retrospective lookup. Predictions used the full mixture before each event.

A stable page convention can make the learner change its mind. The mechanism and prior-work reviewers favored better representation of known relationships. B's marginal annotation terms leave combinations of known factors available to C. The adversarial reviewer and final adjudicator declined to rank the historical explanations. **INSUFFICIENT_EVIDENCE_TO_DISTINGUISH** stands. Separating residual predictive value would need matched unexposed material. NOV26-R222 lacked that material and was never run.

## Evidence

NOV26-R211–216 and R221–222. See the 19 November forensic report §§1–2, independent objections and predictive ZIP `code/candidate.py`. In the forensic tables and code ZIP see `scripts/profile_readback.py`, `scripts/mechanism.py`, `scripts/terminal_label_join.py` and `tables/` entries `profile_*`, `redteam_arithmetic.json`, `primary_segment_states.csv`, `mechanism_summary.json` and `terminal_winner_*`. [check_profiles.py](check_profiles.py) reads the saved fractions, sums rosters and checks terminal labels and concentration. It does not fit profiles or rerun the decomposition.
