# External Read-Only Review & Recommendations — Senior v9.3

- **Date:** 2026-12-24 (Europe/Oslo, CET)
- **Repository:** `Svedkim/Voynich-Research` (`main`)
- **Reviewed commit:** `5af8fb37c1744954600159088d35ea2cf756ec09` (Senior v9.3 activated 2026-12-21 21:52 CET)
- **Reviewers:** Grok Bot Boss (full repo & timeline review) and Voynich Checker (independent verification against native study READMEs, decision files, `recount.json`, `Negative_Results.csv`, reassessment, and candidate/activation reviews)
- **Scope & constraints:** Strictly read-only inspection; no files modified, no experiments rerun. PDFs, ZIP/split-ZIP bundles, and the 53 MB corpus JSON were not unpacked.

---

## Executive Summary

Both independent reviews converge on the same bottom line: **faithful to the records, soft as science.**

- **What works:** Provenance, integrity checks (pinned commits, SHA-256 hashes, byte-identical candidate and installed v9.3 archives `19ccec05…`, replay scripts), respect for pre-registered stops (Priority 1, Priority 2, Physical Boundary), and candor about negative results (17 limiting results logged in v9.3) are genuinely strong.
- **Where the last two weeks fell short:** Scientifically, the 11 post-v9.2 studies mostly re-examine the same handful of passages (`f75v.44–47`, `f84r.15/.22`, `f108r/v.52`), every genuine predictive/out-of-sample test failed or ended inconclusive, governance and release machinery grew faster than new empirical signal (8 corpus versions/candidates in 10 days, 0 of 398 questions or 56 claims reclassified, `scientific_vote: "NONE"`), and the "independent" reviews were AI audits of existing archived documents rather than independent replications.

---

## Part 1: Grok Bot Boss — Full Repository & Timeline Review

### 1.1 Repository State & Timeline (11–21 Dec 2026, CET)
- **Current state:** Senior v9.3 active as of 21 Dec 21:52 CET (`5af8fb37`), 165 commits on `main`, 2,269 files (~2.58 GB), 704 root records in `01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.3.json.zip` (53,068,794 bytes unzipped). Research paused for discussion.
- **11–14 Dec:** Migrated authority from Dropbox to GitHub (`v8.8.47` → `v8.8.50`), merged the graphical repository, ran recovery batches, and stopped Priority 1 (paragraph interiors) at calibration and Priority 2 (physical resumption) at feasibility (0 eligible sites).
- **15–16 Dec:** Open reconnaissance (Continuations 02–09), remeasured Bouchard Study 146 from Yale TIFFs, activated **v9.0**, then ran Grey Mass, Boundary & Interior, Pattern Atlas, Pattern Synthesis, and Physical Boundary v0.2 (closed at calibration).
- **17–19 Dec:** 0 commits.
- **20–21 Dec:** 38 commits across **v9.1**, **v9.2**, and **v9.3** (Option B v0.2/v0.3, Passage Networks 01–16, Exact Midpoints, T-6, Quire M, f108, The Missing Fourth, Local Placement, M-1–f108, IPR-1), followed by the eleven-study reassessment, activation review, and v9.3 activation.

### 1.2 What Holds Up
- **Integrity & negative-result candor:** Pinned commits, SHA-256 verification, byte-identical candidate/installed ZIPs, respected pre-registered stops, and a candid v9.3 negative-results register (17 limiting results).
- **Older Grey Mass result (star pages):** Facing characters predicted order at **71.88%** vs. **54.94%** for whole adjacent groups, dropping to **~51%** across line turns (Boundary & Interior).
- **Bouchard 146 Yale TIFF replication:** Crossbar height replicated (`p = .00005`), though the one-legged-sign result weakens when `f104r` and `f113r` are removed. Notably, this is the one recent check that returned to raw manuscript images.
- **Local photographic spacing contrasts (Study 13):** On 12 `olchedy` instances, recorded divisions measured **18–27 px** vs. **4–9 px** for other gaps; **39 of 40** internal endpoints were narrower than the nearby division.

