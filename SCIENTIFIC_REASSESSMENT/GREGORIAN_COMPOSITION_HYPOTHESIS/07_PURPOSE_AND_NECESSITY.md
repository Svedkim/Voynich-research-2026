# 07 · Purpose, Necessity, and the Two Medieval Inventors

**Pass attribution:** Pass A (Historical Lead) & Pass B (Senior Evidence Lead).  
**Honest exposure record:** Both passes were conducted *after* full familiarity with the Senior v9.3 focal manuscript cases (Q20, f75v.47, f84r.22, f108, LJS 419, *Rationes dictandi*). Accordingly, the Two Medieval Inventors exercise below is explicitly labelled a **retrospective thought experiment**, not a blind pre-exposure derivation.

---

## 1. User, Purpose, Costs, and What Replaces Chant's Words & Occasion

In real Gregorian chant, **two external structures do almost all the semantic heavy lifting**: (1) the fixed Latin biblical/liturgical text, and (2) the liturgical calendar/occasion. Remove them, and a nonmusical writer must replace them with one of five external anchors:

| Proposed External Anchor | Who Possesses It? | How the Page Points to It | What an Unfamiliar Reader Loses | Voynich Evidence Check |
| --- | --- | --- | --- | --- |
| **1. The Drawing** (plant, star wheel, bath diagram) | Anyone holding the codex | Spatial proximity, text wrapping around stems (as in LJS 419), label lines | Fails whenever drawings are stylized/unidentifiable or absent (Quire 20 star pages) | **Weakened:** LABEL-EXACT20 got **0/20** target label recurrences vs. **2/60** alternatives (`p = 1.0`). |
| **2. Known Procedure** (standard apothecary/astrological workflow) | Trained guild/monastic practitioner | Slot order (Frame 1 vs. Frame 2) and fixed closing markers | Cannot recover *which* ingredient, dosage, or plant unless explicitly named | **Undecided:** Works for *reminders*, fails for recording genuinely unfamiliar entries. |
| **3. Oral Lesson / Master's Teaching** | Direct pupil of the author | Compact mnemonic cues (like St. Gallen 388's fixed tonary letters with shifting realization) | **Everything factual** dies with the oral lineage | **Unfalsifiable** from the manuscript alone; explains opacity but cannot distinguish from message-free text. |
| **4. Shared Exemplar** | Scriptorium copying from a master book | Direct visual layout, page/quire correspondence | Loses the exemplar's original key/gloss | Compatible with local bifolio echoes (M-1), but begs the question of how the exemplar was written. |
| **5. Sequence of Observations** (ordered calendar/list) | Observer following a fixed seasonal/astronomical cycle | Ring order, star-paragraph sequence | Fails if entry order is arbitrary or non-cyclical | **Weakened:** Zodiac cycling tested **null** (Notation Lab `REPORT_2`). |

---

## 2. Bro's Bonus Round · Two Medieval Inventors (A vs. B)

**Shared setup:** Two equally capable early-15th-century northern European or northern Italian writers share the same job (compile an illustrated botanical + astronomical reference book that can accept unfamiliar entries later), language (Latin + vernacular), scribal education, writing material and ink (the model herbal for B, Penn LJS 419, is on **paper**, per its catalogue record in [`SOURCES.md`](SOURCES.md)), time, page space, and reader-training budget.
- **Inventor A** has practical monastic chant training (psalmody, tracts, tonaries) and may borrow from it. *(Prior chant training is charged separately from the cost of adapting/teaching it to a nonmusical reader.)*
- **Inventor B** has **no musical training** and chooses the strongest ordinary medieval solution: standard Latin/vernacular prose formulas (*ars dictandi* / *receptaria* style, as in Penn LJS 419), standard medieval Latin abbreviations (suspension/contraction), small tables, and rubricated pointers to drawings.

