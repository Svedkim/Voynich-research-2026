# The proposed transfer on f78v

[Nick Pelling’s argument and comparison](https://ciphermysteries.com/the-voynich-manuscript/voynich-codicology) connects a mark on f78v with the painted face on f81r. [His marked illustration](https://ciphermysteries.com/wp-content/uploads/sites/6/2008/10/f78v-next-to-f81r.jpg) identifies the region. The question here is narrow. Can these photographs distinguish contact with f81r from a mark associated with the reverse of f78?

[![The mark on f78v, the proposed source on f81r and the reverse of f78](stain.jpg)](stain.jpg)

The orange-brown spot sits below the writing on [f78v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006215). The proposed source on [f81r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006220) has several red flecks. I cannot match a distinctive constellation or outline. These two sites were selected from the proposal. Their appearance side by side supplies no independent registration.

The tempting alternative is the red headband on [f78r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006214). I mirrored f78v and compared local grayscale texture with f78r using translations only. A 650-pixel square around the target and a search of ±130 pixels around an initial horizontal offset of 140 put the target near (1497, 2727) on f78r. Two filtered versions locate it within four pixels of this point. A pale patch is visible there, well to the left of the red band. The normalized correlations are weak and a 370-pixel square gives unstable results, including peaks near the search edge. Bowing, scale differences and ink on either side all matter.

**Leave the transfer unresolved.** The reverse check supplies no secure alternative source. Nor do the colors or shapes uniquely identify contact, direction or date. This exercise does not address the independent argument from the water drawings or the original binding order.

[Registration and plate script](contact.py) · [Position estimates and peak correlations](positions.txt) · [TIFF references](../SOURCES.md). Run `python contact.py TIFF_DIRECTORY` with NumPy, SciPy, Pillow and DejaVu Sans.
