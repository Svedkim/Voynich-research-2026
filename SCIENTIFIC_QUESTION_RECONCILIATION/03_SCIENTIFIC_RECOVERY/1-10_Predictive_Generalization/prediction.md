# r353 and r354 · What transferred to withheld bifolios?

**The registered predictor improved next-character forecasts on the original evaluation sheets.** Both alternative streams also improved over their own fitted B. Clean raw ZL covered fewer than half the primary loci. Separating word beginnings from continuations preserved most of the primary gain. An additional advantage from sharing remains unresolved.

## What was withheld

The Step 4A v0.6 normalized Zandbergen–Landini (ZL) ordinary-prose roster comprises 3,986 loci, 32,052 words and 204 logical pages on 50 physical bifolios in 16 quires. The split held together each physical sheet. Development used 25 training bifolios (104 pages) and ten development bifolios (42 pages). The final primary fit used those 35 sheets together. The 15 evaluation sheets comprise 58 pages in ten quires. This split protects the within-study comparison. Earlier research had already exposed this material. It supplies neither a fresh manuscript nor a programme-wide blind sample.

The second metadata-only permutation (PCG64, seed 20261119) met the balance rules. Currier A and B each had to occur on at least 2/2/3 sheets in training/development/evaluation, each hand on six or more sheets had to occur in all partitions, and evaluation needed eight quires. The custodian knew the allocation and had prior exposure to examples. Role separation was procedural. The discovery role received primary training and development text with anonymous selection groups. Baseline design used synthetic data. Prior model exposure is unknown.

**Target and access.** At each event predict one of a–z or an internal space before disclosure. The scorer mixes the completed probability vector with a uniform distribution at weight 10⁻⁸. The models know page starts, line starts, the supplied ZL paragraph-start flag, Currier, hand, illustration code and previously revealed text. The page annotations may themselves draw on the whole page. They have no page or group ID, images, final lengths, future text or pretrained weights. A line start closes the previous word and resets line position. A paragraph marker alone does not clear accumulated history. Page starts and gaps clear local state. Only a page start supplies the page marker. There is no scored end marker, invented final space or prediction of where the next physical line starts.

### What the comparator already knows

| Component | Selected information and fallback |
|---|---|
| B0 | Order-two Jeffreys diagnostic, outside the blend. |
| B1 | Global order-four recursively interpolated character counts with α = 100 and Jeffreys unigram. |
| B2 | Four separate facets use the longest supported suffix through order four, shrunk toward B1. Currier and hand each use 50, illustration and position 200. Position combines paragraph flag, completed words on line capped at three and typed prefix length capped at five. Facet blend weights in this order are 0.2140, 0.6051, 0.0969, 0.0840. |
| B3 | Order-two character cache using all revealed characters since the last reset. Longest supported suffix down to the local unigram, shrunk toward B2 with strength 50. |
| B4 | Trained word unigram and bigram (β = 100) conditioned on current prefix, giving completed matches mass on space. Word pairs can span consecutive lines. An absent predecessor uses unigram. A separate recent-copy model averages the last 32 complete occurrences, half mass on exact form and half on distinct nonempty single-edit neighbors. Trained lexicons support onsets, but copy at empty prefix uses B2. Unmatched prefixes also fall back to B2. |

B is a development-selected convex mixture. Effective direct weights are B3 0.774585, hand 0.093736, bigram 0.079910, recent copy 0.043520, Currier 0.005378 and unigram 0.002870. The remaining direct weights are effectively zero. B1 and B2 still enter via backoff and shrinkage. Crossed page classifications and all possible onset-copy effects need not be exhausted. The optional recurrent comparator was omitted before discovery.

### What C and C-minus add

For each anonymous fitting page *j* the same table records outcomes *y* by slot *s*. Two onset slots distinguish the first word of a line from later words. For continuation the slot is the last observed letter, and outcomes can include space. Let *n* be counts within the page and *N* counts pooled over fitting pages. A dot in the outcome slot means summing over outcomes.

```text
p(s,y)   = (N(s,y) + 0.5) / (N(s,·) + 27 × 0.5)
qⱼ(s,y)  = (nⱼ(s,y) + 10 p(s,y)) / (nⱼ(s,·) + 10)
Rⱼ(s,y)  = qⱼ(s,y) / mean over fitting pages k of qₖ(s,y)
```

