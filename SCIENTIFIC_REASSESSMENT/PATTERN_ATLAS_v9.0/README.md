# Voynich Pattern Atlas

**16 December 2026 · Senior v9.0 · Separate investigation for author review**

Across 27,314 ordinary within-line joins, adding the previous ending improved next-initial accuracy from 25.87% to 30.09%. The average probability score improved on all 50 physical sheets. Exact spelling remained difficult. A group is a transcription unit. The analysis leaves its historical identity open.

| Deliverable | How to use it |
| --- | --- |
| [Author’s report](Voynich_Pattern_Atlas_Report.pdf) | Seven pages of findings, examples and limitations |
| [Offline Atlas and coverage map](Voynich_Pattern_Atlas.html) | Download the raw file and open locally in a browser. Search all 3,986 retained lines. |
| [Searchable evidence table](Voynich_Pattern_Atlas_Table.csv) | 311 measurement rows including controls and overlapping views |
| [Public replay archive in two parts](replay/) | Reassemble with the [Python script](restore_replay.py) below. |

## Recover the public ZIP

Keep the numbered parts in the replay subfolder beside the script. In a local checkout, run this command from the Atlas folder.

```sh
python3 restore_replay.py
```

The script requires Python 3.8 or later and no extra packages. It checks the public SHA-256 and all 273 entries, leaving any existing archive intact. The parts are consecutive byte ranges. Concatenating them in numerical order gives the same ZIP.

The public **Voynich_Pattern_Atlas_Replay.zip** is 75,063,322 bytes. Its SHA-256 is `5d64c59b5d8af555e984fa272444a9e6bf57b054d3108dc7fd6881028b3d3511`. [SHA256SUMS](SHA256SUMS) covers the three standalone files, this guide, the script and each numbered part.

## Replaying the comparison studies

Read `PUBLIC_REPLAY.md` inside the assembled ZIP before running an analysis. The public edition links to the pinned editions of seven GITenberg sources and the NLTK corpus. It excludes two raw books, 15 normalised extracts, two Emma variants and 17 encoded streams. It preserves the independent board and calendar controls and the Voynich data. The 73 affected evidence tables retain their scores or exact-match indicators without reproducing the book passages.

The report, Atlas and evidence table above are unchanged. Only a local replay requires the omitted texts. The guide describes online and offline preparation. The archive includes the original source hashes, a local input check and a separate checksum list for the public package.

The earlier 305-entry archive had SHA-256 `8ddeb40aae5e92ddf121912516cd3842811835c0f9d855fc3ae1f20ff643e46a`. The public parts assemble only the revised edition. Do not mix them with older parts.

The project’s previous [Boundary and Interior investigation](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/) and [Grey Mass investigation](../GREY_MASS_INVESTIGATION_v9.0/) remain separate. The authoritative corpus and its navigation are unchanged.
