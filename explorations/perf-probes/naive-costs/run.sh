#!/bin/bash
# run.sh <tree> <mode> [args]: the compiled microGPT probe (REPORT.md beside this file).  It writes only
# under <tree>/tmp/mgc/ (layouts, private caches, shadows, outputs in tmp/mgc/out).
#   build <prog>        lay out <prog> in <tree>/tmp/mgc/<prog>/w/src, with ../../apl and ../../run-c reaching
#                       the tree's weights, corpus and goldens, and a private copy of the tree's
#                       default_repository/caches-one; then, with FORTRESS_LIBRARY=one, link its quick check
#                       and the driver, and run the quick check at FORTRESS_THREADS=1 (out/run-<prog>-*.txt).
#                       <prog>: c5 (explorations/run-c5/fable: lib/, src/, check/MicroGptQuick.fss, C5Steps.fss),
#                       c4 (explorations/run-c4/src: FlatArrays, FlatData, MicroGptFlat, MicroGptFlatQuick.fss,
#                       C4Steps.fss), and c5h, c4h: the same with c5-r1436-hack.patch, c4-r1435-hack.patch.
#   shadows             compile the class-path shadows, each into tmp/mgc/shadow-<v>/classes:
#                       notx  shadow-notx.patch: BaseTask.inATransaction() false, FortressArrayStore sees no
#                             transaction (right for these programs, which open none);
#                       cc    shadow-closure-table.patch: RTHelpers.loadClosureClass keeps what it loads in a
#                             table that outlives the call.
#                       cn    shadow-count-lookups.patch: RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])
#                             counts its calls, its misses, the distinct tables and the keys it misses, and prints
#                             them as DIAG lines when the JVM exits (a diagnostic, not timed).
#   steps <prog> <threads> <steps> <label> [variant] [jvm flags...]
#                       one run of the driver at FORTRESS_THREADS=<threads>, MG_STEPS=<steps>, out/<label>.txt,
#                       ended by rc=; variant base (default), notx, cc or cn.  The command is bin/run's (java
#                       $JAVA_FLAGS -cp <run_classpath> MainWrapper), the shadow's classes first for notx, cc.
#   session <rounds> <steps>   the timed pairs: <rounds> rounds of c4h and c5h, at 1 and 4 threads, each
#                       variant base, notx, cc in turn: out/time-<prog>-t<n>-<variant>-r<round>.txt.
#   jfr <prog> <threads> <steps> <delay>   one run of the driver with JFR (settings=profile, execution
#                       samples every 2 ms, allocation samples throttled at 2000/s, the recording started
#                       <delay> after the JVM, past the JIT's warm-up): out/jfr-<prog>-t<threads>.{txt,jfr}.
#   summaries           the JFR summaries beside this file (jfr-<prog>-t<n>.txt), from out/jfr-*.jfr.
#   java [forks] [processes]   the pure-Java microGPT's bench (explorations/java-baseline/run.sh bench), its
#                       classes under tmp/mgc/java.
# Each timed run (steps, session, jfr, java) first waits while the gate's timed runs (pgrep -f
# 'checker-count|mg-run.sh') are live, checked every 10 s for at most 30 minutes, and gives up after that.
set -u
T=$(cd "$1" && pwd) || exit 2; MODE=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd); ME=$HERE/run.sh
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=$T/tmp/mgc; O=$R/out; mkdir -p "$O"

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
        [ $n -ge 1800 ] && { echo "the gate's timed runs stayed live for 30 minutes: not started"; return 1; }
        sleep 10; n=$((n + 10))
    done
    [ $n -gt 0 ] && echo "waited ${n}s for the gate's timed runs"
    return 0
}
driver () { case $1 in c5|c5h) echo C5Steps ;; c4|c4h) echo C4Steps ;; *) return 1 ;; esac; }

