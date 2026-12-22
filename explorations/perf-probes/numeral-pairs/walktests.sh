#!/bin/bash
# walktests.sh <OUT> <rule|library|both> <test names, from the base's tests/>: each under walk, with the rule (the prototype's
# classes), with the edited library (OUT/home, made by unpair.py), or both; prints the tests that do not pass.
HERE=$(cd "$(dirname "$0")" && pwd) ; OUT=$1 MODE=$2 ; shift 2 ; B=${BASE:-/home/user/fortress-base42d}
export BASE=$B ; OPT="-Dnumeral.pairs=true" ; [ "$MODE" = library ] && OPT=""
[ "$MODE" = rule ] || export BASE=$OUT/home FORTRESS_AUTOHOME=$(realpath $OUT/home)   # the library is found by the second
mkdir -p "$OUT/w-$MODE" ; JAVA_FLAGS="-Xmx768m -Xss32m" ; export JAVA_FLAGS ; ok=0
for t in "$@" ; do
  mkdir -p "$OUT/tests" ; cp "$B/ProjectFortress/tests/$t".fs* "$OUT/tests/"      # a parse writes logs beside the program
  (cd "$OUT/tests" && "$HERE/proto.sh" walk "$OUT/w-$MODE/caches" "$OUT/proto/classes" "$OPT" $t.fss) > "$OUT/w-$MODE/$t.log" 2>&1
  rc=$? ; if [ $rc = 0 ] ; then ok=$((ok+1)) ; else echo "$MODE $t rc=$rc: $(grep -v '^Naive' "$OUT/w-$MODE/$t.log" | grep -m1 -i 'fail\|error\|FAIL' | cut -c1-200)" ; fi
done ; echo "$MODE: $ok of $# pass"
