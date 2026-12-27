# READ FIRST — Jimmy Carvalho / Eighty experiments on the Voynich manuscript

Acquisition review: 2026-12-11. **External reference only; not merged, not independently replicated.** Senior v8.8.47 remains paused pending new evidence; Junior remains independent. No experiments or authority changes authorized.

## Frozen acquisition

- Repository: https://github.com/JimmyCarvalho/voynich-experiments
- Latest listed commit verified 2026-12-11: `cd7d2236bdbf4dcb12d058dd35959bee637a65c2` (2026-09-02 17:57:15 UTC, site recipe card, AI-claims section and human replication challenge).
- Original ZIP: https://github.com/JimmyCarvalho/voynich-experiments/archive/cd7d2236bdbf4dcb12d058dd35959bee637a65c2.zip
- Destination: `/Voynich Manuscript/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/JIMMY_CARVALHO_VOYNICH_2026-12-11/`.
- Preserve the original ZIP and this index. Extraction optional; useful loose files are README.md, experiments/EXPERIMENTS.md and selected results JSON files. No need to duplicate the whole archive. No unreviewed code execution.
- Public site: https://jimmycarvalho.github.io/voynich-experiments/ (English), https://jimmycarvalho.github.io/voynich-experiments/pt/ (Portuguese).
- README reports Zenodo concept DOI https://doi.org/10.5281/zenodo.22259446 and version DOI https://doi.org/10.5281/zenodo.22259447. DOI contents not independently read in this acquisition.
- README credits Jimmy with Claude (Anthropic) as copilot; independent multi-agent deployment not established. Code MIT; docs and figures CC BY 4.0, third-party rights separate. Raw transcriptions, control texts, Naibbe code and scans are acquired separately by scripts/fetch_data.sh, not redistributed as complete inputs. Do not assume our corpus is an exact substitute without parser/version alignment.

## Pinned reading path

All source links below use the frozen public revision. Blob SHA identifiers are not ZIP hashes. README was read from default branch; other listed files were inspected at the pinned revision. No model was executed.

| File | Purpose / observed Git blob SHA |
|---|---|
| [README.md](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/README.md) | Scope, three-rule model, reproduction, licensing; 34e7188ed3e942a5af2f458ed9891273204133e5 |
| [experiments/EXPERIMENTS.md](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/experiments/EXPERIMENTS.md) | Experiment-to-artifact map; 71b874427046dac90fca6d7a48cdc63bfd222f99 |
| [docs/index.html](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/docs/index.html) | Current English narrative; efb6d66f0223144a2267b3197b99e64973137bc5 |
| [results/exp63_67.json](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/results/exp63_67.json) | Segmentation, memory, Markov + copy; 2c3d023edf98b965aeb4408d05a1fcf6cf7b9a9d |
| [results/exp68_70.json](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/results/exp68_70.json) | Labels, metric transfer, rule size; 0ce78dbe4f5c4d01f1e053820bb28beda57818a1 |
| [results/exp71_yale.json](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/results/exp71_yale.json) | Word-level aggregate statistics; de4ff1be47600133720cdc52a9d1387d143f80d3 |
| [results/exp72_75.json](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/results/exp72_75.json) | DFA, page bias, exclusivity; 1d33d5ce3a762841adfc9a7ce81343a068da973e |
| [results/exp78_80.json](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/results/exp78_80.json) | f57v, labels, solver controls; de5c64071a6bd44d1d3fe9e0b7a59ee126b43517 |

Experiments 1–48 are represented by earlier aggregate outputs `results/numbers.json`, `results/boost.json` and earlier scripts; do not assume eighty complete independent preregistered packages. Those early artifacts have not been individually reviewed. The map identifies actual grouped JSON filenames; exp66.json and exp71.json are not present at the paths initially tried.

## Reported evidence and candidate uses

