#!/bin/bash
# run.sh <tree> <mode> [args]: slice 2 of the unboxing probes (REPORT.md beside this file), on one floor's
# tree.  A copy of perf-probes/unboxed-store/run.sh, extended: a variant is a list of patches and a list of
# the code generator's switches; the programs are C4 and C5 unhacked; the checks run at 1 and 4 threads.
# It writes only under <tree>/tmp/ub2/, except that the mode lib applies the variant's patches to the tree
# for its compile and takes them off again.  Drivers, step reader and JFR reader: the speed probe's
# (explorations/perf-probes/microgpt-compiled/), from the tree's HEAD, extracted into tmp/ub2/mgc.
#   lib base                 tmp/ub2/lib-base: a copy of <tree>/default_repository/caches-one.
#   lib <v> <patches> [<components>]
#                            the variant v of the one library: apply <patches> (comma-separated, each a path
#                            from the repository's root, in order) to the tree, compile their Java into
#                            tmp/ub2/shadow-<v>/classes, then compile, with the shadow first on the class
#                            path and the JVM properties in $UBPROPS, the one library's components whose .fss
#                            or .fsi the patches change, and those named in <components> (comma-separated,
#                            as Library/FortressLibrary), into tmp/ub2/lib-<v>, a copy of lib-base less the
#                            native wrappers of the helper classes that the patches change; then take the
#                            patches off and give the patched files their dates again.
#   build <prog>             lay out <prog> (c4, c5; pb, ProductBench.fss beside this file, whose run takes
#                            MG_STEPS repetitions) in tmp/ub2/<prog>/w/src, link its quick check and driver
#                            against lib-base, and run the quick check at 1 thread (out/run-<prog>-base-t1.txt).
#   overlay <prog> <v>       tmp/ub2/<prog>/caches-<v>: the program's caches with lib-<v>'s jars and native
#                            wrappers that differ from lib-base's.
#   check <prog> <v> [<threads>]   the quick check, compiled, under variant v (out/run-<prog>-<v>-t<n>.txt).
#   steps <prog> <threads> <steps> <label> <v> [jvm flags...]
#                            one run of the driver under variant v, out/<label>.txt, ended by rc=.
#   jfr <prog> <v> <steps> <delay> [<threads>]   one run of the driver with JFR, as the store probe's.
#   storecheck <v> [<patches>]   StoreCheck.fss (perf-probes/unboxed-store), compiled and under walk; with
#                            WALKSRC=<folder>, walk reads the variant's four library files from that folder.
# Every compile and run is under nice -n 19.
set -u
T=$(cd "$1" && pwd) || exit 2; MODE=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd); ME=$HERE/run.sh
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=$T/tmp/ub2; O=$R/out; M=$R/mgc; mkdir -p "$O" "$M"
NICE="nice -n 19"
SP=explorations/perf-probes/microgpt-compiled
for f in C4Steps.fss C5Steps.fss steps.py jfr-breakdown.py; do
    [ -s "$M/$f" ] || git -C "$T" show "HEAD:$SP/$f" > "$M/$f" || { echo "no HEAD:$SP/$f" >&2; exit 2; }
done

