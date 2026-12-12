#!/bin/bash
# run.sh <tree> <mode> [args]: slice 3 of the unboxing plan (REPORT.md beside this file), the class loader's
# specialised instance.  A copy of perf-probes/unboxed-store/run.sh, extended: the unhacked programs on a floor
# tree (F0 or F1, explorations/perf-probes/unboxing-plan/PLAN.md, section 2), variants made of a library copy
# (lib-<l>), a class-path shadow (shadow-<s>) and JVM flags.  It writes only under <tree>/tmp/ub3/, except
# that the mode lib applies a patch of this folder to the tree for its compile and takes it off again.
#   lib base            tmp/ub3/lib-base: a copy of <tree>/default_repository/caches-one (the one library's jars).
#   lib <l> <patch>     the library variant l: patch the tree with <patch> (a file of this folder or a path),
#                       compile the patch's Java into tmp/ub3/shadow-<l>/classes, then compile the one library's
#                       components whose .fss or .fsi the patch changes (and FortressLibrary where NativeArray.fsi
#                       changes) into tmp/ub3/lib-<l>, a copy of lib-base less the native wrappers of the helper
#                       classes that the patch changes, with the shadow first on the class path; then take the
#                       patch off, and give the patched files their dates again.
#   shadow <s> <patch>...   tmp/ub3/shadow-<s>/classes: the Java files that the patches change or add, taken from
#                       the tree, patched in a scratch folder (the tree is not touched), and compiled against the
#                       tree's build.
#   build <prog>        lay out <prog> (c4, c5: the unhacked programs) in tmp/ub3/<prog>/w/src as the speed probe's
#                       run.sh does, link its quick check and driver against lib-base, run the quick check (base).
#   overlay <prog> <l>  tmp/ub3/<prog>/caches-<l>: the program's caches with lib-<l>'s jars and wrappers that differ.
#   check <prog> <v> [threads]   the quick check, compiled, under variant v (out/run-<prog>-<v>-t<threads>.txt).
#   steps <prog> <threads> <steps> <label> <v> [jvm flags...]
#                       one run of the driver under variant v, out/<label>.txt, ended by rc=.
#   jfr <prog> <v> <steps> <delay>   one run of the driver with JFR at one thread: out/jfr-<prog>-<v>.{txt,jfr}.
#   storecheck <v>      unboxed-store's StoreCheck.fss, compiled, under variant v (out/storecheck-<v>.txt).
# The variants (variant () below): base; S (store.patch: lib-S, shadow-S); B1 (b1-leaf.patch: lib-B1, shadow-B1);
# whole (whole.patch: lib-whole); Lv, Lp, LvN (lib-base, shadow-L, -Dfortress.ub3.layout=v|p, -Dfortress.ub3.ops=true);
# LvNe (lib-base, shadow-L2, which adds loader-ops-ew.patch, and -Dfortress.ub3.ew=true).
# Each timed run (steps) first waits while the gate's timed runs (checker-count, mg-run.sh) or another tree's
# C4Steps or C5Steps driver are live, every 10 s for at most 30 minutes.  Every compile and run is under nice -n 19.
set -u
T=$(cd "$1" && pwd) || exit 2; MODE=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd); ME=$HERE/run.sh
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=$T/tmp/ub3; O=$R/out; mkdir -p "$O"
NICE="nice -n 19"
SP=$T/explorations/perf-probes/microgpt-compiled; US=$T/explorations/perf-probes/unboxed-store
MINE=$(dirname "$T")/fortress-ub3