### Task Test (Crowded Page vs. Ample Space)
Both must record: (1) two botanical facts (*hot/dry root, good for damp chest*), (2) a changed condition (*harvested in full bloom*), (3) an exception (*toxic if boiled*), and (4) an **unfamiliar combination** added later (*newly observed foreign herb with cold sap used as a poultice*).

- **Inventor A's design (Chant-inspired modular role-frame):** Uses the A–G functional-role repertoire from `04_NONMUSICAL_ADAPTATION.md` with join mutations, extensible `B/F` slots, and distance compensation (`E → gam`). On a **crowded page**, A compresses joins and relies on shorter variant formulas; on an **ample page**, A expands `B/F` slots. *Error detection:* Reader catches broken frame order or missing `E` before `gam`. *Fatal bottleneck:* To record the **unfamiliar foreign herb**, A **cannot** rely on shared oral memory — A is forced to invent or borrow explicit lexical words/abbreviations anyway!
- **Inventor B's design (Ordinary medieval formulary + abbreviation + pointers):** Uses standard 15th-century northern Italian herbal layout (directly attested in **Penn LJS 419**): short abbreviated Latin/Italian slot-prose wrapped around the plant (*"R. calid. et sicc. c. pect. humid.; collig. in flor.; cav. ne coq."*), with a rubricated letter/dot linking text to root/leaf. On a **crowded page**, B tightens standard Latin suspensions/contractions (which every literate clerk already reads); on an **ample page**, B writes words out more fully. *Error detection:* Ordinary Latin grammar and medical sense catch garbled words immediately. *Unfamiliar combination:* Handled effortlessly in standard abbreviated prose.

### Side-by-Side Comparison Table

| Criterion | Inventor A (Chant-Adapted Craft) | Inventor B (Ordinary Medieval Formulary + Abbr.) |
| --- | --- | --- |
| **Prior expertise cost** | High (years of monastic chant training + extra invention effort to strip pitch/text) | Standard literate clerk education (already sunk) |
| **Reader training budget** | **High** — reader must learn custom role frames, join rules, and non-standard lexical keys | **Near zero** — any literate physician, herbalist, or clerk reads it immediately |
| **Distinct signs & rules** | Small symbol set (~15–20 shapes), **complex** hidden contextual/join/compensation rules | Standard ~24-letter alphabet + ~30–50 standard Latin abbreviations; simple syntax |
| **Writing effort** | Moderate once memorized, high cognitive load to maintain role/join rules on novel facts | Low and automatic for any trained scribe |
| **Page space** | Compact for stock formulas; awkward for novel exceptions | Equally compact via standard Latin suspensions/contractions (e.g., CREMMA Medieval Latin) |
| **Ambiguity / collisions** | **High** without external anchor; two facts easily collide on compact cues | **Low** — self-disambiguating lexical prose |
| **Error recovery** | Structural errors (`E/gam`) caught; **silent content errors** unrecoverable | Grammatical & semantic redundancy catches both copying and content errors |
| **Adaptability to unfamiliar entries** | **Poor** — must fall back on explicit vocabulary anyway | **Excellent** — open-ended natural language |
| **Reader dependence** | **Extreme** — useless outside A's tiny trained circle | **Low** — portable across all of Latin Christendom |
| **Predicted visible traces** | Strict slot/seam regularity, low literal multi-word repetition if abstract, possible cross-unit closure cues | Moderate-to-high literal phrase repetition (*Forme of Cury* 785 triples, CREMMA Latin), standard abbreviation marks, readable word-level layout |

---

## 3. Sequential Feature-Removal Test (Removing Chant Features One by One)