After each reveal, add ln Rⱼ(s,y) to pending onset or continuation evidence. Commit both sums on an observed internal space (including it in continuation evidence) or the next uninterrupted line start. No final update is fabricated at a gap or page end. Let O and I be vectors of cumulative committed sums for onsets and continuations since reset.

- **C** uses the same profile weights softmax((O + I)/5) for both roles. This is the normalized elementwise product of the two separate weight vectors.
- **C-minus** uses softmax(O/5) at onsets and softmax(I/5) elsewhere. The ablation removes cross-role evidence sharing from the profile update. B can still carry information across roles.
- For either version, multiply B(y) by the weighted mean of Rⱼ(s,y) and normalize over y to obtain the expert distribution. Before a completed word or for an unseen slot the expert returns B. The forecast is the convex combination of expert and B before the common safeguard.

Two families (lagged initials or fitting-page tables) supplied four configurations each and matched removals. The selected procedures both used shrinkage 10 and temperature 5, with **independently optimized expert weights** of 0.49860805 for C and 0.58573671 for C-minus. Equal-sheet development losses were B 1.901416, C 1.880021, C-minus 1.878527. The removal's better development result did not replace the scheduled candidate. Planning resolution of 0.008548 suggested roughly 0.028548 true gain might clear the threshold, an optimistic approximation on ten selection sheets. Masks, settings and blends were frozen. Each representation had its own final refit of counts on pooled training and development material before one evaluation bundle.

## How to read the tables

The score is mean negative log₂ probability in bits per scored character. **Gain** means comparator loss minus candidate loss. A positive value favors the candidate. Divide paired differences by all scored events on each bifolio, then average the 15 sheet means equally. Pooling all events instead gives longer sheets greater weight. Both summaries use the same predictions within each representation.

| Stream | Fitting pages / loci / events | Fit gap resets | Evaluation loci / 1,337 | Coverage | Evaluation events | Evaluation gap resets |
|---|---:|---:|---:|---:|---:|---:|
| Normalized ZL | 146 / 2,649 / 128,153 | 60 | 1,337 | 100% | 72,026 | 10 |
| Clean raw ZL | 144 / 1,168 / 52,220 | 519 | 594 | 44.43% | 30,297 | 266 |
| Matched IT | 145 / 2,596 / 125,864 | 82 | 1,316 | 98.43% | 71,572 | 25 |

Each stream retains 58 evaluation pages, 15 bifolios and ten quires. The first admitted line of each page receives a page start. Subsequent skips or interruptions in the underlying raw roster break the history.

- **Clean raw ZL3b-n.** Match the full locator uniquely, remove comments and tags, and map periods and both drawing breaks to word separators. Exclude whole ambiguous or irregular lines. Of 743 exclusions, 466 had uncertain spacing, 222 alternatives, 29 ligatures, 16 rare codes, five unreadable text and five nonbasic or blank material by first recorded reason. Crucially, the cleaned string must equal Step 4A. All 30,297 saved target indices match primary at those offsets. The altered population, fitted tables and interrupted histories change together even though the admitted strings agree.
- **IT2a-n (Takahashi).** Require a unique numeric locus in both editions, matching full locator and type, same immediately neighboring numeric roster including page ends, and no explicit split, merge or partial-extent warning. Apply the conservative character filter in IT without requiring ZL spelling equality. Nineteen unreadable and two neighbor mismatches drop out. ZL flags and page metadata remain.
- **Retrospective roster intersection.** Both masks admit 592/1,337 evaluation loci. No separate score for the intersection was calculated. IT offers evidence across readings of the same ink. The raw result concerns a confidence subset. Neither supplies independent physical replication.

### Held-out performance

| Stream | B loss | C loss | Equal-sheet gain | Favor C | Bifolio 95% | Quire 95% | Equal-event gain¹ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Primary | 1.857455 | 1.843313 | +0.014141 | 12/15 | [0.00757, 0.02039] | [0.00713, 0.02225] | +0.007098 |
| Clean raw | 1.823437 | 1.810507 | +0.012930 | 15/15 | [0.01102, 0.01480] | [0.01132, 0.01447] | +0.013488 |
| Matched IT | 1.828999 | 1.814940 | +0.014059 | 12/15 | [0.00794, 0.02003] | [0.00795, 0.02124] | +0.007729 |

