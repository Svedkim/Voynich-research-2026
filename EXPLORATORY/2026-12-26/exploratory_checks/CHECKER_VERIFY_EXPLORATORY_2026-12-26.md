# Checker verification of the three exploratory checks (26 December 2026)

Report checked: `/workspace/voynich/exploratory_2026-12-26/REPORT_EXPLORATORY_2026-12-26.md`. The folder was copied to `/workspace/vc13_review/exploratory/`, and the hardcoded output paths in the copied scripts were pointed at the copy. I read every script first. Each one writes only inside the exploratory folder (corpora, results), and the copy's paths stayed inside the copy. All scripts were rerun in full with `python3 -B`: check1_score, check1_edges, check2_score, check2_bands and check3. The check-1 and check-2 corpora were not regenerated; the stored corpora were rescored. All five result files are **identical** to Boss's stored results. The original folder was not modified.

**Overall:** the numbers are correct. The method is mostly sound, with the caveats below. The conclusion's "tilt toward meaningless line-by-line production" is **not warranted** and should be softened.

## Reproduction spot-check
- Stored Study #2 corpora, rescored: markov_char3 primary whole 51.78 / facing 75.11, T2 66.75 / 66.90. These match the report's line 6.
- Voynich primary B evaluation, from `run_phaseA_2026-12-25/results_phaseA.json`: T1 whole 54.76 / facing 69.59; T2 ordinary 62.13 / turn 51.11. CONFIRMED.

## Check 1: line-resetting generators. Numbers CONFIRMED
- Line-reset markov_char3, primary arm: whole 51.99, facing 75.41, gap **23.41**; ordinary 66.71, turn 49.25, drop **17.46**. Per-seed drop 13.02–20.49. Strict holdout drop 18.11, gap 24.08. Currier A drop 13.46, gap 17.77. All CONFIRMED.
- Naibbe reset: gap −2.60, drop 0.39, against −2.56 / 0.20 originally. "Changed nothing" is CONFIRMED.
- Bands: FAIL on T1, T2 and T4. T1 fails only the facing clause (5.82 pp from Voynich, limit 4). T2 fails the ordinary clause (4.58 pp, limit 3) and the drop clause (6.44 pp, limit 3). T4: h2 3.03, SD 4.55, TTR 0.52. It passes no target.
- Line-edge profiles CONFIRMED: line-start letters match the Voynich; line-final m is 2.2% against the Voynich's 14.0%.

Method:
- **Training:** `MK.fit_char(V.calibration_tokens(pool), order)`, so the model is fitted on **calibration bifolios only**. There is no leakage from the evaluation arm. Scoring trains on each corpus's own calibration arm, as in Study #2. CONFIRMED.
- **Built in by construction:** `fit_char` starts every calibration line from the `<s>` state (s2_markov_baselines.py l.33). Resetting each generated line to `<s>` therefore reproduces the Voynich line-start letter distribution directly. It also makes the first word of a line independent of the previous line's end, which produces the turn drop. The original char3 already had the facing gap (23.32) without any reset. So the reset adds the turn collapse and the line-start profile, both of which follow from the construction. The report's caveat says this partly; it should say it plainly.
- **Overshoot:** gap 23.4 against the Voynich's 14.83, and drop 17.5 against 11.02. The generator reproduces the direction, not the size.
- **Interpretation:** a character model fitted on the Voynich reproducing Voynich-like local statistics is expected. A cipher, or an abbreviation of meaningful text, could have the same local statistics. It shows that these statistics do not need meaning, not that the Voynich is meaningless.

