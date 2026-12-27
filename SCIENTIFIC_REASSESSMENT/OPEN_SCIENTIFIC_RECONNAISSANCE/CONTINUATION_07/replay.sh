#!/bin/bash
# From this directory, give absolute or relative paths to PACK and a flat folder of numeric original images.
set -eu
pack=$(realpath "$1")
images=$(realpath "$2")
base=$(pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd "$images"; sha256sum -c "$base/images.sha256")
sha256sum -c files.sha256
for d in herbal zodiac objects photo forecast; do
 mkdir "$work/$d"
 cp "$base/$d/"*.py "$work/$d/"
done
cp objects/plates.sh "$work/objects/"
(cd "$work/herbal"; python -B after.py "$pack")
(cd "$work/zodiac"; python -B compare.py "$pack"; python -B literal.py "$pack")
(cd "$work/photo"; python -B geometry.py; python -B spacing.py "$images"; python -B views.py "$images")
(cd "$work/objects"; python -B key.py "$pack"; bash plates.sh "$images")
(cd "$work/forecast"; python -B input.py "$pack" >excerpt.txt; python -B check.py "$pack")
(cd "$work"; sha256sum -c "$base/generated.sha256")
