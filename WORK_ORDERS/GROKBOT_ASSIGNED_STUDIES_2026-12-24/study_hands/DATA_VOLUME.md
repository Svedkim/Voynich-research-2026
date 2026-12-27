# Data volume: hand × section, for the scribe-vs-section question

**Prepared 25 December 2026. Counts only.** No outcome measure (neighbour dependence, two-join, h2, word-length SD, TTR) was computed by hand, by section or at all.

## Sources and definitions

- Line records: Step 4A v0.6 `voynich_step4a_line_records_v0.6.jsonl` (SHA-256 `1232410b…de9b`), the same 3,986 retained paragraph lines Study #2 used. It carries `lfd_hand`, `illustration_code`, `currier_language`, `physical_bifolio`, `paragraph_index` and `line_in_paragraph` for each line.
- Cross-checks: the `$H`, `$I` and `$L` fields in repo `GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/ZL3b.txt` (SHA-256 `8438ba1c…7e2a`; 227 pages, `$H`: 1 = 113, 2 = 46, 3 = 33, 4 = 27, 5 = 7, @ = 1) and line-level `hand` in `SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/evidence/Lines.json` (SHA-256 `af9bff15…fc86`). All three agree on hand, section and Currier language for every retained line.
- **Lines:** retained paragraph loci. The main tables drop the 5 single-token lines, as Study #2 did. The CSV also gives the counts with those lines kept.
- **Word tokens:** transcribed groups in the line.
- **Within-line adjacent word pairs:** tokens − 1 per line. A second column removes pairs that cross a drawing marker (`<->`), since the locked measures treat those separately.
- **Line joins:** consecutive retained lines within the same paragraph (`page_id` + `paragraph_index`).
- **Frozen exclusions removed:** whole bifolios of Quire 20 (T-1 to T-6: f103r–f108v, f111r–f116r), M-1 (f75r, f75v, f84r, f84v) and A-1 (f1r, f1v, f8r, f8v), as in Study #2.
- Reconciliation: after dropping single-token lines, the excluded groups are Quire 20 1,083 lines / 10,092 tokens, M-1 155 / 1,292, A-1 68 / 532, and the remainder 2,675 / 20,131, which equals Study #2's pools plus the unlabelled I-1 and J-1 (43 lines / 352 tokens). The counts match Study #2 exactly.

Section codes: H herbal, P pharmaceutical, B biological, S stars/recipes, T text-only, A astronomical, C cosmological.

## Table 1. With the frozen exclusions included (single-token lines dropped)

| Hand | Section | Pages | Bifolios | Lines | Tokens | Within-line pairs | Pairs excl. drawing | Line joins | Currier (lines) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H | 95 | 24 | 1,217 | 7,459 | 6,242 | 5,745 | 1,038 | A: 1,217 |
| 1 | P | 16 | 3 | 223 | 2,161 | 1,938 | 1,913 | 179 | A: 223 |
| 1 | T | 1 | 1 | 24 | 196 | 172 | 172 | 20 | A: 24 |
| 2 | B | 19 | 5 | 718 | 5,775 | 5,057 | 4,998 | 636 | B: 718 |
| 2 | C | 2 | 1 | 13 | 97 | 84 | 80 | 10 | B: 13 |
| 2 | H | 20 | 5 | 253 | 2,209 | 1,956 | 1,852 | 211 | B: 253 |
| 2 | T | 4 | 2 | 166 | 1,657 | 1,491 | 1,491 | 144 | B: 166 |
| 3 | H | 7 | 2 | 67 | 543 | 476 | 453 | 52 | B: 61; unlabelled: 6 |
| 3 | S | 24 | 7 | 1,118 | 10,351 | 9,233 | 9,233 | 839 | A: 80; B: 1,038 |
| 4 | A | 5 | 1 | 21 | 180 | 159 | 156 | 16 | unlabelled: 21 |
| 4 | C | 3 | 2 | 22 | 172 | 150 | 149 | 19 | unlabelled: 22 |
| 5 | H | 6 | 2 | 62 | 549 | 487 | 451 | 51 | B: 62 |
| 5 | T | 1 | 1 | 32 | 266 | 234 | 234 | 27 | B: 32 |
| @ | S | 1 | 1 | 45 | 432 | 387 | 387 | 32 | B: 45 |
| **Total** | | | | **3,981** | **32,047** | **28,066** | | **3,274** | |

