#!/bin/bash
# run.sh <tree> <mode> [args]: the unboxed-store probe (REPORT.md beside this file).  It writes only under
# <tree>/tmp/ub/, except that the mode lib applies a patch of this folder to the tree for its compile and
# takes it off again.  It reuses the speed probe's drivers, hacks and step reader from commit 4db74d73cc
# (explorations/perf-probes/microgpt-compiled/), which it extracts into tmp/ub/mgc.
#   lib base            tmp/ub/lib-base: a copy of <tree>/default_repository/caches-one (the one library's jars).
#   lib <v> <patch>     the variant v of the one library: patch the tree with <patch> (a file of this folder),
#                       compile the patch's Java into tmp/ub/shadow-<v>/classes, then compile the one library's
#                       components whose .fss or .fsi the patch changes (and FortressLibrary where NativeArray.fsi
#                       changes) into tmp/ub/lib-<v>, a copy of tmp/ub/lib-base less the native wrappers of the
#                       helper classes that the patch changes, with the shadow first on the class path; then take
#                       the patch off, and give the patched files their dates again.  A patch that touches
#                       only Java compiles no component and still exits 0: for the library to rebuild, the
#                       patch must touch a file of Library/FortressLibrary.  The zero exit is no proof.
#   build <prog>        lay out <prog> (c4h, c5h; also c4, c5 unhacked) in tmp/ub/<prog>/w/src as the speed
#                       probe's run.sh does, link its quick check and driver against tmp/ub/lib-base, and run
#                       the quick check at FORTRESS_THREADS=1 (out/run-<prog>-base.txt).
#   overlay <prog> <v>  tmp/ub/<prog>/caches-<v>: the program's caches with lib-<v>'s jars and native wrappers
#                       that differ from lib-base's.
#   check <prog> <v>    the quick check, compiled, under variant v (out/run-<prog>-<v>.txt).
#   steps <prog> <threads> <steps> <label> <v> [jvm flags...]
#                       one run of the driver under variant v, out/<label>.txt, ended by rc=.  The command is
#                       bin/run's, with the variant's shadow first on the class path.
#   session <rounds> <steps> <v>...   rounds of c4h and c5h at one thread, each variant in turn:
#                       out/time-<prog>-t1-<v>-r<round>.txt.
#   storecheck <v> [<patch>]   StoreCheck.fss, compiled and under walk, under variant v (see the mode).
#   jfr <prog> <v> <steps> <delay>    one run of the driver with JFR, as the speed probe's, plus the
#                       threads' allocation totals each second: out/jfr-<prog>-<v>.{txt,jfr}.
# Each timed run (steps) first waits while pgrep -f 'mg-run.sh|checker-count' prints anything, every 10 s
# for at most 30 minutes.  Every compile and run is under nice -n 19.
set -u
T=$(cd "$1" && pwd) || exit 2; MODE=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd); ME=$HERE/run.sh
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=$T/tmp/ub; O=$R/out; M=$R/mgc; mkdir -p "$O" "$M"
NICE="nice -n 19"
SPEED=4db74d73cc; SP=explorations/perf-probes/microgpt-compiled
for f in C4Steps.fss C5Steps.fss c4-r1435-hack.patch c5-r1436-hack.patch steps.py jfr-breakdown.py; do
    [ -s "$M/$f" ] || git -C "$T" show "$SPEED:$SP/$f" > "$M/$f" || { echo "no $SPEED:$SP/$f" >&2; exit 2; }
done

