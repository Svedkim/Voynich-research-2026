#!/bin/sh
# ImageMagick 7, source directory contains the two native TIFFs.
set -eu
src="$1"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
crop() {
 magick "$src"/*"$1".tif -crop "$2" +repage -rotate "$3" +repage -crop "$4" +repage -gravity Center -background '#ffffff' -extent 370x156 -resize 200% -background '#203745' -gravity North -splice 0x36 -fill white -font DejaVu-Sans -pointsize 19 -gravity NorthWest -annotate +12+5 "$5" -strip "$tmp/$6.png"
}
crop 1006203 190x450+7910+867 -68 355x141+75+80 'Cancer  .1     Outer' 1
crop 1006203 320x290+6775+1180 56 360x156+20+140 'Cancer  .34     Innermost' 2
crop 1006204 355x135+2105+790 0 355x135+0+0 'Leo  .20     Intermediate' 3
crop 1006204 370x550+1840+1730 115 355x156+120+210 'Leo  .33     Innermost' 4
magick montage "$tmp"/*.png -tile 2x2 -geometry +3+3 "$tmp"/joined.png
magick "$tmp"/joined.png -resize 58% -strip -define jpeg:extent=28KB pairs.jpg
