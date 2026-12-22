#!/bin/bash
# e0-trace.sh: which files of the caches folder each command reads and writes, by strace, over one private folder.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
fresh e0 ; cd "$P/order" ; OUT=$X/e0 ; rm -rf "$OUT" ; mkdir -p "$OUT"
t () { local n=$1 ; shift
  FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/e0 JAVA_FLAGS="$FLAGS" \
    strace -f -qq -e trace=openat,creat,unlink,rename -o "$OUT/$n.st" "$BASE/bin/fortress" "$@" > "$OUT/$n.out" 2>&1
  echo "== $n: fortress $* -> exit $?" ; grep -v '^\s*at ' "$OUT/$n.out" | tail -3 | cut -c1-200
  python3 -I "$S/tally.py" "$OUT/$n.st" "$X/c/e0" ; }
t compile1   compile UseShapes.fss
t compile2   compile UseShapes.fss
t run1       run UseShapes
t link1      link UseShapes.fss
t run2       run UseShapes
t typecheck  typecheck UseShapes.fss
t parse      parse UseShapes.fss
t api        api UseShapes.fss
t walk1      walk UseShapes.fss
t walk2      walk UseShapes.fss
