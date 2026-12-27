# Voynich Manuscript Research: What We Actually Know (v1.1, corrected)

**Date:** 26 December 2026 · **Prepared for:** Kim Svedberg  
**Replaces:** v1.0 of the same date, after the Voynich Checker's independent verification (`CHECKER_VERIFY_2026-12-26.md`). v1.0 is kept unchanged.  
**Scope:** Read-only audit of `Svedkim/Voynich-Research` (main through Senior v9.3, merged and open PRs), the Voynich Notation Lab's results, and three quick exploratory checks on `ZL3b-n.txt`.

**Bottom line:** The repo holds real, solid knowledge about *how the Voynich text behaves on the page*, and it has ruled out several hypotheses. It has **not** solved what the manuscript means. v1.0 said "overly rigid statistical gates" had turned real findings into "NONE" or "UNANSWERED". That does not hold: the two cases v1.0 called procedural blocks were limited by sample size (Hand 2) and by measurement reliability (BGT-1 v0.3). **No solid result remains that is held back purely by procedure.** The formal record does lag behind the evidence: Senior v9.3 was activated on 21 December with `scientific_vote: "NONE"` and zero of 398 questions formally updated. That is a governance field, not a scientific verdict.

The pattern is clear. Every strong, replicated effect is local, at the scale of neighbouring letters, spaces and line edges. Long-range prediction fails: local patterns from `f75v`, `f84r`, `f108` or Quire 20 do not predict unseen pages or find distant matching passages.

---

## 1. What We Can Say With Confidence

**1. Do the letters facing each other across a space predict word order better than the full neighbouring words do? Yes. High.**  
On Quire 20 (4,901 within-line swaps of equal-length words), the two facing letters predict the recorded order **71.88%** of the time, against **54.94%** for full neighbouring word pairs (`GREY_MASS_INVESTIGATION_v9.0/README.md`). Study #2 replicated this in its **primary held-out Currier B arm**: **69.59%** vs **54.76%** (`study02/run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md`). All 14 unaltered natural-language reference texts do the opposite. Caveat: *The Forme of Cury* scores 75.88% on facing letters, so that score alone is not unique to the Voynich. What is unusual is the low whole-pair score plus the line-turn collapse (item 2).

**2. Does that rule carry across line breaks or drawing interruptions? No. High.**  
Manuscript-wide, ordering accuracy is **62.29%** across ordinary spaces, but falls to **51.07%** across line turns and **51.78%** across drawing interruptions, close to chance (`BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/README.md`). Study #2 replicated this on held-out Currier B (62.13% vs 51.11%). Lines behave like separate units, but this does not show the text is meaningless: each line could be a self-contained short entry.

**3. Do specific letters prefer the start or end of a line? Yes. High, but already known.**  
Within the same page and hand, initial `d` favours line starts in **1,051 of 1,088** contrasts, and final `m` over `r` favours line ends in **340 of 347** (`PASSAGE_LOCAL_PLACEMENT/README.md`). These line-edge preferences were already known from earlier scholarship (Currier 1976, Stolfi 1997); the repo confirms them.

**4. Are all transcribed spaces the same kind of word boundary? No. High for the URT-0 difference; medium for a general two-tier spacing system.**  
In URT-0 (arm U3), uncertain spaces are crossed by the following text **8.17×** as often as certain spaces (**21.41%**, 388/1,812, vs **2.62%**, 527/20,100; `GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md`). The source says this shows the separator classes are not interchangeable, not that there are two kinds of unit. Photographs of `olchedy` show real gap variation (25, 25 and 4 px on `f75v.44`; 18–27 px vs 4–9 px across 12 sites), but those 12 sites were **selected** from transcriptions, so they show local ink variation, not a manuscript-wide rule.

**5. Do standard medieval texts or published Voynich generators reproduce the combined local signature? No, for the tested parameterizations. High, with that limit.**  
Study #2 tested **14 comparator families**: natural texts (*Forme of Cury*, *Le Viandier*, CREMMA Latin, *Faust*, *Kalevala*) and generators (Cardan/Rugg, Timm, Naibbe, Markov chains, slot grammar). **0 of 14** passed the facing-letter target and **0 of 14** passed the line-turn target; only Naibbe passed the within-word statistics target. This applies to the tested parameterizations only, and a fourth target (Target 3) was **underpowered** on every arm, so it tells us nothing either way. A line-resetting generator, or short-line abbreviated prose, was not among the 14.