case $MODE in
  build)
    P=$1; S=$R/$P/w/src; C=$R/$P/caches
    rm -rf "$R/$P"; mkdir -p "$S"
    ln -sfn "$T/explorations/apl" "$R/$P/apl"; ln -sfn "$T/explorations/run-c" "$R/$P/run-c"
    case $P in
      c5|c5h) cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] \
                 "$T"/explorations/run-c5/fable/check/MicroGptQuick.fss "$HERE/C5Steps.fss" "$S/"; Q=MicroGptQuick
              if [ $P = c5h ]; then ( cd "$S" && patch -s -p0 < "$HERE/c5-r1436-hack.patch" ) || exit 1; fi ;;
      c4|c4h) cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] \
                 "$T"/explorations/run-c4/src/MicroGptFlatQuick.fss "$HERE/C4Steps.fss" "$S/"; Q=MicroGptFlatQuick
              if [ $P = c4h ]; then ( cd "$S" && patch -s -p0 < "$HERE/c4-r1435-hack.patch" ) || exit 1; fi ;;
      *) echo "build c5|c4|c5h|c4h" >&2; exit 2 ;;
    esac
    cp -a "$T/default_repository/caches-one" "$C"
    for X in $Q $(driver $P); do
      ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 1500 "$T/bin/fortress" link "$X.fss" ) > "$O/link-$P-$X.txt" 2>&1
      echo "rc=$?" >> "$O/link-$P-$X.txt"
    done
    ( cd "$S" && FORTRESS_THREADS=1 FORTRESS_CACHES="$C" timeout -k 10 1500 "$T/bin/fortress" run "$Q" ) > "$O/run-$P-$Q.txt" 2>&1
    echo "rc=$?" >> "$O/run-$P-$Q.txt" ;;
  shadows)
    for v in notx cc cn; do
      W=$R/shadow-$v; rm -rf "$W"; mkdir -p "$W/src" "$W/classes"
      case $v in
        notx) cp "$T/ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java" \
                 "$T/ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressArrayStore.java" "$W/src/"
              PATCH=$HERE/shadow-notx.patch ;;
        cc)   cp "$T/ProjectFortress/src/com/sun/fortress/runtimeSystem/RTHelpers.java" "$W/src/"
              PATCH=$HERE/shadow-closure-table.patch ;;
        cn)   cp "$T/ProjectFortress/src/com/sun/fortress/runtimeSystem/RTHelpers.java" "$W/src/"
              PATCH=$HERE/shadow-count-lookups.patch ;;
      esac
      ( cd "$W/src" && patch -s -p0 < "$PATCH" ) || exit 1
      javac -nowarn -g -encoding UTF-8 \
          -cp "$T/ProjectFortress/build-one:$T/ProjectFortress/build:$T/ProjectFortress/third_party/asm/asm-9.10.1.jar" \
          -d "$W/classes" "$W"/src/*.java 2>&1 | grep -v '^Note:\|_JAVA_OPTIONS'
      find "$W/classes" -name '*.class' | sed "s|^$R/||"
    done ;;
  steps)
    P=$1 N=$2 STEPS=$3 L=$4 V=${5:-base}; shift 4; [ $# -gt 0 ] && shift
    D=$(driver "$P") || exit 2
    S=$R/$P/w/src; C=$R/$P/caches
    wait_gate > "$O/$L.txt" || exit 3
    CP=$(FORTRESS_CACHES="$C" "$T/bin/run_classpath")
    [ "$V" != base ] && CP="$R/shadow-$V/classes:$CP"
    { machine; echo "variant $V, FORTRESS_THREADS=$N, MG_STEPS=$STEPS, flags $JAVA_FLAGS $*"; } >> "$O/$L.txt"
    start=$(date +%s.%N)
    ( cd "$S" && FORTRESS_THREADS=$N MG_STEPS=$STEPS FORTRESS_CACHES="$C" timeout -k 10 3000 \
        java $JAVA_FLAGS -Dfile.encoding=UTF-8 "$@" -cp "$CP" com.sun.fortress.runtimeSystem.MainWrapper $D ) >> "$O/$L.txt" 2>&1
    rc=$?
    echo "load after '$(cut -d' ' -f1-3 /proc/loadavg)', secs $(echo "$(date +%s.%N) - $start" | bc)" >> "$O/$L.txt"
    gate_busy && echo "WARNING: the gate's timed runs were live at the end of this run" >> "$O/$L.txt"
    echo "rc=$rc" >> "$O/$L.txt" ;;
  session)
    ROUNDS=$1 STEPS=$2
    for r in $(seq "$ROUNDS"); do for P in c4h c5h; do for N in 1 4; do for V in base notx cc; do
      "$ME" "$T" steps $P $N "$STEPS" "time-$P-t$N-$V-r$r" $V
      echo "$(date -u +%H:%M:%S) time-$P-t$N-$V-r$r $(tail -1 "$O/time-$P-t$N-$V-r$r.txt")"
    done; done; done; done ;;
  jfr)
    P=$1 N=$2 STEPS=$3 DELAY=$4; L=jfr-$P-t$N
    "$ME" "$T" steps "$P" "$N" "$STEPS" "$L" base \
        "-XX:StartFlightRecording:filename=$O/$L.jfr,settings=profile,delay=$DELAY,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s" ;;
  java)
    wait_gate || exit 3
    machine; JAVA_BASELINE_OUT=$R/java "$T/explorations/java-baseline/run.sh" bench "$@"
    if gate_busy; then echo "WARNING: the gate's timed runs were live at the end of this run"; fi ;;
  summaries)   # the JFR summaries beside this file: jfr-<prog>-t<n>.txt from out/jfr-<prog>-t<n>.jfr
    for J in "$O"/jfr-*.jfr; do
      L=$(basename "$J" .jfr); F=$HERE/$L.txt
      { echo "# $L: the run's lines (out/$L.txt), then jfr-breakdown.py, then jfr's own views"
        grep -v '^step \|^Picked up' "$O/$L.txt"
        python3 "$HERE/steps.py" 100 "$O/$L.txt" | sed -n 1,3p
        echo; python3 "$HERE/jfr-breakdown.py" "$J"
        for v in hot-methods allocation-by-class gc-pauses gc-cpu-time; do
          echo; echo "## jfr view $v"; jfr view --width 300 "$v" "$J" 2>/dev/null | grep -v '^Picked up' | head -40
        done
      } > "$F"
      echo "$F"
    done ;;
  *) echo "usage: run.sh <tree> build|shadows|steps|session|jfr|summaries|java ..." >&2; exit 2 ;;
esac
