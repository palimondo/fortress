#!/bin/bash
# Tests of wait.sh, in about a minute: bash explorations/coordinator/tools/test_wait.sh
W=$(cd "$(dirname "$0")" && pwd)/wait.sh ; T=$(mktemp -d) ; trap 'rm -rf "$T"' EXIT ; bad=0
mkdir -p "$T/a/tmp/x" "$T/b/tmp" ; : > "$T/a/.git" ; : > "$T/b/.git"
try () {         # try <what> <status> <text in the output> <arguments of wait.sh>
    local what=$1 want=$2 text=$3 out rc ; shift 3
    out=$("$W" "$@" 2>&1) ; rc=$?
    if [ $rc -eq "$want" ] && [[ "$out" == *"$text"* ]] ; then echo "ok   $what" ; else echo "BAD  $what: $rc, $out" ; bad=$((bad+1)) ; fi
}
( sleep 6 ; printf 'BUILD SUCCESSFUL\nEXIT=0\n' >> "$T/a/tmp/x/log" ) &
try "waits for the program's end, and shows its verdict" 0 "BUILD SUCCESSFUL" "$T/a/tmp/x/log" 60
try "a second wait in the same message, for a program that still runs: it does not wait" 1 "NOT WAITED" "$T/a/tmp/other" 60
try "and a third" 1 "NOT WAITED" "$T/a/tmp/other" 60
try "in the same message, for a program that has ended: it answers" 0 "EXIT=0" "$T/a/tmp/x/log"
try "another worktree is not in the way" 1 "Still running after 5" "$T/b/tmp/log" 5
sleep 2.3
try "the wait of the next message" 1 "Still running after 5" "$T/a/tmp/other" 5
sleep 2.3
( cd "$T/a" && "$W" tmp/x/log > "$T/out" ) ; grep -q EXIT=0 "$T/out" && echo "ok   a log named from the tree's folder" || { echo "BAD  a log named from the tree's folder" ; bad=$((bad+1)) ; }
sleep 2.3
{ seq 1 40 | sed 's/^/row /' ; printf 'x%.0s' $(seq 1 300) ; echo ; } > "$T/a/tmp/run" ; echo "beside" > "$T/a/tmp/beside"
"$W" "$T/a/tmp/run" "$T/a/tmp/beside" 5 -g 'row 3' > "$T/out" ; rc=$?
[ $rc -eq 1 ] && grep -q '^row 40$' "$T/out" && ! grep -q '^row 38$' "$T/out" && grep -q '^beside$' "$T/out" && grep -q '^30:row 30$' "$T/out" && [ "$(awk '{ print length }' "$T/out" | sort -n | tail -1)" -le 200 ] \
    && echo "ok   a program that still runs: its last three lines, cut, the other log's last line, and the lines asked for" || { echo "BAD  what it shows of a running program: $rc" ; cat "$T/out" ; bad=$((bad+1)) ; }
sleep 2.3
out=$("$W" "$T/a/tmp/run" 5 ; tail -3 "$T/a/tmp/run" ; ls "$T/a/tmp" ; "$W" "$T/a/tmp/run" 5) ; case "$out" in *"Still running after 5"*"NOT WAITED"*) echo "ok   a tail behind a wait does no harm, and a second wait behind the tail is still seen" ;; *) echo "BAD  a tail between two waits: $out" ; bad=$((bad+1)) ;; esac
sleep 2.3
"$W" "$T/a/tmp/run" 60 > /dev/null 2>&1 & cut=$! ; sleep 1 ; kill $cut ; wait $cut 2>/dev/null
try "a wait that a stop had cut leaves nothing behind: the next one waits" 1 "Still running after 5" "$T/a/tmp/run" 5
# The main tree, where the gate and the writer of the record work at once: neither is in the way of the other.
M=$T/main ; mkdir -p "$M/tmp/gate-batch-1/deep" "$M/tmp/gather" "$M/explorations/coordinator/tools" ; git init -q "$M"
try "in the main tree the gate waits" 1 "Still running after 5" "$M/tmp/gate-batch-1/suite.txt" 5
try "and right after it the writer of the record, in its own folder" 1 "Still running after 5" "$M/tmp/gather/pdf.txt" 5
try "a second wait of the same agent, also for a log deeper in its folder: it does not wait" 1 "NOT WAITED" "$M/tmp/gather/deep/x.txt" 5 
# A word from the coordinator lies in the main tree, whatever tree the script is in.
cp "$W" "$M/explorations/coordinator/tools/" ; ( cd "$M" && git add explorations && git -c user.name=t -c user.email=t@t -c commit.gpgsign=false commit -qm x && git worktree add -q --detach "$T/linked" )
echo "gate.md was corrected: read it again" > "$M/tmp/to-the-agents.txt"
for from in "$M" "$T/linked" ; do
    out=$("$from/explorations/coordinator/tools/wait.sh" "$T/a/tmp/x/log") ; case "$out" in *"-- from the coordinator"*"read it again"*) echo "ok   the coordinator's word is shown, by the script in $(basename "$from")" ;; *) echo "BAD  the coordinator's word: $out" ; bad=$((bad+1)) ;; esac
done
"$W" > "$T/out" ; [ $? -eq 2 ] && grep -q usage "$T/out" && echo "ok   no log named: the usage" || { echo "BAD  no log named" ; bad=$((bad+1)) ; }
grep -q '%N\|%3N' "$W" && { echo "BAD  a date that a Mac does not know" ; bad=$((bad+1)) ; }
echo "problems: $bad" ; exit $((bad > 0))
