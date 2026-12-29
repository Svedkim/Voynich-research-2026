# Can five plants lead to five entries on the same page?

**Oxford MS. Canon. Misc. 408 and Voynich Quire 20 · Exploratory pilot, 27 December 2026 · Published here 29 December**

**Yes in the Oxford herbal. No reliable destination emerged in the Voynich test.** Five Oxford pictures lead to five different entries on one side of a leaf. We therefore allowed the Voynich names to occur in separate paragraphs on the same side. Even the strongest apparent group was unexceptional under the comparisons below.

Confidence is high in the Oxford reading for the one known side. Confidence in any general verdict about Voynich indexing is low. A real address could be a small mark beside a plant, span several groups or lead to a differently spelled heading. The test also missed many deliberately inserted groups. A consistently placed mark identified from the pictures alone, followed by correct predictions among unseen destinations, would change the assessment.

## What the Oxford example teaches

The [Bodleian manuscript](https://digital.bodleian.ox.ac.uk/objects/db2fade4-61ee-4a11-a894-19361c551eed/) separates illustrated plants from discussions of them. For the historical distinction between numbered references and text beside a plant, see [Sivan Gottlieb, 2023, pp. 207–208 and note 25](https://doi.org/10.1017/9781009389792.007). This gives us a precedent for the layout. Whether the two manuscripts have any historical connection is unknown.

Only one treatment side in the [image selection](https://iiif.bodleian.ox.ac.uk/iiif/manifest/db2fade4-61ee-4a11-a894-19361c551eed.json) could be scored. [Modern f. 85r](https://iiif.bodleian.ox.ac.uk/iiif/image/e87aaefb-5901-483e-a5e8-dbb576a044b6/full/1600,/0/default.jpg) has five apparent new entries after a continuation. The older number near the top was tentatively read as *cv* (105). The coordinator knew this example. Five AI readers received different materials for reading the text, recording references, comparing titles and selecting pictures. They shared a model family. There was no second treatment side for independent validation.

| Rule applied to 37 pictures | Expected pictures selected | Extra pictures |
| --- | ---: | ---: |
| Plant serial number 105 | 0 of 5 | 0 |
| Folio number 105, either side | 5 of 5 | 6 |
| Folio 105, front side only | 5 of 5 | 0 |
| Another reader using shuffled reference strings | 5 of 5 | 0 |

**The original rule failed.** It selected eleven pictures. Compare [plant 23](https://iiif.bodleian.ox.ac.uk/iiif/image/9cf2526b-e661-432e-94f3-9f3a02efdb61/full/1600,/0/default.jpg) with [plant 27](https://iiif.bodleian.ox.ac.uk/iiif/image/1ceb6802-c540-43cc-92ac-c0afb7ee9554/full/1600,/0/default.jpg). The latter adds *a tergo*, meaning “on the reverse”. Both illustration readers had already recorded the qualifier on all six extra pictures, numbers 27–31 and 35. Applying it **after inspecting the error** retained pictures 22–26. The additional reader reused one transcription. We could not verify the reverse-side treatments.

A separate title comparison recovered the five pictures in order, although only one initial reading matched the catalogue spelling exactly. The others include uncertain readings. This illustrates the risk of requiring exact agreement even with a known destination. On 32 further pictures the two readers agreed on every base reference. Adjacent pictures shared a leaf reference in 24 of 31 pairs, against a shuffle mean of 6.11. Agreement on the reference does not verify the destination.

## What we looked for in Quire 20

We used [the public transcription pack](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt), primarily ZL3b-n. The 23 sides contained 285 paragraph starts and 9,181 clean groups in ordinary running text. A paragraph was a possible entry. Neither a medicinal function nor a correspondence between every paragraph and a star was assumed.

A dot or drawing interruption separated fields. We excluded uncertain groups, including those with commas, from the primary reading. A missing opening stayed missing. We compared component captions (Lf) on 15 panels with a separate sample of herbal prose openings (H). The records count transcribed locations, not species.

| Candidate source | Records | Usable | Distinct forms | Forms also in Quire 20 | Sides with two or more forms in separate paragraphs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Component captions | 194 | 167 | 159 | 48 | 23 of 23 |
| Herbal openings | 129 | 99 | 95 | 16 | 10 of 23 |

**1. Does a repeated marker name a destination?** Six caption forms and three herbal openings repeated. None matched a unique target opening. Only 16 of 23 target openings were readable and unique. A real reference might appear elsewhere.

**2. Do distinct names converge?** On f107v alone, twelve caption forms could each be assigned to a different paragraph. To limit the influence of common forms, we gave each pair of distinct forms at most one point. For each form, select one of its containing paragraphs uniformly. The pair contributes the probability that the two selected paragraphs differ but lie on the same side. Sum those probabilities over pairs. The side with the highest weighted score can differ from the one with the most raw matches.

| Comparison | Score | Shuffle mean | Middle 95% of shuffles | Shuffle upper tail | Rotation upper tail |
| --- | ---: | ---: | ---: | ---: | ---: |
| All caption pairs, primary | 47.35 | 44.85 | 38.94–53.32 | 0.2226 | 0.7228 |
| Strongest caption side, f113v | 8.35 | 8.24 | 4.22–16.00 | 0.3875 | 0.8000 |
| All herbal pairs | 4.22 | 4.71 | 2.44–8.14 | 0.5928 | 0.7474 |
| Strongest herbal side, f113r | 2.23 | 1.91 | 0.61–4.75 | 0.2812 | 0.2912 |

We shuffled intact paragraphs 9,999 times within hand and length categories (1–15, 16–30, 31–50 and 51+ groups), preserving the slots on each side. All 13 paragraphs on f115r were confined to that side by their hand code. A second comparison kept neighbouring paragraphs together and shifted the page boundaries through all 285 rotations, including the original. Each comparison chose its own strongest side. The tails describe how often a score at least this large occurred, including the observed arrangement. They give no probability that an index exists.

Splitting uncertain ZL spaces gave a pooled shuffle tail of 0.4220. Takahashi (IT) gave 0.2545. A later GC reading that admitted digits approached the shuffle threshold (0.0505) but had a rotation tail of 0.3156. These readings share a manuscript.

**3. Does a shared second field identify a page with both names?** All seven usable two-field captions had different proposed addresses. That left zero eligible caption groups. Three second fields repeated among 93 herbal pairs, yet none led to a shared side with the two first fields in separate paragraphs. In IT, `am` with `otor` and `orar` gave two possible sides, f104v and f107r. Another candidate, `daiin`, gave f105r. Neither address matched the page opening and ZL disagreed on readings or boundaries.

## How easily could a real group escape?

We placed ideal, previously unseen names in separate paragraphs of one side, ten placements per side. Success required the right side to rank uniquely first and pass a 0.05 upper-tail cutoff after searching all sides.

| Names added | Correct side ranked first | Correct side ranked first and passed |
| --- | ---: | ---: |
| 2 | 79 of 230 | 10 of 230 (4.3%) |
| 3 | 138 of 230 | 37 of 230 (16.1%) |
| 5 | 230 of 230 | 154 of 230 (67.0%) |

Even five perfectly recognised names missed the cutoff 76 times. These related placements reuse the same text and fixed length categories. They describe the sensitivity of this particular procedure.

**Disposition.** The predicted clustering of exact forms was unsupported. A general index remains unanswered. The pilot was completed under a limited exception on 27 December. The research pause continues. This public account provides the methods, aggregate results and source references. It excludes reader records and the working files.

[Earlier plant comparisons](../../SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE/LIVING_DISCOVERY_REGISTER/PLANTS.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Home](../../README.md)