machine () {
    echo "machine: date $(date -u +%Y-%m-%dT%H:%M:%SZ), boot $(uptime -s), nproc $(nproc)," \
         "cpu '$(grep -m1 'model name' /proc/cpuinfo | sed 's/.*: //')'" \
         "(family $(grep -m1 'cpu family' /proc/cpuinfo | sed 's/.*: //'), model $(grep -m1 '^model[[:space:]]*:' /proc/cpuinfo | sed 's/.*: //'))," \
         "MHz $(grep 'cpu MHz' /proc/cpuinfo | sed 's/.*: //' | tr '\n' ' ')," \
         "load '$(cut -d' ' -f1-3 /proc/loadavg)', jdk '$(java -version 2>&1 | grep 'Runtime Environment')'"
}
gate_busy () { pgrep -f 'checker-count|mg-run.sh' > /dev/null; }
wait_gate () {
    local n=0
    while gate_busy; do
        [ $n -ge 1800 ] && { echo "mg-run.sh or checker-count stayed live for 30 minutes: not started"; return 1; }
        sleep 10; n=$((n + 10))
    done
    [ $n -gt 0 ] && echo "waited ${n}s for mg-run.sh or checker-count"
    return 0
}
driver () { case $1 in c5|c5h) echo C5Steps ;; c4|c4h) echo C4Steps ;; *) return 1 ;; esac; }
quick () { case $1 in c5|c5h) echo MicroGptQuick ;; c4|c4h) echo MicroGptFlatQuick ;; *) return 1 ;; esac; }
caches () { if [ "$2" = base ]; then echo "$R/$1/caches"; else echo "$R/$1/caches-$2"; fi; }
classpath () {   # <caches> <variant>
    local cp; cp=$(FORTRESS_CACHES="$1" "$T/bin/run_classpath")
    [ "$2" != base ] && cp="$R/shadow-$2/classes:$cp"
    echo "$cp"
}

