# r371 · Does a distant opening help restore a group?

**Inconclusive for an average gain over local information.** The genuine opening beat a displaced one. On the same matched cases, supplying a displaced opening hurt performance, while withholding the opening entirely performed about as well as supplying the genuine one.

## Paired comparisons

Each gain is the mean log₂ probability of the observed **whole spelling** under the first condition minus that under the second. Positive favors the first. The original 95% percentile intervals use 10,000 paired physical-sheet resamples (seed 271828), pooling masks within each draw to preserve overlapping windows.

| Conditions | Masks | Gain, bits per mask | Original 95% interval |
|---|---:|---:|---:|
| Actual opening vs local alone, primary | 2,634 | −0.001285 | −0.010928 to +0.009537 |
| Opening associations without explicit copy or spelling features vs local | 2,634 | −0.002893 | −0.007183 to +0.000373 |
| Actual vs local, donor available | 2,630 | −0.001152 | −0.010790 to +0.009871 |
| Substitute vs local, same masks | 2,630 | −0.018496 | −0.024459 to −0.009900 |
| Actual vs substitute, same masks | 2,630 | +0.017344 | +0.009112 to +0.024977 |

The primary local and extended losses were 10.93520 and 10.93649 bits. Nine of 15 sheets favored the opening. Equal weighting of sheets gave +0.007808 bits as a sensitivity. First-choice hits rose from 75 to 79 (+0.15 percentage points, interval −0.11 to +0.50). Top-five hits **fell** from 397 to 377 (−0.76 points, −1.33 to −0.23). The separate 6,018-mask experiment gained 0.88 points in its top five by revealing the immediate right neighbor. Its targets and handling of unseen spellings differ.

## What the model knew

- **Window.** Slide `A B C L [T] R` within an uninterrupted ZL3b-n P0 prose segment. A and B are four and three places before the concealed T. The window may start anywhere. C stays hidden. Keep only certain lowercase dot groups. Markup, uncertainty, interruptions, drawings, paragraph boundaries and line ends break the sequence.
- **Support.** The inherited Stage 2B split assigned 27 training sheets (25 with eligible prose), ten development and 15 evaluation sheets. Exclude f75v, f80v, f84r, f106v, f114r and f115v throughout. The respective six-group counts were 2,663, 1,025 and 2,634. Evaluation covered 732 loci on 54 pages. The manuscript had already been inspected.
- **Local baseline.** Use training frequencies with a 3% character-bigram component giving individual probabilities to unseen spellings (390 evaluation targets). Include target position from both ends of the raw line, capped at eight and three respectively, and a paragraph-start flag. Use both flanks separately and jointly, two-character edges, copying and spelling similarity. Local counts use all training triplets. The page distribution excludes the entire target locus but can include later lines.
- **Extension.** Fit mixtures on development data. Keep the local predictor fixed and add counts conditioned on A, B, AB, their suffix pair and ABL, plus copying and spelling similarities to A and B. Only 184 test AB pairs had training support at these offsets. ABL had support for zero development queries and one evaluation query. Its apparent weight of 0.43337 therefore largely reproduces the local fallback.
- **Substitute.** Four masks lacked donors. For each remaining mask choose an eligible window from another line on the same page minimizing absolute difference in raw target ordinal. Average the **log gains** of 16 draws (seeds 811–826). T, L, R, position and page counts remain fixed. Selection ignores group identities. Donors can recur and AB can match the original.

Only 71 targets equaled A or B. Their mean gain was +0.97786 bits (13 sheets, interval +0.84376 to +1.22098). The remaining 2,563 averaged −0.02841 (15 sheets, −0.03322 to −0.02352). Identifying either subset requires the answer. This diagnostic cannot select cases in advance or demonstrate copying. The test leaves broader contextual information open. It addresses two-sided restoration of known transcribed forms, with no independent criterion of historical identity.

## Evidence

*Voynich_Masked_Groups_and_Returns.pdf*, 24 November 2026, pp. 1, 5–6. In *Voynich_Masked_Groups_Reproducibility.zip* see `source_summary.json`, `group_split.csv`, `distant/LOCK.md`, `distant/predict.py` (lines 132–238 and 257–362), `distant/context_support.json` and `review/REVIEW.md`. [Retrospective check](check_masked.py) compares saved `distant/predictions.jsonl` means with `distant/results.json` and the original `review/distal_scores.json`. It reads the saved intervals without rerunning the model, choosing donors or resampling.
