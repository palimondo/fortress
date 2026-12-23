#!/bin/bash
# stage.sh fresh|onejvm|run <out> <workers> <list> [<compiled out>]: one stage of the trial, with its times.
#   fresh   each program compiled in a JVM of its own, as step 7 does, <workers> at a time
#   onejvm  <workers> JVMs, each compiling one program after another; a JVM that dies is followed by another, which
#           goes on with the programs that nobody has claimed; ONEJVM_OPTS go to it
#   run     the programs that <compiled out> compiled, each run in a JVM of its own, <workers> at a time; one that fails
#           and imports a component without a jar is linked and run again, as step 7's driver does
# Every worker has its own copy of the clean caches; the programs are claimed from one list.
set -u
. /tmp/claude-0/s/942566632896/scratchpad/queues/onejvm/env1.sh
KIND=$1 O=$2 N=$3 LIST=$4 FROM=${5:-}
PRISTINE=$J/clean ; . $J/driver-functions.sh
rm -rf "$O" ; mkdir -p "$O/claims" "$O/raw/tests" "$O/files"
for i in $(seq $N) ; do mkdir -p $O/w$i/tmp ; cp -a $J/clean $O/w$i/caches ; done ; sync
cd $R/ProjectFortress
ms () { echo $((${EPOCHREALTIME/./}/1000)) ; }
each () {   # each <worker> <function>: the claimed programs, one after another
    local i=0 corpus f ; while IFS=$'\t' read -r corpus f ; do i=$((i+1)) ; mkdir $O/claims/$i 2>/dev/null || continue ; $2 $1 "$corpus" "$f" < /dev/null ; done < $LIST ; }
fresh1 () { local c=$O/w$1/caches a b rc ; a=$(ms) ; timeout -k 5 120 bash -c '. $0/env1.sh ; fjava "$@"' $J $c $O/w$1/tmp com.sun.fortress.Shell compile $2/$3 > $O/raw/$2/$3.compile 2>&1 ; rc=$? ; b=$(ms)
    printf '%s/%s\t%s\t%s\n' $2 $3 $rc $((b-a)) >> $O/results-w$1.tsv ; python3 -I $J/collect.py $c $J/clean $O/files/$3 ; }