## Check 2: one sentence per line. Numbers CONFIRMED, with caveats
- Cury sentence: drop **17.27**, gap **−12.63** (K = 3). Viandier sentence: drop **9.72**, gap **−19.69** (K = 1). Voynich on the same layout, primary pool: gap **+19.12**, drop **+13.09** (K = 3). CONFIRMED.
- **"Same layout" for the Voynich:** `check2_score.py` takes the ZL Step 4A lines of the **full** primary pool (calibration and evaluation bifolios together), in reading order, in disjoint chunks of 288 lines. It lays them onto the 12 × 24 grid with 6-line paragraphs, pages 1–6 as calibration and 7–12 as evaluation. The Voynich line contents and line breaks are kept; only the page and paragraph grid is replaced. So its turns are real Voynich line turns within the artificial paragraphs. The reference is not the Study #2 held-out evaluation arm, which is why gap 19.1 and drop 13.1 differ from 14.83 and 11.02. The per-chunk spread is wide: drop 7.69 / 20.24 / 13.09, gap 8.47 / 21.05 / 19.12. The report should say this.
- **Sentence rule:** split at `. ; : ! ?`, units under 2 tokens dropped. This is crude, as the report says. Cury median sentence line 8 tokens; Viandier 21.5, about twice a Voynich line.
- **Fairness:** forcing sentence = line puts a sentence boundary at every line turn. Dependence breaks at sentence boundaries, so a turn drop is **expected** and largely built in. The flowed controls (Cury 3.43, Viandier −0.57) confirm that the drop comes from the layout. The valid conclusion is the report's point 1: the collapse shows that lines act as separate units, and it does not separate meaningful from meaningless text.
- The negative gap (whole pairs beat facing letters) is the known natural-language signature from the Grey Mass comparators. Note that Cury's **facing** score is high (70.24 here; 75.88% in Grey Mass). What differs from the Voynich is the **sign of the gap**, because Cury's whole-pair score is about 83. "Facing-letter advantage" should be read as "facing beats whole pairs", not as a high facing score.
- Small K (Cury 3, Viandier 1) limits the weight of the recipe results. The report says so.

## Check 3: transcriptions and Currier A/B. Numbers CONFIRMED
- **Definition:** the "matrices" are counts of (last letter of a word, first letter of the next word) across ordinary-space joins, from `T2._joins(recs)['space']`. They are compared as cell shares, with Pearson r over the union of cells. Scores use the published leave-one-sheet-out training on the whole manuscript.
- ZL vs IT 0.999, ZL vs RF reduced 0.998, ZL vs RF expanded 0.997. Currier A vs B: 0.747 (ZL), 0.749 (IT), 0.754 (RF reduced), 0.755 (GC). ZL spaces vs turns 0.641. Gaps: A 9.33, B 13.51. All CONFIRMED.
- The log-share correlations are lower: ZL vs IT 0.986, ZL vs RF expanded 0.954; A vs B about 0.87. The raw r is dominated by the frequent pairs. This does not change the conclusion.
- **Interpretation:** agreement across transcriptions shows transcription stability on the same ink, not independent replication. The report's caveat says this. The A vs B difference is descriptive. "High confidence" is acceptable for "the same pattern appears in every reading"; it is not evidence beyond the manuscript.

## Overall conclusion. DISPUTED in part
Report l.136–139: "The facing-letter advantage is the more telling part of the signature … So 'structured meaningless line-by-line production' gained ground today, and 'meaningful but abbreviated text' lost a little … the balance tilted somewhat toward line-by-line production."

- Point 1 (the turn collapse does not separate the two explanations) is CONFIRMED, with the caveat that the check-2 drop is built in by the sentence = line layout.
- Point 2 is acceptable only if "advantage" means facing beats whole pairs.
- Point 3 and the "tilt" are DISPUTED. The only generator that shows both features was fitted on the Voynich, and its matches are largely built in. It overshoots both effects and fails every band. No abbreviated meaningful text was tested, as the report admits. A cipher or abbreviation of meaningful text could share these local statistics. Exploratory, built-in matches do not move the balance.
- Suggested wording: "These checks are consistent with a local, line-by-line production process, but they do not discriminate meaning from no meaning. Status: still can't tell, with no warranted tilt."
- The suggested next step (abbreviate the recipe texts, then set them one sentence per line) is reasonable.

## Required corrections
1. l.137–139: remove the "gained ground" / "tilted somewhat toward" wording; use the suggested wording above.
2. Check 1 caveats: state that the turn collapse and the line-start profile follow by construction from resetting each line to `<s>`, and that the model is fitted on Voynich calibration lines.
3. Check 2: define "Voynich (same layout)" as full-pool Voynich lines on the 12 × 24 grid, not the held-out evaluation arm, and give the per-chunk spread.
4. Check 2: say that the sentence = line drop is expected because sentence boundaries fall at line turns.
