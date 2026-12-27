# The sign called g at the ends of lines

[![Four separate final signs opposite other endings on the same pages, plus two comparisons](endings.jpg)](endings.jpg)

**A recurring graphic form is visible. Its status as a separate word is unclear.** In the first four details on the left, the final mark has a small upper turn or loop, a bowl opening or closing to the left and a descending stroke on the right. The stroke can sweep a long way back to the left. In f23v.9 it reaches towards the line below. The details opposite show similar forms after other signs without a firm transcription boundary. On f23r.2 the first and last signs in `dain,g` make a useful comparison. Both have two rounded parts. The last carries a conspicuous descending tail.

The best comparison keeps the preceding sign fixed. On f18r the same `r` followed by `g` ends both `chor.g` on line 11 and `ytcharg` on line 3. **The latter is also visibly separated.** In these two images there are about 8 and 4 clear horizontal pixel columns respectively between the main bodies. The direction agrees with the editorial distinction. A difference this small, with a different length and tilt to the preceding stroke, cannot establish two kinds of boundary. Neither the four isolated readings nor any score that counts them as words can settle the issue.

An end flourish or a position-dependent form could travel with a writing habit. A separate sign that happens to occur at line ends remains possible. The small control on f17r.6 has a faint tailed form after a dark stroke. Its upper turn is much less clear. ZL and RF read `cheteg`, IT `chekeg`. The four target endings are all `.g` in ZL, RF and IT. GC marks the corresponding positions with an asterisk. These witnesses read the same ink.

## Check the photographs

Yale, Beinecke MS 408 · [f18r](https://collections.library.yale.edu/iiif/2/1006108/full/full/0/default.jpg) · [f18v](https://collections.library.yale.edu/iiif/2/1006109/full/full/0/default.jpg) · [f23r](https://collections.library.yale.edu/iiif/2/1006118/full/full/0/default.jpg) · [f23v](https://collections.library.yale.edu/iiif/2/1006119/full/full/0/default.jpg) · [f17r](https://collections.library.yale.edu/iiif/2/1006106/full/full/0/default.jpg) · [Project pack and image source](../../SOURCES.md)

The [script](endings.py) uses the original TIFFs and writes the plate. [The log](endings.txt) lists hashes, crop origins and dimensions. Pass one or two folders with the TIFFs. All images are upright at a single enlargement.

```sh
python endings.py TIFF_DIRECTORY > endings.txt
```

For the two `r` comparisons I marked an approximate horizontal split and a vertical window including both bodies, excluding the long descending tails. Within 30 pixels either side, I smoothed green levels by 0.9 pixel and counted consecutive columns around the split with no pixel more than 35 levels darker than the window median. Thresholds of 25 and 45 give ranges of 7–8 and 3–5. The bars show the flanking ink positions. This measures horizontal projection, which can be smaller than the nearest distance between the actual strokes.
