#!/bin/bash
# run.sh <tree> <mode> [args]: the offset-cost probe (REPORT.md beside this file): why the library's rank-2
# bounds check costs about 15 ns a call, and what cheaper checks that keep the error are worth, on slice 3's N
# and on slice H's Fortress leaf with plain access and int counters.  A copy of perf-probes/sized-bounds/run.sh
# that works in $OCR (the scratch folder, default <tree>/tmp/oc) and writes its output under $OCR/out; its
# lib-base, lib-O, lib-Z, shadow-LH, c4 and c5 are copies of the sized-bounds probe's.  Mode prog is new.  Modes: lib, shadow, build, overlay, check,
# steps, jfr, storecheck, as slice H's; lib takes a comma-separated list of patches, a list of components to
# compile again, and the compiler's JVM properties in $UBPROPS, as slice 2's.  Variants (lib, shadow, flags):
#   base                        the floor F1
#   LvN                         slice 3's layout (form v) and its product as one Java operation, N
#   LvNo                        N, its own loop (strides read at run time) through this probe's dispatcher and timer
#   LvNs                        N with a kernel per layout of the operands, unit strides written, sizes passed
#   LvNk                        N with those kernels copied into each instance of mul, its sizes as constants
#   LvNx                        LvNk, and each kernel first tests that its arrays have exactly the sizes' lengths
#   O, LvNO, LvNkO              the floor, LvN, LvNk on lib-O: offset without its check (the upper bound)
# The programs: c5, c4; and c5g, c4g, whose vocabulary reads by get at the sites that the sizes prove in range.
#   LvUZp, LvUZpi               slice H's best, and with rule i (the counters in int slots), on lib-Z
#   LpUZp, LpUZpi               the same with the layout's plain access (daload, dastore) in place of form v
#   LvNL, LvNC, LvNLC ...       N on lib-L, lib-C, ...: offset written so that C2 can inline it (offset-*.patch),
#                               or a code-generator rule (codegen-*.patch); any lib-X runs as LvN<X> and LpUZpi<X>
#                               (the leaf on lib-Z<X>, the library compiled with slice 2's Z and X)
#   LvNB, LvNBO, LpUZpiB, LpUZpiBO   the same floors with the shadow LHB: LH and boolean-canon.patch (the runtime's
#                               two Booleans, made once), on lib-base, lib-O, lib-Z and lib-ZO; LvNLB, LpUZpiLB:
#                               the shadow LHB on lib-L and lib-ZL
#   <v>log                      <v> with the probes' logs;  <v>cnt: <v> counting the calls of offset by site
# A flag given after the variant on a steps line goes to the JVM (as -XX:-RangeCheckElimination).
# Each timed run (steps) first waits while a java or ant process of /home/user/fortress, or mg-run.sh,
# mg-compiled.sh or suite-compiled, is live, every 10 s for at most 30 minutes.
set -u
T=$(cd "$1" && pwd) || exit 2; MODE=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd); ME=$HERE/run.sh
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=${OCR:-$T/tmp/oc}; O=$R/out; mkdir -p "$O"
NICE="nice -n 19"
SP=$T/explorations/perf-probes/microgpt-compiled; US=$T/explorations/perf-probes/unboxed-store

