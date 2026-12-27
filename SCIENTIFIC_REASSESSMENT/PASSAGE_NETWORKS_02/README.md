# Passage Networks 02 · Inside the 198 passages

**20 December 2026 · Exploratory structural study for review.** The most connected passage has 13 direct matches. A different passage with just five partners connects two parts of the network. Removing it separates the other 197 passages into sets of 138 and 59. A literal feature of the third group distinguishes the two sets under the published rule.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json) · [Passage Networks 01](../PASSAGE_NETWORKS_01/README.md)

| File | What to open |
| --- | --- |
| [Illustrated report](Voynich_Network_198.pdf) | Seven pages covering central passages, branches, bridges, gradual variation and sensitivity to the matching rule |
| [Interactive map](Voynich_Network_198.html) | Download the raw HTML and open it locally. Select **Main junction**, then **Remove selected**. Reset to inspect the original pair and alternative paths. |
| [Evidence and replay](Voynich_Network_198_Evidence.zip) | Passage and link tables, full source locations, independent analyses, checks, code and the two files above |
| [SHA-256 checksums](SHA256SUMS) | Exact digests for the three deliverables |

## What holds the network together?

Each passage is a four-group window inside a prose line. Direct partners share no group positions. We allowed up to two transcribed character edits per aligned group and four overall. Of 19,503 possible pairs among the 198 passages, 325 match directly. The other connections require intermediaries.

| Line and groups | Recorded passage | Observation |
| --- | --- | --- |
| f84r.22 · 5–8 | `shedy qokedy qokeedy qokeedy` | 13 direct partners. Removing this passage leaves the other 197 connected. |
| f84v.14 · 5–8 | `otedy okedy okedy qokedy` | All routes between the 138 and 59 pass through this junction. |
| f108r.48 · 8–11 | `otedy qokedy qokeedy qokeedy` | Shortest mean distance to the remaining passages at 4.69 links. |

**Group three.** All 59 passages on one side contain `ch` or `sh` in that position. None of the 138 on the other side do. The two links crossing the distinction both compare `okedy` with `chedy`. We noticed this pattern after examining the graph. Those same characters enter the matching rule. Raising the total allowance to five edits adds one direct bypass among the original disjoint windows. Reducing it to three leaves a largest connected set of only 25.

**Branches and bridges.** Removing ends repeatedly leaves 125 passages and 252 links. The other 73 passages form 44 branches. Of the 80 links whose individual removal disconnects the network, the largest split comes from removing pair 23528 between f103v.14 groups 5–8 and f116r.23 groups 4–7. It separates 21 passages from 177.

## Where the original example fits

| Location | Recorded passage | Edits from preceding row |
| --- | --- | ---: |
| f82r.17 · 2–5 | `qoteey chedy qokeeey qokedy` | — |
| f103r.53 · 5–8 | `qokeey chedy qokeey qokeey` | 3 |
| f112v.16 · 5–8 | `qokey chedy qokeey qokeey` | 1 |
| f108r.49 · 5–8 | `qokeo lchedy qokey qokeey` | 3 |

The seven edits sum to the direct distance between the endpoints. Two shorter routes cost the same. Among 19,090 disjoint endpoint pairs without a direct link, 2,547 admit a route that moves progressively closer to the other endpoint and farther from the first. Of these, 317 admit a route with no extra edits. Every one of those 317 pairs is at most three links apart by its shortest route.

## Evidence boundaries

The windows cover 607 distinct group positions on 132 lines and 42 pages. Of 198 starts, 109 share material with at least one other window. The largest selection without reuse contains 136 starts. The largest connected set shared by every maximum-size selection contains 37 starts and 56 links. This only describes stability under the overlap check. The first comparison with the 57- and 43-passage networks appears on page 6. The proposed follow-up extending the windows is separate.

This study reuses the [Passage Networks 01 evidence at its original revision](../PASSAGE_NETWORKS_01/) and the same project transcription. Alternative readings describe the same manuscript. These descriptive results establish no historical direction, meaning, mechanism or statistical rarity. Option A remains separate. Corpus v9.0 is unchanged.

## Verify and replay

Save the three files and SHA256SUMS together. On Linux with Python 3.10 or newer, Node.js 18 or newer and GNU coreutils, run the following commands.

```sh
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Network_198_Evidence.zip extracted
cd extracted/Network02
bash replay.sh
```

The included README explains the tables. Start with nodes.csv, links.csv, junction_links.csv and gradients/paths.csv. The replay checks the analytical outputs and the interactive logic. Browser layout was not independently verified.
