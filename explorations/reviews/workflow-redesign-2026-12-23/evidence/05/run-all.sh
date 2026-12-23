#!/bin/bash
# run-all.sh: reads the times again, all batches, oldest source first, and writes ../../times.tsv. After a new climb
# batch has landed and its transcripts are in the backup, run it from any folder; nothing else is needed. It takes some
# minutes and one processor; others.py, which reads every worker's transcript, runs only with "all" as an argument.
set -e; cd "$(dirname "$0")"; echo 19 > /proc/self/autogroup 2>/dev/null || true
step () { python3 "$1.py" ${3:-} > .new.tmp && mv .new.tmp "$2"; echo "$(date -u +%T) $2 $(wc -l < "$2")"; }
step launches launches.tsv
step agents agents.tsv
step summaries summaries.tsv
step batches batches.tsv
step gate-steps gate-steps.tsv
step pushes pushes.tsv
step demos demos.tsv
step times ../../times.tsv
step waits waits.tsv
if [ "${1:-}" = all ]; then step others others.tsv; fi
step beside beside.tsv
python3 floor.py > .new.tmp && mv .new.tmp floor.tsv
echo done
