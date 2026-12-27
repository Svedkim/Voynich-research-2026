# How much of the match is on the page?

[![Details of f18v and f23r from Yale MS 408](details.jpg)](details.jpg)

**The three little curves hold up.** In both top details, after the paired uprights of EVA `k` there are three low curves before the much taller curl of `s`. As a check, compare the same ending without the uprights in `qoeees` on f18v.2, and the two low curves before `y` in `qokeey` on f23r.4. ZL, IT and both RF versions give `qokeees` twice. The RF versions are related. GC preserves `4ohds` in both.

**The right boundary is less secure.** GC gives `4ohds,9` on f23r.9. The comma is worth keeping. Look at the small upturn just before the separate `y` in the bottom right detail.

| Nearest dark edges in source pixels | Before `qokeees` | After `qokeees` |
|---|---:|---:|
| f18v.6, followed by `chy` | 32 | 36 |
| f23r.9, followed by `y.oly` | 34 | 13 including the tip, 22 excluding it |

The next gap, between `y` and `oly`, is 28 px. The same EVA adjacency `s.y` in `ychoees.ykchy` on f18v.5 spans 46 px. The figures support a shared stretch of writing more securely than a shared free-standing word.

**The raised marks differ.** On f18v.3 the mark comes down toward a dark horizontal stroke. On f23r.8 the horizontal stroke is faint and broken in the photograph. Expanded RF gives `qok{ch'}y` versus `qokshy`, GC `4oh59` versus `4oh29`. A visually related pattern survives. Exact identity depends on the code.

The fourth pair shows a related difficulty. At `k` to `sh`, f18v.2 `okshy` has 12 px and f23r.9 `ok,shy` has 22. RF and GC join the latter, IT separates it. The nearby variants reuse much of the same writing, so the apparent matches carry less independent weight than a list of words suggests.

[Full f18v](https://collections.library.yale.edu/iiif/2/1006109/full/full/0/default.jpg) · [Full f23r](https://collections.library.yale.edu/iiif/2/1006118/full/full/0/default.jpg) · [Native rows, hashes and sensitivity](checks.txt) · [Crop and measurement script](compare.py)

The third indexed occurrence at f113r.35 is outside this photographic comparison. Run `python compare.py PACK.txt TIFF_FOLDER > checks.txt` with the project's native pack and Yale TIFFs from parts 02 and 03. Manual windows isolate opposing edges. Distances are minima between pixel centers at grayscale below 125, with 115 and 135 also reported. X is horizontal separation of the extreme dark pixel centers. The tip check excludes x ≥ 1440 in the left window. The scans cannot resolve every faint connection.
