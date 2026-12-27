# 04 · Nonmusical Adaptation: Worked Examples, Repertoire, and Failure Modes

**Pass attribution:** Pass A — Historical Lead.  
**Epistemic label:** **INVENTED ILLUSTRATIONS.** Every artificial system, token, and entry in this document is a conceptual construction designed to test what a chant-inspired nonmusical craft can and cannot do. None of these examples assigns meanings to actual Voynich characters or words.

---

## 1. Critique of the Simple Baseline (`rai kai tau`)

The discussion's toy baseline uses three fixed slots — `r` (subject), `k` (event), `t` (time) — with binary interior selectors `a/e` (root/moon, gather/rise, dawn/dusk) and boundary markers `i` (continue) / `u` (close):

- `rai kai tau` → *"Gather the root at dawn."*
- `rei kei tau` → *"The moon rises at dawn."*
- `rei kei teu` → *"The moon rises at dusk."*

### Why This Baseline Fails as a Model of Chant Composition
1. **It is a lookup table, not a compositional craft.** A reader recovers the sentence *only* because someone supplied an explicit dictionary mapping `r+a → root`, `k+a → gather`, `t+a → dawn`. Nothing about `rai kai tau` is "relative" or "formulaic" in the chant sense; it is ordinary agglutinative shorthand.
2. **Hidden pragmatic supply:** Who tells the reader that `rai kai tau` is an **imperative** (*"Gather the root..."*) while `rei kei tau` is a **declarative observation** (*"The moon rises..."*)? The marks do not encode mood or voice — the reader's background knowledge of herbs vs. astronomy silently supplies it.
3. **Combinatorial illusion & learning cost:** Extending the baseline to 5 slots (opening, material, preparation, combination, application) with 3 choices each yields `3⁵ = 243` combinations **only under free combination**. In real technical work, many combinations are nonsensical (e.g., *boil + moon + apply to wound*). Adding restriction rules shrinks the usable inventory while *increasing* the learning burden: a writer must memorize 15 slot-values **plus** every co-occurrence prohibition, with zero advantage over writing 5 abbreviated Latin words.
4. **Zero chant connection:** Nothing here resembles psalmody, tracts, or neumes.

---

## 2. The Stronger Proposal: A Functional-Role Repertoire (A–G)

To give H3 its strongest possible run, we replace lookup syllables with a **seven-role compositional repertoire** inspired by tract/psalmody grammar (where formulas carry *structural function* and adapt to neighbours, while specific content rides on local modifiers + an external anchor):

