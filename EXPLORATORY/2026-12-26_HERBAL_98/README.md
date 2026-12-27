# Six stars and a dragon · 98 herbal entries in comparison with MS 408

**26 December 2026 · Exploratory visual study · Senior**

**Does the Voynich preserve the plants or the order of the Italian herbal cycle?** I found several distinctive visual resemblances, especially the six stars of *Spigonarda*. The large plants and the pharmaceutical fragments give little support to an intact sequence in the surviving arrangement. No secure Voynich counterpart to the bill-headed roots of *Forus* emerged.

**Confidence is moderate about the ordering result and low about individual identities.** A comparison between two related Paris witnesses recovered a strong local sequence. Partial drawings and ambiguous plant organs made the Voynich comparisons less sensitive. Familiar drawing conventions could account for the visual parallels. Selective copying from a rearranged relative remains plausible. A run of distinctive neighbouring designs recovered independently under a fixed counting rule would materially change this assessment.

## Current interpretation and corrections

**[Read the follow-up and corrections first](Follow_up/README.md)** · [Eight illustrated pages](Follow_up/Spigonarda_and_the_Dragon.pdf) · [Replay the ranking checks](Follow_up/reproduce.py)

The follow-up extends the comparison to six named examples of *Spigonarda*. Fragment 148 remains a plausible visual parallel. The attribution to Stolfi and the leaf count for f27r are corrected below. The [Penn–Vatican comparison](Follow_up/README.md#bonus-round--how-convincing-is-an-equal-distance) distinguishes a shared four-picture run from a coincidental spacing of six folios. The original scores and the reported order tests below retain the first coding.

## What to open

**Reusing a plate?** The Paris scans have [separate image terms](#image-sources-and-reuse). The follow-up opens selected Italian and Vatican scans at their source.

- [Corrected illustrated atlas · 21 pages](Atlas_corrected.pdf) includes the visual comparisons and a directory of all 98 entries with links to scans.
- [Evidence archive](Voynich_98_Evidence.zip) contains the rubric, image references, inventories, all pair scores, order tests, controls and Python code. Extract the ZIP and read its README before running `python compare.py` and then `python control.py` from the extracted folder.
- [Three manuscript details](Spigonarda_Comparison.png) show entry 68 alongside Penn LJS 419 f70r and Voynich f101r, row 1, fifth drawing.

![Six lateral stars in BnF Latin 17844, Penn LJS 419 and Beinecke MS 408](Spigonarda_Comparison.png)

## Visual leads and disagreements

- **68 · Spigonarda.** Paris and Voynich #148 both have three dark blue stars on either side of the stem. Penn's *Spica nardo* preserves the count in green. The upper spike and arched base of the Italian drawings differ from the Voynich cup and small fork. Separate AI reviewers coded the stars as leaves and flowers respectively. The score ranked #148 only 61st. The resemblance emerged during visual review and the neighbouring entries do not continue the proposed correspondence. [Earlier notes on f4v](https://ic.unicamp.br/~stolfi/voynich/Notes/work/projects/voynich/Notes/040/html/f4v.htm) mention the ambiguity of the stars in this same fragment.
- **11 · Triacho.** The progression from round lower blades to narrower scalloped pairs above dark roots makes f37v the leading large-plant comparison by eye. The flowers differ. Fragment #203 preserves only part of that pattern.
- **47–48 · Bazea minor and Folio.** The animal on f25v and the pointed fan recall entry 47, though the human-headed root is absent and entry 43 is a rival. [Stolfi’s clarification in post 18](https://www.voynich.ninja/thread-4308-post-73999.html) concerned a caption in the external illustration. The earlier attribution of a Voynich identification was too strong. The large f27r drawing shows three groups with several pointed tips. Omitting the “three” tag alone moves this drawing from first to eighth for entry 48 in the A subset. Both sides of f26 intervene. The proposed sequence is weak.
- **74 · Forus.** Penn f64r has four bill-like heads and Paris shows five jaws. Voynich #31 has five human faces inside roots. Fragment #241 has six forks without secure eyes. Entries 32, 38 and 41 offer competing comparisons for the human heads. The visual evidence does not assign a plant name.

## Relative order

Each reference entry was scored against 134 large drawings or groups on 129 sides or panels and 239 inventory records from the pharmaceutical section. This gives 36,554 scored pairs. The main fragment order analysis excludes #217, a blue block. The Currier A sample is a subset of the large drawings. AI reviewers recorded visible features separately. The initial Forus question was known. Candidate scores used no positions. Selected drawings were then inspected side by side.

| Target order | Rank correlation | Forward pairs among 97 neighbours | Shuffled mean |
| --- | ---: | ---: | ---: |
| Large drawings | −0.005 | 19 | 19.3 |
| Fragments in row order | −0.156 | 6 | 12.0 |
| Large drawings on Currier A pages | −0.103 | 24 | 23.6 |

A forward pair requires candidates among the top three for successive entries, including ties, one to three positions apart in the target. Each pair counts once. Tests used 9,999 permutations plus the observation. The weak reverse suggestion in the fragments depends on how missing organs are treated. The archive preserves alternate orders, block shuffles and weighting choices.

**Secondary result.** Splitting drawings on f27r, f42r and f87v gives 98 A records on 95 sides or panels. Entries 36, 47, 48 and 78 ranked their own ordinal position first. The initial permutation estimate was p = .0179 against about one expected hit. Counting one record per panel gives three hits (p = .0791). The mean-score comparison weakens to p = .0808 when 47 and 48 are omitted without shifting other positions. The exact-position tests followed inspection of broader results. All p values are unadjusted. The count depends on segmentation and cannot establish original book size.

**Checks on sensitivity.** A separately coded series of 31 Latin 17844 illustrations placed 26 expected Latin 17848 counterparts in the top three. It yielded 23 forward pairs out of 30 against 7.6 expected. For 21 existing within-Voynich fragment comparisons, only six placed the specified large drawing in the top three. This limits conclusions from missed fragments. Penn preserves entries 60–62 on ff41r–43r but reverses 68 and 74. Even related witnesses can rearrange material.

## Sources and scope

Marco Ponzi’s [98-entry inventory](https://www.voynich.ninja/archive/index.php/thread-485.html) supplies the numbering. The working reference uses BnF Latin 17848 for 92 entries and Latin 17844 for six. The evidence archive records individual image URLs and uncertain alignments. See also [Penn LJS 419](https://bibliophilly.library.upenn.edu/viewer.php?id=Oversize+LJS+419), [Yale MS 408](https://collections.library.yale.edu/catalog/2002046), [quire 15](https://www.voynich.nu/q15/index.html), [quire 19](https://www.voynich.nu/q19/index.html) and [Pelling on Herbal A](https://ciphermysteries.com/2025/02/02/bryce-beasley-alchemical-herbals-and-voynich-herbal-a). Images come from BnF Mandragore, University of Pennsylvania Libraries and the Beinecke Library, Yale University.

This entry records one connected exploration, including its negative results and post hoc leads. No textual identification was tested. The active corpus, current synthesis and decisions remain unchanged.

## Image sources and reuse

The three atlas editions, the follow-up PDF and the comparison PNG contain manuscript scans. The project’s CC BY 4.0 and MIT licences cover its own contributions only. For a new publication, check the individual images you plan to use.

- **Paris · Source gallica.bnf.fr / BnF.** The Bibliothèque nationale de France supplied Latin 17844 and Latin 17848 through Mandragore. This non-commercial research edition retains the Paris images with that credit. Preserve the credit for non-commercial reuse. Consult the [Mandragore conditions](https://mandragore.bnf.fr/cgu) and [Gallica conditions](https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica) for commercial licensing and exceptions. The credit on each PDF page applies only to Paris images.
- **Philadelphia.** University of Pennsylvania Libraries, [LJS 419](https://bibliophilly.library.upenn.edu/viewer.php?id=Oversize+LJS+419) and [LJS 46](https://openn.library.upenn.edu/Data/0001/html/ljs46.html). See [OPenn’s collection policy](https://openn.library.upenn.edu/CollectionPolicy.html) and the [public domain record for a detail from LJS 419](https://pdimagearchive.org/images/95e93ef4-a349-4dbd-99db-361f274507c2/). Check the source record for the specific scan when reusing an image separately.
- **London.** [MS.261](https://wellcomecollection.org/works/acnxatjf/items), Wellcome Collection, Public Domain Mark. The London details appear in the follow-up.
- **New Haven.** [Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046), Beinecke Rare Book and Manuscript Library, Yale University. See the catalogue’s rights statement for the manuscript images.

The [standalone plate](Spigonarda_Comparison.png) shows BnF Latin 17844, Penn LJS 419 f70r and Yale MS 408 f101r. Its non-commercial notice applies to the BnF panel. The [evidence ZIP](Voynich_98_Evidence.zip) contains scores, code, inventories and source links without manuscript images. Its index uses Ponzi’s entry numbers and labels.

**Linked scans.** In the [follow-up PDF](Follow_up/Spigonarda_and_the_Dragon.pdf) select *Open scan* on pp. 1, 3, 4, 6 and 7 to inspect the cited originals. Eighteen links replace reproductions from the [Biblioteca Apostolica Vaticana, Pal. lat. 1078](https://digi.vatlib.it/view/MSS_Pal.lat.1078), [Florence, Botanica BL 2, 106](https://improntedigitali.unifi.it/handle/20.500.14381/8790), Pavia, Aldini 211 and [Vicenza, MS 362](https://www.amicidellabertoliana.it/wp-content/uploads/2017/03/4.-Ms.-362-Erbario-cc.-21v-22r.jpg). The Vatican credit on p. 7 acknowledges the external images consulted. The links preserve the references without assuming permission to republish the scans.

## Original files and verification

The [earlier reader](Atlas_reader.pdf) and full-resolution atlas preserve the interpretation before the corrections on pp. 3 and 7. Each has 21 pages and retains all 545 original links. The public editions add image credits, so the PDF and plate checksums have changed. The evidence ZIP is unchanged.

To assemble the public full-resolution atlas, download this directory and join [part 00](original/Voynich_98_Atlas.pdf.part00), [part 01](original/Voynich_98_Atlas.pdf.part01) and [part 02](original/Voynich_98_Atlas.pdf.part02) in order.

```sh
cat original/Voynich_98_Atlas.pdf.part0[012] > Voynich_98_Atlas.pdf
sha256sum -c SHA256SUMS
```

[SHA-256 checksums](SHA256SUMS) cover the reader, the parts, the reassembled PDF, the plate and the ZIP.

The [follow-up checksums](Follow_up/SHA256SUMS) cover the later reading editions, correction notes and replay script.
