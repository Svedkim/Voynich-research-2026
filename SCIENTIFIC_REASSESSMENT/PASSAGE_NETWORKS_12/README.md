# Passage networks 12 · Beyond the spaces

**21 December 2026 · Exploratory structural search complete.** Registered for review after [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md). The author authorized this search separately. [Quire M](../PASSAGE_QUIRE_M/README.md) is also complete. Neither changes the active corpus.

[Six-page report](Voynich_Beyond_the_Spaces_12.pdf) · [Offline explorer](Voynich_Character_Explorer_12.html) · [Evidence and code](Voynich_Character_Evidence_12.zip) · [Checksums](SHA256SUMS)

## What changes when a passage can start inside a group?

For 3,986 retained prose lines on 204 page sides, we compared strings of transliteration characters, keeping the original divisions for inspection. Both ends had to agree. The shorter span set the maximum number of insertions, deletions and substitutions. Lengths 16–19 allowed two edits, 20–24 three, 25–29 four, 30–34 five and 35 or more six. The primary comparison stayed inside individual lines and stopped at drawings and unreadable groups.

Of 92 unordered pairs of lines with at least 30 characters on each side, 44 had no prior direct four-, five- or six-group link in [Study 11](../PASSAGE_NETWORKS_11/README.md). Other search rules changed too. Of the 44, 36 still require at least one internal endpoint to reach 30 when any number of whole groups and terminal edits are allowed. In 16 of those, each chosen string occurs uniquely on its own line in all four transcription treatments. Fourteen cross pages. See `Study12/outputs/shortlist.csv`. Three rows reuse f108r.49. The selected cases share evidence.

- On f79v.8 and f81r.12, 18 identical characters appear as three versus four recorded groups. Of 686 maximal exact pairs at 16 or more characters, 73 have differing internal divisions. Thirty retain a specific difference across all four treatments.
- Pair L13 compares 35 characters on f75v.44 with 36 on f83v.14 at six edits. The first span crosses the disputed division within `qolkeey`.
- The separate continuation search found 103 maximal exact pairs at 16 or more characters crossing at least one line turn. The main reading matches 25 characters from f75v.46–47 to f80v.31. RF retains the final 24. Do not add the continuation counts to the within-line counts.

## Limits and follow-up

The 198, 57 and 43 networks can connect when only the per-group edit ceiling is removed. Their merger cannot establish that spaces are misplaced. In 12 rearrangements per control, the 92 long line pairs compare with 5–23 under group shuffling and 63–116 under adjacent-pair preservation. The latter moved fewer than 3% of group positions. Ordinary adjacent combinations remain a possible explanation. No intent, historical sequence, identity of signs, meaning or copying direction follows.

This search reuses the [pinned Study 11 evidence](../PASSAGE_NETWORKS_11/). Four treatments describe one manuscript. Two algorithms agreed on all 370,074 raw coordinates and distances. The author separately authorized photographic review of the fourteen pairs and f75v.44–47, f83v.14 and f80v.31. This release contains the character search only. Option A, Experiment 01 and the 25,140-pair design remain held.

## Inspect or replay

Open the HTML locally in a browser with JavaScript. It contains 1,306 comparisons and opens on L13. The three files named by SHA256SUMS include the original PDF and HTML from the verified evidence archive. On Linux with Python 3.11, GNU C++17 and OpenMP, use a fresh folder and run the following. The included README documents the separate checks, file conventions and optional report build.

```sh
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Character_Evidence_12.zip extracted
cd extracted/Study12
sha256sum -c SHA256SUMS
bash replay.sh
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