**6. Do the cross-page passage networks predict unseen text? No, for the literal methods tested. High.**  
Masked prediction on 16 reserved sheets gained **+0.00027 nats** (95% CI −0.0124 to +0.0082); the **equal-sheet mean was −0.00552**, the opposite sign, and only **8 of 16 sheets** improved. IPR-1 hit **1/76** targets, worse than a simpler comparator's **4/76**. M-1–f108 scored **0/731**. Study 12's 92 long pairs match the control median of **87.5**. There is no hidden network of repeated passages linking pages.

**7. Is there positive support for chant notation, gallows as clefs, plant labels recurring in prose, or CAR-R1D1R? No. High (no positive support).**  
The gallows-as-clefs effect vanished after controlling for section, hand and language (p = 0.127 ZL, 0.281 IT). Neume sequences fit no better than a grille null (1.72 / 1.16 vs 1.59). The CAL4 next-word statistic fired on **17 of 43** non-chant controls, so it is not specific to notation. LABEL-EXACT20 found **0/20** labels recurring in the queried prose. Study #4 found CAR-R1D1R **NOT REPRODUCED**.

**8. Does the Voynich repeat lines and phrases like the Latin Psalms? No. High.** *(Voynich Notation Lab)*  
It has about **1/12 to 1/16** of the Psalms' phrase repetition. Near-duplicate lines: **0.097** Psalms vs **0.006** Voynich. Repeated three-word sequences per 1,000 tokens: **53.9** vs **4.4**. This measures literal repetition only, not notation.

**9. Do the zodiac labels follow a cycle? No. Medium-high.** *(Voynich Notation Lab)*  
Across 295 labels on 12 pages, consecutive labels differ by an edit distance of **0.670**, against **0.682 ± 0.008** for shuffled labels (p = 0.073).

---

## 2. What Is Likely (Medium Confidence)

**10. Is the facing-letter link present across clear spaces, and stronger across uncertain spaces? Likely. Exploratory, post hoc, untested.**  
Our quick check on `ZL3b-n.txt` found facing-letter ordering of **60.07%** across certain spaces (n = 27,719) and **70.00%** across uncertain spaces (n = 2,462), in both Currier A and B. This check uses its own score, **not the locked Study #2 / hands measure**: its line-turn value is **53.55%**, against the locked **51.07%**, so the two should not be compared directly. Transcribers may also mark a space uncertain when the surrounding letters look like a familiar word.

**11. Do paragraphs act as vocabulary units? Likely.**  
Nearby lines share identical spellings more than expected (**1,141 vs 1,034**; the excess shrinks to 1,141 vs 1,103.90 when shuffles are restricted to 12-row bands, p = 0.0026). Our **exploratory, post hoc** check found adjacent-line word overlap of **3.20%** within paragraphs, **2.64%** five lines apart, and **1.67%** across paragraph breaks. Alternative: a scribe reusing words just written.

**12. Is there a real `ch`/`sh` split in the 198-passage network? Likely, but unexplained.** Study 04's split was reproduced in only 0/9,999 and 3/9,999 reconstructions, but it may simply follow folio, hand or register.

**13. Do illustrations and stroke geometry show repeatable local patterns? Likely, locally.** Large and miniature versions of the same plant share motifs, and Graphical Stage 2 found consistent local stroke geometry across 205 records on two discovery pages.

---

## 3. What Is Genuinely Open

**14. Does Hand 2's line-bound effect differ between Biological and Herbal pages? Can't tell (UNANSWERED). Low-medium.**  
Hand 2 Biological is higher than Herbal on both primary measures: **+8.91 pp** (95% CI +5.15 to +11.97) and **+9.69 pp** (+4.56 to +14.43). Both raw p-values are 0.0159 (2/126), and 0.0635 after the Holm correction across 4 tests. The result is not the unique most extreme assignment (2 of 126 are at least as extreme). The limit was **preregistered and declared in advance** (prereg v3 §0.2, §7.2): with only 9 Hand 2 bifolios (5 vs 4), the test is **underpowered by design**. Under pooled training the differences are smaller and not significant (Holm 0.254). Layout, line length and quire position differ between sections (§4.5), so a confound cannot be excluded. The point estimates are large but **not established**. Our exploratory, post hoc line-length split uses a different score and shows only small, untested gaps (+1.98 and +3.63 pp), so it does not rule out layout.

