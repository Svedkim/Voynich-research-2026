# Four occurrences on one line

![Two pairs separated by dal](four.jpg)

On f78r.7 the writer gives us two adjacent pairs separated by the group read as `dal`. The photograph holds the line, local parchment and exposure fixed. Inspect the sign just before the last curl of each group.

| Reading | First pair | Second pair |
|---|---|---|
| ZL, reduced RF, IT | `qokedy.qokedy` | `qokedy.qokedy` |
| Expanded RF | `qokedy.qokedy` | `qoke@152;y.qoke@152;y` |
| GC | `4ohc89.4ohc89` | `4ohc79.4ohc79` |

All four heads show light centers. The second lower bowl appears open toward the upper left. The third has a heavy descending right stroke and an apparent gap near the foot. None of the four target signs visibly touches the adjacent rows. The tail from above near number 3 passes to its left. The repeated contrast in the detailed readings can therefore occur **within one line, with clear space above and below the four signs**. This limits explanations relying solely on interline contact or a single convention for an entire page. It leaves other criteria for the distinction open. The neighboring groups and positions differ, and RF and GC may share editorial precedents.

## How this line came to attention

After seeing f75v, I looked for consecutive identical reduced forms in expanded RF while varying only `d` and `@152;`. The [nine P0 rows](runs.txt) include ten maximal runs of at least two. This was the only qualifying row with two runs. The pattern in those two pairs does not generalize even to the other pairs. Three two-member runs put the special reading first and ordinary second. The f75r.13 triple ends in the special reading. This small, selected concordance supplies examples, with no assumption of independence or inference of a two-position rule.

Run [four.py](four.py) with the [Yale 1006214 TIFF](https://collections.library.yale.edu/catalog/2002046?child_oid=1006214) from part 09 followed by the native pack, redirecting stdout to runs.txt. Uses Python, Pillow and DejaVu Sans. It verifies both hashes. The search splits at drawing breaks and literal dots after removing paragraph markers. A comma-bearing group fails exact matching. The remaining row codes are retained. The plate comes from Yale, Beinecke MS 408. The lower details were enlarged by pixel replication.