machine () {
    echo "machine: date $(date -u +%Y-%m-%dT%H:%M:%SZ), boot $(uptime -s), nproc $(nproc)," \
         "cpu '$(grep -m1 'model name' /proc/cpuinfo | sed 's/.*: //')'" \
         "(family $(grep -m1 'cpu family' /proc/cpuinfo | sed 's/.*: //'), model $(grep -m1 '^model[[:space:]]*:' /proc/cpuinfo | sed 's/.*: //'))," \
         "MHz $(grep 'cpu MHz' /proc/cpuinfo | sed 's/.*: //' | tr '\n' ' ')," \
         "load '$(cut -d' ' -f1-3 /proc/loadavg)', jdk '$(java -version 2>&1 | grep 'Runtime Environment')'"
}
# a process of the batch in the main tree: no timed run beside it
others () {
    ps -eo pid,args | grep -E 'java|ant|mg-run|mg-compiled|suite-compiled' | grep '/home/user/fortress/' | grep -v grep | grep -q .
}
wait_others () {   # until two looks 3 s apart see no such process
    local n=0 clear=0
    while :; do
        if others; then clear=0; else clear=$((clear + 1)); fi
        [ $clear -ge 2 ] && break
        [ $n -ge 1800 ] && { echo "a process of the batch stayed live for 30 minutes: not started"; return 1; }
        sleep 3; n=$((n + 3))
    done
    [ $n -gt 3 ] && echo "waited ${n}s for the batch's processes"
    return 0
}
driver () { case $1 in c5|c5g) echo C5Steps ;; c4|c4g) echo C4Steps ;; *) return 1 ;; esac; }
quick () { case $1 in c5|c5g) echo MicroGptQuick ;; c4|c4g) echo MicroGptFlatQuick ;; *) return 1 ;; esac; }
# variant <v>: "<lib> <shadow> <flags...>"; lib base and shadow - mean the floor's own
variant () {
    local v=$1 log=""
    case $v in *log) v=${v%log}; log="-Dfortress.ub3.log=true -Dfortress.ubH.log=true -Dfortress.sb.log=true" ;;
               *cnt) v=${v%cnt}; log="-Dfortress.sb.count=true" ;; esac
    local L="-Dfortress.ub3.layout=v" N="-Dfortress.ub3.layout=v -Dfortress.ub3.ops=true"
    case $v in
      base)   echo "base LH $log" ;;
      O)      echo "O LH $log" ;;
      LvN)    echo "base LH $N $log" ;;
      LvNo)   echo "base LH $N -Dfortress.sb.k=o $log" ;;
      LvNs)   echo "base LH $N -Dfortress.sb.k=s $log" ;;
      LvNk)   echo "base LH $N -Dfortress.sb.k=k $log" ;;
      LvNx)   echo "base LH $N -Dfortress.sb.k=k -Dfortress.sb.exact=true $log" ;;
      LvNO)   echo "O LH $N $log" ;;
      LvNkO)  echo "O LH $N -Dfortress.sb.k=k $log" ;;
      LvUZp)  echo "Z LH $L -Dfortress.ubH.u=acrp $log" ;;
      LvUZpi) echo "Z LH $L -Dfortress.ubH.u=acrpi $log" ;;
      LpUZp)  echo "Z LH -Dfortress.ub3.layout=p -Dfortress.ubH.u=acrp $log" ;;
      LpUZpi) echo "Z LH -Dfortress.ub3.layout=p -Dfortress.ubH.u=acrpi $log" ;;
      LvNB)   echo "base LHB $N $log" ;;
      LvNBO)  echo "O LHB $N $log" ;;
      LpUZpiB)  echo "Z LHB -Dfortress.ub3.layout=p -Dfortress.ubH.u=acrpi $log" ;;
      LpUZpiBO) echo "ZO LHB -Dfortress.ub3.layout=p -Dfortress.ubH.u=acrpi $log" ;;
      LvNLB)  echo "L LHB $N $log" ;;
      LpUZpiLB) echo "ZL LHB -Dfortress.ub3.layout=p -Dfortress.ubH.u=acrpi $log" ;;
      LpUZpi?*) echo "Z${v#LpUZpi} LH -Dfortress.ub3.layout=p -Dfortress.ubH.u=acrpi $log" ;;
      LvN?*)  echo "${v#LvN} LH $N $log" ;;
      *) echo "unknown variant $1" >&2; return 1 ;;
    esac
}
caches () { if [ "$2" = base ]; then echo "$R/$1/caches"; else echo "$R/$1/caches-$2"; fi; }
classpath () {   # <caches> <shadow>
    local cp; cp=$(FORTRESS_CACHES="$1" "$T/bin/run_classpath")
    [ "$2" != - ] && cp="$R/shadow-$2/classes:$cp"
    echo "$cp"
}
pp () { case $1 in /*) echo "$1" ;; *) echo "$T/$1" ;; esac; }
touched () { local p; for p in $(echo "$1" | tr ',' ' '); do ( cd "$T" && git apply --numstat "$(pp "$p")" | awk '{print $3}' ); done | awk '!s[$0]++'; }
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
    case $P in c5|c4|c5g|c4g) ;; *) echo "build c5|c4|c5g|c4g" >&2; exit 2 ;; esac
    rm -rf "${R:?}/${P:?}"; mkdir -p "$S"
    ln -sfn "$T/explorations/apl" "$R/$P/apl"; ln -sfn "$T/explorations/run-c" "$R/$P/run-c"
    case $P in
      c5|c5g) cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] \
             "$T"/explorations/run-c5/fable/check/MicroGptQuick.fss "$SP/C5Steps.fss" "$S/" ;;
      c4|c4g) cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] \
             "$T"/explorations/run-c4/src/MicroGptFlatQuick.fss "$SP/C4Steps.fss" "$S/" ;;
    esac
    # c5g, c4g: the program's vocabulary with its proven sites reading by get (proven-c5.patch, proven-c4.patch)
    case $P in *g) ( cd "$S" && patch -p1 < "$HERE/proven-${P%g}.patch" ) || exit 1 ;; esac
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
    if [ -n "${NOWAIT:-}" ]; then : > "$O/$L.txt"; else wait_others > "$O/$L.txt" || exit 3; fi   # NOWAIT=1: a run that is not timed
    CP=$(classpath "$C" "$SH")
    { machine; echo "variant $V (lib $LIB, shadow $SH), tree $T, FORTRESS_THREADS=$N, MG_STEPS=$STEPS, flags $JAVA_FLAGS $*"; } >> "$O/$L.txt"
    start=$(date +%s.%N)
    ( cd "$S" && FORTRESS_THREADS=$N MG_STEPS=$STEPS FORTRESS_CACHES="$C" timeout -k 10 3000 $NICE \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 "$@" -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper $D ) >> "$O/$L.txt" 2>&1
    rc=$?
    echo "load after '$(cut -d' ' -f1-3 /proc/loadavg)', secs $(echo "$(date +%s.%N) - $start" | bc)" >> "$O/$L.txt"
    others && echo "WARNING: a process of the batch was live at the end of this run" >> "$O/$L.txt"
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
  prog)
    # prog <variant> <file.fss>: a program of its own (as OffsetErrorCheck.fss beside this file) compiled against
    # the variant's library and run under its shadow and flags, as storecheck does StoreCheck
    V=$1 F=$2; N=$(basename "$F" .fss); set -- $(variant "$V") || exit 2; LIB=$1 SH=$2; shift 2
    PC=$R/pc-$V-$N; rm -rf "${PC:?}"; mkdir -p "$PC/src"; cp -a "$R/lib-$LIB" "$PC/caches"; cp "$F" "$PC/src/"
    { machine; echo "variant $V (lib $LIB, shadow $SH, flags $*), $N compiled"; } > "$O/prog-$N-$V.txt"
    SHADOW=""; [ "$SH" != - ] && SHADOW="$R/shadow-$SH/classes:"
    CP="$SHADOW$(FORTRESS_CACHES="$PC/caches" "$T/bin/fortress_classpath")"
    ( cd "$PC/src" && FORTRESS_CACHES="$PC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS -Dfile.encoding=UTF-8 \
        -cp "$CP" com.sun.fortress.Shell compile "$N.fss" ) >> "$O/prog-$N-$V.txt" 2>&1
    echo "compile rc=$?" >> "$O/prog-$N-$V.txt"
    RCP="$SHADOW$(FORTRESS_CACHES="$PC/caches" "$T/bin/run_classpath")"
    ( cd "$PC/src" && FORTRESS_THREADS=1 FORTRESS_CACHES="$PC/caches" timeout -k 10 1200 $NICE java $JAVA_FLAGS \
        -Dfile.encoding=UTF-8 "$@" -cp "$RCP" com.sun.fortress.runtimeSystem.MainWrapper "$N" ) >> "$O/prog-$N-$V.txt" 2>&1
    echo "rc=$?" >> "$O/prog-$N-$V.txt"; grep 'VERDICT\|rc=' "$O/prog-$N-$V.txt" | tr '\n' ' '; echo ;;
  *) echo "usage: run.sh <tree> lib|shadow|build|overlay|check|steps|jfr|storecheck|prog ..." >&2; exit 2 ;;
esac
