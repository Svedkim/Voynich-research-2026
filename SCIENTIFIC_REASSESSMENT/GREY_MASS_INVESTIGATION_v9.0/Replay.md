# Materials, scope and replay

**Senior programme · 16 December 2026 · Exploratory investigation against active v9.0.** Parent revision [119049b](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-119049b8c7). [Corpus index](../../01_CANONICAL_CORPUS/CURRENT/v9.0-parts/INDEX.json) for the approved JSON with SHA-256 `8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979`. [Combined synthesis](../COMBINED_SCIENTIFIC_SYNTHESIS_v9.0/README.md) and [Senior photographic review](../SENIOR_GOBLIN_REVIEW_v9.0/Results_2026-12-16/README.md) supply the motivating examples. Relevant register entries include r13–14, r35–39, r115, r151–160, r324, r347, r351 and r373.

The five investigations and the critical audit used six specialist agents. The comparison panel and synthesis were added by the coordinating investigator. They share inputs and a model background. Prior signals were known. The anonymous transfer design was recorded before its scoring. The programme overall was exploratory. Every result concerns a specified reading or comparison, with no multiplicity-adjusted discovery claim. No new image scoring, decipherment, corpus installation or alteration of earlier results took place.

## Project inputs

Use the project’s existing numbered input copies. Their SHA-256 values are below. The scripts resolve the original numbered filenames. No coordinate file is needed. Step 4A contains 3,986 retained lines on 204 page sides, including 1,084 on 23 sides in quire T. All means labelled “full” within this investigation refer to those retained lines, subject to the filters in each module. Labels and other excluded inscriptions could differ.

| Input | Digest |
|---|---|
| 01 · Step 4A line records v0.6 | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| 02 · Step 4B token types v0.7 | `d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a` |
| 04 · Transliteration corpus pack v1 | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |
| 05 · IVTFF parser | `c06aa81fa1a41c8d716e5da0653013b568a00ca9ae17a4be4e7f1bfac612fe85` |

## Comparison texts

[Public source manifest](public_inputs.json) pins the repositories, commit IDs, filenames and Git blob IDs. [Preparation](prepare.py) retrieves only those public editions or uses offline staged copies. [Extraction](extract.py) shows the exact text boundaries. The original GITenberg files are decoded as Latin-1, including the ASCII subset. The six raw blobs and the NLTK archive were checked locally against their Git IDs. All fourteen normalized outputs were reproduced from these staged inputs and checked against [their digests](References.sha256). Online retrieval uses raw.githubusercontent.com and requires network access. The external texts are not redistributed here.

| Text | Source and treatment |
|---|---|
| Latin prose | Caesar corpus, *Gallic War* [I–IV](https://www.gutenberg.org/ebooks/218) and [V–VIII](https://www.gutenberg.org/ebooks/18837). Consecutive books joined. |
| Finnish poetry | [Kalevala](https://www.gutenberg.org/ebooks/7000), beginning with the first rune. |
| Middle English cookery | [The Forme of Cury](https://www.gutenberg.org/ebooks/8102), principal recipe roll. Omit standalone uppercase headings and paragraphs beginning with numbered note cues. Strip remaining bracketed material. |
| French cookery | [Le Viandier de Taillevent](https://www.gutenberg.org/ebooks/26567), after the table through the end of the treatise, removing page tags. |
| English cookery | Robert May, [The Accomplisht Cook](https://www.gutenberg.org/ebooks/22790), first section to first FINIS. |
| Narrative English | [NLTK Project Gutenberg selections](https://www.nltk.org/book/ch02.html), the nine texts by Austen, Bryant, Chesterton, Edgeworth and Melville. |

These are edited textual witnesses, including editorial normalization and possible heading or note remnants. They do not preserve the original layout or every abbreviation. They illustrate several informative contrasts. The sample is neither random nor representative of the world's language or writing systems. Lowercase Unicode letter sequences, allowing internal straight apostrophes, define the reference words. The Q20 panel uses the middle 10,093 tokens and its own six-sheet stencil. The anonymous transfer test takes the first 32,052 or 9,992 and uses the corresponding full or short manuscript layout. Different coverage limits the interpretation of raw scores.

## Running the package

Use a working copy. Scripts regenerate result tables. Python 3.12, NumPy 2.3.5 and a C++17 compiler were used. For the avoidance study, standard library implementations of random draws may differ. Set SRC to the directory of the four numbered manuscript inputs. Run from the report root.

```sh
sha256sum -c SHA256SUMS
SRC=/absolute/path/to/project_sources
LINES=$(find "$SRC" -maxdepth 1 -name '01-*.jsonl' -print -quit)
python prepare.py
python levels/Levels.py "$SRC"
python critical/challenge.py "$SRC"
python variants/variants.py "$SRC"
python map/map.py "$SRC"
python grammar/transfer.py "$LINES" refs
python grammar/interiors.py "$LINES"
(cd avoid && python replay.py "$LINES" 1999 && python summarize.py "$LINES")
(cd panel && python panel.py "$LINES" ../refs && python edges.py "$LINES" ../refs && python retention.py "$LINES" ../refs && python chart.py)
```

`panel/edges.py` loads the input parsing functions in `critical/challenge.py`. The panel test uses ordered pairs within retained lines. The map and grammar studies split at drawing interruptions, while the full recurrence counts include marked gaps inside a line. There are no such markers in Q20. The avoidance study conditions on recorded transitions and uses temporary draw tables generated by its replay script. Role scores and uncertainty summaries reuse occurrences and training sets. Treat Monte Carlo intervals as descriptions of the stated controls, not as historical population limits.

The provisional entry definitions differ intentionally. The levels study lets the final star segment run to page end. The map excludes the unstarred tails documented in the earlier transition studies. The common within-line and page-side results do not rely on either assignment.