**15. Is the text meaningful language (perhaps heavily abbreviated or loosely spelled), or structured but meaningless output? Can't tell. Low.**  
Both survive everything tested so far. No test has yet compared a line-bound message-free copying model directly against abbreviated, short-line medieval prose.

**16. Does physical ink spacing on unselected photographs follow text structure? Can't tell. Low.**  
All three attempts stopped before scoring. Physical Boundary stopped at calibration because lines bend around drawings (14/24 and 15/24 registrations), a justified stop. **BGT-1 v0.3 stopped because two independent readers' gap-width measurements disagreed beyond the limit** (95th percentile **0.2799** body heights vs the **0.250** limit; 15 of 180 pairs exceeded it). That is a substantive failure of the measuring instrument, not a procedural stop. Study #3 kept 0 of 138 sides because its line finder merged lines on stains and drawings.

**17. Does physical proximity beat paragraph continuity, and could a Polygraphia-style lookup table fit? Can't tell.** Neither has been tested: Study #1 was parked at preregistration, and Polygraphia was never run in a controlled test.

---

## 4. Results Blocked by Procedure?

v1.0 said some results were blocked purely by procedure. Checked one by one, none holds up:

- **Hand 2 (Biological vs Herbal):** not blocked by procedure. Underpowered by design, with the limit declared in advance, and confounds possible. Can't tell.
- **BGT-1 v0.3:** not a procedural stop. The two readers' gap widths disagreed beyond the limit (0.2799 vs 0.250), so the instrument was not reliable enough to score the photos.
- **CAL4 v1.3** (Notation Lab): fit to lock but never activated. The same design ran as TFR1 and failed at the controls (17/43), so lifting the hold would not give a usable Voynich result.
- **Study #1:** parked at preregistration before running, so there is no result to block.
- **f75v/f84r/f108/Q20 freeze:** justified, because those pages were recycled.

**Nothing solid remains blocked purely by procedure.** What is true is narrower: the formal question list has not been updated to reflect the findings above, and the project has often spent effort on procedure instead of answering questions. That slows the work, but it has not hidden an established result.

---

## 5. Claims That Do Not Hold Up

1. **"71.88% facing-character order is uniquely Voynich."** No: *The Forme of Cury* scores 75.88%.
2. **"92 long pairs and 341 gradual routes prove a global network."** No: controls give 87.5 and 330.
3. **"The Missing Fourth `d`-variant deficit (307 vs 363) is a surviving lead."** Weak: a movement-matched control also gives 307, and the pattern was picked afterwards.
4. **"Four transliterations confirming a match is independent replication."** No: they are four readings of the same ink.
5. **"Pixel gaps on `olchedy` prove a general two-tier spacing rule."** No: the sites were selected.

---

## 6. Questions the Existing Data Could Answer Cheaply

All use existing transcriptions, need no new scans, and would be labelled exploratory:

1. **Does a simple line-resetting generator** (a 3rd-order character Markov chain or Naibbe-like generator that restarts at each line) pass Study #2's targets 1, 2 and 4 together? About ten lines of change to existing scripts. If yes, "meaningless line-by-line production" becomes the leading explanation.
2. **Does short-line, non-wrapping medieval prose** (recipe or herbal lists, each line an independent entry) show the same collapse at line ends? A direct test of meaningful short entries against line mechanics.
3. **Is the facing-letter rule the same in Currier A and Currier B, and across transcriptions** (ZL, IT, RF)?
4. **How much of the uncertain-space jump survives across transcribers?** If a space one transcriber marks uncertain still scores high when another marks it certain, it is a manuscript feature, not transcriber habit.
5. **Does the `ch`/`sh` split track folio, hand or Currier register?**
6. **Do the Notation Lab's negative results hold on the Takahashi (IT) transcription?** A quick rerun of the same scripts.
