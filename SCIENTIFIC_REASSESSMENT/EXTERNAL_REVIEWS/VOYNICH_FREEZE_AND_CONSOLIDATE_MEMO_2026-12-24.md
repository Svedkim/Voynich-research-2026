# Freeze & Consolidate: Interim Baseline Memo for Svedkim/Voynich-Research

**Date:** 24 December 2026
**Baseline:** `main` at `5af8fb37c1744954600159088d35ea2cf756ec09` (Authority v2.3, Senior v9.3)
**Status:** Draft for Kim Svedberg's review. It changes nothing until Kim approves it.
**Citation key:** Shorthand citations (`01`, `06`, `08`, `09`) refer to the PR #4 review package under `SCIENTIFIC_REASSESSMENT/GREGORIAN_COMPOSITION_HYPOTHESIS/`.

---

## 1. Purpose and Plain Verdict

Kim's concern is justified. The repository has grown to **2,269 files** over **165 commits** on `main` (both counted read-only on GitHub at `5af8fb37` on 24 December 2026). The v9.1–v9.3 sprint alone added eleven new passage and photographic studies (recorded in `01_RESEARCH_HISTORY.md`). Yet Senior v9.3 was activated on 21 December 2026 with **`scientific_vote: "NONE"`**, and **zero of 398 questions and zero of 56 claims** changed status.

The reason is a loop. Each pass re-examines the same small set of passages (`f75v`, `f84r`, `f108`, Quire 20) and finds striking local patterns. These are written up as studies. When a pattern is then asked to predict unseen text, it fails or comes out inconclusive. Because the repo will not call anything a conclusion without that prediction, every result stays "held", and the next pass starts mining again.

This memo does not claim the manuscript is solved. It says the repo already has real interim conclusions, and that writing them down plainly is progress, not retreat. A negative or limited result that is stated and retired is worth more than another round of patterns that fail prediction.

## 2. What Is Solidly Replicated (Keep as Baseline Facts)

Everything that reliably holds is **local and bound to the written line**:

- **Facing-character order in Quire 20.** Characters on either side of a space predict order at **71.88%**, against **54.94%** for whole adjacent groups. A four-state shared boundary condition captures **71.66%**, and the signal drops to **~51%** across line turns (`06` rows 6–7). The 71.88% is **not distinctive to the Voynich**: on the same test, *The Forme of Cury* scores **75.88%** and *The Accomplisht Cook* **71.09%** (Grey Mass §3). What is unusual in Q20 is its **whole-pair** score of **54.94%**. The line-turn drop limits the seam relation to within-line scope. It does **not** test linkage across entries or paragraphs, because a line turn is a physical break, not a compositional boundary.
- **Line-edge characters.** Initial `d` favours line starts (**1,051/1,088**), and final `m` over `r` favours line ends (**340/347**) (Local Placement, `06` row 13).
- **Uncertain spaces.** After erasure, uncertain spaces are crossed **8.17 times** as often as certain ones (URT-0 U3: **388/1,812 = 21.41%** vs. **527/20,100 = 2.62%**; `06` row 5).
- **Local pixel gaps.** Study 16 reports internal openings of **29, 36, 28 px** on `f75v.47` and **9, 20, 20 px** on `f84r.22`, noting that the 9 px value is sensitive to an overlying stroke. These sites were chosen from transcriptions, and the cutoffs are local, not universal (`06` row 10).

One more local structure is real but unexplained: Study 04's clean `ch`/`sh` group-three split was reproduced in **0/9,999** variable-length and **3/9,999** fixed-length reconstructions. It says nothing about chant, but it should not be quietly dropped from the baseline (`06` row 8).

## 3. What Has Failed or Stayed Unsupported (Recommend Closing or Retiring)

**Cross-sheet prediction and passage-network generalisation.** Recommend recording these as failed or inconclusive for distant prediction:
- **Local Placement:** pooled masked-prediction gain on 16 reserved sheets **+0.00027 nats** (95% CI **−0.01240 to +0.00820**), equal-sheet mean **−0.00552**.
- **IPR-1:** combined method **1/76** targets in its top 100, against **4/76** for the simpler comparator.
- **M-1–f108:** **0/731** single-candidate hits, and the four-line cover pattern appears in **454/999** controls.
- **Quire M:** **0/5** sheets met the coverage rule. Under the primary rule its "Reach mean out of 120" was **11**. Under the stricter rule only **1 of 945** arrangements scored higher, so the primary-rule figure alone overstates the failure. The study's conclusion still holds: the controls cannot separate sheet membership from volume, vocabulary and distance.

