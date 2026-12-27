# 05 · Token Architecture: Scales, Disputed Spaces, and `X = R(P, S, B, A)`

**Pass attribution:** Pass A (Historical Lead) & Pass B (Senior Evidence Lead).  
**Epistemic rule:** No meanings are assigned to manuscript characters. Structural scales below separate **Observation** (what is measured in Senior v9.3) from **Inference** and **Open question**.

---

## 1. Six Scales of Structure (Stroke → Page Unit)

| Scale | What It Is | Observed Voynich Evidence (Senior v9.3) | Job Under H2/H3 vs. Simpler Rivals |
| --- | --- | --- | --- |
| **1. Stroke** | Pen trajectory, ligature join, crossbar height, gap width in pixels. | Bouchard 146 crossbar height replicated on Yale TIFFs (`p = .00005`); Study 13 `olchedy` gaps **18–27 px** (recorded division) vs. **4–9 px** (join). | Graphic execution, ink flow, nib lift, available-space compression. |
| **2. Transcribed character** | EVA / ZL / IT / RF / ZL_split glyph tokens. | Strong facing-character order signal across spaces (**71.88%** in Q20); initial `d` at line starts (**1,051/1,088**); final `m` over `r` at line ends (**340/347**). | Minimal symbol inventory; carries boundary/seam transitions and possible modifiers. |
| **3. Recurring component** | Sub-token clusters (e.g., `qo-`, `-ke-/-kee-`, `-dy/-y`, `ch-/sh-`). | Step 4B 12-slot template fits **77.17%** of tokens (vs. 19.57% shuffled); three-layer grammar fits **96.91%** (vs. 87.07%); URT-0 U2 localized BPE merges at 32–64 descriptively but **failed** practical depth. | Either morphological/abbreviational chunks, phonetic/syllabic pieces, or sub-formulaic role modifiers. |
| **4. Space-delimited group** | Transcribed "words" separated by spaces. | URT-0 U3: uncertain spaces crossed **8.17×** more often than certain spaces (**21.41%** vs. **2.62%**); Study 14: 93,706 of 1,194,223 pairs (≥7 chars) differ in recorded divisions. | **Unverified unit boundary.** Some spaces are clear editorial/scribal divisions; others are ambiguous intervals (e.g., `qol,keey` at f75v.44, 18 px). |
| **5. Longer formula / multi-group run** | 3–6 group sequences (e.g., `shedy qokedy qokeedy`). | Extremely scarce literally in Q20 (**14** repeated triples, **0** fours in 10,093 tokens vs. 785/369 in *Forme of Cury*); Study 12's 92 long pairs fall inside control range (63–116, median 87.5); Crosswalk `r89` found conservative normalization did not recover robust 4–6 token formulas. | **The missing rung for H3.** Without a reliable unit here, formulaic composition remains unproved. |
| **6. Page / layout unit** | Line, paragraph, star-marked item, ring, plant label, folio/bifolio. | Facing-character order collapses at line turns (~51%); paragraph-start `p/f` gallows ratio (17.0) is layout-only (Notation Lab `REPORT_2`: stratified "clef" effect null, `p = 0.127` ZL); plant labels fail exact body recurrence (LABEL-EXACT20: **0/20** vs. **2/60**). | Strongest indisputable organizer of the manuscript: lines and paragraphs visibly govern edge behaviour. |

### Separating Six Confounded Causes
Any observed string difference between two Voynich passages (such as `qokal olchedy` vs. `qokalol chedy` vs. `qokal ol shedy`) mixes up to six distinct processes:
1. **Content choice** (different underlying fact/meaning, if semantic);
2. **Position** (line-start, line-end, paragraph-start, next to drawing);
3. **Joining / boundary mutation** (seam adaptation between adjacent groups);
4. **Optional elaboration** (extensible interior or stylistic variant);
5. **Copying & transcription** (exemplar drift, scribal slip, or modern transcriber spacing call);
6. **Visual fit** (compressing or splitting a group to fit before a stem or margin, as at f27r.3).

*Inference:* Because Senior v9.3 has **no independent ground truth** for #1 (content choice), any analysis that adjusts #3/#5 (allowing edits or moving spaces) to maximize string matches risks inventing structure out of #5 and #6.

---

## 2. How to Settle a Disputed Space Without Circularity

**Kim's fundamental objection:** If you notice that inserting a space into `olshedy` makes line A match line B (`ol shedy`), you **cannot** use that match as evidence that the space belongs there. Doing so supplies the system through the matching rule.

