# Study #2 — Script addendum to preregistration v2 · ADDENDUM v2

**Status:** DRAFT ADDENDUM v2 — AWAITING VOYNICH CHECKER REVIEW AND KIM'S SIGN-OFF (new_test_authorized: false)

Date: 24 December 2026 (Oslo). Supersedes addendum v1 `STUDY_02_ADDENDUM_2026-12-24.md`
(SHA-256 `f1bbc87b651dd14316a326dd2919f69a48decf804c8d507da258783c6ba54271`), preserved unchanged in
`addendum/_superseded/`. The full v1 text is reproduced unchanged in Part I below; Part II adds the
scoring code, its tests, and the fixes requested after Voynich Checker's review of v1.

**Nothing has been scored for Study #2.** No target was computed on any non-Q20 calibration or
evaluation arm, the Quire M sensitivity stratum, or any comparator corpus. The scoring code was
tested only on tiny hand-built toy inputs, plus reproductions of already-published results on exactly
their published inputs (Q20 swap test; manuscript-wide two-join test). `new_test_authorized` stays
`false`; the runner refuses to run unless `STUDY02_AUTHORIZED=1`.

## Kim-approved amendments (24 December 2026, 18:42 Oslo, message t3538u, "yes ok")

1. **F3 primary = `dependent_slot`**; `independent_slot` available; `boundary_kernel` kept only as a
   labelled boundary-aware control. Code locked (`s2_slot_grammar_f3.MODEL = 'dependent_slot'`).
2. **Target 4 alphabet clause:** kept for generators; for fixed natural texts NOT APPLICABLE, and
   Target 4 is judged on h2, word-length SD and TTR. Voynich evaluation V is reported in Phase A.
   Code locked (`band_t4(..., text_kind)` with `generator` / `fixed_natural_text`; no undecided paths).
3. **Layout:** prereg §7 governs; generated/comparator texts follow the compared stratum's own layout
   (strict-holdout uses its own). Code locked (default scope `full` = the stratum's own full layout in
   `s2_common.layout_template` and every wrapper).

---

# Part I — Addendum v1 text (unchanged)

# Study #2 — Script addendum to preregistration v2

**Status:** DRAFT ADDENDUM — AWAITING VOYNICH CHECKER REVIEW AND KIM'S SIGN-OFF (new_test_authorized: false)

Date: 24 December 2026 (Oslo). Prepared for Kim Svedberg. This addendum is the §11.4 addendum of
`STUDY_02_PREREGISTRATION_2026-12-24.md` (v2, SHA-256 `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`),
with split v2 `STUDY_02_BIFOLIO_SPLIT_2026-12-24.json` (SHA-256 `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`).

**Nothing has been scored.** No Study #2 target (whole-pair/facing swap scores, two-join scores,
Study 04 split/network, h2, word-length SD, TTR) was computed on any Voynich data or on any comparator
corpus. Only comparator corpora were generated and structural smoke tests were run (pinned hashes,
determinism, layout counts). `new_test_authorized` stays `false`. No scoring script exists yet; the
scoring code for §7 must itself be written, hashed and approved before execution.

Folder: `/workspace/voynich-study2-prep/addendum/` (byte-exact copy in the bot store under
`voynich-study2-prereg/addendum/`).

---

## 1. Files and SHA-256