1. **Local chain plus copying:** experiments 65–67. Held-out context-length curve is nearly flat from k=2 to k=3 (1.944 to 1.939 bits). The implemented hybrid actually uses a three-character context (spaces included) and a 4% copy mixture, with 40% exact copies in the hybrid call. In exp67 JSON, reference/model adjacent repeats 281/399; boundary MI .175/.150; line-memory excess .0192/.0242; near-neighbour statistic 4.5/4.2. Thus several selected metrics are close, not identical. Exp66 simple chain matches several aggregate statistics but misses local copying signals. Short predictive context does not prove the historical production mechanism or absence of longer dependencies.
2. **Page reweighting:** exp72–75. Reported DFA rank exponent .682 observed, .489 chain; within-page word shuffle .683, line shuffle .678, page order shuffle .715. Exp74 adds independent page-specific lognormal symbol weights. Sigma .7 produces .682 rank exponent but length exponent .771 versus observed .658, H2 2.24 versus 2.12, TTR .247 versus .213; sigma .5 gives .599 rank and .667 length. This is a tradeoff, not a demonstrated simultaneous match to every target. Exp69 reports whole-book burstiness 1.597 vs 1.005 for two-ingredient model. Compare future common benchmark with Seeton's Taylor concentration and Masciopinto's within-folio decay; DFA and Taylor are not the same endpoint.
3. **Labels:** current site reports 1,119 labels, distinct fraction .74 vs .56 for sampled body text, only 5.5% reappearing on own page. Exp68: initial o+gallows fraction .61 zodiac, .44 f68 stars, .39 plants/jars, .41 nymphs, .45 circular, .12 running text. Zodiac same-position edit distance .716 vs .723 random, 1/833 identical. Exp67 chain label TTR .553 vs observed .74. Candidate structural register, not identified names. Need matched hand, quire, length, locus, spacing and label geometry controls; compare Senior label studies without claiming novelty.
4. **Naibbe:** authors correctly withdrew their first-version argument from low entropy and missing long repeats. Exp80 solver trials on known Naibbe ciphertext fail to recover plaintext (best HMM/EM letter accuracy 23.8%, chance about 8%; segmentation partially recovered). A failed Voynich attack cannot reject a cipher when its known-positive control fails. Keep as tool limitation; tested boundary/copy modifications remain scoped negatives. No broad cipher exclusion.
5. **f57v:** exp78 JSON lists 17 ring items and compares them to text frequencies; six high-frequency EVA characters absent (e,h,a,c,i,s), rare/special characters present. This may be interesting in light of our f57v work but is a transcription-level inventory comparison only; inspect actual Yale image, allographs and segmentation before using. Does not identify ring purpose or rule out a broader inventory convention.
6. **Page-exclusive forms:** exp75 reports no token occurring >=3 times on exactly one page, 17 exclusive twice-occurring types; Latin .20/page and Portuguese .10/page for >=3. Model at sigma .5 gives zero. This is a narrow statistic, not proof of no page content: topic signals can use shared forms, low-frequency terms, substitutions or structural features. Compare existing Senior work on long-sequence scarcity and page-local profiles only after matching corpus boundaries and controls.
7. **Human reproduction proposal:** site suggests five people hand-write pages following a block table and local rules. Not executed. A useful future historical feasibility test only if duration, ergonomics, errors, training, reproduction tolerances and alternative writing processes are controlled. Matching selected metrics would not establish actual historical mechanism.

## Preliminary code-level limitations (direct inspection, not full audit)

- [exp66.py](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/experiments/exp66.py), blob 0d99cd4d3d07d8aac9b9366c0152f6953d14d719: `lines` comes from `voy_lines()` and `train(k)` iterates all those lines. There is no train/test partition inside train. Spaces, start and end symbols included; raw Python character slicing is not automatically a physical-glyph segmentation.
- [exp69.py](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/experiments/exp69.py), blob 16860b8dcc514303306259a223624a6556ebca18: calls `train(3)` from exp66, compares fresh generated output to `voy_words()`. Its out-of-sample description refers to additional metrics / new samples, not demonstrated held-out manuscript sheets. Do not award physical-sheet predictive replication.
- [exp74.py](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/experiments/exp74.py), blob 33cb281531612124d7d1639ea7007292416312f9: `ctx=train(3)`, grid sigma 0/.3/.5/.7 compared with same target; 20 generated lines/page, seeded generation. Scope is exploratory model calibration, not frozen held-out test.
- [exp75.py](https://github.com/JimmyCarvalho/voynich-experiments/blob/cd7d2236bdbf4dcb12d058dd35959bee637a65c2/experiments/exp75.py), blob be3564c9f983b4237909bae88deb2b68035fc244: explicit exclusivity/concentration thresholds; controls adapt page layout, generated pages inherit actual number of lines. Need audit equal effective length and frequency support before interpreting the deficit.
- Site calls the scheme statistically indistinguishable and denies lexicon/page vocabulary beyond habit. Inspected metrics and code do not establish these broad conclusions. A model can reproduce a marginal distribution without identifying its upstream cause; equivalence requires explicit power/tolerances and independent tests.
- Inputs, figures, full code chain and provenance of earlier literature claims are not audited. Same-manuscript alternate transliterations are robustness tracks, not independent manuscripts. No confirmed new evidence relative to Senior corpus, no test or merger authorized.

## Priority for future comparative work

High: exp74 page-bias versus physical-sheet models, exp67 local mechanism as simple rival, exp68 label register, exp80 positive-control failure. Medium-high: exp78 ring inventory as a narrow cross-reference after Yale verification. Medium: exp75 exclusive forms with stronger matched controls; exp70 block rules versus unit-boundary work. Compare all generators under common frozen physical-sheet splits, condition on disclosed layout, score independent constraints and distinguish held-out likelihood from sample distribution matching. Do not reopen Senior on the basis of archive acquisition.

## Acquisition acceptance

Original commit-named ZIP plus readable READ FIRST suffice for external archival acceptance under the lightweight policy. Loose key documents optional. ZIP byte integrity, archive completeness, Dropbox installation and independent experimental results not verified in this preparation. Keep all original code and reports unmodified.