¹ All values are bits per scored character. The last column weights every event equally. All other losses, gains and intervals weight bifolios equally. Differences use unrounded scores. Three of the five longest primary sheets favored B. The primary mean stays positive after each sheet omission (0.01307–0.01561) and quire omission (0.01273–0.01771). Primary B0 scored 1.95892 and B3 1.86938. On clean raw, B2 alone scored 1.81539, better than B but still behind C.

The archived 95% percentile intervals use 10,000 paired draws each of whole bifolios and whole quires. Each sampled quire brings all its evaluation sheets. The decision envelope takes the lower minimum and upper maximum across the two intervals. It is conditional on this partition, representation and fitted procedure. The primary envelope [0.00713, 0.02225] includes 0.020. The gain is positive and its useful magnitude remains unresolved. The raw envelope lies below 0.020. IT also spans 0.020.

### Added value of sharing

| Stream | C-minus loss | C-minus gain over B | C gain over C-minus | Favor sharing | Bifolio 95% for sharing | Quire 95% for sharing |
|---|---:|---:|---:|---:|---:|---:|
| Primary | 1.843861 | +0.013594 | +0.000548 | 6/15 | [−0.00079, 0.00195] | [−0.00060, 0.00190] |
| Clean raw | 1.810639 | +0.012798 | +0.000132 | 9/15 | [−0.00080, 0.00109] | [−0.00077, 0.00080] |
| Matched IT | 1.815352 | +0.013647 | +0.000412 | 9/15 | [−0.00090, 0.00166] | [−0.00094, 0.00172] |

## What survives separation

The original inspection verified identical profile ratio arrays for C and C-minus within each representation. C-minus lets history within each role alter future predictions for that role. Consistently renumbering the onset rows alone would leave its forecasts unchanged. It can exploit the bank without knowing which onset row belongs to a given continuation row. Its primary gain over B divided by C's gain over B gives **96.1%** under equal sheet weighting, **87.9%** under equal character weighting. Neither fraction measures a causal share of writing behavior. Separate development choices for the two blends mean the paired comparison concerns the two selected predictors. All three sharing intervals include zero. There was no demonstration of equivalence.

At the end of 61/68 primary segments the separate weights favored different fitting pages. On f9r the onset favorite was f6v, the continuation favorite f11r and the combined favorite f29v. All three are herbal A, hand 1. Different leaders need not imply greatly different probabilities, let alone different writers. These are end-of-segment diagnostics from the original fit. They are neither forecasts from unseen segments nor evidence that one historical mechanism switched to another.

## Decision and evidence

The minimum primary support of 12 sheets and eight quires was met. The stronger **transferable predictive rule** designation required the primary lower bound above 0.020, a positive lower bound for sharing, and positive lower bounds in both sensitivities with at least ten sheets and half the primary loci each. All three conditions fell short, the last solely on raw coverage, known before scoring. The other two requirements were that the claimed dependency extend beyond an unacknowledged baseline effect and that no integrity defect or single-group exception explain the gain. The historical review identified known precedents and found no such scoring defect. The specific dependency remains unsupported. The result is a new predictive combination of known relationships. No unique production rule follows.

**Sources.** NOV26-R201–210 and R216. In the 19 November predictive ZIP use `EXECUTION_BRIEF.md` §§11–12, `config/` (design, baseline, selected rule and weights), `manifests/` (split, exposure, masks and support), `code/prepare.py` 96–107 and 155–204, `code/candidate.py` (CrossSlotTemplates), `code/scoring.py`, `code/summarize.py`, `results/` (event logs, component scores, estimates and omissions) and both score reviews. In the forensic ZIP use `tables/primary_segment_states.csv` and `tables/mechanism_summary.json`.

[Retrospective arithmetic](check_prediction.py) reads the two original ZIPs in that order. It sums saved logs for B, C and C-minus, joins the supplied masks, compares saved raw target IDs, reads the original intervals and counts terminal leaders. No new predictions, interval draws or subgroup scoring.
