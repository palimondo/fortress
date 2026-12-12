#!/bin/bash
# gated.sh <command...>: waits until no other tree's C4Steps or C5Steps driver (a folder outside /home/user/fortress-ub3*),
# checker-count or mg-run.sh has run for 60 s in a row (at most 3 hours), then runs the command: a timed session of
# slice 3 (REPORT.md beside this file) that runs whole beside another probe's.
quiet=0; n=0
while [ $quiet -lt 60 ]; do
  busy=0
  for p in $(pgrep -f 'MainWrapper (C4Steps|C5Steps)'); do
    case "$(readlink /proc/$p/cwd 2>/dev/null)" in /home/user/fortress-ub3*) ;; '') ;; *) busy=1 ;; esac
  done
  pgrep -f 'checker-count|mg-run.sh' > /dev/null && busy=1
  if [ $busy = 1 ]; then quiet=0; else quiet=$((quiet + 5)); fi
  sleep 5; n=$((n + 5))
  [ $n -ge 10800 ] && { echo "the machine stayed busy for 3 hours: not started"; exit 3; }
done
echo "$(date -u +%H:%M:%S) quiet for 60 s after ${n} s; starting"
exec "$@"
