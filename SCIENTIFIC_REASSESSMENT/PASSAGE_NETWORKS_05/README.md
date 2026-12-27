# Passage Networks 05 · Character combinations

20 December 2026 · Structural inventory for review

[Read the six-page report](Voynich_Character_Combinations.pdf) · [Download the offline explorer](Voynich_Combination_Explorer.html) · [Evidence, source tables and replay](Voynich_Combination_Evidence.zip) · [Checksums](SHA256SUMS)

## Where the extra character fits

Four recorded forms precede exactly the same two groups, once each on four pages. The next column shows where this agreement ends. Group numbers start at one.

| Line | Groups | Variable form | Fixed neighbours | Next |
| --- | --- | --- | --- | --- |
| f112v.16 | 5–8 | qokey | chedy qokeey | qokeey |
| f103r.53 | 5–8 | qokeey | chedy qokeey | qokeey |
| f111v.5 | 5–8 | qokedy | chedy qokeey | qokeedy |
| f108v.52 | 4–7 | qokeedy | chedy qokeey | cheal |

The four forms also follow `qokeedy qokeedy` elsewhere. The earlier [gradual path](../PASSAGE_NETWORKS_03/README.md) used f108v.35 with `chey`. Here f108v.52 supplies `chedy`. Its groups 4–5 also occur in the [ASTRA comparison](../ASTRA_COMPARISON_01/README.md) of groups 3–5. Count that overlap once.

## How common is this arrangement?

Across 31,830 prose positions and 7,851 forms, two compatible single-character changes define 169,087 candidate sets. In 23,348 sets, all four forms occur somewhere in prose. Requiring the same two exact neighbours leaves **four set and context combinations** across three sets and three contexts. Two combinations feature the forms above. Neither of those two meets the stricter rule that both diagonals must be two edits long. A single substitution changes `qokedy` into `qokeey`.

The inventory also finds all 16 combinations of the specified q, k/t, e and d choices on f103r. One form occurs there only once. These results describe transcribed forms and their locations. They establish no historical equivalence, direction or rarity relative to a model.

## Check the result

Save the explorer to disk and open it with JavaScript enabled. Unzip the evidence and read Combinations/README.md for the alignment rules, exclusions, file descriptions and dependencies. From that directory run `bash replay.sh` to regenerate tables and the explorer and check their digests. The automated explorer check uses a simulated document. Live browser layout remains unchecked.

An earlier working copy provisionally used 04. [04 is the adjacent-pair reconstruction study](../PASSAGE_NETWORKS_04/README.md). The release here uses 05 in the reader, report and build sources, with updated checksums. All analytical tables are unchanged. [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md)
