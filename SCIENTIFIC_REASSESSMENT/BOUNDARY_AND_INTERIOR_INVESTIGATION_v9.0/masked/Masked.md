# Can we recover a hidden middle?

**Offering two correct spellings and asking where they go is easier to constrain than asking for the middle from scratch.** In the primary test, a model using detailed neighbours lost to its simpler baseline. Exploratory averaging recovers a small improvement. Seeing which spellings occur elsewhere on the same page helps more in these particular models.

## What the model sees

Cover the interior of one group at a time. Reveal length and the first and last EVA characters. Call this its frame. For example, on f103r.32 positions 2 and 5 both show `s…y` with length five. The four training folds contain **23** possible answers. They include `shedy` (234 occurrences at training centres) and `shety` (four). At position 2 the baseline picks `sheey` and neighbours change it to the recorded `shedy`. At position 5 both pick `shedy` and miss `shety`. The next row begins a new marked entry with `shedy` at position 8. A nearby spelling can help one guess and hurt another. This example was chosen after scoring.

[Plan](Plan.md) · [Script](mask.py) · [Results](Scores.csv) · [Predictions 1](Predictions1.csv) · [Predictions 2](Predictions2.csv)

Sort 50 physical bifolios by identifier. Assign them cyclically to five folds. In each fold, learn on the other four. Use every Step 4A centre of length at least three with a group on either side in the same uninterrupted stretch. No drawing marker is crossed. Candidates are every distinct training centre in that frame. Require two or more choices. This excludes 1,149 of 21,472 sites. In 3,294 of the remaining 20,323, the answer is absent from that training list. It may occur in other positions.

For each frame, fit a separate multinomial logistic model. Begin with log(training count + 0.5) for each possible answer. Fit indicator weights with a penalty of 6 times half the sum of squared weights, including the intercept, using total natural log loss. The baseline uses illustration code, quire, Currier, hand, paragraph start and end flags, row length capped at 14, group positions counted from either end capped at five steps, row third and presence of a drawing break. Neighbours add first and last characters, first and last two characters, length and exact identity, separately by side. The facing variant only adds the two letters touching the centre. Everything including candidate identities is learned anew by fold. This is two-sided reconstruction with the target frame known.

## Primary results

Bits are mean negative log₂ probability of the true answer on **17,029 known** sites. Lower is better. First choices use **all 20,323 eligible** sites and count absent answers as misses. Ties go to higher training frequency and then lexical order. Assignment compares two known different answers in the same frame on **different rows of one page**. It credits whichever placement gives higher joint probability with ties split. This cancels a shared preference for a single answer. It uses 21,934 overlapping comparisons.

| Information above the frame | Bits | First choice | Assignment |
|---|---:|---:|---:|
| Baseline | 2.43693 | 41.13% | 55.42% |
| Baseline and facing characters | 2.43761 | 41.04% | 55.83% |
| Baseline and left group | 2.44837 | 40.93% | 56.46% |
| Baseline and right group | 2.45802 | 40.79% | 55.62% |
| Baseline and both groups | 2.46480 | 40.65% | 56.68% |

Adding both groups corrects 826 first choices and spoils 924. The **loss of 0.02787 bits** has a sheet resampling range of 0.01707 to 0.03697. The Q20 loss is 0.03071 bits on 5,924 known sites. Q20 first choices drop from 38.34% to 37.30% on 7,115 sites while assignment rises from 55.81% to 57.55%. On deeper positions with two neighbours either side, refit on those sites only. Nearest groups cost 0.03177 bits and second neighbours cost 0.04122 on 10,546 known sites. No primary reconstruction gain.

Effects differ by frame. At length five, initial `o` and final `y`, both neighbours save 0.03594 bits and add 13 correct first choices. With `c` in place of `o`, they cost 0.04591 and first choices break even. These examples are descriptive. In Scores.csv depth 1 means deeper positions. Frame summaries require 100 sites and omit assignment scoring.

## Is the model giving neighbours too much weight?

A follow-up mixes the two fitted probability distributions. Giving the neighbour model 10% weight saves **0.00519 bits** over baseline. Equal weights save **0.00824 bits**. The latter is approximately a third of one percent of the baseline log loss. These weights were tried after seeing the loss. They need fresh testing.

[Alignment test](alignment.py) · [Results](Alignment.csv)

On 12,632 known targets another row on that page offers the same frame. Keep each target's own metadata and fitted models. Replace both neighbours together with the ones flanking each such alternative site in turn, averaging log scores over donors before averaging over targets. The actual neighbours with equal model weights save **0.01007 bits**, while displaced neighbours cost **0.00958**. The advantage is 0.01965 bits (0.01424–0.02518), positive on 40 of 50 sheets and five of six Q20 sheets. Using only the full neighbour model loses to baseline on both versions and still prefers the aligned one. Immediate context thus has a small useful association under this check. The replacement can also change local position and writing habits. It does not isolate a causal dependence.

## What if we know nearby stock?

[Follow-up plan](LocalPlan.md) · [Script](local.py) · [Results](Local.csv)

Motivated by [the local repetition result](../context/Context.md), give 10% of the baseline probability mass to the empirical distribution of all matching-frame spellings in selected rows of the test page, whenever any are present. The entire target row is excluded. This changes what is visible. The table shows mean **bits saved per known target**, even when no donor is available.

| Visible rows of this page | All | Q20 | Other |
|---|---:|---:|---:|
| Previous 1–3 | .01291 | .01642 | .01104 |
| Previous 4–6 | .00577 | .00904 | .00402 |
| Either direction 1–3 | .02233 | .02685 | .01992 |
| Either direction 4–6 | .00966 | .01437 | .00715 |
| All other rows | .03844 | .04835 | .03316 |

All other rows provide a larger sample. Distance is better tested by pairing a row at distance 1, 2 or 3 with one three rows farther in the same direction, keeping a pair only when both exist. The near advantage is **0.00983 bits** (0.00212–0.01782) overall and 0.00989 (−0.00515 to 0.02674) on Q20 alone. This matches row opportunities, without forcing equal numbers of groups or equal frame availability. A distance preference within Q20 remains uncertain by this measure.

These gains largely concern familiar forms. Across all other rows only **54 of 3,294** answers absent from the baseline list would become available. Only nine would become available within three rows. Availability gives no guarantee of a correct prediction. In Local.csv the two donor counts refer to known targets with any matching frame and with the exact answer respectively. These counts and absent recovery are placeholders of zero for model contrasts. The ranges use 9,999 bootstrap resamples of whole contributing sheets with predictions fixed. They omit model fitting uncertainty. Shared pages, repeated choices and this investigation's exploratory follow-ups limit inference.
