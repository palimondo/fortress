#!/bin/bash
# mkpatch.sh <tree>: write sized-kernels.patch beside this file, the difference between the shadow's sources
# with the three patches of slices 3 and H (tmp/sb/shadow-src-B3, made by: run.sh <tree> shadow B3 <the three>)
# and the shadow's sources as edited (tmp/sb/shadow-src-LH).
set -eu
T=$(cd "$1" && pwd); HERE=$(cd "$(dirname "$0")" && pwd); R=$T/tmp/sb; G=$R/mkpatch
rm -rf "$G"; mkdir -p "$G"; cp -a "$R/shadow-src-B3/ProjectFortress" "$G/"
( cd "$G" && git init -q . && git add -A && git -c user.name=probe -c user.email=probe@example.invalid commit -qm base )
cp -a "$R/shadow-src-LH/ProjectFortress" "$G/"
( cd "$G" && git add -A && git diff --cached ) > "$HERE/sized-kernels.patch"
grep -c '^+' "$HERE/sized-kernels.patch"
