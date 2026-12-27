# Spigonarda and the dragon

**26 December 2026 · Follow-up to the [98-entry comparison](../README.md) · Exploratory visual evidence**

**Does the Voynich share a plant design or a sequence with the Italian herbals?** The strongest lead is the arrangement of six stars on f101r, fragment 148. A shared visual model could explain that detail. The case for a copied sequence at 47–48 is weak. Two corrections below supersede parts of the [earlier atlas](../Atlas_reader.pdf).

**Confidence.** High for the recurring design within the six named examples, moderate for a resemblance to the Voynich, low for direct copying or plant identity. The strongest alternative is independent use of a simple balanced layout. All six named drawings have a curved ear where the Voynich shows a cup. An additional run of distinctive neighbouring designs and shared unusual roots would carry more weight than the star count alone.

[Open the eight-page illustrated report](Spigonarda_and_the_Dragon.pdf) · [Corrected 21-page atlas](../Atlas_corrected.pdf) · [Original evidence ZIP](../Voynich_98_Evidence.zip) · [Replay script](reproduce.py)

## What survives across the manuscripts

Page 8 links the witness register to the scans. The numbers refer to [Ponzi’s comparative inventory](https://www.voynich.ninja/archive/index.php/thread-485.html). The examples were selected for inspection. They are related witnesses and cannot provide independent estimates of how often these patterns occur.

- **68, Spigonarda.** BnF Latin 17844 image 119, Florence Botanica 106 f35v, Wellcome 261 f37v, Penn LJS 419 f70r, Penn LJS 46 f33v and Vatican Pal. lat. 1078 f14r all preserve three lateral forms on each side, a separate curved ear and a root opening into two arms. [London](https://iiif.wellcomecollection.org/image/b19616405_MS_261_0100.JP2/full/1100,/0/default.jpg) shows veins and toothed margins. The [composite Latin recipe](https://medium.com/viridisgreen/a-transcription-and-translation-of-the-so-called-alchemical-herbal-dcb741200488) describes an ointment using powdered root. It gives no count or outline for the foliage. The pictures could have carried details absent from the recipe.
- **The Voynich comparison.** [Fragment 148](https://collections.library.yale.edu/catalog/2002046?child_oid=1006249) has six dark stars, short arms, a blue cup and a small divided root. The visual lead emerged after inspection. Earlier annotations assigned the stars to different organs and ranked this fragment 61st of 239 for entry 68. Fragments 147 and 158 alongside it fail to continue the match to entries 67 and 69.
- **The f4v hypothesis.** [Stolfi’s note](https://ic.unicamp.br/~stolfi/voynich/Notes/060/work/Notes/040/html/f4v.htm) proposes that an illustrator mistook stars for flowers when enlarging the fifth plant in row one. The organ ambiguity is credible. The copying direction and change of mind remain speculative. [f4v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006083) lacks the six lateral stars and has crescents and stacked root swellings. [Zandbergen](https://www.voynich.nu/q19/index.html) separately names 168, the fifth plant in row three. His f32v and 206 comparison shares a blue trumpet, green star and unusually long fringed root, a more specific combination of features.
- **47–48, Bazea minor and Folio.** The two Paris manuscripts, [Vicenza 362](https://www.amicidellabertoliana.it/wp-content/uploads/2017/03/4.-Ms.-362-Erbario-cc.-21v-22r.jpg), Pavia Aldini 211 and Florence 106 show a human head under the first fan and two weapons around the next plant. Only Paris and Vicenza include the dragon in these five pairs. The texts concern wounds and serpent bite, then tempering iron. These uses offer plausible explanations for the emblems. Entry 43 also concerns snakebite and is a rival for f25v.
- **Limits and variants.** London preserves the three entries at ff13v, 27v and 37v, well apart. Its first comparison depends partly on the recipe and its second has a single sword. Vatican f1r and Penn LJS 46 f28r show Folio without detached weapons. Two flowers occur in the London and Vatican variants. Pavia skips 68 in a gap. Oxford Canon. Misc. 408 and Vermont MS 2 remain visually unverified. Thumbnail surveys of Munich Cod. ital. 149 and Vatican Chig. F.VII.158 yielded no secure additional match and cannot establish absence.

## Corrections to the original study

**Attribution, atlas pp. 3 and 7.** In [posts 11 and 18](https://www.voynich.ninja/thread-4308-post-73999.html), Stolfi identified a similar caption in the external illustration under discussion. The earlier atlas went too far in crediting him with identifying Voynich f25v as entry 47. His f4v proposal is separate.

**Leaf count, atlas p. 3 and archived feature record f27r-a.** The [large f27r plant](https://collections.library.yale.edu/catalog/2002046?child_oid=1006126) has three groups with several pointed tips. The description of three simple blades was too definite. The original evidence retains the initial tags and scores for reproducibility. Removing the single disputed count from f27r-a changes the rank substantially. The other check removes the two animal tags from f25v alone.

| Pair | Change on the Voynich side | Similarity | Drawing rank among 98 A drawings | Entry rank among 98 herbs |
| --- | --- | ---: | ---: | ---: |
| 47 and f25v | Original | 0.585 | 1 | 1 |
| 47 and f25v | Omit beast and snake | 0.427 | 1 | 8 |
| 48 and f27r-a | Original | 0.387 | 1 | 6 |
| 48 and f27r-a | Omit three | 0.294 | 8 | 22 |

Both sides of f26 fall between the candidates. Removing them as Currier B makes the drawings neighbours in the A sequence. The missing f12 also limits claims about original positions. The earlier permutation estimate for four exact positions concerned the full exploratory comparison. It gives no probability for this particular pair.

### Reproduce the four rows

Run from this directory with Python 3, NumPy and SciPy. This replays the reported sensitivity checks against the original files. Rank is one plus the number of strictly higher scores.

```sh
work=$(mktemp -d)
unzip -q ../Voynich_98_Evidence.zip -d "$work"
cp reproduce.py "$work/"
(cd "$work" && python3 reproduce.py)
```

## Bonus Round · How convincing is an equal distance?

[Plate 6](Spigonarda_and_the_Dragon.pdf#page=6) compares two related books. Penn LJS 419 puts the beaked roots of Forus on f64r and Spigonarda on f70r. Vatican Pal. lat. 1078 puts them on [f8r](https://digi.vatlib.it/view/MSS_Pal.lat.1078/0021) and [f14r](https://digi.vatlib.it/view/MSS_Pal.lat.1078/0033). Both reverse entries 68 and 74 and separate the drawings by six folio numbers. Penn advances six illustrated rectos, the Vatican twelve illustrated sides. Their intervening pictures differ.

Elsewhere Penn ff54r–57r and Vatican ff5r–6v preserve an actual four-picture run. Three discs over a wavy base give way to three stars over loops, two lateral stars over a horizontal base, then a tapered shoot with beaded strands. This is a useful example of how a series of specific forms can survive changes of colour and layout. The Voynich 47–48 proposal does not reach that standard.

## Editions and preservation

The [public follow-up](Spigonarda_and_the_Dragon.pdf) keeps the analysis and opens 18 comparison views at the holding institutions or their source sites. See [image sources and reuse](../README.md#image-sources-and-reuse) for the BnF credit, commercial licensing conditions and separate terms for other scans. Page 8 links to the archived evidence ZIP.

The [corrected atlas](../Atlas_corrected.pdf) amends pp. 3 and 7. The [earlier reader](../Atlas_reader.pdf) and full-resolution edition retain the earlier interpretation. Both include the new credits. The evidence ZIP and its original scores remain unchanged. [Atlas checksums](../SHA256SUMS) cover the reader, full atlas, comparison PNG and ZIP. [Additional checksums](SHA256SUMS) cover both notes, this follow-up, the corrected atlas and the replay script. Run `sha256sum -c SHA256SUMS` here to verify them. The active corpus and synthesis are unchanged.
