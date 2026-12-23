#!/bin/bash
# series.sh: the runs of RESULT-one-jvm.md, each after a wait for a machine without another JVM (at most 20 minutes)
. /tmp/claude-0/s/942566632896/scratchpad/queues/onejvm/env1.sh
A=$Q/sample.txt ; B=$J/reversed.txt ; tac $A > $B ; O=$J/m ; mkdir -p $O
quiet () { local n=0 ; [ -e /tmp/claude-0/s/942566632896/scratchpad/batch43/run2-launched ] && { echo "batch 43's run 2 has started: stopped" ; exit 0 ; }
    while pgrep -x java > /dev/null ; do [ $((n % 60)) -eq 0 ] && echo "$(date -u +%T) waiting for a JVM: $(ps -C java -o args= | grep -o '/home/user/[a-z0-9-]*' | sort -u | tr '\n' ' ')" ; sleep 3 ; n=$((n+3)) ; [ $n -ge 1200 ] && { echo "still a JVM after 20 minutes: goes on beside it" ; break ; } ; done ; }
# a run beside which other JVMs used more than 8 % of the machine's processor time is kept as <out>-beside<k> and done again
s () { local k r ; for k in 1 2 3 4 ; do quiet ; bash $J/stage.sh "$@"
    r=$(awk -F'\t' 'NR==2 {a=$1} {b=$1 ; x=$12} END {print (x > 0.08*4*(b-a)) ? 1 : 0}' $2/samples.tsv) ; [ $r = 0 ] && return
    echo "   another JVM ran beside it: $(cut -f3 $2/samples.tsv.others | grep -oE '/home/user/fortress[a-z0-9-]*|scratchpad/[a-z0-9-]+' | sort -u | tr '\n' ' ')" ; [ $k -lt 4 ] && { rm -rf $2-beside$k ; mv $2 $2-beside$k ; } ; done ; }
for what in "$@" ; do case $what in
    ref)   s fresh $O/fresh 1 $A ;;
    ref3)  s fresh $O/fresh-b 3 $B ;;
    one)   s onejvm $O/one-a 1 $A ;;
    oneb)  s onejvm $O/one-b 1 $B ;;
    two)   s onejvm $O/two 2 $A ;;
    four)  s onejvm $O/four 4 $A ;;
    three) s onejvm $O/three 3 $A ;;
    run1)  s run $O/run1 1 $A $O/one-a ;;
    run2)  s run $O/run2 2 $A $O/one-b ;;
    run3)  s run $O/run3 3 $A $O/two ;;
    whole)  s onejvm $O/whole 1 $J/whole.txt ;;
    wholeb) s onejvm $O/whole-b 2 $J/whole-reversed.txt ;;
    wholer) s run $O/whole-run 2 $J/whole.txt $O/whole ;;
esac ; done
