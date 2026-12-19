#!/bin/bash
# oracle.sh [-n] <base-build> <tree> <work-dir>: the byte oracle. It shows that a change of the compiler that is
# meant to keep behaviour left every class file as it was. It compiles the same set of sources twice, cold, once with
# the base build and once with <tree>, and compares the class files of the two compiles, jar entry by jar entry.
#
# Each side compiles its own tree's sources: the base side the base build's, the head side <tree>'s. Each side sets
# its own FORTRESS_HOME to its own tree (the base side through ../old-fortress.sh), whatever the shell holds. If one
# tree's compiler compiled the other tree's library, each component would read its api from its own FORTRESS_HOME,
# and its jar would differ although the compiler did not change.
#
# What each side compiles, every cache in a new, empty folder under <work-dir>/<side>/:
#   - the compiler's prelude: the library order's five components (AnyType, CompilerBuiltin, CompilerLibrary,
#     CompilerAlgebra, CompilerSystem);
#   - the one library's fourteen components, by FORTRESS_LIBRARY=one junit OneLibraryComponents.test;
#   - explorations/cc64-stress's CC64Mandelbrot and CC64MandelbrotStored, compiled on the one library and run;
#   - microGPT's three quick checks (C4's MicroGptFlatQuick, the APL program's MicroGptAplQuick, C5's MicroGptQuick),
#     laid out as ../mg-compiled.sh lays them out, compiled on the one library and run.
# The five programs run at FORTRESS_THREADS=1. Their runs save every class that the class loader stamps
# (-Dfortress.bytecodes.expanded.directory, one expanded.jar each), and the native wrappers' classes are kept too.
# So the comparison covers the classes that the code generator writes and those that the loader stamps for these
# five programs. It covers nothing of walk, no refusal or message of the checker, the run time's own Java classes,
# and no program outside the five.
#
# Needs: both trees built; the base build as worktrees.md of the fortress-repo skill describes it; both trees holding
# the five programs' sources. <work-dir> is outside the base build: put it in your tree's tmp/. The script deletes
# <work-dir>/base and <work-dir>/head first, and nothing else.
#
# Time: the two sides run one after the other. In its one measured run, each side's one-library step took 210 s and
# 244 s; the whole run was not timed. Expect about 15 to 30 minutes in all (an estimate), more under load. Run it in
# the background.
#
# Output: one line for each step, "<side> <step> exit=<code> <seconds>s", and each run's PASS count; the step's
# output is in <work-dir>/<side>/log-<step>.txt. Then jarcmp.py's lines: for each jar, "same <jar>: ..." or
# "DIFFER <jar>: N entries (M classes), D differ, O in one only", with up to 20 "differs: <class>" and
# "in one only: <entry>" lines under it; a jar on one side only is "ONLY-IN-A" (base) or "ONLY-IN-B" (head).
# Last, "TOTAL jars ..., jars differing N".
#
# Exit: 0 if every step exited 0 and no class differs; 1 if a class differs; 2 for wrong arguments, a tree that is
# not built, or a step that failed on either side (then read its log: a failed step writes no jar to compare).
# With -n, it checks the arguments, prints what each side would run, and exits 0 without compiling.
#
# negctl.py SRC_JAR DST_JAR beside it flips one bit in a copy of a jar, to show that jarcmp.py catches a difference.
set -u
USAGE='usage: oracle.sh [-n] <base-build> <tree> <work-dir>'
DRY=0; [ "${1:-}" = -n ] && { DRY=1; shift; }
[ $# -eq 3 ] || { echo "$USAGE" >&2; exit 2; }
TOOLS=$(cd "$(dirname "$0")" && pwd)
OLD=$TOOLS/../old-fortress.sh
built () { [ -x "$1/bin/fortress" ] && [ -e "$1/ProjectFortress/build/com/sun/fortress/Shell.class" ]; }
BASEB=$(realpath -e "$1" 2>/dev/null) && built "$BASEB" || { echo "oracle: $1 is not a built tree" >&2; exit 2; }
HEAD=$(realpath -e "$2" 2>/dev/null) && built "$HEAD" || { echo "oracle: $2 is not a built tree" >&2; exit 2; }
W=$(realpath -m "$3")
case "$W/" in "$BASEB"/*) echo "oracle: $W is inside the base build $BASEB" >&2; exit 2 ;; esac
[ "$BASEB" != "$HEAD" ] || { echo "oracle: the base build and the tree are one folder" >&2; exit 2; }
if [ $DRY = 1 ]; then
  echo "base: sources and FORTRESS_HOME $BASEB, through $OLD; caches under $W/base/"
  echo "head: sources and FORTRESS_HOME $HEAD, through $HEAD/bin/fortress; caches under $W/head/"
  echo "then: python3 -I $TOOLS/jarcmp.py $W/base $W/head"
  exit 0
fi
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES FORTRESS_SOURCE_PATH FORTRESS_HOME
export FORTRESS_THREADS=1
FAILED=0

fx () {   # fx <caches> <fortress args...>: the side's own tree, its FORTRESS_HOME and the caches named
  local c=$1; shift
  if [ "$SIDE" = base ]; then "$OLD" "$H" "$c" "$@"
  else FORTRESS_HOME="$H" FORTRESS_CACHES="$c" "$H/bin/fortress" "$@"; fi
}
onefx () {   # onefx <caches> <args...>: fx with FORTRESS_LIBRARY=one, JAVA_FLAGS=$XF and TMPDIR=$XT where set
  ( export FORTRESS_LIBRARY=one; [ -n "${XF:-}" ] && export JAVA_FLAGS="$XF"; [ -n "${XT:-}" ] && export TMPDIR="$XT"; fx "$@" )
}
step () {
  local n=$1; shift; local t0=$(date +%s)
  "$@" > "$Q/log-$n.txt" 2>&1 < /dev/null; local e=$?
  echo "$SIDE $n exit=$e $(( $(date +%s)-t0 ))s"
  [ $e = 0 ] || FAILED=$((FAILED+1))
}
qc () {   # qc <program> <layout> [components to compile first...]: one quick check, laid out as mg-compiled.sh does
  local t=$1 k=$2 R S C c; shift 2
  R=$Q/qc-$t; C=$R/caches; mkdir -p "$R/tmp"
  case $k in
    c4)  S=$R/c4/w/src; mkdir -p "$S"; ln -sfn "$H/explorations/apl" "$R/c4/apl"; ln -sfn "$H/explorations/run-c" "$R/c4/run-c"
         cp "$H"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$H/explorations/run-c4/src/$t.fss" "$S/" ;;
    apl) S=$R/apl/x/mg; mkdir -p "$S"; ln -sfn "$H/explorations/apl/reference" "$R/apl/x/reference"; ln -sfn "$H/explorations/run-c" "$R/apl/run-c"
         cp "$H"/explorations/apl/mg/*.fsi "$H"/explorations/apl/mg/*.fss "$S/" ;;
    c5)  S=$R/c5/w/src; mkdir -p "$S"; ln -sfn "$H/explorations/apl" "$R/c5/apl"; ln -sfn "$H/explorations/run-c" "$R/c5/run-c"
         cp "$H"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$H"/explorations/run-c5/src/AdamC4.fs[si] "$S/"
         cp "$H"/explorations/run-c5/fable/lib/*.fs[si] "$H"/explorations/run-c5/fable/src/*.fs[si] "$H"/explorations/run-c5/fable/check/*.fss "$S/" ;;
  esac
  cp -a "$Q/one" "$C"
  cd "$S"
  for c in "$@"; do XT=$R/tmp XF="-Xmx4g -Xss64m -Djava.io.tmpdir=$R/tmp" step qc-$t-compile-$c onefx "$C" compile $c.fss; done
  XT=$R/tmp XF="-Xmx4g -Xss64m -Djava.io.tmpdir=$R/tmp" step qc-$t-link onefx "$C" link $t.fss
  mkdir -p "$Q/exp/$t"
  XT=$R/tmp XF="-Xmx4g -Xss64m -Djava.io.tmpdir=$R/tmp -Dfortress.bytecodes.expanded.directory=$Q/exp/$t -Xlog:verification=info:file=$Q/verif/$t.verif" step qc-$t-run onefx "$C" run $t
  rm -rf "$R/tmp"/fortress*rats 2>/dev/null
  grep -c -- '-- ALL PASS' "$Q/log-qc-$t-run.txt" | sed "s/^/$SIDE qc-$t ALL PASS lines: /"
}
side () {   # side <base|head> <tree>
  SIDE=$1 H=$2 Q=$W/$1
  rm -rf "$Q"; mkdir -p "$Q/jtmp"
  export TMPDIR=$Q/jtmp
  BASEFLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$Q/jtmp"
  export JAVA_FLAGS="$BASEFLAGS"
  local c p
  # the prelude
  mkdir -p "$Q/prelude"; cd "$Q"
  for c in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin ../Library/CompilerLibrary ../Library/CompilerAlgebra ../Library/CompilerSystem; do
    step prelude-$(basename $c) fx "$Q/prelude" compile "$H/ProjectFortress/$c.fss"
  done
  # the one library
  mkdir -p "$Q/one"
  step one-library onefx "$Q/one" junit "$H/ProjectFortress/one_library_tests/OneLibraryComponents.test"
  grep -m1 '^OK (\|^Tests run:' "$Q/log-one-library.txt"
  # the stress programs
  mkdir -p "$Q/progs" "$Q/exp" "$Q/verif"
  for p in CC64Mandelbrot CC64MandelbrotStored; do
    cp -a "$Q/one" "$Q/cc-$p"; cp "$H/explorations/cc64-stress/$p.fss" "$Q/progs/"
    cd "$Q/progs"
    step compile-$p onefx "$Q/cc-$p" compile $p.fss
    mkdir -p "$Q/exp/$p"
    XF="$BASEFLAGS -Dfortress.bytecodes.expanded.directory=$Q/exp/$p -Xlog:verification=info:file=$Q/verif/$p.verif" step run-$p onefx "$Q/cc-$p" run $p
    grep -c PASS "$Q/log-run-$p.txt" | sed "s/^/$SIDE run-$p PASS lines: /"
  done
  # the quick checks
  qc MicroGptFlatQuick c4
  qc MicroGptAplQuick apl
  qc MicroGptQuick c5 ArrayAlgebra MicroGptData MicroGpt
  echo "$SIDE verif Fail over lines: $(cat "$Q"/verif/*.verif 2>/dev/null | grep -c 'Fail over')"
  echo "$SIDE VerifyError lines: $(cat "$Q"/log-*.txt | grep -c VerifyError)"
  echo "$SIDE done"
}

mkdir -p "$W"
side base "$BASEB"
side head "$HEAD"
cd "$W"
python3 -I "$TOOLS/jarcmp.py" base head; CMP=$?
if [ $FAILED -gt 0 ]; then echo "oracle: $FAILED steps failed; read their logs under $W"; exit 2; fi
exit $CMP