### 1.3 Key Weaknesses
1. **Evidence recycling across the 11 studies:** Studies repeatedly orbit `f75v.44–47`, `f84r.15/.22`, and `f108r/v.52`. Exact four-group pair `ID 10631` (IPR-1 edge 901) recurs across Midpoints, Study 16, Quire M, and IPR-1; **39 of 92** Study 12 long pairs touch `f108` (at most 13 can coexist without sharing characters); **97 of 940** photographic coordinate keys recur across studies. Four "readings" of the same ink are not independent replications.
2. **Predictive tests failed or ended inconclusive:**
   - **Study 12:** 92 line pairs ≥30 chars vs. adjacent-pair-preserving control median **87.5** (range 63–116) — not unusual.
   - **Quire M:** **0 of 5** sheets met the coverage rule (required ≥3); sheet membership could not be separated from text volume, vocabulary, and folio distance.
   - **Local Placement:** Pooled masked-prediction gain **+0.00027 nats** (CI `−0.01240` to `+0.00820`), improving on 8/16 sheets — effectively zero.
   - **M-1–f108:** **0 of 731** single-candidate lists hit; whole-sheet blind test recovered **0** from 13,962 triples and 11,011 fours; a four-line arrangement like the observed one appears in **454 of 999** controls.
   - **IPR-1:** Inconclusive — combined method found **1 of 76** targets in its top 100 vs. **4** for the simpler comparator; the 38 test pairs merge into one connected component.
3. **Post-hoc choices & transcription circularity:** Thresholds (30 vs. 31 chars, whole endpoints), edit budgets, stricter Quire M rules, and "Bonus Round" findings were chosen after inspection, with no multiple-testing correction and small control draws (12, 99, 240). Sites were selected using transcriptions that already encode transcriber spacing decisions, and masked readers shared a model family.
4. **Governance outran the science:** Eight corpus versions/candidates in ten days, ~278 MB in duplicate files (73 copies), split ZIPs up to 30 parts (IPR-1), and a 398-question crosswalk where zero questions or claims changed disposition.
5. **Under-documented holds:** Eight holds are preserved across navigation files, but most lack written designs or rationale explaining whether they are deliberate pauses or unfinished threads.
6. **"Independent" reviews are document audits, not replications:** The v9.3 activation review, scientific review, recount, and technical review explicitly state they did not rerun searches, randomisations, optimisations, or image measurements. They caught genuine wording and counting errors (useful QC), not independent manuscript confirmation.

---

## Part 2: Voynich Checker — Independent Verification Report

### 2.1 Faithfulness of Senior v9.3 & Orientation Docs
Every checked number matches the underlying study READMEs and decision files (no fabricated figures), and the installed v9.3 ZIP matches the reviewed candidate ZIP (`19ccec05…`). However, four substantive omissions and framing slips were found:

1. **Missing Fourth's strongest lead omitted from v9.3:** `SCIENTIFIC_REASSESSMENT/PASSAGE_MISSING_FOURTH/Voynich_Missing_Fourth_Decision.md` reports that swapping intact groups within the same page and hand yields more qualifying adjacent sets than the observed **307** in **all 999 draws** (median **363**; excluding `f108`: **290 vs. 342**), suggesting `d`-variant placement is more concentrated than chance. Neither `01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.3.md` nor `SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/science/Reassessment.md` mentions this; both discuss only the forced absence of D.
2. **Local Placement equal-sheet mean omitted in synthesis:** The synthesis reports pooled masked-prediction gain (`+0.00027`, 8/16 sheets) while omitting the equal-sheet mean (**`−0.00552`**, opposite sign) recorded in `…/v9.3/reviews/Scientific.md` and `…/v9.3/critique/Challenges.md` (along with `e` gain **`−0.00442`**).
3. **Quire M rank softened:** The synthesis states the assigned arrangement *"exceeded most alternative assignments"*, whereas `Reassessment.md` shows **11 of 120** opposite-half assignments reach the observed `40.03` (median `29.65`, counting itself), and `…/v9.3/photoneg/Negative_Results.csv` (`N-QM`) logs **0 of 5** sheets meeting `combined050` coverage.
4. **Top-level summaries lead with favourable Study 15 settings:** `00_AI_NAVIGATION/README_FIRST.md` and root `README.md` lead with standard-setting counts (`5/5`, `17/19`) and masked readers (`16/19`), leaving the stricter all-27-settings counts (`3/5`, `11/19`) to the synthesis.
5. **Holds & earlier work:** Only Experiment 01 (`SCIENTIFIC_REASSESSMENT/METHODS_HISTORY_2026-12-20/experiment01/README.md`) and the 25,140-pair design (`SCIENTIFIC_REASSESSMENT/ONE_EDIT_STUDY_v0.1/Voynich_One_Edit_Design_v0.1.md`) have defining docs in inspected paths; Option A, Study 17, `olchedy` census, and wider spacing design are undefined. Earlier CAL3, CAL4, and CAR work is absent from `START_HERE` and inspected navigation files.