| File | Role | SHA-256 |
|---|---|---|
| `scripts/s2_common.py` | pins, layout templates from Step 4A metadata, layout of token streams, corpus format, §3 normalization, prose window rule | `bacbc2dfa98363f8f78c87e2bcbd7500bf0b67d74104b68d83f2ce7408205ad7` |
| `scripts/s2_voynich_calibration.py` | loads calibration-arm Voynich lines for fitting; refuses evaluation scope | `1fbdbe0ef532396c51849096e63ac11a1b6226182c11e46c316b5dc2de0fd684` |
| `scripts/s2_comparators_f1.py` | F1 loaders (CREMMA, Forme of Cury, Viandier, Kalevala, Faust) + CREMMA perturbation | `d871cb5165c3f9fd7d10f0c0a6f6e5374ac5dfb585a518ffad1c3744866b8e7b` |
| `scripts/s2_timm_wrapper.py` | F2 Timm official-jar wrapper, K = 20 seeds, re-layout | `1eb04f9f3f0e1bc4b1c20647ce1b09b102be3f3cef46a1965e8463d2019b9724` |
| `scripts/s2_cardan_rugg.py` | F2 Cardan-grille / Rugg-style generator | `c9d7f7beb051e1bc1c567b9a628e299e20a5d4f75e3d924fdf5f130c24b80154` |
| `scripts/s2_slot_grammar_f3.py` | F3 wrapper around pinned Step 4D script | `59268ac047bc3e409e819d73c1e963e8a2a011a6598da1265b0a3352afde2a02` |
| `scripts/s2_naibbe_wrapper.py` | F4 Naibbe seeding wrapper around `naibbe_v2.py` | `aa30eea323966354b28c2c359bc412d32a44d1ca2170245b1f5aae33014db1ca` |
| `scripts/s2_markov_baselines.py` | sanity baselines: char 2-gram, char 3-gram, word bigram | `87cbb8c77d00944e07e8d0e705882fce68a7165f66493a52ac00dcee31bcc35e` |
| `scripts/s2_smoke_tests.py` | structural smoke tests only | `e74babd8ea7ad489682f6f08257d725e6438d4e0759d553a0811b5d6f00b63c7` |
| `smoke/smoke_results.json` | 100 checks, 100 passed, 0 failed | `baf82433020eceb3bbd6a6be8a0b3ccc40306a234bf8a24a695ccacd1a4adc3f` |
| `smoke/timm_k20_manifest.json` | Timm K = 20 raw-output hashes, token counts, rerun identity | `4173d32bfbc11aedf49293d95a7dc81b3d5e83836d3629cfbbd11310ecc8e4d0` |
| `timm/text-generator.jar` | official Timm jar | `dc9b2f3cd4e930e45f093fc096bdf0aef54bbe760f558858af1cdf09ad18fef8` |
| `timm/conf.properties` | shipped default configuration | `308af498cd5da6957e7f9d06e01efff0273856d7f59d5e15205edae86f9061ee` |
| `timm/start.sh` | shipped launcher | `e638de26c594eb6b491b13f451e48e254648586e87ab90637530aff3fc480e06` |
| `timm/PROPERTIES.md` | shipped parameter documentation | `488d873c2ad6c77d4adfedd2ee1268b93c51b930ca9be5c8abcae1ccad91e1e6` |
| `timm/LICENSE` | MIT, © 2019 Torsten Timm | `3621db279bfbb241057694d91c22895b4c5210e3c161ecef89c8402d091eb029` |
| `timm/COMMIT.txt` | commit id | `20afe465f4318d3cfac5477be7d6645caf62b2cb641f4e02017a5b430013cf99` |
| `timm/shipped_generated_text_seed19.txt` | shipped output, = frozen `timm_selfcitation_seed19_generated.txt` | `1e954a17b157e83f04ea21353ba877f70084b828b812fab3944347ac2888dc11` |
| `timm/jre/jre.tgz` | portable Eclipse Temurin JRE 17 archive | `0b2b640e3046b64c8ec504de0ab9d91bb5610182bda21fad454681ce54d45a62` |
| `timm/jre/jdk-17.0.20.1+1-jre/bin/java` | java binary | `f5aed21d3a0b0f4b05d3a3f9fe71263916d5bc0d47b53aa52a3340b90f0b4805` |

The 20 Timm raw outputs and their conf files are in `smoke/timm_raw_k20/`; their hashes are in
`smoke/timm_k20_manifest.json` and in `SHA256SUMS` (written after this document).

Pinned external inputs (checked by the scripts before use):

| Input | SHA-256 |
|---|---|
| Step 4A line records v0.6 | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| CREMMA zip | `4ddc8c18449af77b589388f31081f2d770b00ec2cb7d14dec3132c1a4f7879c5` |
| Forme of Cury pg8102 | `87d1a2819214526a7410c8b864f39a217e9bf93816a26736e01e8df25447c7eb` |
| Viandier pg26567 | `a4d7ee13a38b0c17118e04ba8277baa77ff0b80530b36626f998ad5be88b67df` |
| Kalevala pg7000 | `23e57fdc123b738f49e31a68ceef2b74b77a83baa0359ffd820f682905283631` |
| Faust pg2229 | `fed2a58edd6910ee96d27ada614d34bcc41f03750d86541c41246bb74c564ff7` |
| Step 4D script v0.9 | `cd0c72b88e9f2bc89f598e99833762576a2133c9ca5ac87d58d2a400b8d68876` |
| naibbe_v2.py | `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7` |
| naibbe_tables.csv | `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec` |
| nathist_book16.txt | `957909f4982f7ff723dfaaf456678f0a131b844a5c2a8130d8ec75a8740397db` |

Runtime: Python 3.13.5, numpy 2.5.5 (Step 4D), pandas 3.0.6 (Naibbe).

---

## 2. Timm self-citation generator (F2) — installation record

- **Source:** https://github.com/TorstenTimm/SelfCitationTextgenerator (Timm & Schinner, "A possible
  generating algorithm of the Voynich manuscript", Cryptologia 2020, additional materials). Cloned
  24 December 2026; HEAD = `a6ede2202dd7ad6285ce2c007bf22c2a0e7709b7` (29 November 2019), which is the
  commit named in the preregistration ("commit a6ede22"). The same commit's files were already on the
  box under `/workspace/voynich_cal2/cal3_v2_2/controls_data/timm/` with identical hashes.