**Non-circular criteria required to settle a disputed space (e.g., `qol,keey` at f75v.44, 18 px):**
1. **Transcription-blind photographic measurement on unselected lines:** Measure *every* inter-glyph gap on the same line and folio using fixed, automated ink-projection geometry (independent of EVA transcription), then locate the disputed gap against that line's empirical distribution of clear intra-glyph vs. inter-group intervals.
2. **Local orthographic legality (trained on *other* folios):** Check whether the left and right edges created by splitting vs. joining obey the manuscript's out-of-sample character-edge and line-boundary laws (e.g., does splitting produce an illegal final or initial character on held-out sheets?).
3. **Cross-scriber / paleographic ductus:** Check pen-lift cues, baseline shifts, and stroke-entry angles on raw Yale TIFFs (not cropped around a pre-selected match).
4. **Independent downstream prediction:** Only if the split/join decision — made *before* looking at distant passages — improves out-of-sample prediction on a held-out feature (e.g., line-end closure or next-line behaviour) does it earn functional status.

*Observation:* At f75v.44 (`qol|keey`, 18 px), Study 13 honestly left the gap **unresolved**. That is the right standard.

---

## 3. Three Recovery Regimes Compared

| Regime | What the Writer Encodes | What a Trained Reader Recovers | What Survives Without External Anchor | Compatibility with Senior v9.3 |
| --- | --- | --- | --- | --- |
| **A. Full recovery** (self-contained prose, cipher, or explicit lookup notation) | Complete factual propositions recoverable from text alone (given language/key). | Exact unfamiliar facts, quantities, and procedures. | Full message once language/key is known. | **Strained** by extreme triple scarcity (14 vs. 785 in cookery), 0/20 plant-label recurrence, and failure of masked prediction (+0.00027 nats), unless heavily obscured by homophonic/abbreviational splitting. |
| **B. Trained-user reminder** (mnemonic notation, adiastematic neumes, shorthand notes) | Compact structural cues + partial selectors pointing to memorized oral/procedural knowledge or drawings. | Prompts an already-known procedure or recalls a class; **cannot** uniquely reconstruct an unfamiliar fact without the external anchor. | Structural roles, boundary rhythm, and relative contrasts — **not** unique factual content. | **Compatible** with local structure, low literal phrase reuse, and St. Gallen 388's fixed-cue/shifting-realization precedent — **but** hard to distinguish empirically from Regime C without an external anchor test. |
| **C. Message-free constrained pattern** (Cardan grille, self-citation, slot generator) | No factual proposition; only local graphic/positional production rules. | Nothing semantic (any "reading" is pareidolia). | Exact local statistics (12-slot grammar, seam predictability, line-edge constraints, low literal triples). | **Highly compatible** with every failed Senior predictive test (Local Placement, IPR-1, M-1–f108, LABEL-EXACT20, CAL4 Rugg +61.90). |

---

## 4. Formal Analysis of `X = R(P, S, B, A)`

The earlier shorthand models the visible written form `X` as a rendering function `R` of four inputs:
- **`P`** — Possible persistent underlying material (content item, plant, concept, or musical/structural cue; **may be absent, `P = ∅`**);
- **`S`** — Positional state (within-token slot, position in line/paragraph, preceding seam state);
- **`B`** — Boundaries (certain vs. uncertain space, line turn, drawing interruption, page edge);
- **`A`** — Available repertoire (scribe/hand habit, section vocabulary, Currier A/B dialect, local echoes).

### Observable Inputs vs. Hidden Assumptions
- **Directly observable:** `X` (ink/transcription), `S` (line/paragraph coordinates), `B` (physical breaks, drawings, measured pixel gaps), and empirical proxies for `A` (hand, quire, section vocabulary).
- **Hidden / unverified:** `P` (persistent underlying item) and `R` (whether `R` is injective/invertible or many-to-one). Crosswalk `r378` explicitly records the status of `P`: *"Form predicts location. The same underlying item changing spelling remains unproved. No independently identified persistent item."*

### Collisions and the `P = ∅` Degeneracy
1. **Collision (`P₁ ≠ P₂` yielding the same `X`):** If `R(P₁, S₁, B₁, A) = R(P₂, S₂, B₂, A) = X`, two different instructions produce the exact same visible string. Only an **external cue** (a drawing pointer, a rubricated rubric/heading, a known oral lesson, or an arithmetic checksum like mensural perfection) can resolve the collision. Without an external cue, the page is **lossy**.
2. **The `P = ∅` degeneracy:** If `P` is absent entirely, `X = R(∅, S, B, A)` still produces strong positional order (`S`), line-turn collapse (`B`), and hand/section vocabulary clustering (`A`) — i.e., **almost every positive statistical signal currently established in Senior v9.3**. Therefore, proving `P ≠ ∅` requires showing structured variation in `X` *after* controlling for `S`, `B`, and `A`, or showing `X` covarying with an independent external observable (which LABEL-EXACT20 tested and failed at 0/20).