## Table 2. Frozen exclusions removed (single-token lines dropped)

| Hand | Section | Pages | Bifolios | Lines | Tokens | Within-line pairs | Pairs excl. drawing | Line joins | Currier (lines) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H | 92 | 23 | 1,173 | 7,123 | 5,950 | 5,497 | 1,001 | A: 1,173 |
| 1 | P | 16 | 3 | 223 | 2,161 | 1,938 | 1,913 | 179 | A: 223 |
| 2 | B | 15 | 4 | 563 | 4,483 | 3,920 | 3,905 | 498 | B: 563 |
| 2 | C | 2 | 1 | 13 | 97 | 84 | 80 | 10 | B: 13 |
| 2 | H | 20 | 5 | 253 | 2,209 | 1,956 | 1,852 | 211 | B: 253 |
| 2 | T | 4 | 2 | 166 | 1,657 | 1,491 | 1,491 | 144 | B: 166 |
| 3 | H | 7 | 2 | 67 | 543 | 476 | 453 | 52 | B: 61; unlabelled: 6 |
| 3 | S | 2 | 1 | 80 | 691 | 611 | 611 | 73 | A: 80 |
| 4 | A | 5 | 1 | 21 | 180 | 159 | 156 | 16 | unlabelled: 21 |
| 4 | C | 3 | 2 | 22 | 172 | 150 | 149 | 19 | unlabelled: 22 |
| 5 | H | 6 | 2 | 62 | 549 | 487 | 451 | 51 | B: 62 |
| 5 | T | 1 | 1 | 32 | 266 | 234 | 234 | 27 | B: 32 |
| **Total** | | | | **2,675** | **20,131** | **17,456** | | **2,281** | |

What the exclusions remove: all of hand 3's Currier B stars (Quire 20), f115r (hand @), hand 2's M-1 biological pages, and hand 1's A-1 pages (including the only hand 1 text-only page). Hand 3 stars shrinks from 1,118 lines to 80, and those 80 (f58r, f58v) are Currier A.

Pages with no retained paragraph text (labels or diagrams only) are not in the tables: 23 pages, including 19 of hand 4's 27 pages (all zodiac pages, the rosette and several astronomical/cosmological panels).

## Sections written by two or more hands

After the frozen exclusions:

| Section | Hands (lines) | Usable for a within-section hand comparison? |
|---|---|---|
| **Herbal (H)** | 1 (1,173), 2 (253), 3 (67), 5 (62) | **Yes, the only one.** But hand 1 is Currier A and hands 2, 3, 5 are Currier B, and hands 3 and 5 are small. |
| Text-only (T) | 2 (166), 5 (32) | No. Hand 5 has one page. |
| Stars (S) | 3 only (80) | No. |
| Biological, pharmaceutical, cosmological, astronomical | one hand each | No. |

With exclusions included, stars also has hands 3 (1,118) and @ (45), but @ is one page inside frozen Quire 20.

## Hands written in two or more sections

| Hand | Sections (lines, exclusions removed) | Usable? |
|---|---|---|
| 1 | H 1,173; P 223 | Yes, both Currier A. |
| 2 | B 563; H 253; T 166; C 13 | Yes for B vs H; T borderline; C too small. |
| 3 | S 80 (Currier A); H 67 (Currier B) | No. Both small, and the language changes with the section. |
| 5 | H 62; T 32 | No. Both small. |
| 4 | A 21; C 22 | No. |

## Rule of thumb for minimum cell size (a rule of thumb, not a power calculation)