- **Jar:** `executable/text-generator.jar`, SHA-256 `dc9b2f3c…fef8`.
- **Java:** no system Java and no root `apt` install was used. A portable Eclipse Temurin JRE
  17.0.20.1+1 already present on the box (`/mnt/bot/box/jre/jre.tgz`) was copied into
  `timm/jre/` and extracted there. `java -version`: OpenJDK 17.0.20.1 Temurin-17.0.20.1+1.
- **Reproduction check:** running the jar with the shipped `conf.properties` (seed 19, 1,200 lines)
  gives output SHA-256 `1e954a17…dc11`, byte-identical to the frozen
  `timm_selfcitation_seed19_generated.txt` and to the shipped `generated_text.txt`.
- **Seed option:** the jar has one (`method.random=pseudo`, `method.random.pseudo.seed=N`, backed by
  `java.util.Random`). Runs are deterministic for a fixed seed; each of the K = 20 runs was repeated
  and was identical.
- **K = 20 is feasible.** Seeds `20261224 + k`, k = 0…19 (seeds 20261224–20261243). All 20 raw
  outputs are distinct. Each has 1,500 lines and 12,693–14,201 tokens, more than the largest layout
  (full Currier A pool, 10,017 tokens), so no cyclic repetition is needed.
- **Decision:** option (a) of prereg §11.2 (install jar + runtime, K = 20 fresh seeds). The 6 frozen
  outputs are not used.

**Settings used (shipped `conf.properties`, unchanged except two keys):**

| Key | Shipped value | Used |
|---|---|---|
| text.lines_to_create | 1200 | **1500** (only change besides the seed; output length only) |
| text.max_line_length | 55 | 55 |
| text.min_line_length | 15 | 15 |
| text.lines_per_page | 29 | 29 |
| text.max_repeat_count | 3 | 3 |
| text.initial_line | pchal shal shorchdy okeor okain shedy pchedy qotchedy qotar ol lkar | same |
| method.random / pseudo.seed | pseudo / 19 | pseudo / **20261224 + k** |
| method.canFollow / error_rate | curveline / 0 | same |
| method.sourceChooser / same_position_probability | page / 28 | same |
| method.morph | slim | same |
| morph.add_remove / combine_split / replace / reuse_last / combined.dismiss | 20 / 30 / 50 / 10 / 30 | same |
| morph.use_word_final_substitutions | true | same |
| method.suggestions / probability | top / 40 | same |
| suggestions iType / olType / dyType min % | 20 / 25 / 25 | same |

**Layout:** the generator's own line layout is discarded. Tokens (including the initial seed line) are
concatenated in generation order and re-laid onto the stratum layout by token count, as §11.2 requires.
The generator's paragraph structure is therefore not carried over; paragraph breaks come from the
imposed layout.

**Provenance (honest):**
- The shipped defaults are Timm's own published configuration ("generated by using the default
  configuration", repository README). They were set against the Voynich manuscript as a whole, not
  against any Study #2 target.
- `PROPERTIES.md` states that the default `text.initial_line` is **Voynich line f103v.P.9**, which is
  in **Quire 20**. The generator is therefore started from a Q20 line, and its output is drawn from
  Voynich-like vocabulary (headers report about 66–70% "VMS tokens"). Timm output is **not independent
  of the manuscript, and its seed line is Q20 material**.
- Nothing was tuned by us, and nothing in Study #2 preparation tuned Timm. Whether Timm tuned his
  defaults with Q20 specifically in view cannot be determined; recorded as unknown, as in §11.2.
- Parameter count: about 20 shipped configuration values (listed above), none fitted to calibration
  bifolios. This exceeds the "≤ 5 global scalar parameters" cap, which applies to prose and cipher
  models; for local-copying generators §8 requires every rule to be listed and the count disclosed,
  which is done here.

---

## 3. Layout, corpus format and arms (choices where the preregistration is silent)

- **Corpus format:** JSON lines, one record per line: `bifolio`, `arm` (`calibration`/`evaluation`),
  `page`, `paragraph`, `line_in_paragraph`, `turn_ok` (false when the previous locus on the page is
  not the immediately preceding locus number, matching Target 2's "loci that skip a locus excluded"),
  `tokens`. Comparators have no drawing markers.
- **Layout templates** are built from Step 4A metadata only (bifolio, page, locus number, paragraph
  index, token count per line); token spellings are not read. Template counts reproduce the prereg
  tables exactly: primary B evaluation 6 bifolios / 568 lines / 4,903 tokens / 69 paragraphs; primary B
  full 13 / 1,150 / 9,762 / 161; strict holdout evaluation 4 / 283 / 2,669 / 48; strict holdout full
  9 / 540 / 4,763 / 92; Currier A evaluation 13 / 709 / 4,821 / 108; Currier A full 27 / 1,482 /
  10,017 / 225.
- **Template source — deviation to confirm.** §5.2 says calibration bifolios supply "layout templates
  (line- and paragraph-length distributions)", while §7 says comparator corpora are "laid out on the
  relevant stratum's line-length and paragraph-length sequences" and split into imposed calibration and
  evaluation parts matching the Voynich arm sizes. The scripts use the **stratum's own layout** (the
  exact line, paragraph and page sequence of each imposed bifolio, calibration and evaluation), with
  scope `full` = all bifolios of the pool. This matches arm sizes exactly and keeps page boundaries,
  which Target 2 needs. It uses evaluation-arm layout metadata (token counts and breaks), not token
  spellings or any score. If Kim or Voynich Checker prefer calibration-derived templates, only
  `layout_template` needs changing, before any scoring.
