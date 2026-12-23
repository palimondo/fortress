#!/bin/bash
# fill-caches.sh <tree> <caches> <scratch>: a caches folder that holds the one library's interfaces as <tree>'s
# checker analyses them, by a compile of RatioNothing.fss from an empty folder: enough to compile a program, as a
# compile reads no jar of the library (F-588), not to run one.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$3/empty" ; rm -rf "$2"
"$HERE/compile-one.sh" "$1" "$3/empty" "$3" - "$HERE/../programs/RatioNothing.fss" && mv "$3/caches" "$2"
