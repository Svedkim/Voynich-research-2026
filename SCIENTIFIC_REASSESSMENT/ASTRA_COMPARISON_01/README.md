# ASTRA and the Voynich passage networks

**20 December 2026 · Structural comparison for review**  
[Valery35 source snapshot](../../06_EXTERNAL_LITERATURE/VOYNICH_SWARM/VALERY35_ASTRA_2026-12-20/README.md) · [Passage Networks 03](../PASSAGE_NETWORKS_03/README.md) · [Evidence and replay](ASTRA_comparison_replay.zip) · [Checksums](SHA256SUMS)

**The strongest overlap is a single line on f84r that connects to both faces of f108.** Two readers agree on the groups and disagree on the start of the paragraph. The strongest caution concerns coordinated changes. A conspicuous pattern of paired d differences becomes ordinary once we preserve the two adjacent pairs around the intervening group. Adjacent e lengths retain a narrower predictive signal concentrated on a single sheet.

This comparison covers selected structural claims from ASTRA 383, 500–503, 542–548, 559–568 and the later controls in 571–572. It uses the same manuscript as the original work. ZL3b and IT2a provide two readings. Independent counting can expose errors and sensitivity, but cannot turn either reading into a new manuscript. No interpretation of language, purpose, historical process or meaning is required. Corpus v9.0 remains unchanged. The separate 37/57/43 investigation is outside this comparison.

## One four-group span, two destinations

| Location | First | Second | Third | Fourth |
|---|---|---|---|---|
| f108r.48 | qokedy | qokeedy | qokeedy | |
| **f84r.22** | **qokedy** | **qokeedy** | **qokeedy** | **chedy** |
| f108v.52 | | qokeedy | qokeedy | chedy |

ZL starts an entry on f84r.22. IT places the same line in the entry starting at f84r.20. Requiring common entry starts across ZL, IT and ZL with uncertain spaces joined gives 11 shared triples by address, representing 10 distinct types. Matching on actual lines gives 13, representing 12 types. The two additions share their middle groups. Count one overlapping passage.

All three sites are in our earlier network of 198 passages. The f84r span and the overlapping f108r window ending in `lchdy` appear together on routes 116, 238, 287, 299, 310 and 312. The f108v overlap requires moving the alignment one place. The two corresponding four-group nodes never occur together on those 341 routes. The [crosswalk](coord/routes.tsv) makes the distinction explicit. Six routes reuse one comparison.

We searched the entire eligible set for this arrangement. The only observed split across two different starred pages led to f108. Preserving local pairs, at least one such split occurred in about half the ZL draws. Restricting the destinations to opposite sides of one leaf gave about 5.5% in ZL and 7.9% in IT. We chose the narrower question after seeing the example. Page-level pair frequencies leave only one possible opposite-face combination in ZL and two in IT. This is a useful test of how we define recurrence. It supplies weak evidence for a broader rule.

## Do changes in one position predict changes in another?

On f78v.8 the sequence `qokedy otedy qokain oteedy qokeedy` puts the outer two forms in reverse order after the centre, each with one extra e. We reproduced ASTRA 563's sole double increase under every spacing and interruption setting we checked. We then excluded the whole line.

1. **Do both forms change?** Match two different bases across sheets. In the same order and immediately adjacent, 435 of 2,424 ZL e/e comparisons differ in both places against 357 expected when shuffling variants within base and page. Of these, 314 move together and 121 move apart. The corresponding IT counts are 305 and 121. The directional excess weakens when sheets M4 and T6 are excluded. The reversed order gives less decisive results.
2. **Does the direction survive stronger controls?** Compare forms differing by d before final y, with one intervening group. In matching order ZL has 334 parallel versus 139 opposing changes, a difference of 195. The page-and-base shuffle expects 66. Preserving both adjacent pair distributions instead predicts 203. Reversed order and IT give the same qualitative answer. The adjacent structure already accounts for this apparent longer connection.
3. **Can we predict a neighbouring form on another sheet?** Learn from the rest of the same hand. Separate estimates for each pair of bases generally harmed prediction. Pooling the association across bases gave a small improvement for adjacent d and a larger local one for e length in Hand 3. Only 71/289 ZL and 70/293 IT Hand 3 e targets had adequate training examples. Sheet T6 supplied 5.48 of 5.73 total bits gained in ZL and 4.42 of 4.26 in IT. Outside T6 those same held-out scores almost cancel. Refitting after excluding M4 and T6 leaves 24 targets per reading, with a positive mean gain. The restricted target set differs from the original one.