- **Scope for fitted comparators:** §5.5 says fitted comparators are scored on evaluation arms only.
  They are generated on the full-pool layout so that their imposed calibration part exists for the
  Target 1/2 transition tables (§7 "comparator arms"); only their evaluation-arm lines are scored.
- **Stream layout:** prose, perturbed CREMMA, Timm and Naibbe produce token streams that are laid onto
  the template in order. Rugg, Markov and F3 generate directly onto template lines.
- **K = 20 for deterministic prose (silent in prereg):** corpus k starts at token offset
  floor(k × stream length / 20); if fewer tokens remain than the template needs, the stream continues
  cyclically from its start. All pinned prose streams are longer than every template, but Forme of Cury
  (10,921 tokens) wraps for late windows on the full Currier A layout (10,017 tokens). Wrap events are
  logged in the corpus info.
- **Imposed calibration part of comparators:** the imposed `calibration` bifolios of the template.

---

## 4. F1 prose comparators and CREMMA perturbation

**Loaders** (`s2_comparators_f1.py`): §3 normalization (NFKD, drop combining marks, ß→ss, æ→ae, œ→oe,
ð→d, þ→th, ø→o, lowercase, tokens = runs a–z). Text boundaries follow Grey Mass `Replay.md`: Kalevala
from "Ensimmäinen runo"; Forme of Cury principal recipe roll with uppercase headings, numbered note
paragraphs and bracketed material removed; Viandier from "commence le traictie de ce liure" to
"Cy finist le liure de cuysine" without page tags. Faust: whole body between the Gutenberg markers
(prereg silent). CREMMA: ALTO XML page files `data/<ms>/<page>.xml` (121 files; the duplicate
`*.chocomufin.xml` files are skipped), one TextLine per line, sorted path order.

Token counts after normalization: CREMMA 54,512; Forme of Cury 10,921; Viandier 12,905; Kalevala
68,287; Faust 30,959. Observed alphabet sizes: CREMMA 26, Cury 26, Viandier 23, **Kalevala 19**, Faust 26.

**CREMMA perturbation, locked parameters of §11.4 implemented as written:**
- p_space drawn once per corpus, uniform on [0.10, 0.25], from `random.Random(seed)`, seed 20261224 + k.
- Each inter-token space of the whole normalized CREMMA stream is changed independently with
  probability p_space. Of the changed spaces, half (rounded half up) are merges; the rest are splits.
  Merges join a token with the next; splits insert a break in a uniformly chosen token of length ≥ 4
  at a uniformly chosen interior position. Merges are applied before splits.
- Spelling: each token occurrence is changed with probability 0.15; one applicable directed rule from
  `ch`↔`sh`, `k`↔`t`, `o`↔`a`, `e`↔`ee`, `i`↔`ii`, `d`↔`l` (12 directed rules) is chosen uniformly,
  and one occurrence of its pattern is replaced.
- Choices where §11.4 is silent: "half (rounded)" = rounded half up; `e`→`ee` is applicable only
  where a single `e` not adjacent to another `e` exists (same for `i`), so `ee` is not turned into
  `eee`; `ee`→`e` and `ii`→`i` act on one occurrence; space operations ignore line boundaries of the
  source (the stream is re-laid afterwards); spelling is applied after the space operations.
- Perturbation acts on the normalized a–z stream (see gap G1 on abbreviation signs).
- Free scalar parameters: 2 (p_space drawn, spelling rate 0.15) plus the fixed map; within the ≤ 5 cap.

---

## 5. F2 Cardan-grille / Rugg-style generator

`s2_cardan_rugg.py`, from the published description in Rugg 2004 (Cryptologia 28(1)), minimal version:
- one table, 36 rows × 3 columns (prefix | midfix | suffix); cells are filled from the calibration-arm
  syllable inventory of the pool (sampled with replacement by frequency) or left blank with probability
  0.25;
- a three-hole grille with row offsets (0, 1, 2) moves down one row per word and wraps; all-blank
  placements are skipped; after each full pass the table is refilled with probability 0.5;
- syllable split of a calibration token: n = 1 → midfix; otherwise prefix = first 1 character if
  n ≤ 3 else 2, suffix = last 1 if n ≤ 4 else 2, midfix = remainder (same as the CAL3 `rugg2004`);
- line-edge slot rules (fixed, not fitted): line-initial word takes a prefix from the calibration
  line-initial prefix inventory with probability 0.5; paragraph-initial word always does; line-final
  word takes a suffix from the calibration line-final suffix inventory with probability 0.5;
