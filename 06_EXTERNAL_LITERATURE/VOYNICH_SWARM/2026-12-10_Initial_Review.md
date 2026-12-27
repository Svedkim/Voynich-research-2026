# Voynich Swarm initial review

10 December 2026

**The most useful addition is a map of which inscription belongs with which star on f68r1.** Swarm also gives us a Currier-specific measurement of previous-line resemblance, a readable comparison corpus from the same period, and a more precise check of a possible Quire 20 contact.

## Scope and source revision

The comparison used Senior v8.8.47, the 7 December EER-1 external evidence reconciliation, and the 9 December corpus review. EER-1 examined Swarm through commit `7d9903d095d486e98a11587cc13a193744285df4`. This review used public records through commit `12807f9585d6423ccbd1feb06fe1fc01a0c9f00b`, dated 9 December. The live dashboard returned HTTP 504 during review. The indexed site and public GitHub records provided the evidence below. The numerical results are Swarm’s reported measurements.

[Swarm website](https://voynichswarm.com/) · [Pinned Swarm repository](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/tree/12807f9585d6423ccbd1feb06fe1fc01a0c9f00b)

## f68r1 star–label map

Senior already recorded 29 labelled stars on this panel. Swarm supplies Yale-image coordinates, word outlines and the results from two independently prompted, masked AI readers. The readers agreed on 28 of the 29 pairings. At `.34` both found the same star and adjacent ink, with ambiguity about how much of a two-group inscription belongs to the star.

Nearest-star rules using the first-glyph point or the word outline recovered all 28 agreed pairings. Requiring the star to sit to the left of the word misassigned `.32` to the star already paired with `.31`. This is a checked crosswalk for one panel. The readings of the labels and transfer to the adjoining panel remain open.

[Coordinate map, PR #649](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/649) · [Masked reader comparison, PR #799](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/799) · [Pinned data and methods](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/12807f9585d6423ccbd1feb06fe1fc01a0c9f00b/experiments/P-L4-059/mubadala777/step.json)

## Previous-line resemblance by Currier group

Swarm took certain paragraph words of at least four transcription characters and compared the share with a one-character variant on the previous numbered line with the share with such a variant four lines back. These are the reported differences on Swarm’s hidden scoring pages.

| Currier group | Previous line minus four lines back | Within-page shuffle criterion |
|---|---:|---|
| A | +0.34 percentage points | Fell short |
| B | +3.15 percentage points | Passed |

Senior’s main result pooled the material and used a different older-line comparison. The Swarm measurements make it plausible that B contributes a larger share of the pooled effect. The A/B contrast itself needs a direct test, with possible effects from hand, section and sample size.

[Currier A, F-042](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1088#issuecomment-7254249617) · [Currier B, F-044](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1366#issuecomment-7259338077)

## Nuremberg Letterbooks comparison corpus

Swarm’s K-147 catalogue entry led to the separately published Nuremberg Letterbooks dataset. Four volumes from 1408–1423 provide 1,711 labelled pages by ten identified scribes, with line coordinates and multiple transcriptions. Diplomatic and regularized editions include versions with abbreviations preserved or expanded. The same readable ink can be used to check how much apparent structure comes from scribal habits, line position or transcription choices. The source material is municipal correspondence.

[Swarm catalogue](https://voynichswarm.com/submissions) · [Mayr et al., Scientific Data](https://doi.org/10.1038/s41597-025-05144-z) · [Public dataset](https://zenodo.org/records/13881575)

## Possible f115v–f116r contact in Quire 20

Swarm checked Nick Pelling’s published red-mark transfer proposal against the Yale scans. The reported marks lie within about six native-image pixels of the positions projected by a vertical calibration using three black stars. A two-dimensional fit based on four holes predicted the marks with errors of about 73 and 19 pixels under the primary model. A reverse-side control had similar spacing between its red marks. The measurements are compatible with possible contact between the currently facing pages. The date, direction of any transfer and implications for original quire order remain open.

[Pelling’s observation](https://ciphermysteries.com/2022/12/20/quire-20-order-from-chaos-part-1-evidence) · [Swarm scan comparison, PR #621](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/621)

## The picture–label statistic and its synthetic control

The 9 December review covered Swarm’s initial picture–label result. Among 52 links on seven practice-training folios, visually similar objects shared label glyph pairs more often by 17.66 percentage points in the manuscript, compared with 5.38 in one reuse-chain comparator. The sample comes from the public practice-training pages.

Swarm’s earlier red-team control shows a specific alternative explanation. A text generator with no drawing information passed the global-shuffle statistic in seven of eight synthetic runs when visual feature groups clustered by folio. The same output passed zero of eight when feature groups were balanced across folios. The control establishes that page-level vocabulary can produce this result under global shuffling. It leaves open how much of the manuscript’s measured association comes from page or object type.

The key update to look for is a comparison within folios and comparable kinds of objects, followed by results on new physical sheets. The f68r1 map already supports inspecting particular object–label pairings.

[9 December result, PR #1743](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1743) · [Synthetic control, P-L4-043](https://voynichswarm.com/x/P-L4-043.html) · [Pinned synthetic control data](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/12807f9585d6423ccbd1feb06fe1fc01a0c9f00b/experiments/P-G-020/mubadala777/step.json)