case $MODE in
  lib)
    V=$1; PATCH=${2:-}
    if [ "$V" = base ]; then rm -rf "${R:?}/lib-base"; cp -a "$T/default_repository/caches-one" "$R/lib-base"; exit 0; fi
    P=$HERE/$PATCH; L=$R/lib-$V; W=$R/shadow-$V
    ( cd "$T" && git apply --check "$P" ) || exit 1
    # keep the dates of the patched files, so that no later compile of the tree takes them for edited
    TOUCHED=$( cd "$T" && git apply --numstat "$P" | awk '{print $3}' ); mkdir -p "$R/dates"
    for f in $TOUCHED; do [ -e "$T/$f" ] && touch -r "$T/$f" "$R/dates/$(echo "$f" | tr / _)"; done
    ( cd "$T" && git apply "$P" ) || exit 1
    # ONLY=<component path> ... compiles those components alone into the lib-<v> that is there (a repair)
    if [ -z "${ONLY:-}" ]; then rm -rf "${L:?}" "${W:?}"; cp -a "$R/lib-base" "$L"; fi; mkdir -p "$W/classes"
    JAVA=$( cd "$T" && git apply --numstat "$P" | awk '{print $3}' | grep '\.java$' )
    # the native wrapper of each helper class that the patch changes is made again by the compile
    for j in $(echo "$JAVA" | grep 'nativeHelpers/'); do
        rm -f "$L/nativewrapper_cache/native/com/sun/fortress/nativeHelpers/$(basename "$j" .java).class"
    done
    FSS=$( cd "$T" && git apply --numstat "$P" | awk '{print $3}' | grep '\.fs[si]$' )
    rc=0
    if [ -n "$JAVA" ]; then
        ( cd "$T" && $NICE javac -nowarn -g -encoding UTF-8 \
            -cp "ProjectFortress/build-one:ProjectFortress/build:ProjectFortress/third_party/asm/asm-9.10.1.jar" \
            -d "$W/classes" $JAVA ) 2>&1 | grep -v '^Note:\|_JAVA_OPTIONS'
        [ "${PIPESTATUS[0]}" = 0 ] || rc=1
    fi
    # the components to compile, in the order of ProjectFortress/one_library_tests/OneLibraryComponents.test
    ORDER="ProjectFortress/LibraryBuiltin/AnyType ProjectFortress/LibraryBuiltin/FortressBuiltin Library/FortressLibrary Library/RangeInternals ProjectFortress/LibraryBuiltin/NativeArray Library/FlatString Library/String Library/List Library/Stream ProjectFortress/LibraryBuiltin/NatReflect Library/TypeProxy Library/Writer Library/CovariantCollection Library/OneShotFlag"
    WANT=""
    for c in $ORDER; do
        if echo "$FSS" | grep -q "^$c\.fs[si]$"; then WANT="$WANT $c"; fi
        if [ "$c" = Library/FortressLibrary ] && echo "$FSS" | grep -q 'NativeArray\.fsi$'; then WANT="$WANT $c"; fi
    done
    WANT=$(echo $WANT | tr ' ' '\n' | awk '!s[$0]++' | tr '\n' ' '); [ -n "${ONLY:-}" ] && WANT=$ONLY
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
  build)
    P=$1; S=$R/$P/w/src; C=$R/$P/caches
    case $P in c5|c5h|c4|c4h) ;; *) echo "build c5|c4|c5h|c4h" >&2; exit 2 ;; esac
    rm -rf "${R:?}/${P:?}"; mkdir -p "$S"
    ln -sfn "$T/explorations/apl" "$R/$P/apl"; ln -sfn "$T/explorations/run-c" "$R/$P/run-c"
    case $P in
      c5|c5h) cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] \
                 "$T"/explorations/run-c5/fable/check/MicroGptQuick.fss "$M/C5Steps.fss" "$S/"
              if [ $P = c5h ]; then ( cd "$S" && patch -s -p0 < "$M/c5-r1436-hack.patch" ) || exit 1; fi ;;
      c4|c4h) cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] \
                 "$T"/explorations/run-c4/src/MicroGptFlatQuick.fss "$M/C4Steps.fss" "$S/"
              if [ $P = c4h ]; then ( cd "$S" && patch -s -p0 < "$M/c4-r1435-hack.patch" ) || exit 1; fi ;;
    esac
    Q=$(quick $P)
    cp -a "$R/lib-base" "$C"
    for X in $Q $(driver $P); do
      ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 2400 $NICE "$T/bin/fortress" link "$X.fss" ) > "$O/link-$P-$X.txt" 2>&1
      echo "rc=$?" >> "$O/link-$P-$X.txt"; tail -1 "$O/link-$P-$X.txt"
    done
    "$ME" "$T" check "$P" base ;;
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
    P=$1 V=$2; S=$R/$P/w/src; C=$(caches "$P" "$V"); Q=$(quick $P)
    CP=$(classpath "$C" "$V")
    { machine; echo "variant $V, quick check $Q, FORTRESS_THREADS=1"; } > "$O/run-$P-$V.txt"
    ( cd "$S" && FORTRESS_THREADS=1 FORTRESS_CACHES="$C" timeout -k 10 2400 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper "$Q" ) >> "$O/run-$P-$V.txt" 2>&1
    echo "rc=$?" >> "$O/run-$P-$V.txt"; grep 'VERDICT\|^rc=' "$O/run-$P-$V.txt" ;;
  steps)
    P=$1 N=$2 STEPS=$3 L=$4 V=$5; shift 5
    D=$(driver "$P") || exit 2
    S=$R/$P/w/src; C=$(caches "$P" "$V")
    wait_gate > "$O/$L.txt" || exit 3
    CP=$(classpath "$C" "$V")
    { machine; echo "variant $V, FORTRESS_THREADS=$N, MG_STEPS=$STEPS, flags $JAVA_FLAGS $*"; } >> "$O/$L.txt"
    start=$(date +%s.%N)
    ( cd "$S" && FORTRESS_THREADS=$N MG_STEPS=$STEPS FORTRESS_CACHES="$C" timeout -k 10 3000 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 "$@" -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper $D ) >> "$O/$L.txt" 2>&1
    rc=$?
    echo "load after '$(cut -d' ' -f1-3 /proc/loadavg)', secs $(echo "$(date +%s.%N) - $start" | bc)" >> "$O/$L.txt"
    gate_busy && echo "WARNING: mg-run.sh or checker-count was live at the end of this run" >> "$O/$L.txt"
    echo "rc=$rc" >> "$O/$L.txt" ;;
  session)
    ROUNDS=$1 STEPS=$2; shift 2
    for r in $(seq "$ROUNDS"); do for P in c4h c5h; do for V in "$@"; do
      "$ME" "$T" steps $P 1 "$STEPS" "time-$P-t1-$V-r$r" $V
      echo "$(date -u +%H:%M:%S) time-$P-t1-$V-r$r $(tail -1 "$O/time-$P-t1-$V-r$r.txt")"
    done; done; done ;;
  jfr)
    P=$1 V=$2 STEPS=$3 DELAY=$4; L=jfr-$P-$V
    "$ME" "$T" steps "$P" 1 "$STEPS" "$L" "$V" \
        "-XX:StartFlightRecording:filename=$O/$L.jfr,settings=profile,delay=$DELAY,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s,jdk.ThreadAllocationStatistics#period=1s" ;;
  storecheck)
    # StoreCheck.fss beside this file, compiled against lib-<v> and run, then under walk with the library's
    # files that <patch> changes, patched, in the folder that walk runs from (the source path's first
    # entry hides the library's own), with the shadow first on the class path and a private caches folder
    # that the variants share: out/storecheck-<v>-compiled.txt and out/storecheck-<v>-walk.txt.
    V=$1; PATCH=${2:-}
    SC=$R/sc-$V; rm -rf "${SC:?}"; mkdir -p "$SC/src" "$SC/walk"; cp -a "$R/lib-$V" "$SC/caches"
    cp "$HERE/StoreCheck.fss" "$SC/src/"; cp "$HERE/StoreCheck.fss" "$SC/walk/"
    SHADOW=""; [ "$V" != base ] && SHADOW="$R/shadow-$V/classes:"
    CP="$SHADOW$(FORTRESS_CACHES="$SC/caches" "$T/bin/fortress_classpath")"
    { machine; echo "variant $V, StoreCheck compiled"; } > "$O/storecheck-$V-compiled.txt"
    ( cd "$SC/src" && FORTRESS_CACHES="$SC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8         -cp "$CP" com.sun.fortress.Shell compile StoreCheck.fss ) >> "$O/storecheck-$V-compiled.txt" 2>&1
    echo "compile rc=$?" >> "$O/storecheck-$V-compiled.txt"
    RCP="$SHADOW$(FORTRESS_CACHES="$SC/caches" "$T/bin/run_classpath")"
    ( cd "$SC/src" && FORTRESS_THREADS=1 FORTRESS_CACHES="$SC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS         -Dfile.encoding=UTF-8 -cp "$RCP" com.sun.fortress.runtimeSystem.MainWrapper StoreCheck ) >> "$O/storecheck-$V-compiled.txt" 2>&1
    echo "rc=$?" >> "$O/storecheck-$V-compiled.txt"; grep 'VERDICT\|rc=' "$O/storecheck-$V-compiled.txt"
    if [ -n "$PATCH" ]; then
        G=$SC/git; FS=$( cd "$T" && git apply --numstat "$HERE/$PATCH" | awk '{print $3}' | grep '\.fs[si]$' )
        for f in $FS; do mkdir -p "$G/$(dirname "$f")"; git -C "$T" show "HEAD:$f" > "$G/$f"; done
        ( cd "$G" && git apply --include='*.fss' --include='*.fsi' "$HERE/$PATCH" ) || exit 1
        for f in $FS; do cp "$G/$f" "$SC/walk/"; done
    fi
    WCP="$SHADOW$(FORTRESS_LIBRARY= "$T/bin/fortress_classpath")"
    WC=$R/walkcaches; mkdir -p "$WC"   # one walk caches folder for every variant: a patched file is its own entry
    { machine; echo "variant $V, StoreCheck under walk; library files in the folder: $(cd "$SC/walk" && ls | tr '\n' ' ')"; } > "$O/storecheck-$V-walk.txt"
    ( cd "$SC/walk" && FORTRESS_LIBRARY= FORTRESS_THREADS=1 FORTRESS_CACHES="$WC" timeout -k 10 1800 $NICE         java $JAVA_FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches="$WC" -cp "$WCP" com.sun.fortress.Shell StoreCheck.fss ) \
        >> "$O/storecheck-$V-walk.txt" 2>&1
    echo "rc=$?" >> "$O/storecheck-$V-walk.txt"; grep 'VERDICT\|rc=' "$O/storecheck-$V-walk.txt" ;;
  unitcast)
    # UnitCastWitness.fss beside this file, compiled against lib-base and run: out/unitcast.txt.
    U=$R/unitcast; rm -rf "${U:?}"; mkdir -p "$U/src"; cp -a "$R/lib-base" "$U/caches"; cp "$HERE/UnitCastWitness.fss" "$U/src/"
    { machine; ( cd "$U/src" && FORTRESS_CACHES="$U/caches" timeout -k 10 1200 $NICE "$T/bin/fortress" compile UnitCastWitness.fss ) 2>&1
      echo "compile rc=$?"
      ( cd "$U/src" && FORTRESS_THREADS=1 FORTRESS_CACHES="$U/caches" timeout -k 10 1200 $NICE "$T/bin/fortress" run UnitCastWitness ) 2>&1
      echo "rc=$?"; } > "$O/unitcast.txt"; grep -m4 'witness\|VerifyError\|Reason\|rc=' "$O/unitcast.txt" ;;
  *) echo "usage: run.sh <tree> lib|build|overlay|check|steps|session|jfr|storecheck|unitcast ..." >&2; exit 2 ;;
esac