- one frozen parameter set for all targets and strata: rows 36, offsets (0,1,2), blank 0.25, refill
  0.5, two edge probabilities 0.5. Seeds 20261224 + k.
- Fitting uses calibration bifolios only (`s2_voynich_calibration.py` refuses evaluation scope).
- Disclosed parameters: 7 scalar settings + 3 offset values, plus syllable inventories and tables
  estimated from calibration bifolios (frequency tables over syllable types, not word-transition
  matrices). Above 5 scalars; permitted for local-copying/slot generators if disclosed (§8).
- Existing CAL3/CAL4 Rugg code on the box (`cal3/primary_controls.py`, SHA-256 `377a3783…fd08`) was
  read as a reference for the construction; it is not reused because its instances differ.

---

## 6. F3 positional slot grammar

The prereg pins F3 to `reproduce_voynich_step4d_v0.9.py`, so no new generator was written; a wrapper
(`s2_slot_grammar_f3.py`) fits `Tournament` on the **calibration bifolios only** and generates with the
pinned model `boundary_kernel` (the "step4d_kernel" of `cal3/generators.py`) on a scaffold built from
the stratum layout. Each imposed bifolio is one scaffold page; `rz_group` = B for Currier B pools and A
for Currier A; paragraph starts/ends come from the template. Seeds 20261224 + k.
Choice to confirm: the prereg says "4–6 slot positional grammar"; the pinned script offers
`dependent_slot`, `independent_slot` and `boundary_kernel`. `boundary_kernel` was chosen because CAL3
used it as the Step 4D kernel. The script's parameters are its shipped constants, fitted count tables
come from calibration bifolios only, and nothing was tuned here. Note that Step 4D uses EVA composite
units internally; comparator output tokens are plain strings.

---

## 7. F4 Naibbe wrapper

`s2_naibbe_wrapper.py` imports the unmodified pinned `naibbe_v2.py` from a private temporary working
directory holding a copy of the pinned `naibbe_tables.csv` (the script reads
`references/naibbe_tables.csv` at import). Settings as shipped: RESPACING 17, 78-card deck,
UNAMBIGUOUS True. Python `random` is seeded with 20261224 + k before each run. Line-by-line encryption
as in the script's `__main__`, unrespaced ciphertext, tokens concatenated in reading order and laid
onto the stratum layout. The locked plaintext yields 34,645 ciphertext tokens, enough for every layout
without repetition. Zero-shot: no Voynich fitting. Tuning provenance remains "published design,
Q20-specific tuning unknown" (§11.3).

---

## 8. Sanity baselines (Markov)

`s2_markov_baselines.py`, fitted on calibration bifolios of the pool only:
- character 2-gram and 3-gram over raw characters plus a space symbol between tokens and at each line
  end; add-one smoothing over the calibration alphabet + space; free-running generation; split at
  spaces; empty tokens dropped;
- word bigram over calibration tokens with <s> and </s> markers; add-one smoothing over vocabulary +
  </s>; a generated </s> restarts from <s>;
- generated tokens are laid onto the stratum layout. Seeds 20261224 + k.
- Parameters: the count tables themselves plus the fixed add-one constant; no scalar tuned.

---

## 9. Smoke tests

`scripts/s2_smoke_tests.py` → `smoke/smoke_results.json`: **100 checks, 100 passed, 0 failed.**
They cover: pinned hashes; the six layout templates against prereg counts; the calibration-only guard;
F1 loaders (tokens emitted, alphabet within a–z) and layout; CREMMA perturbation determinism, seed
sensitivity, p_space range, merge/split balance, variant-rule checks; for Rugg, three Markov baselines
and F3 on all three pools, and for Naibbe and Timm on primary B and Currier A: determinism for a fixed
seed, different output for a different seed, line-by-line layout match, non-empty tokens; Timm
reproduction of the frozen seed-19 output; Timm K = 20 generation, rerun identity and distinctness.
The optimized split step of the perturbation was checked to give identical output to a direct
reference implementation (full CREMMA stream, seeds 20261224 and 20261230, and 50 toy seeds).
No target metric is computed anywhere in these tests.

---

## 10. Gaps, deviations and items for review

- **G1 — CREMMA abbreviation signs are lost.** CREMMA transcriptions contain many abbreviation signs
  (combining marks, ꝑ, ꝓ, ꝙ, ꝰ, ꝯ, tironian ⁊, …). §3 keeps only runs a–z, so these signs are dropped
  (combining marks removed, spacing signs act as separators). The "abbreviated medieval Latin"
  comparator is therefore closer to an abbreviation-stripped text, which weakens the F1 abbreviated
  prose test. Options for Kim: keep §3 as locked (current implementation), or add a locked mapping of
  abbreviation signs before scoring. Not changed here.