Caveat, from the hostile review (`08`): these tests look for literal or near-literal reuse. They weaken literal-reuse models. They count against an abstract role system only once roles are defined independently of the manuscript.

**Gregorian chant, psalmody and gallows-as-clefs.** Recommend retiring as unsupported:
- The gallows-as-clefs effect vanished after stratification by section, hand and language (**p = 0.127** ZL, **0.281** IT).
- Neume sequences fit the Voynich word grammar at the grille null (square notation **1.72**, St Gall **1.16**, vs. null **1.59**).
- In CAL4 TFR1, the chant control passed, but **17/43** non-target controls were Holm-significant, including the Rugg generator (**+61.90 pp**), CREMMA Latin (**+23.94 pp**) and abbreviated Latin (**+19.94 pp**). Verdict: **STOP / UNINTERPRETABLE**, with no Voynich result (`r306`).
- The PR #4 Gregorian review concludes **"probably not"**, and the independent hostile review agrees with that verdict. Use "unsupported", not "refuted", for the plain musical hypothesis H1: no test refutes it (`08`, C1).

**Exact label-to-text grounding.** LABEL-EXACT20 found **0/20** registered visual-target labels recurring in the query text, against **2/60** alternatives (**p = 1.0**).

**The Missing Fourth `d`-variant concentration (307 vs. median 363).** Do not carry this forward as the surviving positive signal. It is **weak and qualified**: its own record notes retrospective selection, that the swaps disturb immediate neighbours, and that `s` also shows a deficit. Local Placement §3 reports that "a control with matched movement also gives 307", alongside fragment-distance controls with medians **333** and **332**.

## 4. Immediate Freeze Rule

Freeze all new exploratory overlap and passage-network mining on **`f75v`, `f84r`, `f108` and Quire 20**. No new "Study 17+" on previously mined pages unless it passes the gate in §5 and Kim authorises it. The eight existing Senior holds stay in force.

## 5. Three-Part Gate for Any Future Study

1. **Fixed observable unit.** Define the unit, spacing and spelling rules before looking. No post-hoc space-shifting, no widening of spelling tolerance, and no elastic redefinition of what counts as a match.
2. **Held-out sheets, stratified.** Score on whole sheets not used to tune the design, stratified by hand, section and Currier A/B. Blinding must be procedural (definitions frozen and hashed before scoring), because the reserved sheets "had already appeared in earlier surveys" and analysts have seen almost every sheet (`08`, `09`). If too little independent material remains, say so before scoring rather than recycling mined sheets.
3. **A stopping rule that can close the question.** State in advance what counts as pass, fail and mixed, including split outcomes between test arms, and accept that a null result retires the hypothesis. Call it "closed for now", not "permanently closed", if the design may be underpowered (`08`).

The draft `VOY-FUT-01` design in `09` is not yet ready for pre-registration in its original form; the hostile review lists the gaps.

## 6. Two Highest-Value Next Directions (If Continuing)

1. **Abbreviated prose vs. message-free copying.** Run a direct head-to-head test between a simple local copying or message-free scribal process and meaningful abbreviated or variably spelled medieval prose. This is the unsplit core of H4: H4 survives partly because it covers both, and nothing so far separates them (`08`, disagreement 7).
2. **Physical and visual tests.** Use genuine physical or visual manuscript evidence, such as a transcription-blind photographic spacing audit on unselected lines (`09`, Rank 2), rather than more transcription-only overlap mining. "Wider spacing" is on hold, so this needs Kim's authorisation.

## 7. Status

Draft for Kim Svedberg's review. It does not modify Senior v9.3, `scientific_vote`, or any existing hold until Kim approves it. Every figure above is taken from the PR #4 review files (`README.md`, `01_RESEARCH_HISTORY.md`, `06_VOYNICH_EVIDENCE.md`, `08_HOSTILE_REVIEW.md`, `09_TESTABLE_PREDICTIONS.md`, `SOURCES.md`), except the file and commit counts, which were counted directly on GitHub. This memo covers the GitHub repository baseline (`Svedkim/Voynich-Research`) and leaves off-repo Dropbox studies outside its scope. No new corpus experiments were run.
