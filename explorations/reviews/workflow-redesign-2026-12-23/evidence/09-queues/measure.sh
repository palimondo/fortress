#!/bin/bash
# measure.sh <set name> <list: corpus<TAB>file> <queues> ...: one run per number of queues, in the order given. Each run
# starts from copies of the clean library, waits until no other JVM runs, and leaves its files in <set name>/run<k>-q<n>/.
set -u
Q=/tmp/claude-0/s/942566632896/scratchpad/queues
R=/home/user/fortress
SET=$1 LIST=$2 ; shift 2
OOM=$(ls -d /sys/fs/cgroup/memory/process_api/*/claude-code-bash)/memory.oom_control
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_HOME="$R" FORTRESS_LIBRARY=one
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
CLEAN=$R/tmp/gate-batch-43/suite-compiled/one/root/pristine
[ -d "$Q/clean" ] || cp -a "$CLEAN" "$Q/clean"
k=0
for n in "$@" ; do
    k=$((k+1))
    if [ -e /tmp/claude-0/s/942566632896/scratchpad/batch43/run2-launched ] ; then echo "STOPPED before run $k: batch 43's run 2 has started" ; break ; fi
    w=0
    while pgrep -x java > /dev/null ; do
        [ $((w % 30)) -eq 0 ] && { echo "$(date -u +%T) waiting, a JVM runs:" ; ps -C java -o pid=,etime=,args= | cut -c1-300 ; }
        sleep 2 ; w=$((w+2))
    done
    D=$Q/$SET/run$k-q$n ; rm -rf "$D" ; mkdir -p "$D/claims"
    c0=$(date +%s.%3N)
    for i in $(seq "$n") ; do
        mkdir -p "$D/queue$i/root" ; cp -a "$Q/clean" "$D/queue$i/root/ladder-caches" ; ln -s "$Q/clean" "$D/queue$i/root/pristine"
        cp "$LIST" "$D/queue$i/subset.txt"
        python3 "$Q/make-driver.py" "$R/explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh" "$D/queue$i/driver.sh" "$D/queue$i" "$D/claims" || exit 1
    done
    sync ; c1=$(date +%s.%3N)
    python3 "$Q/sampler.py" "$D/samples.tsv" "$D/stop" & S=$!
    sleep 2
    o0=$(awk '/^oom_kill /{print $2}' "$OOM") ; b0=$(awk '/^cpu /{print $2+$3+$4+$7+$8, $9}' /proc/stat)
    t0=$(date +%s.%3N)
    P=()
    for i in $(seq "$n") ; do bash "$D/queue$i/driver.sh" > "$D/queue$i/driver.txt" 2>&1 & P+=($!) ; done
    codes= ; for p in "${P[@]}" ; do wait "$p" ; codes="$codes $?" ; done
    t1=$(date +%s.%3N)
    b1=$(awk '/^cpu /{print $2+$3+$4+$7+$8, $9}' /proc/stat) ; o1=$(awk '/^oom_kill /{print $2}' "$OOM")
    touch "$D/stop" ; wait "$S"
    { echo "queues	$n" ; echo "copy	$c0	$c1" ; echo "t0	$t0" ; echo "t1	$t1" ; echo "jiffies	$b0	$b1" ; echo "oomkills	$o0	$o1" ; echo "exits	$codes" ; } > "$D/meta.txt"
    # the queues' results joined, and the gate's own judge on them
    mkdir -p "$D/work/one/raw/tests" "$D/work/prelude" ; : > "$D/work/candidates.txt" ; : > "$D/work/prelude/results.tsv"
    cat "$D"/queue*/results.tsv | sort > "$D/work/one/results.tsv" ; cp "$D"/queue*/raw/tests/* "$D/work/one/raw/tests/"
    awk -F'\t' '{print $1 "/" $2 "\tone"}' "$LIST" > "$D/list.tsv"
    python3 -B "$R/explorations/coordinator/tools/suite-compiled/judge.py" "$D/list.tsv" "$D/work" "$D/out" > "$D/judge.txt" 2>&1
    rm -rf "$D"/queue*/root/ladder-caches
    echo "$(date -u +%T) run $k, $n queue(s): $(awk -v a="$t0" -v b="$t1" 'BEGIN{printf "%.1f", b-a}') s, exits$codes, $(head -1 "$D/judge.txt")"
done