### 2.2 Statistical & Methodological Audit
- **Holds up (descriptively):**
  - *Physical spacing variability (Studies 13 & 15):* `olchedy` divisions 18–27 px vs. joins 4–9 px across 9 settings; 39/40 internal endpoints narrower than a nearby division. Study 15 goes the expected way on 17/19 exact pairs at standard settings (11/19 across all 27); all 3 reader misses (`X08–X10`) reuse one ambiguous site (`f8v.16`). Caveats: transcription-selected sites and single-family AI readers.
  - *Initial-`d` line-start preference (Local Placement):* **1,051/1,088** (270/292 without reuse), 45/46 sheets, 300/309 on reserved sheets, matched by face and hand. Solid, though close to known Voynichese line-initial effects.
  - *Long matches cross recorded groups (Study 12):* Methodologically valid (36/44 novel pairs need an internal endpoint), but 92 long pairs sit squarely inside adjacent-pair-preserving controls (63–116).
- **Fragile, confounded, or failed:**
  - *Quire M physical pairing:* Weak rank (11/120), 0/5 coverage, confounded with text volume, vocabulary, and distance.
  - *M-1 & `f108` overlaps (Studies 16, f108, M-1–f108):* Post-hoc selection, reused ink, threshold sensitivity (at 30 chars, 4 links drop to 1 with whole endpoints), 4-line cover in 454/999 controls, and "both assignments" condition added post-hoc.
  - *Missing Fourth:* Absence of D is forced (required pairs never share a face), not a prohibition.
  - *Conditional completion (M-1–f108) & IPR-1:* Unique completion required supplied donor locations; 731 misses across 196 lines; 0 blind whole-sheet recoveries. IPR-1 got 1/76 vs. 4/76 (1 merged cluster vs. 10 needed).
  - *Cross-cutting gaps:* Four readings are one manuscript; adjacent-pair controls perturb only ~2.4–2.9% of positions; no multiple-testing correction; no Currier A/B stratification in v9.3 files read; out-of-sample prediction tests failed (`d` gain `+0.00027`, CI `[−0.01240, +0.00820]`; `e` gain `−0.00442`).

### 2.3 Reassessment, Activation Review & Holds
- **Reassessment (`Reassessment.md` & `recount.json`):** Honest bookkeeping verifying 600 file hashes and recalculating selected contrasts from published tables without rerunning searches, randomisations, or photo scoring; adds no new evidence and misses the Missing Fourth concentration lead.
- **Activation review:** The navigation-linked file (`01_CANONICAL_CORPUS/VALIDATIONS_AND_MERGES/Voynich_v9.3_Independent_Activation_Review_2026-12-21.md`, 2.2 KB) is mostly procedural; the substantive critique sits in `…/v9.3/reviews/{Activation,Scientific,Technical}.md` and `critique/Challenges.md`, which caught real scope issues (283 vs. 318 placements share only 153 cases; donor addresses drove completion more than order; 731 misses span 196 lines; IPR strict screen does not require cross-reading stability). Independent in role, not in data.
- **Holds:** Consistently frozen across receipt, authority v2.3, `START_HERE`, and synthesis; they stop further work rather than protecting positive findings.

---

## Part 3: Combined Actionable Recommendations

### Worth doing next
1. **Pre-register one held-out test of `d`-variant concentration:** Turn the omitted Missing Fourth lead (`307` vs. median `363`) and Local Placement's exploratory visible-endings signal (`14/16` sheets) into a single frozen test on untouched leaves/quires, stratified by Currier A/B and hand, with neighbour-matched controls (and/or test a single locked claim such as the initial-`d` line-start preference on a second transcription).
2. **Spacing — go unselected or close it:** If spacing work stays open, run a transcription-blind gap audit across whole, unselected lines rather than reusing selected `olchedy` / Study 15 sites. Otherwise close the `olchedy` census and wider spacing design.
3. **Write one plain-language state-of-evidence summary** outside the release machinery (established vs. failed vs. open, anchored on `Negative_Results.csv`) so the current pause is genuinely useful.
4. **Tighten documentation without another release sprint:** Add the Missing Fourth concentration lead and Quire M's `11/120` rank to the v9.3 synthesis notes, define each of the eight holds explicitly in the research register (keep, drop, or redesign with reasons), and explicitly note whether earlier CAL/CAR work is linked or excluded.
5. **External replication:** When ready for a real verification step, have a party outside the pipeline rerun one study from raw transcription and Yale TIFFs (following the Bouchard 146 model).

### Permanently drop / do not spend more time on
- Study 17, reconstruction, and successive-line work (post-hoc patterns, reused ink, failed retrieval).
- Further `M-1` / `f108` / `f84r.22` "Bonus Round" overlap descriptions (controls match them).
- Experiment 01 (blind detection 6.5% and 4.0% vs. 80% target).
- Option B edited-reuse detection (failed alert rules in all 4 conditions).
- Further release versions, activation reviews, checksum re-audits, or 398-question crosswalks.
