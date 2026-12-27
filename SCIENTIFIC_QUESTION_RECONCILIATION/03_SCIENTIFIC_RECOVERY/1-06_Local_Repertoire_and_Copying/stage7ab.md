# r73 · Stage 7A and 7B · What can a paragraph identify?

**Stage 7A replicated recognition of the physical bifolio in a restricted candidate set. Stage 7B left the explanation open.** Its new holdouts were recognizable even from length and format. The raw textual score beat that control by 0.013701 in mean reciprocal rank, below the required 0.030000.

## Recognition comparisons

A bifolio is a physical sheet folded into two leaves. Each paragraph query was removed from its authentic comparison text. For bifolio ranking, the authentic and decoy contexts shared research section, Currier regime and attributed hand. The holdouts had one authentic and four decoy blocks per query. Mean reciprocal rank (MRR) gives 1 for first, ½ for second, and so on. With five choices, random MRR is 0.456667 and random first-place accuracy is 0.20. Scores below use MRR except for the two section rows.

| Test | Queries and candidates | ZL | RF | LENGTH_ONLY | Chance | Outcome |
|---|---|---:|---:|---:|---:|---|
| 7A-H1 section discovery | 182 paragraphs, two classes | 0.836538 | 0.967949 | 0.666667 | 0.500000 | Balanced accuracy, model selection only |
| 7A-H1 section transfer | 27 paragraphs, one same-quire pair | 0.355882 | 0.520588 | 0.720588 | 0.500000 | Restricted transfer pattern missed |
| 7A-H2 bifolio discovery | 451 queries, 35 bifolios, 4–5 choices | 0.637376 | 0.759516 | 0.393972 | 0.471333 | Passed discovery |
| 7A-H2 bifolio replication | 56 queries, four holdouts, five choices | **0.631898** | 0.634188 | 0.369568 | 0.456667 | All gates passed |
| 7A-H3 page within bifolio | 412 queries, 31 bifolios, 2–4 eligible pages | 0.691143 | 0.703864 | 0.651592 | 0.604615 | Discovery negative, replication unopened |
| 7B-H0 bifolio discovery | 428 queries, 36 bifolios, 2,056 candidate rows | 0.711664 | 0.751205 | 0.402487 | 0.520833 or 0.456667 | Passed on normalized scores |
| 7B-H0 bifolio replication | 89 queries, four holdouts, 445 candidate rows | **0.736217** | **0.827941** | **0.722516** | 0.456667 | Failed incremental margin |

### How the tasks differ

