#!/bin/bash
# run-all.sh: reads the transcripts and writes every table of this folder again. To add a batch: run evidence/05/run-all.sh
# first (its batches.tsv names the runs), or add a line to runs-added.tsv; then this. A run that was read before is kept
# in work/; name it to read it again: ./run-all.sh wf_e7c5453b-f43. Two minutes for one run, ten from nothing.
set -e; cd "$(dirname "$0")"; echo 19 > /proc/self/autogroup 2>/dev/null || true; export PYTHONDONTWRITEBYTECODE=1
step () { python3 "$1.py" > .new.tmp; mv .new.tmp "$2"; echo "$(date -u +%T) $2 $(wc -l < "$2")"; }
python3 parse.py; [ $# -eq 0 ] || python3 parse.py "$@"
[ -n "${NOMAIN:-}" ] || python3 main-parse.py
step lapses lapses.tsv; step causes causes.tsv; step tokens tokens.tsv
python3 main-lapses.py > .new.tmp 2> main-sums.txt; mv .new.tmp main-lapses.tsv; cat main-sums.txt
step calibrate life.txt; step tables tables.txt; step waits waits.txt; step beside beside.txt; step starts starts.txt; step headless headless.txt
