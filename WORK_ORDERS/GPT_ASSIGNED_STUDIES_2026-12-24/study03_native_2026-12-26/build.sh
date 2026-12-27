#!/bin/sh
set -eu
python3 -B pack/runtime.py image
gcc -O3 -std=c11 -fPIC -shared -Wall -Werror pack/native.c -o image/lib/native.so -l:libtiff.so.6
ldd image/lib/native.so | awk '/=> \//{print $3}' | while read -r n; do
    target="image/lib/x86_64-linux-gnu/${n##*/}"
    if test -e "$target"; then cmp "$n" "$target"; else cp -L "$n" "$target"; fi
done
PYTHONPATH=pack python3 -B -c "from runtime import *;print(digest(Path('image')))"