Study #2's primary Currier B evaluation arm had 568 lines and 4,903 tokens on 6 bifolios. Its bifolio-clustered 95% intervals were about 7 percentage points wide for the facing-character score (65.16–71.98) and about 6 points for line turns (48.05–53.90). Widths scale roughly with 1/√lines, and clustering means the number of bifolios matters too.

Proposed rule of thumb, to be fixed in the preregistration:

- **Adequate:** at least 200 lines, at least 1,500 within-line pairs, at least 150 line joins, and at least 3 bifolios. Expected interval width on the order measures is roughly 10 points or less.
- **Borderline:** 100–200 lines, or only 2 bifolios. Usable only as supporting evidence.
- **Too small:** under 100 lines, under 50 line joins, or a single bifolio.

Study #2's Target 3 lesson was about a different kind of shortage (network components of 2–4 against a floor of 30), but the principle carries over: a cell can look non-empty and still be unable to answer.

## Feasibility by cell (exclusions removed)

| Cell | Lines | Pairs | Joins | Bifolios | Judgement |
|---|---:|---:|---:|---:|---|
| Hand 1 herbal | 1,173 | 5,950 | 1,001 | 23 | Adequate |
| Hand 1 pharmaceutical | 223 | 1,938 | 179 | 3 | Adequate |
| Hand 2 biological | 563 | 3,920 | 498 | 4 | Adequate |
| Hand 2 herbal | 253 | 1,956 | 211 | 5 | Adequate |
| Hand 2 text-only | 166 | 1,491 | 144 | 2 | Borderline |
| Hand 3 herbal | 67 | 476 | 52 | 2 | Too small |
| Hand 3 stars (Currier A) | 80 | 611 | 73 | 1 | Too small |
| Hand 5 herbal | 62 | 487 | 51 | 2 | Too small |
| Hand 5 text-only | 32 | 234 | 27 | 1 | Too small |
| Hand 4 astronomical | 21 | 159 | 16 | 1 | Too small |
| Hand 4 cosmological | 22 | 150 | 19 | 2 | Too small |
| Hand 2 cosmological | 13 | 84 | 10 | 1 | Too small |

**Hand 4:** too thin for anything. 43 paragraph lines in total, Currier-unlabelled, and no herbal.
**Hand 5:** too thin. Its largest cell, herbal, has 62 lines on 2 bifolios, and its text-only cell is one page.

## Which comparisons the data can support

1. **Section, hand held fixed: supported.**
   - Hand 1: herbal vs pharmaceutical (both Currier A). Both cells adequate.
   - Hand 2: herbal vs biological (both Currier B), with text-only as a borderline third section. Adequate.
2. **Scribe, section and Currier language both held fixed: not supported.** This needs herbal hands 2, 3 and 5. Hand 2 herbal is adequate, but hands 3 and 5 herbal are too small (67 and 62 lines, 2 bifolios each). Pooling hands 3 and 5 would give about 129 lines on 4 bifolios, still borderline, and would blur which scribe is being tested.
3. **Hand 1 vs hand 2 within the herbal: supported in volume, confounded in meaning.** Both cells are adequate, but this is also Currier A vs Currier B, so a difference could be scribe or language.
4. **Crossed design: partly.** The usable part is hand 1 (herbal, pharmaceutical) and hand 2 (herbal, biological). It can show whether the measures change with section inside each of two hands, and whether hands 1 and 2 differ inside the herbal. It cannot separate scribe from Currier language.
5. **Keeping Quire 20** would make hand 3 stars large (1,118 lines), giving a hand 3 stars-vs-herbal comparison, but the herbal side is still only 67 lines, Quire 20 is the discovery quire for the neighbour-dependence measure, and it is under the overlap freeze. Not recommended without Kim's explicit decision.

**Bottom line:** the data can answer the section half of the question well. They cannot answer the scribe half cleanly, because the only same-language, same-section hand contrasts (herbal hands 2, 3, 5) are too small.
