#!/bin/sh
set -eu
src=$1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
make() {
 magick "$src"/*"$1".tif -crop "$2" +repage -gravity North -background '#203745' -splice 0x29 -gravity NorthWest -font DejaVu-Sans -fill white -pointsize 18 -annotate +12+4 "$3" -strip "$tmp/$4.png"
}
make 1006209 750x103+420+2467 'f75v.47    qokain   olshey   qokain' 1
make 1006219 750x103+1500+2300 'f80v.31    qokain   olshey   qokain' 2
make 1006209 750x103+1220+2491 'f75v.47    ol   shedy   qokedy   qokeedy' 3
make 1006226 750x103+820+1326 'f84r.22    ol   shedy   qokedy   qokeedy' 4
make 1006209 750x103+1920+2410 "f75v.46    tol   olchedy   |   row end" 5
make 1006219 750x103+1050+2310 "f80v.31    olkain   ol   chedy   qokain" 6
magick "$tmp"/*.png -append -strip -define jpeg:extent=28KB rows.jpg