onejvm () { local n rc pid
    while [ $(ls $O/claims | wc -l) -lt $(wc -l < $LIST) ] ; do
        EXTRA="${ONEJVM_OPTS:-}" fjava $O/w$1/caches $O/w$1/tmp OneJvm $LIST $O/claims $O/w$1/caches $J/clean $O > $O/w$1/jvm.txt 2>&1 & pid=$! ; wait $pid ; rc=$?
        [ $rc -eq 0 ] && return
        for n in $(grep -lxE "[0-9]+" $O/claims/*/pid 2>/dev/null) ; do   # the program that the JVM held when it died
            local p=$(sed -n "$(basename $(dirname $n))p" $LIST | tr '\t' /) k=$(cat $n)
            grep -qF "$p	" $O/results-*.tsv && continue ; [ -d /proc/$k ] && continue
            printf '%s\t%s\t%s\n' "$p" $rc 0 >> $O/results-died.tsv ; echo "$p ended its JVM, exit $rc" >> $O/died.txt
        done
        rm -rf $O/w$1/caches ; cp -a $J/clean $O/w$1/caches
    done ; }
run1 () { local c=$O/w$1/caches a b crc rrc= ct rt= comp cmd=compile ; crc=$(awk -F'\t' -v p="$2/$3" '$1==p{print $2}' $FROM/results*.tsv) ; ct=$(awk -F'\t' -v p="$2/$3" '$1==p{print $3}' $FROM/results*.tsv)
    comp=$(component_of $2/$3) ; [ -n "$comp" ] || comp=${3%.*} ; cp $FROM/raw/$2/$3.compile $O/raw/$2/ ; local T=$(ms)
    if [ "$crc" = 0 ] ; then
        cp -a $FROM/files/$3/added/. $c/ ; a=$(ms) ; timeout -k 5 60 bash -c '. $0/env1.sh ; rjava "$@"' $J $c $O/w$1/tmp $comp > $O/raw/$2/$3.run 2>&1 ; rrc=$? ; b=$(ms) ; rt=$((b-a))
        if [ $rrc != 0 ] && imports_unbuilt $2/$3 ; then
            cmd=link ; mv $O/raw/$2/$3.run $O/raw/$2/$3.unlinked.run
            a=$(ms) ; timeout -k 5 120 bash -c '. $0/env1.sh ; fjava "$@"' $J $c $O/w$1/tmp com.sun.fortress.Shell link $2/$3 > $O/raw/$2/$3.compile 2>&1 ; crc=$? ; b=$(ms) ; ct=$((b-a)) ; rrc= ; rt=
            [ $crc = 0 ] && { a=$(ms) ; timeout -k 5 60 bash -c '. $0/env1.sh ; rjava "$@"' $J $c $O/w$1/tmp $comp > $O/raw/$2/$3.run 2>&1 ; rrc=$? ; b=$(ms) ; rt=$((b-a)) ; }
        fi
        rm -rf $O/w$1/drop ; python3 -I $J/collect.py $c $J/clean $O/w$1/drop
    fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $2 $3 "$comp" "$crc" "$rrc" "$ct" "$rt" $cmd $(($(ms)-T)) >> $O/runs-w$1.tsv ; }
UNBUILT=$(unbuilt_components) ; [ $KIND = fresh ] && F=fresh1 ; [ $KIND = run ] && F=run1
python3 -I $J/sampler2.py $O/samples.tsv $O/stop & S=$! ; sleep 1
others=$(pgrep -x java | wc -l) ; T0=$(ms) ; J0=$(awk '/^cpu /{print $2+$3+$4+$7+$8}' /proc/stat) ; P=()
for i in $(seq $N) ; do if [ $KIND = onejvm ] ; then onejvm $i & else each $i $F & fi ; P+=($!) ; done ; wait "${P[@]}"
T1=$(ms) ; J1=$(awk '/^cpu /{print $2+$3+$4+$7+$8}' /proc/stat) ; touch $O/stop ; wait $S
peak=$(awk -F'\t' 'NR>1{if($2>m)m=$2; if($11>j)j=$11; if($9>o)o=$9; x=$12} END{print "peak memory " m " MiB, largest JVM " j ", other JVMs at most " o+0 " with " x+0 " processor seconds"}' $O/samples.tsv)
rm -rf $O/w*/caches
if [ $KIND = run ] ; then
    mkdir -p $O/work/one $O/work/prelude ; ln -s $O/raw $O/work/one/raw ; cat $O/runs-w*.tsv | cut -f1-7 | sort > $O/work/one/results.tsv ; : > $O/work/prelude/results.tsv ; : > $O/work/candidates.txt
    awk -F'\t' '{print $1 "/" $2 "\tone"}' $LIST > $O/list.tsv
    python3 -B $R/explorations/coordinator/tools/suite-compiled/judge.py $O/list.tsv $O/work $O/verdicts > $O/judge.txt 2>&1
    v=$(python3 -I - $O/verdicts/verdicts.tsv $R/explorations/compile-ladder/climb-batch-43/gate/suite-compiled/verdicts.tsv <<'PY'
import sys
r = lambda p: {l.split('\t')[0]: l.rstrip('\n').split('\t')[3:] for l in open(p) if l.split('\t')[1:2] == ['one']}
a, b = r(sys.argv[1]), r(sys.argv[2]); d = [p for p in a if a[p] != b.get(p)]
print('verdicts', len(a), 'unlike the gate:', ' '.join(d) or 'none')
PY
)
fi
echo "$(date -u +%T) $KIND workers=$N $(basename $O): $(awk "BEGIN{printf \"%.1f s, processors %.2f\", ($T1-$T0)/1000, ($J1-$J0)*10/($T1-$T0)}"), $peak ${v:-}" | tee $O/line.txt
