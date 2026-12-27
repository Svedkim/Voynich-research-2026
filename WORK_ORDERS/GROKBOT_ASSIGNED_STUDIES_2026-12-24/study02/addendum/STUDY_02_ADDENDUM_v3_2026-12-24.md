# Study #2 — Script addendum to preregistration v2 · ADDENDUM v3

**Status:** DRAFT ADDENDUM v3 — AWAITING VOYNICH CHECKER REVIEW AND KIM'S SIGN-OFF (new_test_authorized: false)

Date: 24 December 2026 (Oslo). Supersedes addendum v2 `STUDY_02_ADDENDUM_v2_2026-12-24.md`
(SHA-256 `98062def364596bdcc2dbbbb6090aa387968455b81c69b302c06cdb20b95eb7e`), which is left unchanged in place.
Preregistration v2 `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`; split v2
`7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`.

**Nothing has been scored for Study #2.** No target was computed on any non-Q20 calibration or evaluation
arm, the Quire M stratum, any sensitivity reading, or any comparator corpus. Tests used toy inputs,
structural smoke checks (generation and layout only), and reproductions on the published Passage
Networks 04 (Study 04) inputs. The runner still refuses to run unless `STUDY02_AUTHORIZED=1`.

## History

- Voynich Checker reviewed addendum v2: everything matched prereg §6–§7 except the Target 3 marker.
  The frozen single-digraph search picks `dc` (smaller piece 1, split 1/196) on the published PN04
  data and cannot recover Study 04's published {ch OR sh} split (138/59).
- **Kim-approved amendment 4 (24 December 2026, 19:16 Oslo):** an unsupervised Target 3 marker search
  over classes of up to two digraphs, run identically inside the nulls.
- v3 work was paused by Kim at 20:14 until Study #4 finished; Study #4 finished at 21:49 and v3 was
  resumed. Around 20:10–20:18 the box ran out of memory (kernel OOM kills logged at 20:17:58). The
  PN04 classes reproduction had in fact completed at 19:30 and written complete outputs; the later
  OOM event did not corrupt them. It was nevertheless rerun from scratch for this addendum (below).

## Where the v3 code is

Because existing files are never overwritten, the v3 code set is in the NEW folder
**`addendum/scripts_v3/`** (20 scripts). `addendum/scripts/` is left exactly as the interrupted v3 work
left it. Differences between the two folders: `s2_run_study02.py` and `s2_toy_tests.py` (final v3
changes), and `s2_write_comparator_corpora.py` (new). All other scripts are byte-identical.
`scripts_v3` resolves `../inputs` and `../timm` relative to the addendum folder, so it runs in place.
Copies of the in-progress v3 scripts and result files are in `_superseded/` (suffix
`_v3_inprogress_pre_final`), as a record; the originals remain in place.

## Changes from addendum v2

1. **Target 3 marker search over classes of up to two digraphs** (`s2_target3_network.py`, edited 19:25
   during the earlier v3 session). `MARKER_SEARCH = 'digraph_classes_up_to_2'`.
   - Candidate markers: every single digraph and every unordered pair of distinct digraphs occurring
     in group three of any four-group window (234 digraphs on PN04 → 234 + C(234,2) = 27,495 classes).
   - A passage carries a class if its group three contains at least one digraph of the class (the
     Study 04 "ch OR sh" reading).
   - Selection unchanged from prereg 7.3: clean split with the largest smaller piece; ties → junction
     earliest in reading order, then class in lexicographic order. Tuples sort so a single digraph
     comes before a pair that starts with the same digraph.
   - The search is inside `analyze()`, which is called for the observed data and for every null
     reconstruction, so it runs identically inside the nulls.
   - The prereg-as-written single-digraph search is kept as a labelled diagnostic
     (`single_digraph_diagnostic`) and as mode `'single_digraph'`.
   - Marker rule: "recovered" if the selected class is {ch, sh}, {ch} or {sh}.