- **A** = Introduction / Frame opener (sets domain register & subject pointer)
- **B** = Property / Intrinsic quality (observable state of the subject)
- **C** = Relationship / Comparison (links subject to a second entity, season, or organ)
- **D** = Condition / Circumstance (when, where, or under what state the rule holds)
- **E** = Exception / Warning (overrides or narrows a preceding rule; analogous to Hornby's *emphatic departure*)
- **F** = Procedure / Action (what the practitioner does)
- **G** = Close / Terminal cadence (seals the entry and marks transition readiness)

### Comparing Two Legal Frames: `A–B–C–D–G` vs. `A–D–C–F–G`
- **Frame 1 (`A–B–C–D–G`): Descriptive / Observational Entry.** Used when recording what something *is* and when it *behaves* a certain way (Intro → Property → Relation → Condition → Close).
- **Frame 2 (`A–D–C–F–G`): Procedural / Prescriptive Entry.** Used when instructing a practitioner what to *do* under a condition (Intro → Condition → Relation → Procedure → Close).

**Explicit Grammar Rules (Invented Illustration):**
1. **Frame choice:** The writer chooses Frame 1 if the entry's goal is *classification/observation* (no `F` slot) and Frame 2 if the goal is *action* (`F` required before `G`).
2. **Licensed extension:** Only `B` (properties) and `F` (procedural steps) are extensible (like a psalm tone's *tenor* reciting note), allowing `A–B–B–C–D–G` or `A–D–C–F–F–G`. `A` and `G` cannot repeat inside one entry.
3. **Join mutation (boundary rule):** Whenever a role ending in an open vowel (`-o`) precedes a role beginning with a hard onset (`t-` or `k-`), the ending shifts to `-ol` (join-marked) and the following onset softens (`t- → d-`), or the two may be written with a reduced gap.
4. **Reader rejection rules:** A trained reader rejects: (i) an entry lacking `A` or `G`; (ii) `F` appearing *before* `D` in Frame 2 without an `E` marker; (iii) an unmarked `-o` directly before `t-/k-`; (iv) two `G` closures inside one unsplit paragraph.

### Distance-Compensation Rules (Does Changing the Middle Require a Change at a Distance?)
- **Case where it MUST compensate:** If the writer inserts an **`E` (Exception)** in the middle (turning `A–D–C–F–G` into `A–D–E–C–F–G`), the closing cadence **`G` must switch from ordinary close `g-u` to restricted close `g-am`** so the reader scanning the entry's end knows the procedure is conditional/hazardous. *(Analogous to a psalm tone selecting a specific differentia, or mensural closure.)*
- **Case where it NEED NOT compensate:** Replacing one property inside `B` (e.g., *bitter* → *sweet*) or adding a second `B` property in Frame 1 changes only the local `B–C` seam; `A` and `G` remain untouched. *(Analogous to adding extra syllables on a psalm tone's reciting tenor.)*

---

## 3. Worked Example 1 — Botanical Domain (Invented Illustration)

**External anchor assumed by writer & reader:** An illustrated herbal page showing a specific drawn plant (say, *Plant #14*, a thick-rooted marsh herb) plus shared oral training in 6 standard humoral properties (`p1–p6`), 6 body targets (`r1–r6`), 4 harvest conditions (`d1–d4`), and 4 standard preparations (`f1–f4`).

- **Plain statement (Target):** *"This drawn plant [A], if gathered before frost [D], acts against dampness of the chest [C]: steep the root in wine [F], then seal [G]."*
- **Writer's ordered choices:** Prescriptive goal → choose **Frame 2 (`A–D–C–F–G`)**.
  - `A` = `aro` (points to drawn root on this page)
  - `D` = `t-an` (before frost; precedes `C`, and `aro` ends in `-o` before `t-` → **join rule triggers**: `aro` → `arol`, `t-an` → `dan`)
  - `C` = `k-em` (damp chest; `dan` ends in `-n`, no join mutation)
  - `F` = `s-or` (steep in wine)
  - `G` = `gu` (standard close)
- **Produced text:** `arol dan kem sor gu`
- **What a trained reader reconstructs:** Sees Frame 2 (`A–D–C–F–G`), sees `arol` pointing to the page's drawn root, decodes `dan` (condition: pre-frost), `kem` (target: damp chest), `sor` (steep in wine), `gu` (standard unrestricted close).
- **What an unfamiliar reader loses:** Without the drawing, `arol` has *no plant name*; without the oral training table, `kem` and `sor` are opaque role-markers — the reader can tell *"this is a 5-slot prescriptive entry with a join at slots 1–2 and a normal close"*, **and nothing else**.

### Four Required Stress Cases (Botanical)
1. **New statement (unseen combination):** *"This drawn plant [A] is hot and dry [B, B], opposes cold joints [C], when dried in summer [D]."* → Frame 1 (`A–B–B–C–D–G`): `aro b-al b-es k-ot d-ir gu`. Legal because `B` is extensible; reader parses both properties without having seen the combination before.
2. **Information-preserving rearrangement:** In Frame 1, swapping the two extensible properties `b-al b-es` → `b-es b-al` (`aro b-es b-al k-ot d-ir gu`) preserves the exact botanical claim (*hot and dry* = *dry and hot*) while changing the local `A–B` and `B–C` seams.
3. **Changed fact in the same frame:** Replacing *before frost* (`dan`) with *during full bloom* (`dur`) in Frame 2: `arol dur kem sor gu`. Same frame, same slots, single-slot factual change — *except* if *full bloom* makes the plant mildly toxic, the writer must insert `E` (`ex-i`) and trigger distance compensation on `G` (`gu → gam`): `arol dur exi kem sor gam`.
4. **Ambiguous / impossible reading:** Suppose a scribe drops the space between `arol` and `dan` and blurs `l/d` into `aroldan`, or omits `E` while writing `gam` (`arol dur kem sor gam`). In the first case, the reader cannot tell whether `arol-dan` is one extended `A` pointer or `A+D`. In the second, `gam` signals a restricted close with *no `E` exception present* — the reader detects an **error** (broken distance-compensation rule) and knows a warning was dropped, even if they cannot reconstruct *which* warning it was.

---

## 4. Worked Example 2 — Astronomical Domain (Invented Illustration)

**External anchor assumed:** A circular star/zodiac diagram on the facing leaf numbering 12 sectors, plus a practitioner's familiarity with seasonal risings, conjunctions, and weather/calendrical rules.

- **Plain statement (Target):** *"In this marked sector [A], the bright star is high [B], stands opposite the waning moon [C], at winter dawn [D] [Close G]."*
- **Writer's ordered choices:** Observational goal → **Frame 1 (`A–B–C–D–G`)**.
  - `A` = `aso` (sector pointer to diagram star)
  - `B` = `t-el` (high altitude; `-o + t-` triggers join rule → `asol del`)
  - `C` = `k-ur` (opposite waning moon)
  - `D` = `n-av` (winter dawn)
  - `G` = `gu` (standard close)
- **Produced text:** `asol del kur nav gu`
- **What a trained reader reconstructs:** Observational entry for the marked sector, high star, opposite waning moon, at winter dawn.
- **Four stress cases (Astronomical):**
  1. **New statement:** Adding a procedural calendrical instruction (*"count three nights before planting"*, Frame 2): `asol nav kur f-tri gu`.
  2. **Information-preserving rearrangement:** Extending `B` with two concurrent qualities (*high* and *clear*): `asol del b-in kur nav gu` ↔ `asol b-in del kur nav gu` (same sky state).
  3. **Changed fact in the same frame:** Shifting *winter dawn* (`nav`) to *summer dusk* (`nim`): `asol del kur nim gu`.
  4. **Ambiguous / impossible reading:** Writing `asol del f-tri nav gu` puts procedure `F` *before* condition `D` inside a Frame 1 opening — rejected as ungrammatical. Worse, if two different stars in the same diagram sector share the same altitude `del` and phase `kur`, the entry **collides**: the page alone cannot tell which star is meant unless a physical pointer (a rubricated dot or line to the diagram) disambiguates it.

---

## 5. Honest Verdict on the Stronger Proposal

*Inference:* Building the A–G repertoire proves two crucial things:
1. **It *can* work conceptually** — a role-based formula grammar *can* generate novel, readable nonmusical entries with low literal multi-word repetition and strong local boundary mutations.
2. **Yet it exposes the fatal flaw of H3 as a Voynich explanation:** The moment you make the system genuinely usable for unfamiliar botanical or astronomical facts, **every bit of factual recovery depends on either an explicit lexical code (`kem`, `sor`, `nav`) or a tight, unambiguous external pointer to the diagram** — and the Voynich manuscript has **failed** its controlled external-pointer test (LABEL-EXACT20: 0/20 vs. 2/60) and has **never** shown a distance-compensation rule like `E → gam` surviving out-of-sample testing (Local Placement: +0.00027 nats).
