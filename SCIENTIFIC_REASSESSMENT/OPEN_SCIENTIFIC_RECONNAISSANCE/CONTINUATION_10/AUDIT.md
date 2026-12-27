# Reading materials and audit trail

[Findings](README.md) · [Decisions for the six, with all 56 IDs retained](DECISIONS.csv) · [Original claim table](../CONSOLIDATION_THROUGH_09/CLAIMS.csv) · [SHA-256 manifest](SHA256SUMS)

Base revision [fadb8d5](../CONSOLIDATION_THROUGH_09/). The [worklist](../CONSOLIDATION_THROUGH_09/WORKLIST.md) fixes the six questions. The plans in the study folders are records of choices during this round, published with their outcomes. They have no independent registration timestamp. The decision categories summarize what each particular comparison settled.

## What the readers saw

The same two separately instructed AI readers of the same model completed four tasks in the order below. They received no prior project conversation, answer key, other reader's scores or feedback between tasks. Both had the same stimuli, so their errors can be correlated. They are not human palaeographers. The preparers knew the material. No general blindness is claimed for site selection, context, interpretation or exploratory checks.

| Study | Instructions | Exact image inputs | Returns |
|---|---|---|---|
| [H02](H02/README.md) | [Facing edges](H02/instructions.txt) | [1](H02/1.png) · [2](H02/2.png) · [3](H02/3.png) | [A](H02/readerA_H.csv) · [B](H02/readerB_H.csv) |
| [Z07](Z07/README.md) | [Contour crossings](Z07/read.txt) | [A](Z07/A.jpg) · [B](Z07/B.jpg) | [A](Z07/readerA_Z.csv) · [B](Z07/readerB_Z.csv) |
| [T07](T07/README.md) | [Curve categories](T07/read.txt) | [Guide](T07/guide.jpg) · [1](T07/set1.jpg) · [2](T07/set2.jpg) | [Both calls](T07/calls.txt) |
| [S02](S02/README.md) | [Run ends](S02/read.txt) | [1](S02/1.jpg) · [2](S02/2.jpg) · [3](S02/3.jpg) · [4](S02/4.jpg) | [A](S02/readerA_S.csv) · [B](S02/readerB_S.csv) |

[T04](T04/README.md) used shuffled annotation by an analyst with the transcriptions available. Only measurement from the annotations was separated from the pair key. [T09](T09/README.md) reproduced known masks and answers before applying the comparators. A separate critical check examined the Z07, T07 and T09 methods and limits. The formal independent review is still pending.

## Rebuild and check

The six reports supply their own replay commands. Use the project's original numbered TIFF archives from [Yale University Library, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046). The images here are measurement crops and schematic annotations of those photographs. Their source identifiers and digests are recorded in the study folders. For the additional [two-row plate](reciprocal.jpg), see [input digests](reciprocal.sha256). Python tools require Pillow, NumPy, SciPy and DejaVu Sans. For the unmodified [source pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) use SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`.

From a working copy of this directory, first verify the supplied files. Then rebuild the cross-reference and decision table. The two-row illustration uses manually located groups, with approximate horizontal extents for display. The two additional scripts check the support identities and headline counts. They do not reproduce human judgment or elicit reader responses.

```sh
sha256sum -c SHA256SUMS
python -B shared.py "$PACK" "$ARCHIVE_12" > reciprocal.sha256
python -B index.py
```

[shared.py](shared.py) joins correct standard masks to the 71 ZL pairs using the literal triple and both row IDs. [shared.csv](shared.csv) lists the two directions separately, including the duplicate use of pair 68. Empty columns flag absence from that file's clean triple list. A failed match can reflect a special code, a split or an alternate reading. [index.py](index.py) checks the six IDs against the earlier actionable flags and builds the 56-row comparison table. “Outside six” preserves the scope of this round.

No additional recovery routes, marker assignments, reserved tests or new corpus version were initiated.
