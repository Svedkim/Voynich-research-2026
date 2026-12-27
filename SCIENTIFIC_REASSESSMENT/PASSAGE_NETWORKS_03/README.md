# Passage Networks 03 · Gradual variations and recurring modifications

**20 December 2026 · Exploratory structural study for review.** The original 317 endpoint pairs yield 341 routes whose steps cost exactly the edit distance between the endpoints. At most 31 of these routes can be selected together without reusing a manuscript group. The archive includes a selection across 94 distinct lines and a check of the upper bound.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json) · [Inside the 198](../PASSAGE_NETWORKS_02/README.md) · [Original search](../PASSAGE_NETWORKS_01/README.md)

| File | What to look for |
| --- | --- |
| [Illustrated report](Voynich_Gradual_Variations.pdf) | Seven pages on alternative routes, repeated changes, longer windows and links between networks |
| [Offline explorer](Voynich_Gradual_Explorer.html) | Download the raw HTML and open it locally. Compare routes 318 and 319, then choose Character edits. |
| [Evidence and replay](Voynich_Gradual_Evidence.zip) | Inputs, scripts, full lists of routes and changes, overlap checks, successful and failed extensions, report and explorer |
| [SHA-256 checksums](SHA256SUMS) | Digests for the three downloads |

## Two routes with the same endpoints

Either middle row can connect the first and last rows. The two steps cost 1 + 3 edits through f103r.53 or 2 + 2 through f111v.5. Both endpoints also match directly. These shorter paths occur inside longer routes starting at f108r.49 group 5.

| Line and groups | Recorded passage |
| --- | --- |
| f112v.16 · 5–8 | qokey chedy qokeey qokeey |
| f103r.53 · 5–8 | qokeey chedy qokeey qokeey |
| f111v.5 · 5–8 | qokedy chedy qokeey qokeedy |
| f108v.35 · 5–8 | qokeedy chey qokeey qokeedy |

We retained original four-group passages inside prose lines. Direct matches allow at most two character edits per aligned group and four overall. To count a complete route, the two endpoints must occupy separate positions, have no direct link, and be connected by steps that add no extra edits over the direct endpoint distance. The routes can be read in either direction.

## What recurs and how far it continues

- The 230 links used in these routes contain 201 different changes between forms. We found 277 three-form patterns at the same aligned position on consecutive steps. Twenty-seven can be exhibited twice without reusing a line.
- Among 85 triples with one edit per step, the 68 distinct edit patterns include 14 that recur in different triples on separate lines inside the 198. A separate comparison found ten of the 68 in different forms on wholly new lines in other networks.
- Of 291 endpoint pairs with room for another group on at least one side, seven retain a complete gradual route. They describe four distinct five-group chains. None reaches six within the same prose lines. A separate check permitting the previous study’s admitted line turns adds one five-group chain.
- Individual links can extend farther. Both four-group windows can shift together into four other original components while the longer span still passes the length-adjusted rule. This is shared physical context across windows.

The analysis reuses the [published Passage Networks 02 archive](../PASSAGE_NETWORKS_02/) and its ZL3b-n transcription. Edit limits, overlapping positions and common forms shape these observations. No historical order, meaning, mechanism or statistical rarity is inferred. The proposed joint 37/57/43 study and Option A remain separate. Corpus v9.0 is unchanged.

## Verify and replay

Save the three downloads with SHA256SUMS and run the following on Linux with Python 3.10+, Node.js 18+ and GNU coreutils.

```sh
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Gradual_Evidence.zip extracted
cd extracted/Gradual
bash replay.sh
```

The replay regenerated the analytical tables and explorer and verified the disjoint selections. The explorer passed automated logic checks. Full browser layout was not verified.