2. **IT2a / RF1b sensitivity readings** (`s2_score_common.py`, `s2_run_study02.py`). Phase A also scores
   the evaluation arm of each stratum on IT2a, RF1b expanded (RF1b-e), RF1b reduced (RF1b-er) and raw
   STA1 RF1b, with a log of dropped loci (absent, non-alphanumeric, single-token). Sensitivity results
   are reported only; they are not passed to `phase_a_decision`.
   Inputs (SHA-256 checked): IT2a `/workspace/rb/IT2a-n.txt` `7f27a8b0…36fb5`; `inputs/RF1b-e.txt`
   `e7d3238e…18782`; `inputs/RF1b-er.txt` `eb857a1f…644d2`; `RF1b.txt` (STA1) `81c331b7…b17`.
3. **Target 4 classification locked** (`s2_target4_entropy.FAMILY_TEXT_KIND`): perturbed CREMMA is a
   **fixed natural text** (with CREMMA diplomatic, CREMMA a–z stripped, Forme of Cury, Viandier,
   Kalevala, Faust). Naibbe, Timm, Cardan/Rugg, F3 and the three Markov baselines are generators. The
   Phase B runner takes the kind from this table; a `kind.txt` that disagrees stops the run; unknown
   family labels are refused.
4. **`--nulls` locked at 1,999** (`s2_run_study02.py`): any other value is refused before anything is
   read or written. `T3.N_NULL = 1999`.
5. **Comparator corpus writer** (new `s2_write_comparator_corpora.py`). Writes
   `<out>/<family>/<pool>/<k>.jsonl`, `<out>/<family>/kind.txt` and `<out>/corpus_manifest.json`
   (seeds, K_eff, per-file SHA-256, generator info). Computes no target. All families on the pool's
   full layout (scope `full`). Stochastic generators: K = 20, seed 20261224 + k. Fixed prose: disjoint
   chunks. Perturbed CREMMA: corpus k = disjoint chunk k of the stream perturbed with seed 20261224 + k;
   unavailable if k ≥ K_eff of that perturbed stream. Refuses an existing output directory.
6. **Prereg §5.5 descriptive scoring** (`s2_run_study02.py`, Phase B). Zero-shot families (F1 prose,
   perturbed and stripped CREMMA, Naibbe) are additionally scored on the full 13-bifolio primary
   Currier B pool, with Target 1/2 tables trained on the imposed calibration lines only, and compared
   descriptively with the Phase A full-pool Voynich figures. Output key
   `full_pool_descriptive_5_5`; never enters a verdict. Fitted families are not included.
7. **Toy tests updated** (`s2_toy_tests.py`): see Tests.

## PN04 (Study 04) reproduction of the Target 3 marker

Published PN04 inputs (`groups.csv` SHA-256 `3682d68f…b191`), manuscript-wide published network.
Rerun 21:59–22:04 Oslo, single process, peak RSS about 1.6 GB.

| Search | Network (component / links / routes) | Selected marker | Junction | Pieces | S |
|---|---|---|---|---|---|
| single digraph (prereg 7.3 as written) | 198 / 325 / 341 | `dc` | f111r.6:2-5 | 1 / 196 | 1 (UNDERPOWERED) |
| classes of up to two digraphs (amendment 4) | 198 / 325 / 341 | **`ch+sh`** | f84v.14:5-8 | **59 / 138** | 59 |

**Result: the two-digraph unsupervised search recovers {ch, sh} and the published 138/59 split.**
The rerun is identical to the 19:30 output in every field except timings.

Caveat, stated plainly: the selection is a tie. Of 207 clean class splits, two reach smaller piece 59,
both at the same junction: `{ch, sh}` and `{hd, he}`. They mark exactly the same passages: in the
198-passage component, every passage whose group three contains ch or sh also contains hd or he, and
vice versa (59 passages; the other 139 contain neither). `{ch, sh}` wins only through the
lexicographic tie-break (`ch` < `hd`). So the split is recovered, but the marker label `ch+sh` is
not uniquely determined by the data; an equivalent label `hd+he` describes the same partition.
Nothing was tuned.

Files: `scoring_tests/pn04_classes_v3/`.

## Tests

