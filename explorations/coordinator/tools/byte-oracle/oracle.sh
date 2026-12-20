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
#     laid out as ../mg-compiled.sh lays them out, compiled on the one library and run;
#   - the gate's atomic programs: the ones that the gate's atomic runs compile, read from the batch script's
#     ATOMIC_COMPILER (compiler_tests/) and ATOMIC_OTHER (other_compiler_tests/), ../../climb-batch-workflow.js, in
#     the gate's order; copied into one folder, compiled there on the compiler's prelude, as the gate compiles them,
#     one after another into one caches folder that starts as a copy of the side's prelude caches, then each run
#     once. Each compile has 300 s and each run 120 s, the gate's limits. A program that is not in both trees is
#     named and left out on both sides. These alone emit an access of a cell through the transaction route and a
#     cell in a task's class (FACTS.md, F-570), which the libraries and the five programs above do not.
# Every program runs at FORTRESS_THREADS=1, as the oracle's runs always have (F-354: two runs of one program stamp
# the same classes), the atomic programs too, though the gate runs them at four. The runs save every class that the
# class loader stamps (-Dfortress.bytecodes.expanded.directory, one expanded.jar each, where the run stamped any), and
# the native wrappers' classes are kept too. So the comparison covers the classes that the code generator writes and
# those that the loader stamps for these programs. It covers nothing of walk, no refusal or message of the checker,
# the run time's own Java classes, and no program outside the set.
#
# The negative control, in place: after the comparison, jarcmp.py runs again with --flip for one jar of each earlier
# part of the set (the prelude's CompilerBuiltin, the one library's FortressLibrary, CC64MandelbrotStored's and
# MicroGptQuick's stamped classes) and for each atomic program's jar and stamped classes: each is read on the head
# side with one bit flipped, nothing on disk changing, and must then differ. It shows that those jars are compared,
# at the same path on both sides. For a change that a part of the set alone emits, also show that the oracle sees
# the change itself: a one-line change of the emitter in a scratch copy of the tree, built, then this script against
# it, must print DIFFER for the jars that hold it. At 8d7128af67, the line
#     if (route == CellRoute.TRANSACTION) mv.visitInsn(Opcodes.NOP);
# put before the transaction route's getCurrentTransaction in VarCodeGen.emitCellAccess gave "jars differing 5", the
# jars of AtomicOwnWriteNestedCompiled, AtomicThrowRevertsCompiled, AtomicTopLevelObjectVar, NestedAtomicAbortCompiled
# and nestedTransactions0, and no other jar of the 339.
#
# Needs: both trees built; the base build as worktrees.md of the fortress-repo skill describes it; both trees holding
# the programs' sources. <work-dir> is outside the base build: put it in your tree's tmp/. The script deletes
# <work-dir>/base and <work-dir>/head first, and nothing else. Nothing that it runs leaves a file in either tree: the
# parser's logs beside a library source that it parses are deleted again (../old-fortress.sh's header).
#
# Time: the two sides run one after the other. In its first measured run, each side's one-library step took 210 s and
# 244 s; the whole run was not timed. With the atomic programs, a run of 2026-12-20 on this 4-CPU machine, beside
# another agent's oracle and suite, took 31.5 minutes: each side's one-library step 454 s and 518 s, its atomic
# programs 108 s and 109 s. Expect about 15 to 35 minutes in all, more under load. Run it in the background.
#
# Output: one line for each step, "<side> <step> exit=<code> <seconds>s", each run's PASS count, and for the atomic
# programs "<side> atomic runs PASS without FAIL: <n> of <m>"; the step's output is in <work-dir>/<side>/log-<step>.txt.
# Then jarcmp.py's lines: for each jar, "same <jar>: ..." or "DIFFER <jar>: N entries (M classes), D differ, O in one
# only", with up to 20 "differs: <class>" and "in one only: <entry>" lines under it; a jar on one side only is
# "ONLY-IN-A" (base) or "ONLY-IN-B" (head). Then "TOTAL jars ..., jars differing N". Last, the negative control's
# "FLIPS n, caught m", with a line for each flip not caught; its whole output is <work-dir>/negative-control.txt.
#
# Exit: 0 if every step exited 0, no class differs and every flip was caught; 1 if a class differs; 2 for wrong
# arguments, a tree that is not built, the atomic programs not read from the batch script, a step that failed on
# either side (then read its log: a failed step writes no jar to compare), or a flip not caught.
# With -n, it checks the arguments, prints what each side would run, and exits 0 without compiling.
#
# negctl.py SRC_JAR DST_JAR beside it flips one bit in a copy of a jar, as --flip does in place.
set -u
USAGE='usage: oracle.sh [-n] <base-build> <tree> <work-dir>'
DRY=0; [ "${1:-}" = -n ] && { DRY=1; shift; }
[ $# -eq 3 ] || { echo "$USAGE" >&2; exit 2; }
TOOLS=$(cd "$(dirname "$0")" && pwd)
OLD=$TOOLS/../old-fortress.sh
WF=$TOOLS/../../climb-batch-workflow.js
built () { [ -x "$1/bin/fortress" ] && [ -e "$1/ProjectFortress/build/com/sun/fortress/Shell.class" ]; }
BASEB=$(realpath -e "$1" 2>/dev/null) && built "$BASEB" || { echo "oracle: $1 is not a built tree" >&2; exit 2; }
HEAD=$(realpath -e "$2" 2>/dev/null) && built "$HEAD" || { echo "oracle: $2 is not a built tree" >&2; exit 2; }
W=$(realpath -m "$3")
case "$W/" in "$BASEB"/*) echo "oracle: $W is inside the base build $BASEB" >&2; exit 2 ;; esac
[ "$BASEB" != "$HEAD" ] || { echo "oracle: the base build and the tree are one folder" >&2; exit 2; }

# The gate's atomic programs, "folder/name" under ProjectFortress/, in the gate's order: those in both trees.
atomic_names () { sed -n "s/^const $1 = '\([A-Za-z0-9_ ]*\)'\$/\1/p" "$WF" 2>/dev/null; }
AC=$(atomic_names ATOMIC_COMPILER) AO=$(atomic_names ATOMIC_OTHER)
[ -n "$AC" ] && [ -n "$AO" ] || { echo "oracle: ATOMIC_COMPILER and ATOMIC_OTHER not read from $WF" >&2; exit 2; }
ATOMIC=()
for p in $AC $AO; do
  case " $AC " in *" $p "*) d=compiler_tests ;; *) d=other_compiler_tests ;; esac
  if [ -f "$BASEB/ProjectFortress/$d/$p.fss" ] && [ -f "$HEAD/ProjectFortress/$d/$p.fss" ]; then ATOMIC+=("$d/$p")
  else echo "oracle: atomic program $d/$p.fss is not in both trees: left out"; fi
done

if [ $DRY = 1 ]; then
  echo "base: sources and FORTRESS_HOME $BASEB, through $OLD; caches under $W/base/"
  echo "head: sources and FORTRESS_HOME $HEAD, through $HEAD/bin/fortress; caches under $W/head/"
  echo "atomic programs (${#ATOMIC[@]}): ${ATOMIC[*]}"
  echo "then: python3 -I $TOOLS/jarcmp.py $W/base $W/head, and again with --flip for the negative control"
  exit 0
fi
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES FORTRESS_SOURCE_PATH FORTRESS_HOME
export FORTRESS_THREADS=1
FAILED=0

fx () {   # fx <caches> <fortress args...>: the side's own tree, its FORTRESS_HOME and the caches named; under timeout $TO where set
  local c=$1 t=(); shift
  [ -n "${TO:-}" ] && t=(timeout -k 5 "$TO")
  if [ "$SIDE" = base ]; then "${t[@]}" "$OLD" "$H" "$c" "$@"
  else FORTRESS_HOME="$H" FORTRESS_CACHES="$c" "${t[@]}" "$H/bin/fortress" "$@"; fi
}
xfx () {   # xfx <caches> <args...>: fx with JAVA_FLAGS=$XF and TMPDIR=$XT where set
  ( [ -n "${XF:-}" ] && export JAVA_FLAGS="$XF"; [ -n "${XT:-}" ] && export TMPDIR="$XT"; fx "$@" )
}
onefx () {   # onefx <caches> <args...>: xfx with FORTRESS_LIBRARY=one
  ( export FORTRESS_LIBRARY=one; xfx "$@" )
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
atomic () {   # the gate's atomic programs: copied, compiled on the prelude into one caches folder in order, each run once
  local A=$Q/atomic p n=0 ok=0
  mkdir -p "$A/src"; cp -a "$Q/prelude" "$A/caches"
  for p in "${ATOMIC[@]}"; do cp "$H/ProjectFortress/$p.fss" "$A/src/"; done
  cd "$A/src"
  for p in "${ATOMIC[@]##*/}"; do TO=300 step atomic-compile-$p fx "$A/caches" compile $p.fss; done
  for p in "${ATOMIC[@]##*/}"; do
    mkdir -p "$Q/exp/$p"
    TO=120 XF="$BASEFLAGS -Dfortress.bytecodes.expanded.directory=$Q/exp/$p -Xlog:verification=info:file=$Q/verif/$p.verif" step atomic-run-$p xfx "$A/caches" run $p
    n=$((n+1))
    grep -q PASS "$Q/log-atomic-run-$p.txt" && ! grep -q FAIL "$Q/log-atomic-run-$p.txt" && ok=$((ok+1))
  done
  echo "$SIDE atomic runs PASS without FAIL: $ok of $n"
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
  # the gate's atomic programs
  atomic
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
# The negative control, in place: one jar of each earlier part of the set, and every atomic program's jars.
FLIPS=(prelude/bytecode_cache/fortress.CompilerBuiltin.jar one/bytecode_cache/fortress.FortressLibrary.jar
       exp/CC64MandelbrotStored/expanded.jar exp/MicroGptQuick/expanded.jar)
for p in "${ATOMIC[@]##*/}"; do
  FLIPS+=(atomic/caches/bytecode_cache/$p.jar)
  [ -f "head/exp/$p/expanded.jar" ] && FLIPS+=(exp/$p/expanded.jar)
done
FA=(); for f in "${FLIPS[@]}"; do FA+=(--flip "$f"); done
python3 -I "$TOOLS/jarcmp.py" "${FA[@]}" base head > negative-control.txt; NEG=$?
grep '^FLIP' negative-control.txt | grep -v '^FLIP caught '
if [ $NEG = 2 ]; then echo "oracle: the negative control missed a flip; read $W/negative-control.txt"; exit 2; fi
exit $CMP
