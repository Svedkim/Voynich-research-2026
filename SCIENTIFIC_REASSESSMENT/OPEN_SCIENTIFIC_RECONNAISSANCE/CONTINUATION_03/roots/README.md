# Where would the stems meet the bar?

The surviving stalk on 213 sits roughly where a reduced copy of the **joint** on f23r would put it. Neither stem of the full drawing attaches there. This is the main difficulty with shrinking the double root as a whole, even if the two curves in 213 represent a joint.

![Two stems projected onto the small bar by its endpoints](stems.jpg)

## A check that takes the width out of the comparison

Keep left and right fixed, with no reflection. Mark the centre of each neck immediately above the bar on f23r at about x960 and 1835. Take the [earlier endpoints and joint](../../CONTINUATION_02/details/README.md) at 405, 1370 and 2305. For each candidate span transfer the horizontal fraction occupied by the neck to the observed extent of 213, x6850–7850. This allows a different scale for each hypothesis. The red marks show where the full version puts the stems and the joint. The coordinates below are rounded to aid replay.

| f23r portion fitted to 213 | Predicted stem x | Predicted joint x |
|---|---:|---:|
| Whole bar | 7142 and 7603 | 7358 |
| Left portion | 7425 | — |
| Right portion | 7347 | — |

I can follow one faint branching stem to the bar near x7290 (approximately x7270–7310 across the neck). It is closer to the right portion's projection than the left's, but a shift of even a few dozen pixels in the landmarks matters here. The two-stem prediction is the more conspicuous miss. The dark crease compromises the left side. Faint vertical traces occur farther right, but I cannot trace a second comparable branching neck there. This is a visual assessment with prior knowledge of the hypotheses.

![Joint, stalks and miniature](junctions.jpg)

Look under the stem. I see two adjacent curved forms. The f23r joint has nested arcs against the curved start of the next section. The two rows of short hatching strokes approach the break. At both f23r stalks the hatching continues beneath the neck, with a pale lateral face on either side. In 213 I cannot trace the same rows reliably across this region. Pale rounded faces repeat elsewhere on the little bar, and its crossing strands obscure the lower edge. Neither the paired curves nor a tally of exposed tips securely identifies a joint.

**One central attachment is easier to explain with a single component.** Its position alone gives no secure identification of which component. If the curves preserve a joint, 213 could combine a double bar with a repositioned or merged stem. That would involve a change in how the drawing is assembled. Related designs derived from a shared model also remain possible. Each projection is a comparison of finished drawings, with no implied copying direction.

## A stronger case for selective depiction on the other side of f102

![f19r and fragment 240 on f102v1](collars.jpg)

[René Zandbergen's illustrated index](https://www.voynich.nu/q19/index.html#f102v1) already pairs f19r with 240, just as it pairs f23r with 213. The interest lies in **what remains drawn when much of the foliage is missing**.

Follow the brown root down from its flared collar. In both drawings the sides spread outward and turn down, while the central pair encloses a long pale opening and crosses near the bottom. On f19r the ends converge again. In 240 they diverge. Now follow the collar upward. On 240 I count five apparent stalk positions, each outlined by paired strokes. Four run out in the parchment below the writing. The one at far right continues to a drooping comb of green leaflets. On f19r the collar carries the central flowering shoot and overlapping combs on **both** sides. The overlap and paint make a one-for-one assignment hazardous.

This offers a useful comparison for 213. In 240, abbreviated foliage leaves several visible stalk bases. If two stems on 213 had simply been shortened in that fashion, we could look for two bases at the expected positions. I cannot identify them. One example supplies no universal rule. It also remains possible that 240 depicts a cut specimen, or that work stopped at different stages. The combination of collar, crossing and comb makes this a convincing recurring design at component level. Neither a common template nor an instruction to omit particular parts follows.

The comparison was selected from known correspondences after inspecting nearby illustrations. A local warning is the cluster of hatched tubes on [f102r1, middle row](https://collections.library.yale.edu/catalog/2002046?child_oid=1006251). There, narrow strands enter the round ends of tubes arranged around a common centre. Pale faces and hatching can belong to quite different arrangements.

## Sources and replay

Beinecke Rare Book and Manuscript Library, Yale University, MS 408. Original TIFFs from canonical parts 02 ([f19r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006110)), 03 ([f23r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006118)) and 12 ([f102r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006251), [f102v1](https://collections.library.yale.edu/catalog/2002046?child_oid=1006253)). Run [compare.py](compare.py) with the directory of extracted TIFFs as its argument. Requires Python, Pillow and DejaVu Sans. The script checks file hashes, computes the projections from the visual picks and generates all plates. Coordinates are pixels from the upper left. Crops use the original colours. Display scales vary in the top pair of the collar plate. The lower details are in native pixels. This is an exploratory inspection of selected cases.
