#!/bin/bash
# oracle.sh <side> <tree> <work-dir>: one side of K1's byte oracle (the compiler architecture review, section 3.1).
# <side> base runs the batch's base build through old-fortress.sh; <side> head runs <tree>'s own bin/fortress.
# Every cache starts empty in <work-dir>/<side>/: the library order's five prelude components, the one library's
# fourteen (OneLibraryComponents.test), CC64Mandelbrot and CC64MandelbrotStored compiled cold against a copy of the
# one library's folder, and the three quick checks laid out as mg-compiled.sh lays them out, fixed folder names.
# The two stress programs and the three quick checks run at FORTRESS_THREADS=1 with the loader's expanded.jar and
# the verifier's log.
set -u
SIDE=$1 H=$(cd "$2" && pwd) W=$3
OLD=/home/user/fortress-base42b/explorations/coordinator/tools/old-fortress.sh
BASEB=/home/user/fortress-base42b
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES FORTRESS_SOURCE_PATH
export FORTRESS_THREADS=1
Q=$W/$SIDE; rm -rf "$Q"; mkdir -p "$Q/jtmp"
export TMPDIR=$Q/jtmp
BASEFLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$Q/jtmp"
export JAVA_FLAGS="$BASEFLAGS"
fx () {   # fx <caches> <fortress args...>
  local c=$1; shift
  if [ "$SIDE" = base ]; then "$OLD" "$BASEB" "$c" "$@"
  else FORTRESS_HOME="$H" FORTRESS_CACHES="$c" "$H/bin/fortress" "$@"; fi
}
onefx () {   # onefx <caches> <args...>: fx with FORTRESS_LIBRARY=one, JAVA_FLAGS=$XF and TMPDIR=$XT where set
  ( export FORTRESS_LIBRARY=one; [ -n "${XF:-}" ] && export JAVA_FLAGS="$XF"; [ -n "${XT:-}" ] && export TMPDIR="$XT"; fx "$@" )
}
step () { local n=$1; shift; local t0=$(date +%s); "$@" > "$Q/log-$n.txt" 2>&1 < /dev/null; local e=$?; echo "$SIDE $n exit=$e $(( $(date +%s)-t0 ))s"; }

# O-1a, the prelude
mkdir -p "$Q/prelude"; cd "$Q"
for c in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin ../Library/CompilerLibrary ../Library/CompilerAlgebra ../Library/CompilerSystem; do
  step prelude-$(basename $c) fx "$Q/prelude" compile "$H/ProjectFortress/$c.fss"
done
ls "$Q/prelude/bytecode_cache"
# O-1b, the one library
mkdir -p "$Q/one"
step one-library onefx "$Q/one" junit "$H/ProjectFortress/one_library_tests/OneLibraryComponents.test"
grep -m1 '^OK (\|^Tests run:' "$Q/log-one-library.txt"
# O-1c and O-2, the stress programs
mkdir -p "$Q/progs" "$Q/exp" "$Q/verif"
for p in CC64Mandelbrot CC64MandelbrotStored; do
  cp -a "$Q/one" "$Q/cc-$p"; cp "$H/explorations/cc64-stress/$p.fss" "$Q/progs/"
  cd "$Q/progs"
  step compile-$p onefx "$Q/cc-$p" compile $p.fss
  mkdir -p "$Q/exp/$p"
  XF="$BASEFLAGS -Dfortress.bytecodes.expanded.directory=$Q/exp/$p -Xlog:verification=info:file=$Q/verif/$p.verif" step run-$p onefx "$Q/cc-$p" run $p
  grep -c PASS "$Q/log-run-$p.txt" | sed "s/^/$SIDE run-$p PASS lines: /"
done
# O-1c and O-2, the quick checks, laid out as mg-compiled.sh lays them out
qc () {
  local t=$1 k=$2 R S C; shift 2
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
  local c
  for c in "$@"; do XT=$R/tmp XF="-Xmx4g -Xss64m -Djava.io.tmpdir=$R/tmp" step qc-$t-compile-$c onefx "$C" compile $c.fss; done
  XT=$R/tmp XF="-Xmx4g -Xss64m -Djava.io.tmpdir=$R/tmp" step qc-$t-link onefx "$C" link $t.fss
  mkdir -p "$Q/exp/$t"
  XT=$R/tmp XF="-Xmx4g -Xss64m -Djava.io.tmpdir=$R/tmp -Dfortress.bytecodes.expanded.directory=$Q/exp/$t -Xlog:verification=info:file=$Q/verif/$t.verif" step qc-$t-run onefx "$C" run $t
  rm -rf "$R/tmp"/fortress*rats 2>/dev/null
  grep -c -- '-- ALL PASS' "$Q/log-qc-$t-run.txt" | sed "s/^/$SIDE qc-$t ALL PASS lines: /"
}
qc MicroGptFlatQuick c4
qc MicroGptAplQuick apl
qc MicroGptQuick c5 ArrayAlgebra MicroGptData MicroGpt
echo "$SIDE verif Fail over lines: $(cat "$Q"/verif/*.verif 2>/dev/null | grep -c 'Fail over')"
echo "$SIDE VerifyError lines: $(cat "$Q"/log-*.txt | grep -c VerifyError)"
echo "$SIDE done"