machine () {
    echo "machine: date $(date -u +%Y-%m-%dT%H:%M:%SZ), boot $(uptime -s), nproc $(nproc)," \
         "cpu '$(grep -m1 'model name' /proc/cpuinfo | sed 's/.*: //')'" \
         "(family $(grep -m1 'cpu family' /proc/cpuinfo | sed 's/.*: //'), model $(grep -m1 '^model[[:space:]]*:' /proc/cpuinfo | sed 's/.*: //'))," \
         "MHz $(grep 'cpu MHz' /proc/cpuinfo | sed 's/.*: //' | tr '\n' ' ')," \
         "load '$(cut -d' ' -f1-3 /proc/loadavg)', jdk '$(java -version 2>&1 | grep 'Runtime Environment')'"
}
driver () { case $1 in c5) echo C5Steps ;; c4) echo C4Steps ;; pb) echo ProductBench ;; *) return 1 ;; esac; }
# another tree's timed run: a driver of the speed probe's (C4Steps, C5Steps, or a hacked form's) run by another
# tree's probe, which this probe's timed runs wait for, so that the probes' timed runs take turns
others_timed () { pgrep -af 'MainWrapper C[45]Steps' | grep -v -- "$T/" | grep -v pgrep; }
wait_others () {
    local n=0
    while others_timed > /dev/null; do
        [ $n -ge ${UB2_WAIT:-900} ] && { echo "WARNING: another tree's timed run stayed live for ${n}s: started beside it"; return 0; }
        sleep 5; n=$((n + 5))
    done
    [ $n -gt 0 ] && echo "waited ${n}s for another tree's timed run"
    return 0
}
quick () { case $1 in c5) echo MicroGptQuick ;; c4) echo MicroGptFlatQuick ;; *) return 1 ;; esac; }
caches () { if [ "$2" = base ]; then echo "$R/$1/caches"; else echo "$R/$1/caches-$2"; fi; }
classpath () {   # <caches> <variant>
    local cp; cp=$(FORTRESS_CACHES="$1" "$T/bin/run_classpath")
    [ "$2" != base ] && cp="$R/shadow-$2/classes:$cp"
    echo "$cp"
}
pp () { case $1 in /*) echo "$1" ;; *) echo "$T/$1" ;; esac; }
touched () { local p; for p in $(echo "$1" | tr ',' ' '); do ( cd "$T" && git apply --numstat "$(pp "$p")" | awk '{print $3}' ); done | awk '!s[$0]++'; }

case $MODE in
  lib)
    V=$1; PATCHES=${2:-}; EXTRA=${3:-}
    if [ "$V" = base ]; then rm -rf "${R:?}/lib-base"; cp -a "$T/default_repository/caches-one" "$R/lib-base"; exit 0; fi
    L=$R/lib-$V; W=$R/shadow-$V
    TOUCHED=$(touched "$PATCHES"); mkdir -p "$R/dates"
    for f in $TOUCHED; do [ -e "$T/$f" ] && touch -r "$T/$f" "$R/dates/$(echo "$f" | tr / _)"; done
    APPLIED=""
    for p in $(echo "$PATCHES" | tr ',' ' '); do
        ( cd "$T" && git apply "$(pp "$p")" ) || { echo "patch $p does not apply" >&2; for q in $APPLIED; do ( cd "$T" && git apply -R "$(pp "$q")" ); done; exit 1; }
        APPLIED="$p $APPLIED"
    done
    rm -rf "${L:?}" "${W:?}"; cp -a "$R/lib-base" "$L"; mkdir -p "$W/classes"
    JAVA=$(echo "$TOUCHED" | grep '\.java$')
    for j in $(echo "$JAVA" | grep 'nativeHelpers/'); do
        rm -f "$L/nativewrapper_cache/native/com/sun/fortress/nativeHelpers/$(basename "$j" .java).class"
    done
    FSS=$(echo "$TOUCHED" | grep '\.fs[si]$')
    rc=0
    if [ -n "$JAVA" ]; then
        ( cd "$T" && $NICE javac -nowarn -g -encoding UTF-8 -cp "$(FORTRESS_CACHES="$L" bin/fortress_classpath | tail -1)" \
            -d "$W/classes" $JAVA ) 2>&1 | grep -v '^Note:\|_JAVA_OPTIONS'
        [ "${PIPESTATUS[0]}" = 0 ] || rc=1
    fi
    ORDER="ProjectFortress/LibraryBuiltin/AnyType ProjectFortress/LibraryBuiltin/FortressBuiltin Library/FortressLibrary Library/RangeInternals ProjectFortress/LibraryBuiltin/NativeArray Library/FlatString Library/String Library/List Library/Stream ProjectFortress/LibraryBuiltin/NatReflect Library/TypeProxy Library/Writer Library/CovariantCollection Library/OneShotFlag"
    WANT=""
    for c in $ORDER; do
        if echo "$FSS" | grep -q "^$c\.fs[si]$"; then WANT="$WANT $c"; fi
        if [ "$c" = Library/FortressLibrary ] && echo "$FSS" | grep -q 'NativeArray\.fsi$'; then WANT="$WANT $c"; fi
        if echo ",$EXTRA," | grep -q ",$c,"; then WANT="$WANT $c"; fi
    done
    WANT=$(echo $WANT | tr ' ' '\n' | awk '!s[$0]++' | tr '\n' ' ')
    CP="$W/classes:$(FORTRESS_CACHES="$L" "$T/bin/fortress_classpath" | tail -1)"
    echo "variant $V: patches $PATCHES; components $WANT; properties ${UBPROPS:-none}" > "$O/lib-$V.txt"
    for c in $WANT; do
        # a compile of an unchanged source whose jar exists writes nothing: the jar goes first, so that the
        # variant's code generator writes it again
        rm -f "$L/bytecode_cache/$(case $c in */AnyType|*/FortressBuiltin|*/FortressLibrary) echo fortress.;; esac)$(basename $c).jar"
        # and a component that no patch changes goes through the phases again only without its analyzed entry
        echo "$FSS" | grep -q "^$c\.fss$" || rm -f "$L/analyzed_cache/$(basename $c)"-*.tfs
        echo "compile $c.fss into lib-$V"
        ( cd "$T/ProjectFortress" && FORTRESS_CACHES="$L" timeout -k 10 3000 $NICE java $JAVA_FLAGS ${UBPROPS:-} -Dfile.encoding=UTF-8 \
            -cp "$CP" com.sun.fortress.Shell compile "../$c.fss" ) > "$O/lib-$V-$(basename $c).txt" 2>&1
        r=$?; echo "rc=$r" >> "$O/lib-$V-$(basename $c).txt"; tail -3 "$O/lib-$V-$(basename $c).txt"
        [ $r = 0 ] || rc=1
        [ -s "$L/bytecode_cache/$(case $c in */AnyType|*/FortressBuiltin|*/FortressLibrary) echo fortress.;; esac)$(basename $c).jar" ] || { echo "no jar for $c"; rc=1; }
    done
    for q in $APPLIED; do ( cd "$T" && git apply -R "$(pp "$q")" ) || { echo "could not take $q off the tree" >&2; exit 1; }; done
    for f in $TOUCHED; do [ -e "$R/dates/$(echo "$f" | tr / _)" ] && touch -r "$R/dates/$(echo "$f" | tr / _)" "$T/$f"; done
    echo "rc=$rc" >> "$O/lib-$V.txt"
    exit $rc ;;
  build)
    P=$1; S=$R/$P/w/src; C=$R/$P/caches
    case $P in c5|c4|pb) ;; *) echo "build c5|c4|pb" >&2; exit 2 ;; esac
    rm -rf "${R:?}/${P:?}"; mkdir -p "$S"
    ln -sfn "$T/explorations/apl" "$R/$P/apl"; ln -sfn "$T/explorations/run-c" "$R/$P/run-c"
    case $P in
      c5) cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] \
             "$T"/explorations/run-c5/fable/check/MicroGptQuick.fss "$M/C5Steps.fss" "$S/" ;;
      c4) cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] \
             "$T"/explorations/run-c4/src/MicroGptFlatQuick.fss "$M/C4Steps.fss" "$S/" ;;
      pb) cp "$HERE/ProductBench.fss" "$S/"
          cp -a "$R/lib-base" "$C"
          ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 2400 $NICE "$T/bin/fortress" link ProductBench.fss ) > "$O/link-pb.txt" 2>&1
          echo "rc=$?" >> "$O/link-pb.txt"; tail -1 "$O/link-pb.txt"; exit 0 ;;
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
    P=$1 V=$2 N=${3:-1}; S=$R/$P/w/src; C=$(caches "$P" "$V"); Q=$(quick $P)
    CP=$(classpath "$C" "$V")
    { machine; echo "variant $V, quick check $Q, FORTRESS_THREADS=$N"; } > "$O/run-$P-$V-t$N.txt"
    ( cd "$S" && FORTRESS_THREADS=$N FORTRESS_CACHES="$C" timeout -k 10 2400 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper "$Q" ) >> "$O/run-$P-$V-t$N.txt" 2>&1
    echo "rc=$?" >> "$O/run-$P-$V-t$N.txt"; grep 'VERDICT\|^rc=' "$O/run-$P-$V-t$N.txt" ;;
  steps)
    P=$1 N=$2 STEPS=$3 L=$4 V=$5; shift 5
    D=$(driver "$P") || exit 2
    S=$R/$P/w/src; C=$(caches "$P" "$V")
    CP=$(classpath "$C" "$V")
    W=$(wait_others)
    { machine; echo "variant $V, FORTRESS_THREADS=$N, MG_STEPS=$STEPS, flags $JAVA_FLAGS $*"; [ -n "$W" ] && echo "$W"; } > "$O/$L.txt"
    start=$(date +%s.%N)
    ( cd "$S" && FORTRESS_THREADS=$N MG_STEPS=$STEPS FORTRESS_CACHES="$C" timeout -k 10 3000 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 "$@" -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper $D ) >> "$O/$L.txt" 2>&1
    rc=$?
    echo "load after '$(cut -d' ' -f1-3 /proc/loadavg)', secs $(echo "$(date +%s.%N) - $start" | bc)" >> "$O/$L.txt"
    others_timed > /dev/null && echo "WARNING: another tree's timed run was live at the end of this run" >> "$O/$L.txt"
    echo "rc=$rc" >> "$O/$L.txt" ;;
  jfr)
    P=$1 V=$2 STEPS=$3 DELAY=$4 N=${5:-1}; L=jfr-$P-$V-t$N
    "$ME" "$T" steps "$P" "$N" "$STEPS" "$L" "$V" \
        "-XX:StartFlightRecording:filename=$O/$L.jfr,settings=profile,delay=$DELAY,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s,jdk.ThreadAllocationStatistics#period=1s" ;;
  storecheck)
    # StoreCheck.fss of the store probe, compiled against lib-<v> and run, then under walk with the library's
    # files that <patches> change, patched, in the folder that walk runs from, the shadow first on the class path.
    V=$1; PATCHES=${2:-}; SCF=$T/explorations/perf-probes/unboxed-store/StoreCheck.fss
    SC=$R/sc-$V; rm -rf "${SC:?}"; mkdir -p "$SC/src" "$SC/walk"; cp -a "$R/lib-$V" "$SC/caches"
    cp "$SCF" "$SC/src/"; cp "$SCF" "$SC/walk/"
    SHADOW=""; [ "$V" != base ] && SHADOW="$R/shadow-$V/classes:"
    CP="$SHADOW$(FORTRESS_CACHES="$SC/caches" "$T/bin/fortress_classpath" | tail -1)"
    { machine; echo "variant $V, StoreCheck compiled"; } > "$O/storecheck-$V-compiled.txt"
    ( cd "$SC/src" && FORTRESS_CACHES="$SC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp "$CP" com.sun.fortress.Shell compile StoreCheck.fss ) >> "$O/storecheck-$V-compiled.txt" 2>&1
    echo "compile rc=$?" >> "$O/storecheck-$V-compiled.txt"
    RCP="$SHADOW$(FORTRESS_CACHES="$SC/caches" "$T/bin/run_classpath")"
    ( cd "$SC/src" && FORTRESS_THREADS=1 FORTRESS_CACHES="$SC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp "$RCP" com.sun.fortress.runtimeSystem.MainWrapper StoreCheck ) >> "$O/storecheck-$V-compiled.txt" 2>&1
    echo "rc=$?" >> "$O/storecheck-$V-compiled.txt"; grep 'VERDICT\|rc=' "$O/storecheck-$V-compiled.txt"
    [ -n "${SC_NOWALK:-}" ] && exit 0   # a variant of the code generator alone: walk runs as the text's variant
    if [ -n "${WALKSRC:-}" ]; then
        # the variant's library files, already patched, from a folder laid out as the tree
        for f in Library/FortressLibrary.fss Library/FortressLibrary.fsi ProjectFortress/LibraryBuiltin/NativeArray.fss ProjectFortress/LibraryBuiltin/NativeArray.fsi; do
            cp "$WALKSRC/$f" "$SC/walk/"
        done
    elif [ -n "$PATCHES" ]; then
        G=$SC/git; FS=$(touched "$PATCHES" | grep '\.fs[si]$')
        for f in $FS; do mkdir -p "$G/$(dirname "$f")"; cp "$T/$f" "$G/$f"; done
        for p in $(echo "$PATCHES" | tr ',' ' '); do ( cd "$G" && git apply --include='*.fss' --include='*.fsi' "$(pp "$p")" ) || exit 1; done
        for f in $FS; do cp "$G/$f" "$SC/walk/"; done
    fi
    WCP="$SHADOW$(FORTRESS_LIBRARY= "$T/bin/fortress_classpath" | tail -1)"
    WC=$R/walkcaches; mkdir -p "$WC"
    { machine; echo "variant $V, StoreCheck under walk; library files in the folder: $(cd "$SC/walk" && ls | tr '\n' ' ')"; } > "$O/storecheck-$V-walk.txt"
    ( cd "$SC/walk" && FORTRESS_LIBRARY= FORTRESS_THREADS=1 FORTRESS_CACHES="$WC" timeout -k 10 1800 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches="$WC" -cp "$WCP" com.sun.fortress.Shell StoreCheck.fss ) \
        >> "$O/storecheck-$V-walk.txt" 2>&1
    echo "rc=$?" >> "$O/storecheck-$V-walk.txt"; grep 'VERDICT\|rc=' "$O/storecheck-$V-walk.txt" ;;
  *) echo "usage: run.sh <tree> lib|build|overlay|check|steps|jfr|storecheck ..." >&2; exit 2 ;;
esac