| Suite | Result | File |
|---|---|---|
| Toy tests | **90 / 90 passed** (22:0x Oslo) | `scoring_tests/toy_test_results_v3_2026-12-24.json` |
| Structural smoke tests | **100 / 100 passed** (22:12–22:13 Oslo); identical to the earlier smoke results, Timm K=20 manifest identical, all 40 Timm raw/conf files identical | `smoke/smoke_results_v3_2026-12-24.json` |
| Corpus writer | prose families on all 3 pools; Naibbe, Cardan/Rugg, F3, Markov ×3 and Timm on strict holdout; layout counts match the prereg tables; Naibbe k=3 byte-identical to the direct generator | `scoring_tests/writer_v3/` |

Toy suite before the final v3 edits: 79 / 80. The one failure was the planted T3 toy, which still
expected the single-digraph answer `he`. Under the class search, `he` and `{ch, he}` give the same
clean 24/20 split, and the lexicographic tie-break selects `ch+he`. The test now expects `ch+he`,
and checks that the single-digraph diagnostic and single-digraph mode still give `he`. The search
itself was not changed. New toy checks: default marker search, writer family labels and refusal of an
existing directory, `--nulls` lock (runner refuses `--nulls 50` and writes nothing), and §5.5
full-pool scoring on toy records.

Writer K_eff observed (primary B / strict holdout / Currier A): CREMMA diplomatic 5 / 12 / 5; CREMMA
a–z stripped 5 / 11 / 5; perturbed CREMMA 5 / 12 / 5; Cury 1 / 2 / 1; Viandier 1 / 2 / 1; Kalevala
6 / 14 / 6; Faust 3 / 6 / 3 — matching addendum v2 II.5.2.

Note: `s2_toy_tests.py` and `s2_smoke_tests.py` write fixed output names
(`scoring_tests/toy_test_results.json`, `smoke/smoke_results.json`). They were run in a scratch copy
so that no existing file was overwritten. Running them in place would overwrite those files.

## Disclosures

- **Amendment 4 is a post-review change to a frozen rule.** The prereg 7.3 marker search was single
  digraph; the class search was approved by Kim after the single-digraph search was seen to fail on
  the published PN04 data. It was approved before any Study #2 arm was scored.
- **Tie-break dependence** of the `ch+sh` label on PN04 (see above).
- **Target 3 power.** The Study #2 Target 3 arms are much smaller than the manuscript-wide PN04
  network: primary B evaluation 6 bifolios / 568 lines, strict holdout evaluation 4 bifolios / 283
  lines, Currier A evaluation 13 bifolios / 709 lines. Component sizes, floors and runtime on these
  arms are unknown because nothing has been scored. Target 3 may be UNDERPOWERED on the smaller arms;
  that is reported as "closed for now" and never aborts the study. Runtime of 2 × 1,999 nulls per arm
  or corpus in Python is untested; a full 9,999-null run is not feasible in Python. Memory: one PN04
  analysis peaked near 1.6 GB; nulls must be run one job at a time.
- **Class search cost.** Searching up to two-digraph classes multiplies the marker candidates by
  about 117 on PN04 (27,495 vs 234); null runtime grows accordingly.
- **ZL only.** ZL is primary. The Phase A decision (Target 1 exit ramp) and all verdicts use ZL.
  IT2a, RF1b expanded/reduced and raw STA1, the comma sensitivity and the sensitivity strata are
  reported only and cannot rescue a ZL failure. RF readings are in the RF encoding; their
  character-level Target 4 values are never compared numerically with EVA bands.
- **Perturbed CREMMA** stream length varies by seed, so K_eff can vary by seed; K_eff is logged per
  corpus in the writer manifest.
- **§5.5** full-pool figures are descriptive; calibration bifolios appear in both training and scored
  text.
- **Sensitivity readings alignment.** Reading records use the Step 4A roster of locus IDs; loci absent
  from a reading are dropped and logged. Counts of dropped loci per reading are produced only when
  Phase A runs.
- The v2 `SHA256SUMS` no longer matches 7 files that the earlier v3 session edited in place
  (`scripts/s2_run_study02.py`, `s2_score_common.py`, `s2_target3_network.py`, `s2_target4_entropy.py`,
  `s2_toy_tests.py`, `scoring_tests/toy_test_results.json`, `smoke/smoke_results.json`). The new
  `SHA256SUMS_v3` is the governing manifest for v3.

## Remaining before scoring

Voynich Checker review of this addendum, then Kim's written sign-off. Scoring needs Kim's go-ahead.