- **7A-H1.** Herbal versus Pharmaceutical, Currier A and hand 1. Holdout O-1 and O-2 ZL recalls were 0.300000 and 0.411765. The restricted descriptive pattern required balanced accuracy ≥0.65, both recalls ≥0.60, gain over length ≥0.10 and agreement in RF direction. All five checks failed. The two blocks cannot resolve section effects elsewhere.
- **7A-H2 and H3.** ZL used binary line-level token unigrams and adjacent bigrams, RF reduced character 1–3-grams. H2 used query-to-context centroid cosine, inventory Jaccard and the change in dispersion after insertion. H3 restricted comparisons to eligible pages on the same bifolio. Discovery averaged paragraphs within bifolios, then bifolios equally. Both tests required MRR ≥chance +0.10, gain over length ≥0.05, ≥70% positive bifolios, RF agreement and Benjamini–Hochberg q <0.05. First-place accuracy had to beat chance by ≥0.08 for H2 and ≥0.10 for H3. Both had q ≈0.000010 from 100,000 restricted assignments preserving label multiplicities. H3 missed the MRR and length margins despite that small q. Its ZL gain over length was +0.039551. Keep the original discovery closure.
- **7B.** The four new holdouts had appeared in 7A discovery. They were reserved prospectively for 7B carrier tests. The RAW models each used a single centroid cosine from the corresponding ZL or RF representation. The 15 C0 controls included query lines, tokens, clean characters and uncertainty, differences and log ratios to context means, plus remaining candidate pages, paragraphs and tokens. The 7A-H2 control used four absolute differences and three original candidate-size fields. These control designs and populations differ.
- **7B discovery.** Scores were averaged within bifolio, equally across bifolios within stratum, then equally across strata. For candidate count *n*, normalized MRR is (MRR − chance)/(1 − chance), where chance is the mean of the reciprocal ranks 1, ½, …, 1/*n*. ZL 0.437439 cleared 0.20. Its gain over C0 was 0.619361 against 0.10. Normalized first-place accuracy 0.360451 cleared 0.15, 91.67% of bifolios cleared chance against 70% required, RF was positive (0.504800) and one-sided p ≈0.000010 cleared 0.05.

### What made 7B stop?

Each holdout block contributes one quarter of its study's macro score. The pre-feature 7A addendum replaced Q-1, which had no allocation-eligible pages, with G-1. The 7B format control put the authentic candidate first for every query in two strata.

| Stratum | 7A block · queries | 7A ZL MRR | 7B block · queries | 7B RAW ZL | 7B RAW RF | 7B length | 7B adjacency |
|---|---|---:|---|---:|---:|---:|---:|
| H_A1 | G-1 · 10 | 0.850000 | F-4 · 11 | 0.601515 | 0.681818 | 0.393939 | 0.454545 |
| H_B2 | E-1 · 7 | 0.630952 | D-2 · 8 | 0.816667 | 1.000000 | 1.000000 | 1.000000 |
| B_B2 | M-4 · 8 | 0.570833 | M-5 · 27 | 0.862346 | 0.845062 | 1.000000 | 0.981481 |
| S_B3 | T-2 · 31 | 0.475806 | T-4 · 43 | 0.664341 | 0.784884 | 0.496124 | 1.000000 |

Both holdout tests required ZL MRR ≥chance +0.07, ZL gain over length ≥0.03, ≥3/4 strata above chance, RF in the positive direction and restricted-null p <0.05. Each used 100,000 assignments of a uniform pseudo-authentic index per query conditional on fixed candidates and scores. These p values test recognition against chance. They do not test the gain over length or quantify generalization across new sheets. The reports give no confidence interval for that gain.

| Test | ZL first-place accuracy | Positive strata | Recognition p | ZL MRR gain over length |
|---|---:|---:|---:|---:|
| 7A-H2 | 0.424280 | 4/4 | 0.000250 | +0.262330 |
| 7B-H0 | 0.606046 | 4/4 | 0.000010 | **+0.013701** |

Preserve 7A-H2 `DISCOVERY_AND_ONE_SHOT_REPLICATION_PASSED` and 7B `NEW_HOLDOUT_BASELINE_NOT_REPLICATED_STOP_AND_DEMOTE_MECHANISM_LOCALIZATION`. RF served as a direction check. High RF performance could not replace the ZL margin. Format could be informative in its own right or proxy for correlated text properties. These scores cannot partition their effects.

## The five carriers

**All holdout diagnostics below were computed. None received a formal mechanism classification.** Sufficiency (S) asks how well a feature family ranks candidates alone. Necessity (N) asks how much ranking declines when that family is removed from the combined model. Both concern these specific models.

| Family | Operational summary |
|---|---|
| C1 exact inventory | Order-free type and count cosines, Jaccard, occurrence and type coverage, unigram divergence |
| C2 component families | Step 4B components, slots, layers and soft/hard profiles |
| C3 adjacency | Token transitions at lags one and two and family transitions relative to unigram expectations, plus bigram-type overlap above 64 within-line query shuffles |
| C4 position | Excess exact and family compatibility by line role, token position and paragraph position on page |
| C5 copy and near-copy | Nonidentical Damerau–Levenshtein neighbors, edit distances, preserved affixes, near-bigrams, line similarity and bigram/trigram reuse above shuffles. No temporal direction is tested. |

### Discovery diagnostics

S required ≥75% of RAW normalized excess, ≥0.08 normalized gain over length and ≥70% positive bifolios. N required loss ≥0.04 normalized MRR with Holm p <0.05.

| Family | nMRR | RAW recovery | Gain over length | Positive bifolios | N loss | Holm p | S / N |
|---|---:|---:|---:|---:|---:|---:|---|
| C1 | −0.151725 | −0.347 | +0.030196 | 55.56% | −0.048233 | 1.000000 | No / No |
| C2 | 0.005645 | 0.013 | +0.187566 | 69.44% | +0.153223 | 0.000050 | No / Yes |
| C3 | 0.209769 | 0.480 | +0.391690 | 63.89% | +0.151692 | 0.000050 | No / Yes |
| C4 | −0.068712 | −0.157 | +0.113209 | 63.89% | +0.019373 | 0.514225 | No / No |
| C5 | −0.085601 | −0.196 | +0.096320 | 61.11% | −0.033181 | 1.000000 | No / No |

### Holdout diagnostics

S required ≥65% of RAW excess above chance, gain ≥0.03 MRR over length and ≥3/4 strata above chance. N required loss ≥0.03, positive loss in ≥3/4 strata and Holm p <0.05. The paired null reuses the same pseudo-authentic index for full and ablated models within each query. Each phase corrected its five one-sided necessity tests separately. Recovery ratios can exceed one when the standalone model outranks RAW. They are not shares of explained variance.

| Family | MRR | RAW recovery | Gain over length | Above chance | N loss in MRR | Positive loss | Holm p | S / N |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| C1 | 0.690935 | 0.838 | −0.031581 | 4/4 | −0.026883 | 2/4 | 1.000000 | No / No |
| C2 | 0.737039 | 1.003 | +0.014523 | 4/4 | −0.049618 | 1/4 | 1.000000 | No / No |
| **C3** | **0.859007** | 1.439 | +0.136491 | 3/4 | **+0.056377** | 3/4 | **0.006450** | **Yes / Yes** |
| C4 | 0.702471 | 0.879 | −0.020045 | 3/4 | +0.021805 | 2/4 | 0.597394 | No / No |
| C5 | 0.819191 | 1.297 | +0.096675 | 4/4 | −0.011364 | 1/4 | 1.000000 | Yes / No |

**Metric qualification.** The 7B preregistration, `hypotheses_and_gates → 7B-H1_to_H5_carrier_tournament → necessity_replication`, names normalized MRR. The pre-opening 7B3 activation record, `multiplicity_record.metric_for_replication_delta`, explicitly specifies raw MRR. The 7B4 execution script's `paired_mrr_null` and `nec_rep` use raw MRR. The table preserves those outputs. C3 already cleared 0.03 in raw units. The other four all failed the sign-count and Holm requirements independently. H0 is unaffected.

**Register clarification.** In r73, “Copying passed numerical sufficiency alone” means C5 met S but missed N on the holdouts. C3 also met S and was the only family meeting both holdout conditions. Neither met discovery S. No family met both requirements in both phases. The short v0.1.1 final synthesis singles out C3 as `INACTIVE_NUMERICAL_LEAD_H0_FAILED`. Its corrected companion report retains C5's numerical S. The execution JSON's automatic C3 label `NECESSARY_SHARED_CONTRIBUTOR` is superseded for interpretation by the gate-precedence addendum.

### Joint and residual diagnostics

| Diagnostic | Discovery | Holdout | Decision |
|---|---|---|---|
| C0–C5 together, excluding RAW | 0.253347 nMRR, 57.9% recovery against 85% | 0.825004 MRR, 131.8% against 80% | H6 inactive |
| Residual RAW cosine after discovery-fitted ridge prediction from C0–C5 | 0.224813 nMRR, 75% positive bifolios, p ≈0.000010 | 0.673111 MRR, 3/4 positive strata, p ≈0.000010 | H6 inactive |

Residual diagnostics numerically cleared ≥0.08 nMRR and ≥70% positive bifolios in discovery, ≥chance +0.05 MRR and ≥3/4 positive strata in replication, and p <0.05 in each. H0 blocked both H6 interpretations. Neither a joint explanation nor an unidentified bifolio state was established. Stage 7C addressed the surviving inventory and order questions under a different comparison.

## Source pointers

- 7A child preregistration and pre-feature compatibility addendum, discovery v0.1.1 method record, hypothesis summary and per-bifolio CSV, H1/H2 outcomes and H2 method record, v0.1 closeout synthesis. See `stage7a_section_block_page_identity_v0_1.hypothesis_outcomes`.
- 7B preregistration, discovery execution results, residualizer compatibility addendum and residual discovery results. Complete closeout contains the 7B3 activation record, 7B4 execution code and results, gate-precedence addendum, corrected replication report and final 7B5 synthesis. The standalone final JSON and both bundled copies match SHA-256 `c4a21389e61ae5ce862ba31a3b8da2ce7974be48b58a783d1e974b9dcf90351e`.
- In `stage7b_bifolio_signature_mechanism_localization_v0_1` consult `mandatory_activation_gate`, `carrier_tournament` and `joint_and_residual`. All comparisons use archived outputs. No models or nulls were rerun.
