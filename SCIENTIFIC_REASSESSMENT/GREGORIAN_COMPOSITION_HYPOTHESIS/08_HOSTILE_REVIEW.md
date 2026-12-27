# 08 · Hostile Review: Independent Critique of the Gregorian Composition Drafts

**Stage 2 · Independent hostile critic (@Voynich Checker) · 24 December 2026**
**Commission:** `Svedkim/Voynich-Research` PR #4, `WORK_ORDERS/GREGORIAN_COMPOSITION_2026-12-24/GROKBOT_WORK_ORDER.md` @ `57df0cc7cbd4bf4d29c4b2b3e43fbd9a7c4a2993`
**Baseline checked:** `main` @ `5af8fb37c1744954600159088d35ea2cf756ec09` (Senior v9.3), read-only through the GitHub API. Local Notation Lab reports under `/workspace/voynich_notation/`, `/workspace/voynich_cal2/` and `/workspace/tfr1_review/verify/` were read, not modified.
**Scope:** Read-only critical audit. No new scans, corpus runs, calibrations or model fits. The 10 Stage 1 drafts were read and left unchanged. All eight holds and the closed status of Physical Boundary are untouched.
**Prior exposure:** The critic previously audited Senior v9.3, the CAL3/CAL4 notation programme and the CAR robustness question. The drafts' focal cases (Q20, M-1, f75v.47, f84r.22, f108, Missing Fourth) were therefore already familiar. This review is retrospective, like the drafts it audits.

Labels: **[Obs]** = checked against a primary record; **[Inf]** = the critic's inference; **[Open]** = unresolved.

---

## 0. Summary verdict

1. **The drafts' direction is right, but their reasoning is softer than their verdict.** "Probably not" is the correct answer to Kim's question. However, the drafts reach it mainly by listing failed Senior tests that were **not designed to test H3**. The stronger case against H3 comes from two sources the drafts under-use: H3's rules were built by looking at the manuscript, so it can accommodate whatever it finds; and the manuscript does not show the one chant feature that would be distinctive, a link from one unit's ending to the next unit's opening.
2. **The "probably not" is too harsh in one place.** The drafts call H1 "Refuted as sole account" (`03_HYPOTHESES.md`). No test refutes it. The evidence is absence of musical apparatus plus failed specificity, which leaves H1 **unsupported**, not refuted.
3. **The "probably not" is too soft in another place.** The drafts keep an "untested abstract-role window" open for H3 on the strength of the Missing Fourth 307-vs-363 lead. That lead is retrospective. Its own record says the exchanges "disturb immediate neighbours", and a later control reported in Local Placement gives 307 as well (see §4.3). Presenting it as "the one genuinely interesting unexplored signal" overstates it.
4. **The strongest rival is not plain *ars dictandi* prose.** It is **abbreviated, variably spelled natural-language prose** (or a layout-sensitive local scribal or message-free process). Plain formulary prose is strained by the scarcity of literal triples. Grey Mass already showed that frequency-matched identity splitting can push ordinary narratives down to about 15–30 repeated triples, and its ranges include Q20's 14. The drafts say this, but then still call the "combination" of seam predictability and triple scarcity the feature hardest for ordinary prose to explain. They also leave out that *The Forme of Cury* scores **75.88%** on the same facing-character test, higher than Q20's 71.88%.
5. **`09_TESTABLE_PREDICTIONS.md` is not yet a pre-registration.** It leaves the role definitions, the scored outcome and the decision rule for split outcomes unspecified. It sets a success bar (+0.02 nats/mask) that no existing result suggests is reachable. Its "permanently closed" clause would close the question on a null that an underpowered design could easily produce.

**Bottom line for Kim:** Nothing in these drafts turns the chant idea into evidence. The useful residue is a question about **local scribal and layout constraints versus any higher-level unit**, and that question needs a design that cannot be answered by the patterns that suggested it.

---

## 1. Attacking the strongest chant-transfer case (H3)

### 1.1 The strongest version the drafts offer

H3 says that a writer trained in chant composes fresh nonmusical entries by choosing from a stock of functional formulas (opening, extensible middle, medial pivot, close), adapting each to its neighbours (join mutation), and sometimes compensating at a distance (exception → restricted close). `04_NONMUSICAL_ADAPTATION.md` builds this as the A–G repertoire. `02_HISTORICAL_FOUNDATIONS.md` gives it historical roots in psalm-tone slots (R1), *differentia* selection (R2) and tract text-cues (R3).