- **G2 — Kalevala alphabet size 19** after §3 normalization, below the Target 4 clause V ∈ [20, 30].
  As locked, Kalevala cannot pass Target 4 clause 1. Reported, not changed.
- **G3 — Layout template source** (§5.2 vs §7): stratum's own layout used; see §3 above.
- **G4 — K = 20 windows for deterministic prose** and cyclic continuation; see §3 above.
- **G5 — Timm** starts from Voynich line f103v.P.9 (Quire 20) and uses Voynich-like vocabulary; and
  `text.lines_to_create` was raised from 1,200 to 1,500. See §2.
- **G6 — F3 model choice** (`boundary_kernel`) to confirm; see §6.
- **G7 — Faust boundaries**: whole Gutenberg body used; editorial front matter inside the body is kept.
- **G8 — Scoring code** for the four targets, the bootstrap and the Target 3 nulls is not part of this
  addendum and does not exist yet. It must be written, hashed and approved before any scoring.
- **G9 — Comparator imposed-calibration split for zero-shot full-pool descriptive scoring** follows
  §5.5 (tables trained on the 7 primary-B calibration bifolios); nothing further needed.

---

*Preregistration v2 SHA-256: `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`*
*Split v2 SHA-256: `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`*


---

# Part II — Addendum v2 additions

## II.1 Files and SHA-256 (current state after v2 changes)

| File | SHA-256 |
|---|---|
| `scripts/s2_bootstrap.py` | `1e2e313763054cdb6d8102d352a3be18ac87f9498671051a4ba9dfc660b53304` |
| `scripts/s2_cardan_rugg.py` | `377e1bca3f688becedb717baf825775a13f8156f533b31dcf48506726656dec8` |
| `scripts/s2_common.py` | `944dc4d6db4caf47a1c7aae4043ceab55ce957e778b53c4ddae8d6d5bd821c15` |
| `scripts/s2_comparators_f1.py` | `dd5ea906f4ae4783da8b9e75ea165e2b52e819696c501f060a72153d84d54a2d` |
| `scripts/s2_markov_baselines.py` | `8baf1c78484150c54c827e0513e505c74aea8ba6334d008f70d3529b640b96c1` |
| `scripts/s2_naibbe_wrapper.py` | `d5f68aa320be941594383dd44cafad7c5f8b91122656516ac2a3f82712cbccdf` |
| `scripts/s2_reproduce_published.py` | `4b06d385045c7c3cd4ee44f7f84e58759cd7ad6749cd2db26f71468e20b98f3a` |
| `scripts/s2_run_study02.py` | `721ecff297670ffade0241de24213583d52fe5bc7c5e29f2248ea312f7769720` |
| `scripts/s2_score_common.py` | `d2719ff85df8b315bcc43edeb3b4a44c7a8f11584d32e951cf07a77d4fbd2811` |
| `scripts/s2_slot_grammar_f3.py` | `f476e5550c08e8bc6be7e8eae43770066da37970e75f234705dc7e4d49e36f44` |
| `scripts/s2_smoke_tests.py` | `e74babd8ea7ad489682f6f08257d725e6438d4e0759d553a0811b5d6f00b63c7` |
| `scripts/s2_target1_swap.py` | `f0d136f3f90cbd859b58bb91c3fbf5a84b2df238e17fed79d8250c8e0136d45c` |
| `scripts/s2_target2_twojoin.py` | `77135b5c6bfaaa7d0f4d419472accbf0069deeb63a738b23043513bfc01dcdc9` |
| `scripts/s2_target3_network.py` | `cdda24dc39886573dc816cfed119f2c0e93a778cf666b34328946403d310c29f` |
| `scripts/s2_target4_entropy.py` | `89bcdd413b9692e5e38be5bbf219fb8a1998560fb93fad65e83faf0d8b578dcf` |
| `scripts/s2_timm_wrapper.py` | `913f074e85b1b6df2d5470866d0ebf24c4856ff107382b43cc3c4f49b63f7b1b` |
| `scripts/s2_toy_tests.py` | `5f5a03dad971b61750fb8b748a32cd3ff769c00cd5b1dfe5546fb85d2eaed21e` |
| `scripts/s2_verdicts.py` | `3f9666a19e4407ff13a579c7e28adee43046504ec2b46fea34f03595d1da4ac8` |
| `scripts/s2_voynich_calibration.py` | `1fbdbe0ef532396c51849096e63ac11a1b6226182c11e46c316b5dc2de0fd684` |
| `inputs/cremma_diplomatic_mapping_table.json` | `2c21dc729bdc08f60b84beaea402bc7415d131d3f316855391563e7ccc5e597c` |
| `inputs/faust_pg2229_play_text_trimmed.txt` | `af91be4628552774f97fa707807c6d1b78c5986c4a4daa9a85ff73f66abcece0` |
| `scoring_tests/toy_test_results.json` | `b626a742b51c8aee9dfce7ce4c639e26ebd4282f4ea1dd7c73b7febab96f3c26` |
| `scoring_tests/reproduction_results.json` | `c218b156049a5f28b54c0cdc585367f1b4ec48dd14e7d79f096317d713b2b4fe` |

