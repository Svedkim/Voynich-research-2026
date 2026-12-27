# A third setting for `qokeees`

**The same three low curves recur with different neighbours.** On [f113r](https://collections.library.yale.edu/iiif/2/1006270/full/full/0/default.jpg), the form sits well inside the second line of a three-line starred paragraph, with clear space on both sides. There is no plant drawing on this page. The uprights of `k`, three low curves and a taller `s` curl are all visible. The third curve has its own low stroke before the foot of the curl.

[![Full starred paragraph, five letterform details and three occurrences compared with lkeeos](third.jpg)](third.jpg)

## The whole passage

[ZL, pack lines 8020–22](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L8020-L8022), with paragraph markers omitted.

```text
34  palshsar.lshdaiin.otshsaiin.shocfhy.qopchear.shkair.qopchdy.qoteedy.rchedy.ldy
35  y,sh,s,sheeo,lkeeos.aiin.qokeees.okchedy.qotaiin.otar.okar.ockhy.rchdy.qosain
36  dcheey.sheody.shedain
```

The opening of .35 varies across readings. ZL marks several uncertain divisions, IT has `yshs.sheeo.lkeeos` and both related RF versions have `yshssheeo.lkeeos`. All four retain `aiin.qokeees.okchedy`. GC has `am.4ohds.oh1c89`. The same GC core occurs on the herbal pages, with a comma before the following `9` on f23r.9.

| Nearest dark edges in TIFF pixels | Before | After |
|---|---:|---:|
| [f18v.6](https://collections.library.yale.edu/iiif/2/1006109/full/full/0/default.jpg) · `otchy.qokeees.chy` | 32 | 36 |
| [f23r.9](https://collections.library.yale.edu/iiif/2/1006118/full/full/0/default.jpg) · `[d:j]she.qokeees.y.oly` | 34 | 13, or 22 excluding the tip |
| f113r.35 · `aiin.qokeees.okchedy` | 29 | 41 |

On f113r the nearby divisions `lkeeos.aiin` and `okchedy.qotaiin` measure 42 and 27. The target's left gap rises to 39 under the darkest cutoff. This local comparison supports a separate written group here. It leaves [the f23r boundary](../../CONTINUATION_01/leaves/INK.md) open.

## The near match on the same line

Look just left of `aiin`. In `lkeeos`, two low curves precede a third with a conspicuous upward return on the right. In `qokeees` the corresponding stroke runs out much lower. **Both shapes have an opening.** Even the adjacent readings `sheeo` and `lkeeos` give the same `eeo` for visibly different endings.

As a check, a path through pale pixels escapes the bowl in `lkee[o]s`, `qokee[e]s` and `[o]kchedy` at all three cutoffs. It stays trapped in `shee[o]` and `q[o]keees`. A rule assigning every open bowl to `e` would disagree with two local readings of `o`. This is a property of the photograph. The scan cannot establish a pen lift or exclude faded ink.

The sequence occurs away from the two plant drawings. It could still name a plant mentioned in running text. A general expression or a recurring way of building groups would also fit. The useful next comparison is to mask the context and ask readers to distinguish the two endings by the right-hand return before seeing the transliterations. There is no basis here to merge or recode them.

[Measurements, native rows and hashes](measurements.txt) · [Reproduce the comparison](third.py)

Run `python third.py PACK.txt TIFF_FOLDER > measurements.txt` with the archived pack and Yale TIFFs from parts 02, 03 and 13. Distances use the closest pixel centres in hand-selected windows at grayscale below 125, rounded above. The script also checks 115 and 135. The aperture check follows four-connected pale pixels from the listed interior coordinates to a local window edge. All measurements use the TIFFs before display resizing.
