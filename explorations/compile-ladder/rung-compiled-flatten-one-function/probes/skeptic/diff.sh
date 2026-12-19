#!/bin/bash
# diff.sh <side> <tree> <skeptic-dir>: the skeptic's differential, one side. <side> base runs the base build through
# old-fortress.sh, head the tree's bin/fortress; each side starts from its own oracle side's prelude folder, or one
# library folder. The compiled tests of difflist.txt (the worktree's files) in one junit JVM; then the skeptic's
# programs, compiled and run at one thread with the loader's expanded.jar, under the prelude and the one library.
set -u
SIDE=$1 H=$(cd "$2" && pwd) S=$3
W=/home/user/fortress-compiled-flatten-one-function
OLD=/home/user/fortress-base42b/explorations/coordinator/tools/old-fortress.sh
BASEB=/home/user/fortress-base42b
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES FORTRESS_SOURCE_PATH
export FORTRESS_THREADS=1
Q=$S/diff/$SIDE; rm -rf "$Q"; mkdir -p "$Q/jtmp" "$Q/exp" "$Q/progs"
export TMPDIR=$Q/jtmp
BASEFLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$Q/jtmp"
export JAVA_FLAGS="$BASEFLAGS"
fx () { local c=$1; shift
  if [ "$SIDE" = base ]; then "$OLD" "$BASEB" "$c" "$@"; else FORTRESS_HOME="$H" FORTRESS_CACHES="$c" "$H/bin/fortress" "$@"; fi; }
step () { local n=$1; shift; local t0=$(date +%s); "$@" > "$Q/log-$n.txt" 2>&1 < /dev/null; local e=$?; echo "$SIDE $n exit=$e $(( $(date +%s)-t0 ))s"; }
cp -a "$S/oracle/$SIDE/prelude" "$Q/tests"
L=(); while read -r t; do L+=("$W/ProjectFortress/compiler_tests/$t"); done < "$S/difflist.txt"
cd "$W/ProjectFortress/compiler_tests"
step tests fx "$Q/tests" junit "${L[@]}"
grep -a -m3 '^OK (\|^Tests run:\|^FAILURES' "$Q/log-tests.txt"
grep -a '^[0-9]*) ' "$Q/log-tests.txt" | sed 's/(com.sun.*//' | sed "s|^|$SIDE failed |"
cp "$S"/progs/*.fs? "$Q/progs/"; cd "$Q/progs"
for lib in prelude one; do
  C=$Q/p-$lib; cp -a "$S/oracle/$SIDE/$lib" "$C"
  if [ $lib = one ]; then export FORTRESS_LIBRARY=one; P="SkTupleSites SkVarargs SkVarargsObject"; else unset FORTRESS_LIBRARY; P="SkTupleSites"; fi
  for p in $P; do
    step $lib-compile-$p fx "$C" compile $p.fss
    mkdir -p "$Q/exp/$lib-$p"
    JAVA_FLAGS="$BASEFLAGS -Dfortress.bytecodes.expanded.directory=$Q/exp/$lib-$p" step $lib-run-$p fx "$C" run $p
    grep -a -c '^PASS' "$Q/log-$lib-run-$p.txt" | sed "s/^/$SIDE $lib-run-$p PASS lines: /"
  done
  step $lib-compile-SkTupleVarExport fx "$C" compile SkTupleVarExport.fss
  step $lib-compile-SkTupleVarImport fx "$C" compile SkTupleVarImport.fss
  step $lib-run-SkTupleVarImport fx "$C" run SkTupleVarImport
  grep -a -c '^PASS' "$Q/log-$lib-run-SkTupleVarImport.txt" | sed "s/^/$SIDE $lib-run-SkTupleVarImport PASS lines: /"
done
unset FORTRESS_LIBRARY
echo "$SIDE done"
