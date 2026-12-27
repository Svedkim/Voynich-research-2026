#!/bin/bash
# ImageMagick 7.1.1, original TIFF directory as argument. All crop coordinates are in native pixels.
set -eu
for row in A B; do
 if [ "$row" = A ]; then
  scan=1037112
  crop=2280x760+110+149
  bands='rectangle 474,674 1640,760 rectangle 1640,719 2280,760 rectangle 2170,0 2280,135'
  labels='rectangle 485,163 712,289 rectangle 814,239 939,319 rectangle 1012,225 1170,350 rectangle 1242,265 1407,349 rectangle 1606,232 1747,349 rectangle 1943,200 2113,341'
  hold='rectangle 550,411 2020,464'
 else
  scan=1006247
  crop=2340x650+338+83
  bands='rectangle 225,551 1450,650 rectangle 1450,549 1836,650 rectangle 1836,499 2110,650 rectangle 2100,553 2180,650'
  labels='rectangle 244,93 414,213 rectangle 497,129 645,207 rectangle 655,145 737,226 rectangle 820,103 922,197 rectangle 1013,223 1107,301 rectangle 1151,211 1254,298 rectangle 1420,23 1575,124 rectangle 1629,85 1728,174 rectangle 1789,71 1911,168 rectangle 1973,43 2131,181'
  hold='rectangle 280,343 2320,395'
 fi
 convert "$1/$scan.tif" -crop "$crop" +repage -strip -quality 93 "$row-full.jpg"
 convert "$1/$scan.tif" -crop "$crop" +repage -fill '#eeeae2' -draw "$bands" -fill '#47586b' -draw "$labels" -strip -quality 93 "$row-map.jpg"
 convert "$1/$scan.tif" -crop "$crop" +repage -fill '#eeeae2' -draw "$bands $labels $hold" -strip -quality 93 "$row-parts.jpg"
done
