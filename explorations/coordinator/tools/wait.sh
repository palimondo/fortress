#!/bin/bash
# wait.sh LOG [OTHER-LOG] [SECONDS] [-g PATTERN]: waits until a program in the background has ended, for 240 seconds at most.
#
# The program was started with nohup, and the line that started it writes EXIT=<status> into LOG as its last line. If that
# line is there, or comes while this waits, the program has ended: this prints the lines of LOG that give the verdict, and
# returns 0. If the time is over first, it says "Still running", with the seconds, and returns 1. Then run it again, in a
# new message.
#
# In both cases it also prints the last three lines of LOG, the last line of OTHER-LOG if one is named, and with -g the
# lines of LOG that match PATTERN, twenty at most. A line is cut after 200 characters. So no tail, grep or ls is needed
# after it. (Two of three waits of climb batch 43 had one behind them, mostly on the same log.) One that stands there
# all the same does no harm.
#
# Why no longer than 240 seconds, and why each wait alone in its message.
#
# An agent works in messages. With each message the server gets the whole conversation again. It keeps a copy for five
# minutes, the prompt cache, so that only what is new has to be written. Each message renews those five minutes. If none
# comes for longer, the server has forgotten, and the next message writes the whole conversation again, up to 690,000
# tokens. The five minutes count from the start of the message that holds the wait, and the agent's thinking before it is
# part of them. That once took 45 seconds. Hence 240 seconds and not 300.
# So an agent that waits for an hour does not sleep for an hour. It waits four minutes, sends a message of one line, waits
# four minutes, and so on: about 15 short messages an hour, and the copy is never lost.
#
# An agent may put several commands into one message. They run one after another, and the next message goes out only when
# the last has ended. So two waits in one message are eight minutes without a message, and the copy is lost. Agents were
# told so, and ten of twelve who copied the text of this program into their own commands shortened it. Hence this file, and
# hence the guard in it: a wait that begins right after the end of another one is in the same message. It does not wait. It
# says so and returns 1. The two cases are easy to tell apart: in 3,160 waits, the second wait of a message began 0.3 to 0.8
# seconds after the end of the first, and the wait of a next message never sooner than 2.3 seconds.
#
# The end of the last wait is kept for each worktree, in its tmp/.last-wait, so that agents in other trees are not in the way.
# Agents run this file from the main tree, so a correction of it reaches those that are at work. It runs on Linux and macOS.
#
# A word from the coordinator. If <main tree>/tmp/to-the-agents.txt is there, each wait shows its lines. An agent that goes on
# after a stop does not see that a file which it had read was corrected, and no message can tell it. This can. The coordinator
# writes the file, such as "gate.md was corrected at 18:40 UTC: read it again", and deletes it when each agent has seen it.
set -u
log= other= max=240 pattern=
while [ $# -gt 0 ] ; do
    case "$1" in
        -g) pattern=${2:-} ; shift ;;
        *[!0-9]*) if [ -z "$log" ] ; then log=$1 ; else other=$1 ; fi ;;
        ?*) max=$1 ;;
    esac
    shift
done
[ -n "$log" ] || { echo "usage: wait.sh LOG [OTHER-LOG] [SECONDS] [-g PATTERN]" ; exit 2 ; }
[ "$max" -gt 240 ] && max=240

# The worktree that the log lies in, or else the one that this is run from: the first folder upwards that holds .git.
tree=$(cd "$(dirname "$log")" 2>/dev/null && pwd || pwd)
while [ "$tree" != / ] && [ ! -e "$tree/.git" ] ; do tree=$(dirname "$tree") ; done
[ "$tree" = / ] && tree=${TMPDIR:-/tmp}
mark=$tree/tmp/.last-wait
word=$(cd "$(dirname "$0")/../../.." 2>/dev/null && pwd)/tmp/to-the-agents.txt
mkdir -p "$tree/tmp"

finish () {      # finish <status>: shows where the program stands, and keeps the time at which this wait ended
    if [ -e "$log" ] ; then
        echo "-- the last lines of $log"
        tail -n 3 "$log" | cut -c 1-200
        [ -z "$pattern" ] || { echo "-- its lines with $pattern" ; grep -n -e "$pattern" "$log" | tail -n 20 | cut -c 1-200 ; }
    else
        echo "There is no file $log."
    fi
    [ ! -s "$word" ] || { echo "-- from the coordinator" ; cut -c 1-400 "$word" ; }
    [ -z "$other" ] || { echo "-- the last line of $other" ; tail -n 1 "$other" 2>&1 | cut -c 1-200 ; }
    date +%s > "$mark"
    exit "$1"
}

has_ended () { grep -q '^EXIT=' "$log" 2>/dev/null ; }

waited=0
while ! has_ended ; do
    if [ "$waited" -eq 0 ] ; then
        last=$(cat "$mark" 2>/dev/null || echo 0)
        case "$last" in ''|*[!0-9]*) last=0 ;; esac
        if [ $(( $(date +%s) - last )) -le 1 ] ; then
            echo "NOT WAITED. Another wait in this tree has just ended, so this one stands in the same message. Send each wait alone, as the only command of its message."
            finish 1
        fi
    fi
    if [ "$waited" -ge "$max" ] ; then
        echo "Still running after $waited seconds. Run this again, alone in your next message."
        finish 1
    fi
    sleep 5
    waited=$((waited + 5))
done
grep -n '^BUILD \|^Total time:\|^OK (\|^FAILURES!!!\|^Tests run:\|^EXIT=' "$log" | cut -c 1-200
finish 0