### 1.2 Where it breaks

**A. The chant constraints that select formulas are exactly the ones removed.** [Inf]
In every chant case the drafts cite, formula choice is driven by something outside the melody:
- psalmody: the fixed verse text, its accent and the antiphon's opening;
- second-mode tracts: the fixed biblical text, prosody, punctuation and exegetical emphasis (Billett's review of Hornby);
- responsories: the liturgical cycle.

`02` §4 lists these as non-transferable. So the transferable remainder is "ordered slots with an extensible middle". That is a description of formulaic prose in general, not of chant. H3's distinctive content disappears at the first step of the transfer.

**B. The A–G repertoire was written with the Voynich in view, so its fit proves nothing.** [Inf]
`07_PURPOSE_AND_NECESSITY.md` honestly records that both passes knew the focal cases. The A–G rules then reproduce features already known from the manuscript:
- **Join mutation.** In `04` rule 3, an ending `-o` before `t-`/`k-` becomes `-ol`, and `t-` becomes `d-`. The manuscript has frequent `ol` forms and line-start `d`, and the join rule produces exactly the `qokal olchedy` / `qokalol chedy` spacing-and-attachment pattern of Studies 12–15. The rule is also written to allow a "reduced gap", which mirrors the disputed spaces.
- **Final `-y` / `-dy` choices** in the Study 05 grouping `qo / ke or kee / y or dy`.
- **Low literal repetition** through abstract roles.

A model assembled after seeing these patterns will fit them. That fit is accommodation, not prediction. The work order's H3 criterion says the proposal is weakened if "it can describe any sequence after the fact". The A–G system has not been shown to fail that criterion: its rejection rules (missing `A`/`G`, `F` before `D`, unmarked `-o`) are defined on invented tokens and have no stated mapping onto manuscript groups. Until roles are mapped by a rule fixed in advance, **every Voynich line can be parsed as some role sequence**.

**C. Emphatic departure (R4) is an escape hatch.** [Obs/Inf]
`02` itself marks R4 "Unfalsifiable without external ground truth: any anomaly can be labelled an 'emphatic departure'". A role system with a licensed exception class can absorb counterexamples. The drafts deserve credit for saying so, but they do not carry the consequence through: the same elasticity applies to role assignment in general.

**D. The one chant-specific signature is not shown, and the drafts' argument against it is mis-aimed.** [Inf]
`03` §3 proposes, as a chant-specific signature, a *differentia*-style link where the close of unit `N` predicts the opening of unit `N+1` **across a major structural boundary**. It then says the manuscript shows "the exact opposite" because facing-character predictability collapses across **line turns** (about 51%). But a line turn is a physical break, not a compositional boundary. A chant-style link could run from the end of one entry or paragraph to the start of the next, which may sit inside a line or across several. So the line-turn collapse does not test the *differentia* prediction. The drafts' conclusion may still be right, but this argument does not establish it. The fair statement is that **no test of ending-to-opening linkage across entry or paragraph boundaries has been run**, and the drafts' own Rank 4 design (`09` §1) is the right place for it.

**E. Historical transmission is absent, and the drafts say so.** [Obs]
No documented 14th–15th-century route carries chant compositional practice into nonmusical prose while bypassing *ars dictandi*. The drafts' ancestry judgement ("Very Weak / Unsupported") is sound.

### 1.3 Is the drafts' negative verdict too harsh, too soft, or glossing?

| Point | Assessment | Reason |
| --- | --- | --- |
| Overall "probably not" | **Correct** | Ancestry unsupported; mechanism not distinguishable from generic formula use or local processes. |
| H1 "Refuted as sole account" (`03` table) | **Too harsh (wording)** | No refutation exists. H1 is unsupported: no staff, one text stream, PLAN3-NOTATION found no qualifying match, and CAL4 was never applied to the Voynich (`r306` Untested). |
| Treating failed literal/1-edit prediction (Local Placement, IPR-1, M-1–f108) as weakening H3 | **Overstated as evidence against H3** | These tests look for string reuse or string prediction. An abstract-role H3 predicts low literal reuse, as the README's own counterargument says. The failures count against literal-reuse models, and against H3 only if roles are first defined independently. |
| "Untested abstract-role window" kept open via Missing Fourth 307 vs 363 | **Too soft** | Retrospective selection; neighbours disturbed by the swaps; later Local Placement control reproduces 307 with matched movement (§4.3). |
| Line-turn collapse used as evidence against *differentia* linkage | **Mis-aimed** | A line turn is not a compositional boundary (§1.2 D). |
| Confidence "Moderate-to-high" that chant ancestry is unsupported | **Acceptable** | Supported by the absence of any transmission route and by the non-specificity of every candidate feature. |

**Hidden bias check.** [Inf] The drafts lean anti-H3 in rhetoric ("fatal flaw", "Worse") but pro-H3 in architecture: they keep H3 alive at the abstract-role level and make the Missing Fourth lead the top future test. Neither lean changes the verdict, but the README should not present the failed literal-reuse tests as if they had tested role composition.

---

## 2. Strongest nonmusical rivals

Each rival is given **the same flexibility** the drafts grant H3: spelling and spacing tolerance, context-dependent forms, and learned local habits.

### 2.1 Rival 1 (strongest): abbreviated, variably spelled natural-language prose

- **What it accounts for without chant:**
  - Within-token slot order (Step 4B strict fit 77.17%): positional morphology and abbreviation conventions.
  - Line-edge constraints (initial `d` 1,051/1,088; final `m` over `r` 340/347): scribal line-initial and line-final conventions, common in medieval hands (for example enlarged or decorated initials and line-final flourishes). [Inf]
  - Graded spacing (URT-0 U3, 8.17×): scribal spacing variability.
  - Facing-character predictability: **not distinctive to Q20.** [Obs] In `GREY_MASS_INVESTIGATION_v9.0/panel/Comparisons.md` §3, the last→first character score is 75.88% for *The Forme of Cury*, 71.09% for *The Accomplisht Cook*, 65.76% for *Le Viandier*, 64.06% for *Emma* and 60.27% for Latin, against Q20's 71.88%.
- **Where it is strained:** literal triple and four scarcity (Q20 14/0 against cookery 785/369 and Latin 50/4). But the same Grey Mass file (§2) shows that frequency-matched identity splitting lowers narratives to medians of 15–30 repeated triples (*Sense and Sensibility* 15, *Moby-Dick* 17, *Emma* 30) and cookery to 32–62. It concludes: "The count 14 is inside several narrative ranges." The drafts report this, then still frame the combination as hardest for ordinary prose.
- **What is genuinely unusual in Q20** is the **whole-pair** order score of 54.94%, where every reference scores higher on whole pairs than on edges, and none of the 24 split medians falls as low (Grey Mass §3). That is a fact about weak whole-group order, not about chant.

### 2.2 Rival 2: *ars dictandi* and recipe formularies

Documented slot-based prose composition with explicit teaching on shortening, moving parts and variation (`Rationes dictandi`, c. 1135). It accounts for openings, middles and closes, and for reusable frames. It is strained by the same literal-repetition scarcity as Rival 1, and it shares that strain. It is **not** a separate explanation of the scarcity.

### 2.3 Rival 3: copying with local change, shared exemplars, local imitation

Accounts for the three focal lines on bifolio M-1 (f75v.47, f84r.15, f84r.22), the spacing ambiguity at the same sites, and local echoes on f108. It needs no compositional grammar. Its weakness is that it pushes the question back to whoever produced the exemplar.

### 2.4 Rival 4: message-free local generation (grille, self-citation, slot table)

Accounts for slot compliance, seam predictability, line-edge effects and low literal repetition without any message. The drafts note that in CAL4 TFR1 the Rugg grille control reached **+61.90**, far above the chant control's +4.27 pp [Obs, Notation Lab TFR1 review]. Every Senior test that needed a recoverable item or external referent failed or was inconclusive (LABEL-EXACT20 0/20 vs 2/60; Local Placement +0.00027 nats; IPR-1 1/76 vs 4/76). This rival stays live.

### 2.5 Rival 5: cipher or homophonic encoding

Can produce low literal phrase repetition and strict slot templates. The drafts' objection, that line boundaries constrain character choice, is fair, but a layout-sensitive encoding is not excluded.

**Critic's ranking.** [Inf] For explaining the manuscript's **measured** regularities, Rivals 1 and 4 together cover everything currently established, with Rival 3 explaining the local passage overlaps. H3 adds no regularity that these rivals do not already cover, and it adds unobservable roles.

---

## 3. Methodological and logical audit

### 3.1 Circular unit definitions

- **A–G roles** are defined by function (introduction, property, condition...), but no rule maps a manuscript group or component to a role. Any later "role" analysis would have to infer roles from the very sequences it then explains. [Inf]
- **`qo / ke|kee / y|dy`** (Study 05) is a descriptive split of forms chosen because they share a context. The drafts correctly note that four written combinations cannot establish two independent choices. [Obs]
- **Disputed spaces.** `05_TOKEN_ARCHITECTURE.md` §2 states Kim's objection correctly and proposes non-circular criteria. Good. But `09` Rank 1 allows "spacing changes alone" as a transcription regime, with join/split rules "frozen from training". If the training-fold join rules were themselves derived from passage matches, the circularity returns one level up. The design must say where the join rules come from. [Inf]

### 3.2 Elastic spacing, spelling and boundary tolerance

- Study 11: one added division at f75v.41 joins the 198-start network to the 43, and it was one of two such divisions among 2,435 tested [Obs]. Any account that may move spaces gains links.
- Study 12: long character matches often start or end inside groups (39/40 photographed internal endpoints narrower than a nearby division) [Obs]. Matches that ignore group boundaries are a different unit from groups.
- The drafts mostly flag these. The gap is `09`, where the four regimes are compared "side-by-side" without saying which one is primary if they disagree (see §5.2).

### 3.3 Reused evidence counted twice

- `06` flags f84r.22, f75v.44–47, f108 and Catalogue ID 10631 = IPR edge 901 as reused. Good.
- **Not flagged:** the 71.88% facing-character figure appears in README, `01`, `03`, `05`, `06` and `07`, and the 14/0 triple count likewise. They are one Grey Mass result each, repeatedly cited. That is acceptable as citation, but the README's list of "every strong, repeatable signal" presents related seam and edge facts side by side as if they were separate confirmations. The seam score, the four-state shared-condition score (71.66%) and the line-turn collapse are **all descriptions of the same within-line seam relation**. [Inf]
- The four transcriptions are one manuscript. `06` row 8 says so. [Obs]

### 3.4 Post-hoc adaptability

Covered in §1.2 B–C. In addition, `04`'s distance-compensation rule (`E` → `gam`) is invented, and `04` §5 then treats the absence of such a rule in Local Placement as evidence against H3. An invented rule cannot be both the model's prediction and the test it failed, unless the rule was fixed before the evidence was seen. Here the evidence (Local Placement) predates the rule. [Inf]

### 3.5 Leaps from mechanism (H3) to ancestry (H4)

The drafts mostly keep mechanism and ancestry separate, as the work order requires. Two slips:
- README "Confidence" groups "H1, and the ancestry part of H2/H3" against "H4 / ordinary formularies / scribal conventions". H4 is an ancestry claim (convergence), not a mechanism. A reader could take "H4 strongest" to mean a specific mechanism has been identified. [Inf]
- `03` lists H4 as "Strongest surviving umbrella". An umbrella that contains both meaningful abbreviated prose and message-free generation explains the data only because it contains both. It should be described as **not yet discriminated**, not as supported. [Inf]

---

## 4. Specific evidence checks against the repository

### 4.1 Figures that check out [Obs]

| Draft claim | Primary record | Status |
| --- | --- | --- |
| Q20 14 repeated triples, 0 fours; *Forme of Cury* 785/369; Caesar 50/4; Finnish 227/121; 71.88% vs 54.94% on 4,901 exchanges | Grey Mass `Comparisons.md` | Matches |
| Four-state shared condition 71.66%; line turns about 51% | Boundary & Interior `README.md` (51.07% across line turns; Q20 alone 50.08%) | Matches |
| Local Placement +0.00027 nats, CI −0.01240 to +0.00820, 8/16 sheets; 1,051/1,088; 340/347 | `Voynich_Local_Placement_Decision.md` | Matches |
| Equal-sheet mean −0.00552 | `SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/reviews/Scientific.md` | Matches (locator issue, §6) |
| IPR-1 1/76 vs 4/76; medians 6,874 vs 4,268; INCONCLUSIVE | `PASSAGE_IPR_1/README.md` | Matches |
| M-1–f108 454/999 | `PASSAGE_M1_F108/README.md` | Matches |
| 18 doubled `qokeedy`, 17 distinct following groups | `Voynich_M1_Decision_16.md` | Matches |
| Study 05: 169,087 candidate sets, 31,830 positions, 4 set+context combinations, neither diagonal passes | `PASSAGE_NETWORKS_05/README.md` | Matches |
| Study 15: standard 5/5 and 17/19; all 27 settings 3/5 and 11/19 | `PASSAGE_NETWORKS_15/README.md` | Matches |
| 325/19,503; 138/59 split at f84v.14; 839/1,196; 341 routes vs median 330 | Studies 01, 02, 04, 11 | Matches |
| Missing Fourth 307 vs median 363, all 999 draws; excluding f108 290 vs 342 | `Voynich_Missing_Fourth_Decision.md` | Matches |
| Crosswalk `r89`, `r304`–`r307`, `r368`, `r371`, `r377`–`r379` | `reconcile/Crosswalk.json` | Matches |
| CAL2 0.645 vs 0.482 (n = 471); CAL3-A +0.0427 [0.0271, 0.0589] (n = 914); CAL4 17/43, Rugg +61.90, CREMMA +23.94, abbreviated Latin +19.94 | Local CAL2/CAL3/TFR1 records | Matches |
| Notation Lab `p/f` 17.0 layout-only; stratified null 0.127 ZL, 0.281 IT; neumes 1.72 / 1.16 vs null 1.59, bar 3.19 | `/workspace/voynich_notation/REPORT*.md` | Matches |
| Saulnier quotations on oral tradition and "intelligent reading" | `_sources/saulnier.txt` | Matches |
| Steiner on varying lesson length and constant responsories | `_sources/steiner.txt` | Matches |

### 4.2 Quire M "rank was 11/120" (README, `06` row 11)

[Obs] `PASSAGE_QUIRE_M/README.md` gives, for the primary within-line rule, "Reach mean out of 120 | 11". Under the stricter rule it reports that "only one" of 945 arrangements scores higher, and that the strict rate "is reached by two of 120". So 11/120 is a **primary-rule** figure, and the stricter rule is much more favourable to the recorded pairing. Reporting only 11/120 as a failure understates the recorded pairing's standing. The study's own conclusion still holds: the controls cannot separate sheet membership from volume, vocabulary and distance, and 0/5 sheets met coverage. **Correction:** state the rule attached to 11/120 and mention the stricter-rule result.

### 4.3 Missing Fourth lead: later controls omitted

[Obs] `Voynich_Local_Placement_Decision.md` §3 reports on the same 307 sets:
- fresh page shuffles: median 362;
- matching exact distance from fragment start or end: medians 333 and 332;
- "Matching both adjacent forms after d removal produces 307 but changes only 12 slots at the median. A control with matched movement also gives 307."
- "Roughly 41 of the 55 missing sets involve at least one d insertion away from final y."

The Missing Fourth decision itself says: "The exchanges disturb immediate neighbours. Other characters such as s also show a deficit in a separate exploratory check... Selection was retrospective throughout."

The drafts present 307 vs 363 as the surviving positive lead and the top future test, without these qualifications. The direction survives some controls (333, 332), but a control that matches movement and adjacent forms gives 307. **The lead is weaker than the drafts say.** [Inf]

### 4.4 Study 04 split result omitted

[Obs] `PASSAGE_NETWORKS_04/README.md`: the 341 gradual routes are near the control median of 330, **but** "A large split that separates the two character classes perfectly is much harder to reproduce." Both thresholds and the split together occurred in 0 of 9,999 variable-length and 3 of 9,999 fixed-length reconstructions. `06` row 8 cites only the gradual-route match and concludes "Predicted by local adjacent-pair structure alone." That is selective. The `ch`/`sh` group-three split is a real, not-yet-explained structure, though it says nothing about chant.

### 4.5 Facing-character scores of the comparators omitted

[Obs] See §2.1. Q20's 71.88% is below *The Forme of Cury*'s 75.88%. The drafts never say this, and `07` §4 claims ordinary formulary B shows "no hard collapse of local transition structure at arbitrary physical line breaks" without citing any measurement of line-turn behaviour in the comparators.

### 4.6 f75v.47 pixel values

[Obs] `06` row 10 writes "`f75v.47` (`ol shedy`/`olshedy`, 29 & 9 px)". The work order asks to check both `ol shedy` and `olshedy` at f75v.47 with "the reported 29 and 9 pixel intervals". `Voynich_M1_Decision_16.md` gives internal openings of 29, 36 and 28 px on f75v.47 and 9, 20 and 20 px on f84r.22, and says the 9 px value is sensitive to an overlying stroke. The draft attaches both values to f75v.47 without saying which gap each measures. **Correction:** state the source and the gap for each value.

### 4.7 Minor locator issue

`06` row 13 cites `PASSAGE_LOCAL_PLACEMENT/README.md, reviews/Scientific.md`. There is no `reviews/` folder under `PASSAGE_LOCAL_PLACEMENT/` (404). The −0.00552 figure is in `SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/reviews/Scientific.md`.

---

## 5. Audit of `07_PURPOSE_AND_NECESSITY.md` and `09_TESTABLE_PREDICTIONS.md`

### 5.1 Two Medieval Inventors (`07`)

1. **The comparison is loaded.** [Inf] Inventor A is given the A–G role system, whose lexical keys (`kem`, `sor`, `nav`) and join rules the leads invented. Inventor B is given ordinary abbreviated Latin, rubricated pointers and tables. A is then faulted for needing lexical keys for unfamiliar items. Any invented compact code would have that problem. The exercise shows that **this particular invented A** loses to B, not that a chant-trained writer would design A.
2. **False dichotomy in the goals.** The setup assumes a reference book meant to be read by others and extended later. `07` §3 row 5 admits that mnemonic omission is rational only for "secrecy or private shorthand". If the writer's goal was private notes, B's advantage in portability and reader training matters less. The drafts should state that the verdict depends on the assumed goal.
3. **A chant-trained writer can choose B's solution.** Nothing stops Inventor A from writing ordinary abbreviated prose. The interesting question is whether chant training changes the **choice**, not whether a chant-style design beats prose. `07` does not separate these.
4. **Invented quantities.** "1/10th the complexity" (margin `Nota` vs `E → gam`) and "Small symbol set (~15–20 shapes)" are not measurements. The second echoes Petersen's "~15–20 core shapes". `07` says it avoids inventing medieval speed, but these figures are invented costs.
5. **Unsupported comparator claims.** §4 says ordinary formulary B produces "no hard collapse of local transition structure at arbitrary physical line breaks". No comparator measurement is cited. The claim that B produces "standard abbreviation marks" as a visible trace is fine, but the line-break claim needs a source or should be removed.
6. **Material mismatch.** `07` gives both inventors "vellum/ink", while `SOURCES.md` describes Penn LJS 419 as 100 **paper** leaves. Minor, but B's model manuscript is on paper.
7. **What survives.** [Inf] The feature-removal table is the strongest part of `07`. It correctly classifies slot frames and extensible middles as shared with nonmusical practice, and join mutation as not task-necessary. That supports "no ancestry value" even if the A-vs-B contest is loaded.

### 5.2 Future design `VOY-FUT-01` (`09`)

1. **Roles are undefined.** Arm 1 predicts from "a pre-specified opening/medial role class (defined strictly on the training fold...)". It never says what observable feature makes a group an "opening" or "medial" role. If roles are inferred from frequent line-initial or positional forms, the role model collapses into the line-position baseline. **Fix:** give an explicit, mechanical role definition (for example by position class or by a component inventory fixed on training sheets), and show it is not identical to the baseline's position features.
2. **The scored outcome is not fixed.** "e.g., predicting line-end closure class or distant character-class presence" leaves the outcome open. Also, line-end closure is strongly tied to line position (final `m` over `r` 340/347), so a position baseline will be hard to beat, and success or failure may reflect position rather than roles.
3. **Four transcription regimes with no primary.** The mandatory failure gate says that beating the baseline "only under one flexible spacing/spelling regime" is a formal fail. But the success condition requires the result "across all four transcriptions". The two rules differ, and neither says what happens if exact readings pass but one transcription fails. **Fix:** name one primary regime and treat the others as sensitivity checks.
4. **Unreachable or arbitrary success bar.** "+0.02 nats/mask" is not justified. The exploratory visible-endings gain in Local Placement was +0.00897 nats (CI 0.00450 to 0.01274) [Obs, `Voynich_Local_Placement_Decision.md` §2], below 0.02. A real but modest role effect could therefore fail the bar. **Fix:** justify the threshold with a power or minimum-detectable-effect calculation on the held-out size, or use "CI above zero plus a pre-set minimum".
5. **Split outcomes are undecided.** The "toward" rule needs Arm 1 **and** Arm 2; the "away" rule needs Arm 1 null **and** Arm 2 vanishing. If Arm 1 passes and Arm 2 fails, or the reverse, no outcome is defined. Two arms also raise a multiple-comparison issue; no correction is stated.
6. **"Permanently closed" is too strong.** A null result from a design that may lack untouched Currier B sheets (the draft's own sufficiency limit) or that sets a high bar cannot justify permanent closure. Also, the holds mean this design needs Kim's authorisation; the draft should say so.
7. **Held-out contamination.** The draft puts the M-1 / f108 / f84r / f75v cluster in development, which is good. But "untouched" is hard to guarantee: Local Placement records that the reserved sheets "had already appeared in earlier surveys", and the Missing Fourth census covered the whole manuscript. Analysts have seen almost every sheet. Blinding must be procedural (frozen definitions hashed before scoring), not based on sheets being unseen.
8. **Arm 2 repeats a known weakness.** Arm 2 reruns the within-page, within-hand intact-group swaps. Local Placement reports that a control with matched movement gives 307 (§4.3). If Arm 2 keeps the same swap design, it can reproduce a neighbour effect. **Fix:** add a control that preserves immediate neighbours or matches movement, and report with and without f108, as the Missing Fourth decision asks.
9. **Confounds.** Currier A/B and hand stratification are specified. Section (herbal, balneological, astronomical, recipes) and line position are not explicitly listed for Arm 2, although the "away" clause mentions line-start `d`. Add them.
10. **Transcription artefacts.** Eligibility requires lines readable "in all four transcriptions (ZL joined, ZL split, IT, RF)". This selects cleaner lines and may bias toward regular spacing. Report how many lines are excluded.
11. **Message-free and nonmusical processes can pass.** A local copying or self-citation process that repeats forms within a page would produce concentration (Arm 2). A positional or line-edge regularity could produce a small distant-prediction gain if roles are defined positionally (Arm 1). The draft says a pass supports "mechanism only", which is right, but it should add that **a pass would not separate a role system from local copying or positional habits** unless the baseline includes those.
12. **Rank 4 (*differentia* test)** is the only proposed comparison aimed at a chant-specific feature. It is ranked last. If the aim is to decide H3's ancestry rather than generic formula use, Rank 4 deserves more weight, with paragraph or entry boundaries defined in advance rather than line turns.
13. **Rank 2 (spacing audit)** is reasonable, but "wider spacing" is on hold. The draft should state that Rank 2 needs Kim's authorisation before any execution.

---

## 6. Factual corrections needed before Stage 3

| # | File | Current text | Correction |
| --- | --- | --- | --- |
| C1 | `03_HYPOTHESES.md` H1 row | "Unsupported / Refuted as sole account" | "Unsupported". No test refutes H1; CAL4 never scored the Voynich (`r306`). |
| C2 | README and `06_VOYNICH_EVIDENCE.md` row 11 | Quire M "rank was 11/120 opposite-half assignments" | Say 11/120 is the primary-rule "Reach mean out of 120"; add that under the stricter rule only one of 945 arrangements scored higher. Keep the study's conclusion that controls cannot separate sheet membership from volume, vocabulary and distance. |
| C3 | README, `03`, `06` row 12, `09` | Missing Fourth 307 vs 363 presented as the surviving positive lead | Add: retrospective selection; swaps disturb immediate neighbours; `s` shows a deficit too; Local Placement §3 reports medians 333/332 for fragment-distance controls and 307 for a matched-movement control. Describe it as a weak, qualified lead. |
| C4 | `06_VOYNICH_EVIDENCE.md` row 8 | "gradual-route count (341) equals adjacent-pair controls (330)"; "Predicted by local adjacent-pair structure alone" | Add Study 04's result that the clean `ch`/`sh` group-three split is much harder to reproduce (0/9,999 variable-length, 3/9,999 fixed-length for thresholds plus split). |
| C5 | README, `03_HYPOTHESES.md`, `06` row 6, `07` §4 | 71.88% facing-character score presented as a strong or distinctive Voynich signal | Add that *The Forme of Cury* scores 75.88% and *The Accomplisht Cook* 71.09% on the same test (Grey Mass §3). What is unusual is Q20's whole-pair score of 54.94%. |
| C6 | README answer 3; `03` Rival R-A | Triple scarcity plus seam predictability as hardest for ordinary prose | Note Grey Mass §2: frequency-matched splitting puts 14 inside several narrative ranges (medians 15–30). Splitting is not a historical spelling model, but the scarcity alone does not exclude variably spelled prose. |
| C7 | `06_VOYNICH_EVIDENCE.md` row 10 | "`f75v.47` (`ol shedy`/`olshedy`, 29 & 9 px)" | Give the source and gap for each value; Study 16 reports 29, 36, 28 px on f75v.47 and 9, 20, 20 px on f84r.22. |
| C8 | `06_VOYNICH_EVIDENCE.md` row 13 | `PASSAGE_LOCAL_PLACEMENT/README.md, reviews/Scientific.md` | Use `SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/reviews/Scientific.md` for −0.00552. |
| C9 | `03_HYPOTHESES.md` §3 | Line-turn collapse is "the exact opposite" of *differentia* linkage | Say that line turns are physical breaks, not compositional boundaries, and that ending-to-opening linkage across entries or paragraphs has not been tested. |
| C10 | `07_PURPOSE_AND_NECESSITY.md` | "vellum/ink"; "1/10th the complexity"; B shows "no hard collapse ... at arbitrary physical line breaks" | Note LJS 419 is paper; mark the "1/10th" as illustrative; cite or remove the line-break claim. |
| C11 | `09_TESTABLE_PREDICTIONS.md` | Success bar +0.02 nats/mask; "permanently closed" | Justify or replace the bar; soften "permanently closed"; define split outcomes between the two arms. |

---

## 7. Unresolved disagreements with the Stage 1 leads

These are preserved for `README.md` and should not be smoothed away.

1. **Weight of the failed literal-reuse tests against H3.** Leads: Local Placement, IPR-1 and M-1–f108 weaken H3. Critic: they weaken literal-reuse models; they bear on H3 only after roles are defined independently of the manuscript patterns.
2. **Status of the Missing Fourth 307-vs-363 lead.** Leads: "the one genuinely interesting unexplored signal" and the top future test. Critic: a weak, qualified, retrospective lead; later controls in Local Placement §3 include one that gives 307.
3. **H1's status.** Leads (`03`): "Refuted as sole account". Critic: unsupported, not refuted.
4. **Hardest feature for ordinary prose.** Leads (README answer 3): the combination of 71.88% seam predictability and 14/0 triple scarcity. Critic: the seam score is not distinctive (Cury 75.88%), and splitting brings narrative triple counts into Q20's range; the unusual figure is the 54.94% whole-pair score.
5. **Line-turn collapse as evidence against chant-style linkage.** Leads (`03` §3): "the exact opposite" happens. Critic: line turns are not compositional boundaries; the linkage has not been tested.
6. **Readiness of `VOY-FUT-01`.** Leads: a full pre-registered specification. Critic: not yet pre-registerable; roles, outcome, primary regime, threshold justification and split outcomes are missing (§5.2).
7. **H4 as "strongest surviving umbrella".** Leads (`03`): strongest. Critic: it survives because it includes both meaningful prose and message-free generation, which remain undiscriminated.

**Possible lead responses (not received).** The leads have not replied to this review. Under the work order, their responses should be recorded beside these disagreements if they are given.

---

## 8. Limitations of this review

- Read-only. No result was recomputed; figures were checked against written repository records and local Notation Lab reports.
- Native CSV files inside split evidence ZIPs and illustrated PDFs were not unpacked, the same limit the drafts record.
- Paywalled historical works (Hornby 2009 book, Treitler 1975, Old Hispanic monographs) were not read by the critic; comments on chant history rely on the drafts' cited accessible sources and the two local source texts.
- TST-0 remains unlocated, as the drafts report.
- The critic had prior exposure to the focal cases and to earlier Senior, CAL and CAR audits.

---

## 9. Direct answer

The chant-transfer idea does not survive as an explanation of the Voynich. Its transferable part is ordinary formulaic composition, which nonmusical medieval practice already taught, and its distinctive part depends on a fixed text, pitch and occasion that a nonmusical book would not have. The drafts reach the right verdict, "probably not", but they lean on tests that did not target role composition, overstate one retrospective lead, and understate how well variably spelled prose and local processes already fit the measurements. What remains worth testing is whether any unit above the within-line seam exists at all, judged by rules and outcomes fixed before looking, with neighbour-preserving controls and explicit Currier, hand, section and line-position stratification.