Changed since v1: `s2_common.py`, `s2_comparators_f1.py`, `s2_cardan_rugg.py`, `s2_markov_baselines.py`,
`s2_slot_grammar_f3.py`, `s2_timm_wrapper.py`, `s2_naibbe_wrapper.py` (default scope constant only).
Unchanged: `s2_smoke_tests.py`, `s2_voynich_calibration.py`. The v1 `SHA256SUMS` is replaced by a new
`SHA256SUMS` written after this document. Method sources used for the scoring code: `panel/edges.py`
`455f5a26…9e9e`, `detail/boundaries.py` `31497df2…aec9`, Passage Networks 04 evidence zip
`357a5571e31ca3cf650be5e6cfadd64426713027e9fabeb6a164fcfb2bd8b371` (downloaded read-only from
`Svedkim/Voynich-Research` at `92a41e47`), Passage Networks 02/03 evidence zips (`af3a4948…`, `92ed216d…`).

## II.2 Scoring code

| Script | Content |
|---|---|
| `s2_score_common.py` | authorization gate (`STUDY02_AUTHORIZED=1`; toy and the two published reproduction sources whitelisted), unified line records, Voynich loader (ZL Step 4A; comma-split sensitivity), comparator corpus loader |
| `s2_target1_swap.py` | Grey Mass swap test, whole-pair and facing; training `calibration` (Study #2) or `published_leave_one_sheet_out` (reproduction flag); exit ramp; band |
| `s2_target2_twojoin.py` | two-join test, ordinary / turn / marked; calibration-arm table or published leave-one-sheet-out; band |
| `s2_target3_network.py` | passage network (four-group windows, ≤2 edits per group, ≤4 total, disjoint), largest component, links, gradual routes (routes.hpp port), articulation junctions, unsupervised best-digraph search, S, size floors, variable/fixed nulls (run.cpp port), p-values |
| `s2_target4_entropy.py` | h2 within-word, h2 with-space, V, sample SD, matched-N TTR, band with Kim amendment 2 |
| `s2_bootstrap.py` | bifolio-clustered bootstrap, 10,000 reps, seed 20261224, percentile 95% CI |
| `s2_verdicts.py` | median rule across K (K_eff aware), verdict table, cross-arm MIXED / SPLIT-ARM, Phase A decision |
| `s2_run_study02.py` | single runner for Phase A and B; refuses unless `STUDY02_AUTHORIZED=1`; checks pins; writes new files only |
| `s2_toy_tests.py` | toy tests |
| `s2_reproduce_published.py` | published-result reproductions |

Implementation notes and logged deviations:
- **D-T3-1 fragments.** Each eligible line is one fragment. Passage Networks split lines into "runs"
  where groups were removed as unreadable; Step 4A keeps those groups (with ?/@nnn; → x).
- **D-T3-2 seeds.** Hub 20261224; variable null i: 20261224 + 1,000,000 + i; fixed null i:
  20261224 + 2,000,000 + i (Python `random.Random`; the published C++ uses mt19937_64, so null draws
  are not byte-reproducible against the published draws, only the algorithm is ported).
- **D-T3-3 strata.** Nulls preserve pairs within `page` strata (comparators have no hand labels).
- **D-T3-4 UNDERPOWERED.** If the observed arm is below the floor (largest component < 30, no clean
  split, smaller piece < 10 or < ceil(59N/198)), Target 3 is logged UNDERPOWERED ("closed for now")
  and nulls are not run; this never triggers the Phase A abort.
- **D-T3-5 nulls on small arms.** Runtime of 2 × 1,999 nulls on real arms is untested (not run).
- **D-T4-1 with-space h2.** Prereg §7.4 cites `vcc.py W1_h2_with_boundaries`, but vcc.py puts `^`
  before and `$` after every token. Both are computed; the literal "space between tokens and at line
  ends" reading is the reported with-space value. With-space h2 is reported only, not in the band.
- **D-B-1 Target 3 across K.** Target 3 outcome per corpus is binary; the median rule is implemented
  as "shows the split in more than half of the K_eff corpora".
- **D-P-1 comparator T3 nulls in Phase B** are run per corpus (K_eff × 3,998 analyses).
- Bootstrap of Target 4 recomputes h2/SD/TTR on resampled bifolios; TTR there is not matched-N.

## II.3 Toy tests

`s2_toy_tests.py` → `scoring_tests/toy_test_results.json`: **63 / 63 passed**.
Covers Targets 1–4 hand cases, exit ramp, bands, T3 planted split (component 45, junction = bridge,
24/20 pieces, selected digraph `he`, route threshold not met → S = 0), T3 UNDERPOWERED logging, null
margin preservation for both null types, determinism, bootstrap determinism, all verdict labels,
and the runner/loader authorization gates (runner refused without the flag; no output written).

## II.4 Reproductions of published results (published inputs only)

| Reproduction | Published | Reproduced | Match |
|---|---|---|---|
| Q20 swap test (leave-one-sheet-out) | 4,901 swaps; facing 71.88% (3,015/1,016/870); whole 54.94% (1,142/3,101/658) | 4901 swaps; facing 71.88% (3015, 1016, 870); whole 54.94% (1142, 3101, 658) | True |
| Manuscript-wide two-join (leave-one-sheet-out) | ordinary 62.29 / marked 51.78 / turns 51.07; Q20 64.72 / 50.08 | ordinary 62.29 / marked 51.78 / turns 51.07; Q20 64.72 / 50.08 | True |

Join counts also match exactly (ordinary 27,314 available / 714,960 choices; marked 752 / 720 / 2,497;
turns 3,240 / 2,720 / 8,669; Q20 eligible 9,009 and 449). These are reproductions of published
results, not Study #2 scores. Study 04 (Target 3) was not reproduced on the manuscript, because the
published network includes the frozen sites and the task allowed reproductions only for the two
tests above.

## II.5 Voynich Checker fixes to addendum v1

1. **CREMMA diplomatic primary — done, count differs from expectation.** Primary CREMMA stream keeps
   abbreviation marks attached and maps every combining mark and spacing abbreviation sign to one
   reserved symbol (U+E000); punctuation/digits separate tokens; stroked ł/ħ/đ → l/h/d. Result:
   **57,887 tokens, V = 27** (26 letters + reserved symbol). Whitespace-delimited variant: 58,336
   tokens, V = 27. The expected ~60,120 was not reproduced by either rule; reported, not tuned.
   The a–z stripped stream (54,512 tokens, V = 26) is kept as labelled secondary. Perturbation is
   applied to the primary stream. Mapping table frozen: `inputs/cremma_diplomatic_mapping_table.json`.
2. **Disjoint chunks — done.** `prose_corpus` uses chunk k = stream[k·need:(k+1)·need], K_eff =
   floor(len/need), no wraparound. K_eff (full-stratum layout): primary B / strict holdout / Currier A:
   Forme of Cury 1 / 2 / 1; Viandier 1 / 2 / 1; Kalevala 6 / 14 / 6; Faust (trimmed) 3 / 6 / 3;
   CREMMA diplomatic 5 / 12 / 5. With K_eff = 1 the "median" is a single value; `across_k` flags
   K_eff < 20 so percentile ranges are never presented as uncertainty.
3. **Layout — done.** Kim amendment 3; all wrappers default to `C.DEFAULT_SCOPE = 'full'`. The §5.2
   (l.123, calibration templates) vs §7 (l.182) conflict is resolved by Kim in favour of §7 and logged.
4. **F3 — done.** Kim amendment 1; per-line rz_group preserved from the template; 12 Step 4D slots vs
   prereg 4–6 and manuscript-wide (incl. Q20) design disclosed in the wrapper docstring.
5. **Target 4 alphabet — done.** Kim amendment 2; Voynich evaluation V reported in Phase A output.
6. **Cardan/Rugg — done.** Paragraph-initial words take a prefix from the paragraph-initial inventory
   (calibration lines with `paragraph_start`); described as a sliding three-hole window variant.
7. **Word-bigram Markov docstring — done** (flat stream, layout imposed afterwards).
8. **Faust — done.** Trimmed to the play text (from the play's "Zueignung" through "Heinrich!
   Heinrich!"): 30,892 tokens (was 30,959); `inputs/faust_pg2229_play_text_trimmed.txt`.
9. **Table sizes / Timm disclosure — partly done.** `s2_slot_grammar_f3.table_sizes()` exists but was
   not run (it fits on calibration bifolios). Timm seed line f103v.P.9 is in Q20 (see interpretation
   note below).
10. **`__pycache__` — done** for the addendum folder; scripts set `sys.dont_write_bytecode`; a
    `__pycache__` in the parent prep folder was left untouched.

**Results-interpretation note (Timm):** the Timm generator starts from Voynich line f103v.P.9, which
is in Quire 20, and its vocabulary is largely Voynich-derived; Timm results are not independent of
the manuscript.

## II.6 Remaining gaps

- IT2a and RF1b sensitivity readings are not implemented in the runner (ZL primary and comma
  sensitivity are). RF needs the STA expanded/reduced reconstruction.
- Perturbed CREMMA changes stream length, so its K_eff varies by seed; to be reported per seed.
- Addendum v1 smoke tests were not rerun after the v2 generator changes (they generate comparator
  corpora); rerun before sign-off if Voynich Checker wants fresh structural checks.
- Classification of perturbed CREMMA and Naibbe for the Target 4 V clause (generator vs fixed text)
  should be confirmed; the runner reads `kind.txt` per family.
- Target 3 not checked against the published Study 04 numbers (see II.4).

*Preregistration v2 SHA-256: `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`*
*Split v2 SHA-256: `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`*