machine () {
    echo "machine: date $(date -u +%Y-%m-%dT%H:%M:%SZ), boot $(uptime -s), nproc $(nproc)," \
         "cpu '$(grep -m1 'model name' /proc/cpuinfo | sed 's/.*: //')'" \
         "(family $(grep -m1 'cpu family' /proc/cpuinfo | sed 's/.*: //'), model $(grep -m1 '^model[[:space:]]*:' /proc/cpuinfo | sed 's/.*: //'))," \
         "MHz $(grep 'cpu MHz' /proc/cpuinfo | sed 's/.*: //' | tr '\n' ' ')," \
         "load '$(cut -d' ' -f1-3 /proc/loadavg)', jdk '$(java -version 2>&1 | grep 'Runtime Environment')'"
}
# a timed run of another tree: the gate's, or another probe's driver whose folder is not under this probe's trees
others () {
    pgrep -f 'checker-count|mg-run.sh' > /dev/null && return 0
    local p
    for p in $(pgrep -f 'MainWrapper (C4Steps|C5Steps)'); do
        case "$(readlink /proc/$p/cwd 2>/dev/null)" in "$MINE"*) ;; '') ;; *) return 0 ;; esac
    done
    return 1
}
wait_others () {
    local n=0
    while others; do
        [ $n -ge 1800 ] && { echo "another timed run stayed live for 30 minutes: not started"; return 1; }
        sleep 10; n=$((n + 10))
    done
    [ $n -gt 0 ] && echo "waited ${n}s for another timed run"
    return 0
}
driver () { case $1 in c5) echo C5Steps ;; c4) echo C4Steps ;; *) return 1 ;; esac; }
quick () { case $1 in c5) echo MicroGptQuick ;; c4) echo MicroGptFlatQuick ;; *) return 1 ;; esac; }
# variant <v>: "<lib> <shadow> <flags...>"; lib base and shadow - mean the floor's own
variant () {
    case $1 in
      base)  echo "base -" ;;
      S)     echo "S S" ;;
      B1)    echo "B1 B1" ;;
      whole) echo "whole -" ;;
      Lv)    echo "base L -Dfortress.ub3.layout=v" ;;
      Lp)    echo "base L -Dfortress.ub3.layout=p" ;;
      LvN)   echo "base L -Dfortress.ub3.layout=v -Dfortress.ub3.ops=true" ;;
      LvNlog) echo "base L -Dfortress.ub3.layout=v -Dfortress.ub3.ops=true -Dfortress.ub3.log=true" ;;
      LvNe)  echo "base L2 -Dfortress.ub3.layout=v -Dfortress.ub3.ops=true -Dfortress.ub3.ew=true" ;;
      LvNelog) echo "base L2 -Dfortress.ub3.layout=v -Dfortress.ub3.ops=true -Dfortress.ub3.ew=true -Dfortress.ub3.log=true" ;;
      Lvlog) echo "base L -Dfortress.ub3.layout=v -Dfortress.ub3.log=true" ;;
      *) echo "unknown variant $1" >&2; return 1 ;;
    esac
}
caches () { if [ "$2" = base ]; then echo "$R/$1/caches"; else echo "$R/$1/caches-$2"; fi; }
classpath () {   # <caches> <shadow>
    local cp; cp=$(FORTRESS_CACHES="$1" "$T/bin/run_classpath")
    [ "$2" != - ] && cp="$R/shadow-$2/classes:$cp"
    echo "$cp"
}
patchfile () { case $1 in /*) echo "$1" ;; *) echo "$HERE/$1" ;; esac; }
javac_into () {   # <out classes dir> <java files...>, run from a folder
    local W=$1; shift
    $NICE javac -nowarn -g -encoding UTF-8 \
        -cp "$T/ProjectFortress/build-one:$T/ProjectFortress/build:$T/ProjectFortress/third_party/asm/asm-9.10.1.jar:$T/ProjectFortress/third_party/asm/asm-tree-9.10.1.jar:$T/ProjectFortress/third_party/asm/asm-util-9.10.1.jar:$T/ProjectFortress/third_party/asm/asm-analysis-9.10.1.jar" \
        -d "$W" "$@" 2>&1 | grep -v '^Note:\|_JAVA_OPTIONS'
    return "${PIPESTATUS[0]}"
}

case $MODE in
  lib)
    V=$1; PATCH=${2:-}
    if [ "$V" = base ]; then rm -rf "${R:?}/lib-base"; cp -a "$T/default_repository/caches-one" "$R/lib-base"; exit 0; fi
    P=$(patchfile "$PATCH"); L=$R/lib-$V; W=$R/shadow-$V
    ( cd "$T" && git apply --check "$P" ) || exit 1
    TOUCHED=$( cd "$T" && git apply --numstat "$P" | awk '{print $3}' ); mkdir -p "$R/dates"
    for f in $TOUCHED; do [ -e "$T/$f" ] && touch -r "$T/$f" "$R/dates/$(echo "$f" | tr / _)"; done
    ( cd "$T" && git apply "$P" ) || exit 1
    rm -rf "${L:?}" "${W:?}"; cp -a "$R/lib-base" "$L"; mkdir -p "$W/classes"
    JAVA=$( cd "$T" && git apply --numstat "$P" | awk '{print $3}' | grep '\.java$' )
    for j in $(echo "$JAVA" | grep 'nativeHelpers/'); do
        rm -f "$L/nativewrapper_cache/native/com/sun/fortress/nativeHelpers/$(basename "$j" .java).class"
    done
    FSS=$( cd "$T" && git apply --numstat "$P" | awk '{print $3}' | grep '\.fs[si]$' )
    rc=0
    if [ -n "$JAVA" ]; then ( cd "$T" && javac_into "$W/classes" $JAVA ) || rc=1; fi
    ORDER="ProjectFortress/LibraryBuiltin/AnyType ProjectFortress/LibraryBuiltin/FortressBuiltin Library/FortressLibrary Library/RangeInternals ProjectFortress/LibraryBuiltin/NativeArray Library/FlatString Library/String Library/List Library/Stream ProjectFortress/LibraryBuiltin/NatReflect Library/TypeProxy Library/Writer Library/CovariantCollection Library/OneShotFlag"
    WANT=""
    for c in $ORDER; do
        if echo "$FSS" | grep -q "^$c\.fs[si]$"; then WANT="$WANT $c"; fi
        if [ "$c" = Library/FortressLibrary ] && echo "$FSS" | grep -q 'NativeArray\.fsi$'; then WANT="$WANT $c"; fi
    done
    WANT=$(echo $WANT | tr ' ' '\n' | awk '!s[$0]++' | tr '\n' ' ')
    CP="$W/classes:$(FORTRESS_CACHES="$L" "$T/bin/fortress_classpath")"
    for c in $WANT; do
        echo "compile $c.fss into lib-$V"
        ( cd "$T/ProjectFortress" && FORTRESS_CACHES="$L" timeout -k 10 3000 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8 \
            -cp "$CP" com.sun.fortress.Shell compile "../$c.fss" ) > "$O/lib-$V-$(basename $c).txt" 2>&1
        r=$?; echo "rc=$r" >> "$O/lib-$V-$(basename $c).txt"; tail -3 "$O/lib-$V-$(basename $c).txt"
        [ $r = 0 ] || rc=1
    done
    ( cd "$T" && git apply -R "$P" ) || { echo "could not take $PATCH off the tree" >&2; exit 1; }
    for f in $TOUCHED; do [ -e "$R/dates/$(echo "$f" | tr / _)" ] && touch -r "$R/dates/$(echo "$f" | tr / _)" "$T/$f"; done
    exit $rc ;;
  shadow)
    S=$1; shift; W=$R/shadow-$S; G=$R/shadow-src-$S
    rm -rf "${W:?}" "${G:?}"; mkdir -p "$W/classes" "$G"; ( cd "$G" && git init -q . )
    for PATCH in "$@"; do
        P=$(patchfile "$PATCH")
        for f in $( cd "$T" && git apply --numstat "$P" | awk '{print $3}' ); do
            [ -e "$G/$f" ] || { [ -e "$T/$f" ] && mkdir -p "$G/$(dirname "$f")" && cp "$T/$f" "$G/$f"; }
        done
        ( cd "$G" && git apply "$P" ) || { echo "shadow $S: $PATCH does not apply" >&2; exit 1; }
    done
    ( cd "$G" && javac_into "$W/classes" $(find . -name '*.java') ) || exit 1
    find "$W/classes" -name '*.class' | sed "s|^$R/||" ;;
  build)
    P=$1; S=$R/$P/w/src; C=$R/$P/caches
    case $P in c5|c4) ;; *) echo "build c5|c4" >&2; exit 2 ;; esac
    rm -rf "${R:?}/${P:?}"; mkdir -p "$S"
    ln -sfn "$T/explorations/apl" "$R/$P/apl"; ln -sfn "$T/explorations/run-c" "$R/$P/run-c"
    case $P in
      c5) cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] \
             "$T"/explorations/run-c5/fable/check/MicroGptQuick.fss "$SP/C5Steps.fss" "$S/" ;;
      c4) cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] \
             "$T"/explorations/run-c4/src/MicroGptFlatQuick.fss "$SP/C4Steps.fss" "$S/" ;;
    esac
    Q=$(quick $P)
    cp -a "$R/lib-base" "$C"
    for X in $Q $(driver $P); do
      ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 2400 $NICE "$T/bin/fortress" link "$X.fss" ) > "$O/link-$P-$X.txt" 2>&1
      echo "rc=$?" >> "$O/link-$P-$X.txt"; tail -1 "$O/link-$P-$X.txt"
    done
    "$ME" "$T" check "$P" base 1 ;;
  overlay)
    P=$1 V=$2; C=$R/$P/caches; CV=$(caches "$P" "$V"); L=$R/lib-$V
    [ "$V" != base ] || exit 2
    rm -rf "${CV:?}"; cp -a "$C" "$CV"
    for j in "$L"/bytecode_cache/*.jar; do
        b=$(basename "$j"); cmp -s "$j" "$R/lib-base/bytecode_cache/$b" || { cp "$j" "$CV/bytecode_cache/$b"; echo "overlay $b"; }
    done
    for w in $(cd "$L/nativewrapper_cache" && find . -name '*.class'); do
        cmp -s "$L/nativewrapper_cache/$w" "$R/lib-base/nativewrapper_cache/$w" || { mkdir -p "$(dirname "$CV/nativewrapper_cache/$w")"; cp "$L/nativewrapper_cache/$w" "$CV/nativewrapper_cache/$w"; echo "overlay wrapper $w"; }
    done ;;
  check)
    P=$1 V=$2 N=${3:-1}; S=$R/$P/w/src; Q=$(quick $P)
    set -- $(variant "$V") || exit 2; LIB=$1 SH=$2; shift 2
    C=$(caches "$P" "$LIB"); CP=$(classpath "$C" "$SH")
    { machine; echo "variant $V (lib $LIB, shadow $SH, flags $*), quick check $Q, FORTRESS_THREADS=$N"; } > "$O/run-$P-$V-t$N.txt"
    ( cd "$S" && FORTRESS_THREADS=$N FORTRESS_CACHES="$C" timeout -k 10 2400 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 "$@" -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper "$Q" ) >> "$O/run-$P-$V-t$N.txt" 2>&1
    echo "rc=$?" >> "$O/run-$P-$V-t$N.txt"; grep 'VERDICT\|^rc=' "$O/run-$P-$V-t$N.txt" | tr '\n' ' '; echo ;;
  steps)
    P=$1 N=$2 STEPS=$3 L=$4 V=$5; shift 5
    D=$(driver "$P") || exit 2
    set -- $(variant "$V") "$@" || exit 2; LIB=$1 SH=$2; shift 2
    S=$R/$P/w/src; C=$(caches "$P" "$LIB")
    wait_others > "$O/$L.txt" || exit 3
    CP=$(classpath "$C" "$SH")
    { machine; echo "variant $V (lib $LIB, shadow $SH), tree $T, FORTRESS_THREADS=$N, MG_STEPS=$STEPS, flags $JAVA_FLAGS $*"; } >> "$O/$L.txt"
    start=$(date +%s.%N)
    ( cd "$S" && FORTRESS_THREADS=$N MG_STEPS=$STEPS FORTRESS_CACHES="$C" timeout -k 10 3000 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 "$@" -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper $D ) >> "$O/$L.txt" 2>&1
    rc=$?
    echo "load after '$(cut -d' ' -f1-3 /proc/loadavg)', secs $(echo "$(date +%s.%N) - $start" | bc)" >> "$O/$L.txt"
    others && echo "WARNING: another timed run was live at the end of this run" >> "$O/$L.txt"
    echo "rc=$rc" >> "$O/$L.txt" ;;
  jfr)
    P=$1 V=$2 STEPS=$3 DELAY=$4; L=jfr-$P-$V
    "$ME" "$T" steps "$P" 1 "$STEPS" "$L" "$V" \
        "-XX:StartFlightRecording:filename=$O/$L.jfr,settings=profile,delay=$DELAY,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s,jdk.ThreadAllocationStatistics#period=1s" ;;
  storecheck)
    V=$1; set -- $(variant "$V") || exit 2; LIB=$1 SH=$2; shift 2
    SC=$R/sc-$V; rm -rf "${SC:?}"; mkdir -p "$SC/src"; cp -a "$R/lib-$LIB" "$SC/caches"; cp "$US/StoreCheck.fss" "$SC/src/"
    { machine; echo "variant $V (lib $LIB, shadow $SH, flags $*), StoreCheck compiled"; } > "$O/storecheck-$V.txt"
    SHADOW=""; [ "$SH" != - ] && SHADOW="$R/shadow-$SH/classes:"
    CP="$SHADOW$(FORTRESS_CACHES="$SC/caches" "$T/bin/fortress_classpath")"
    ( cd "$SC/src" && FORTRESS_CACHES="$SC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8 \
        -cp "$CP" com.sun.fortress.Shell compile StoreCheck.fss ) >> "$O/storecheck-$V.txt" 2>&1
    echo "compile rc=$?" >> "$O/storecheck-$V.txt"
    RCP="$SHADOW$(FORTRESS_CACHES="$SC/caches" "$T/bin/run_classpath")"
    ( cd "$SC/src" && FORTRESS_THREADS=1 FORTRESS_CACHES="$SC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS \
        -Dfile.encoding=UTF-8 "$@" -cp "$RCP" com.sun.fortress.runtimeSystem.MainWrapper StoreCheck ) >> "$O/storecheck-$V.txt" 2>&1
    echo "rc=$?" >> "$O/storecheck-$V.txt"; grep 'VERDICT\|rc=' "$O/storecheck-$V.txt" | tr '\n' ' '; echo ;;
  *) echo "usage: run.sh <tree> lib|shadow|build|overlay|check|steps|jfr|storecheck ..." >&2; exit 2 ;;
esac