| Chant-Derived Feature Removed from A | Specific Task That Fails? | Can B Solve It More Cheaply? | Classification |
| --- | --- | --- | --- |
| **1. Fixed functional slot frame** (opening → middle → close) | Entries become disorganized and harder to scan quickly. | **Yes** — *ars dictandi* and *receptaria* already use fixed slot frames. | **Convenient** (forced on both by the reference-book genre → **weakens chant ancestry**) |
| **2. Extensible middle** (like psalmody *tenor*) | Cannot handle entries with 1 property vs. 5 properties cleanly. | **Yes** — ordinary prose lists handle variable length automatically. | **Necessary under given constraints** (shared by both → **zero ancestry value**) |
| **3. Boundary-conditioned join mutation** (`-o + t- → -ol d-`) | **No factual task fails.** Removing it actually *reduces* ambiguity and error! | **Yes** — B simply separates words cleanly. | **Learned preference / Unsupported** (or graphic/scribal habit, not task-necessary) |
| **4. Distance compensation** (`E → gam` / *differentia*) | Scanning only the end of an entry loses an early warning flag. | **Yes** — B puts a rubricated `Nota` / `Cave` mark in the margin (a qualitatively simpler device; *no measured cost comparison exists — the Stage 1 wording "1/10th the complexity" was an invented figure and has been removed*). | **Learned preference / Cheaper rival wins** |
| **5. Mnemonic omission of explicit content** (adiastematic neume style) | **Unfamiliar entries fail completely**; only a private reminder survives. | **Yes** — B writes abbreviated prose unless *deliberate secrecy/obfuscation* is the hidden goal. | **Unsupported** for a reference manual; only rational if secrecy or private shorthand is the unstated purpose |

---

## 4. Strongest Surviving Difference Between A and B

*Caveats on the comparison (Stage 3, after [`08_HOSTILE_REVIEW.md`](08_HOSTILE_REVIEW.md) §5.1):* The contest is loaded: Inventor A is given the A–G role system, whose lexical keys and join rules the leads invented, and is then faulted for needing lexical keys; any invented compact code would share that problem. The setup also assumes a reference book meant for other readers; if the goal were private notes, B's portability advantage would matter less. And a chant-trained writer could simply choose B's solution — the question is whether chant training changes the *choice*, not whether a chant-style design beats prose. The comparison therefore shows only that this particular invented A loses to B.

*Inference:* Once you give B the best plausible medieval solution, **B dominates A on every practical metric** (training cost, error recovery, adaptability, portability) *unless* the writer had an unstated goal like **deliberate secrecy** (which points to cipher/steganography, Rival R-B, not chant) or **purely private mnemonic shorthand**.

The **one strongest surviving visible difference** that a third observer could use to tell A apart from B is:
- **B (ordinary medieval formulary)** produces **high literal multi-word phrase repetition** (*Forme of Cury* 785 triples, *Le Viandier* 564) and — *as an expectation, not a measurement*: no comparator study of line-turn behaviour in the formularies has been cited or run — presumably no hard collapse of local transition structure at arbitrary physical line breaks, whereas
- **A (chant-adapted / relative-role craft)** predicts **abstract role-level predictability across structural boundaries (e.g., closing-to-opening or exception-to-close compensation) even when literal word strings rarely repeat**.

*Verdict against the actual Voynich manuscript:* Voynich **does** lack B's high literal phrase repetition (only 14 triples in Q20) — **which is why B in its plain unencoded form is also strained** — **yet Voynich ALSO fails A's masked-prediction signature** (Local Placement +0.00027 nats, IPR-1 1/76). The drop at line turns to ~51% does not test A's cross-boundary signature, because a line turn is a physical break, not a compositional boundary, and ending-to-opening linkage across entries or paragraphs has not been tested. That leaves **neither A nor plain B triumphant**, pushing attention toward either (i) a heavily split/abbreviated/encoded representation of B, (ii) a local scribal/copying process, or (iii) a message-free constrained generator (Rival R-D). Note also that Q20's within-line seam predictability (71.88% facing characters) is not distinctive: *The Forme of Cury* scores 75.88% and *The Accomplisht Cook* 71.09% on the same test (Grey Mass §3); the unusual Q20 figure is its whole-pair score of 54.94%. Grey Mass §2 adds that frequency-matched splitting puts Q20's 14 triples inside several narrative ranges, so the triple scarcity alone does not exclude variably spelled prose.