The new work uses independent searches across prose lines. It does not condition the tests on the original 198 passages. [Full methods, effects, negative results and limits](coord/README.md) distinguish cross-sheet differences, local predictions and overlapping triple matches. The refits and the stronger control were selected during exploration. The reported tails are unadjusted.

## What ASTRA and our work have in common

| Source | What we could check | Evidence |
|---|---|---|
| 383 | The archive describes a reversal. We found a compatible pair at f77r.35 and f80v.8 in both readings. The note lacks the addresses needed to establish identity. | [Reconstruction](early/reversals.tsv) |
| 500–503 | We recovered the 12 frequent ZL B triples, with 42 occurrences on 38 lines. Five types and 11 occurrences fall inside our network. The exact adjacent-pair expectation is 11.47 types. Holding hand and sheet fixed weakens the selected shey/chey contrast to a scan tail of 1/9. | [Models and baselines](model/README.md) · [42-site comparison](coord/network.tsv) |
| 542–546 | ASTRA's f76v.11 and f84v.12 appear together on our route 241. Shift one group left and they appear on 235 and 252. The two ZL 543 matches with coordinated lengthening and shared continuation both use f84r.19. | [Matched windows](early/README.md) |
| 547–548 | Without opening lines, Hand 3 repeated forms gain versus lose d within the same line 26 to 6 in ZL and 27 to 11 in IT. Hand 2 gives 17 to 17 and 24 to 21. This is a separate direction-of-reading result. | [Sheet checks](early/sheet_signs.tsv) |
| 559–566 | Variable neighbours, the f78v mirror and the three-way cheey chey link reproduce. The same middle form can accompany different changes. | [Mirror checks](mirrors/README.md) · [Neighbouring forms](late/README.md) |
| 567–568 and subsequent controls | Across 87 bath paragraphs and 318 starred entries, 30 ZL and 23 IT matches compare with independent page-pair shuffle means of 28.49 and 23.07. The new f84r overlap concerns boundaries and locations. | [Controls](late/controls.tsv) · [Lines](late/triples.tsv) · [Overlap opportunities](coord/bridge_support.tsv) |

The generator counts come from ASTRA's published result tables. We independently measured the manuscript baselines and implemented the stated comparison tests. We did not rerun the third-party generators or verify every upstream stage. The study pages use different segmentation choices. Each methods note records the corresponding choices. The crosswalk uses [the earlier explorer at revision 6eaf64ce](../PASSAGE_NETWORKS_03/Voynich_Gradual_Explorer.html).

## Reproduce the comparison

Download [ASTRA_comparison_replay.zip](ASTRA_comparison_replay.zip) and extract it into a working directory. Use Python 3.12 with NumPy 2.3.5 for the tested environment. No upstream code is run. Supply the project transliteration pack or a directory containing the original [ZL3b-n.txt](https://www.voynich.nu/data/ZL3b-n.txt) and [IT2a-n.txt](https://www.voynich.nu/data/IT2a-n.txt). The [source credits](https://www.voynich.nu/transcr.html) and [upstream input hashes](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/experiments/501-503/phase503/inputs.sha256) identify the versions. A hash mismatch stops the replay. The input files are external and are not included in the comparison ZIP.

```sh
python replay.py /path/to/input_directory
```

The replay overwrites the 36 working tables and compares every file with its initial digest. The 14 archives in the separate source snapshot are unnecessary for this replay. For a check of the imported source itself, follow the snapshot's verification instructions.
