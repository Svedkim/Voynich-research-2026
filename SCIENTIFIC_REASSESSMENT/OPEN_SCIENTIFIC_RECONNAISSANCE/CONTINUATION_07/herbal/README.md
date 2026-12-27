# What comes after the two opening rows?

**A rare group recurs further down both pages. The best rival points back to the other side of f23.** These are retrospective discoveries in the transcription. Neither supplies a previously concealed prediction.

## The fourth group on f18v.4 becomes the first on f21v.7

Compare rows 3–8 on both pages. The longest shared sequence of complete groups in editorial order, allowing omissions, has three members in all five readings. In ZL the two passages share just four types. The fourth, `daiin`, falls after the other three on f18v and before them on f21v.

| ZL | First | Next | Last | Intervening fields |
|---|---|---|---|---|
| f18v | .4 `ykcho` | .6 `otchy` | .6 `s` | 9 then 2 |
| f21v | .7 `ykcho` | .7 `otchy` | .7 `s` | 2 then 0 |

On f18v.4 the first shared group comes just after `qotchy.qokay.qokchy`. On f18v.6 the last two enclose the already familiar `qokeees.chy`. On f21v.7 we read `ykcho.lchol.cho,l,chaiin.otchy.s.sheaiin`. The local sequences and their positions diverge. The adjacent `qokchy` and the rare plant comparison reuse familiar material.

[All five paths](traces.csv) · [Every strict occurrence of the first group and three ZL alternatives](locations.csv) · [Local and global counts](anchors.csv)

Only f86v3.20 adds a strict ZL `ykcho`, immediately followed by `dar`, which follows `ykcho.ydl` on f18v.4. RF and GC add f56r.6 where ZL has `ykch[o:a]`. IT also separates out the form at f27v.7 and f51r.6. Only the two focal faces in quire 3 contain it in any of the five readings. By contrast, `otchy` and `s` each occur on ten of the sixteen ZL faces. The single printed letter contributes one third of our matched sequence.

## How easily does a rival appear?

For an equal row window take .3 through .8, the last row of f21v. Each focal page supplies 38 clean ZL groups. Among 96 cross-sheet comparisons in quire 3, **29 give a longer ordered match and 19 tie**, including the focal case. Skipping arbitrary material makes order easy to recover. Dropping single-character groups leaves just two here.

After seeing `ykcho`, ask whether another sequence of three *distinct* types begins with a group at least as scarce across regular prose. In ZL the upper limit is three occurrences. Each rendering uses its own count for the focal form.

| Comparison | Qualifying ZL page pairs | What changes |
|---|---:|---|
| Quire 3, rows 3–8 | 1 of 96 | f18v/f21v alone. IT adds two rivals. |
| Quire 3, row 3 through end | 3 of 96 | `toy` on f19v/f20r and `ycho` on f19v/f23v qualify too. Longer pages offer more chances. |
| Herbal A, rows 3–8 | 6 of 3,058 | All five other pairs still qualify when single letters are removed. The focal pair drops out. |

The threshold, window and interest in a rare *first* member all reflect this discovery. The new correspondence strengthens the case for shared short material. The gaps and rivals leave little support for a longer copied passage.

[Summary](summary.csv) · [Eligible pages](eligible.csv) · [All strict ZL quire 3 pairs for rows 3–8, focal comparisons and qualifying strict rivals](pairs.csv)

## A stronger positional comparison on f23

A longer rival on the same two sheets drew attention to `tshol`. On f20v.5 it begins `tshol.folchol.otor.shol`. On f23v.6–7 start at `tshol`, skip across a drawing interruption and a row end, then find `otor.oiin.sho.shol`. Both begin the second marked paragraph. GC distinguishes the first groups as `k+oe` and `k2oe`. The proposed extension is loose.

**Turn f23 over.** A tighter comparison is already there.

| ZL | Marked paragraph | Beginning through the second shared group |
|---|---:|---|
| f23r.6 | 3 | `tshol.y,kor.qokaiin.yky.dar.okol` |
| f23v.6 | 2 | `tshol.shor.shkshy.okol` |

Both are row six, and both reach `okol` before any drawing interruption. All five renderings retain the two forms in order, with GC `k2oe` and `ohoe`. The intervening material differs throughout. ZL has six complete `tshol` occurrences in regular prose. Four open marked paragraphs, including f11r.1. An inclination to begin paragraphs is a plausible part of the explanation.

Among 1,113 comparisons on simple recto and verso page IDs at the same numbered ZL row with clean initial groups, eight share the opening group. Of 41 opportunities with both rows marked as paragraph starts after row one, only f23.6 agrees. GC and IT give the same sole match in 44 and 51 eligible cases respectively. The two RF files lack these markers. A rival without that condition is f112r/v.18, where both sides give `saiin` and then `chey` at the third ZL field. Comparing recto with verso on *different* leaves also gives three matches among 1,164 same-number marked opportunities beyond row one.

This comparison was selected after discovering the rival. The same row number gives no assurance of physical alignment, and the two sides share a leaf. Placement at a paragraph opening, a local practice, copying and a shared topic remain possible. Neither illustration is independently tied to the repeated forms.

[Six ZL occurrences and comparisons](tshol.csv) · [Recto/verso counts](recto_verso.csv) · [Shared starts and every jointly marked opportunity](matched_rows.csv) · [Different leaves](other_leaves.csv)

## Replay

Run `python -B after.py PACK` here with Python 3.10+ and the native v1 pack. The program checks its digest. ZL metadata gives quire, bifolium, Herbal and Currier A status. Page IDs must have P0 rows .1–.8 for the sequence comparison. Read in numeric order, remove paragraph marks, split at dots and drawing interruptions and accept complete ASCII alphanumeric fields only. Commas and other annotations invalidate their field. Counts between matches include those excluded fields. Positions after # start at one. Skips can cross rows, paragraphs and drawings, so the reported subsequences imply no adjacency. The longest common subsequence permits repeats. The rare-start comparison separately searches for three different types in order. The multi policy excludes one-character groups in the native encoding. Renderings describe the same ink.

The follow-up uses all P0 rows. Pair plain fNr and fNv by identical numerical locus, excluding suffixed panels. Use only clean first fields and count a paragraph start only when the raw text begins with `<%>`. Different-leaf controls compare each qualifying recto to every qualifying verso of another numbered leaf at that locus. Repeated pages, outcome selection and disparate opportunities preclude treating any fraction as a calibrated probability.

[Photographs and interval checks](../photo/README.md) · [Separate forecast](../forecast/README.md)
