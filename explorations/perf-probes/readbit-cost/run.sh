#!/bin/sh
# Build ReadBit into a scratch folder and run it: two default runs and one
# with -XX:-UseSuperWord, one after another, at nice 19, one thread of work.
# Usage: ./run.sh OUTDIR [ROUNDS] [TARGET_MS_PER_PASS]
set -e
OUT=${1:?outdir}; ROUNDS=${2:-40}; TARGET=${3:-100}
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT/classes"
javac -d "$OUT/classes" "$HERE/ReadBit.java"
{ echo "nproc $(nproc)"; grep -m4 -E '^(model name|cpu family|model|cpu MHz)' /proc/cpuinfo
  echo "boot $(uptime -s)"; echo "loadavg-start $(cat /proc/loadavg)"
  java -version 2>&1 | grep -v Picked; } > "$OUT/machine.txt"
for run in 1 nosw 2; do
  FLAGS=""; [ "$run" = nosw ] && FLAGS="-XX:-UseSuperWord"
  echo "loadavg-before-$run $(cat /proc/loadavg)" >> "$OUT/machine.txt"
  nice -n 19 java $FLAGS -cp "$OUT/classes" ReadBit "$ROUNDS" "$TARGET" > "$OUT/run-$run.txt" 2>&1
  echo "loadavg-after-$run $(cat /proc/loadavg)" >> "$OUT/machine.txt"
done
python3 "$HERE/analyze.py" "$OUT/run-1.txt" "$OUT/run-2.txt" > "$OUT/pooled.txt"
python3 "$HERE/analyze.py" "$OUT/run-nosw.txt" > "$OUT/nosw.txt"
# Section 5's map probe: a vectorisable loop, with and without SuperWord.
javac -d "$OUT/classes" "$HERE/MapProbe.java"
for sw in on off; do
  FLAGS=""; [ "$sw" = off ] && FLAGS="-XX:-UseSuperWord"
  echo "loadavg-before-map-$sw $(cat /proc/loadavg)" >> "$OUT/machine.txt"
  nice -n 19 java $FLAGS -cp "$OUT/classes" MapProbe 40 100 > "$OUT/map-$sw.txt" 2>&1
  nice -n 19 java -DlogN=12 $FLAGS -cp "$OUT/classes" MapProbe 40 25000 > "$OUT/map12-$sw.txt" 2>&1
done
python3 "$HERE/analyze.py" "$OUT/map-on.txt" > "$OUT/map-on-summary.txt"
python3 "$HERE/analyze.py" "$OUT/map-off.txt" > "$OUT/map-off-summary.txt"
python3 "$HERE/analyze.py" "$OUT/map12-on.txt" > "$OUT/map12-on-summary.txt"
python3 "$HERE/analyze.py" "$OUT/map12-off.txt" > "$OUT/map12-off-summary.txt"
# The read and write probe once more at a cache-resident 2^12 elements.
echo "loadavg-before-small $(cat /proc/loadavg)" >> "$OUT/machine.txt"
nice -n 19 java -DlogN=12 -cp "$OUT/classes" ReadBit "$ROUNDS" "$TARGET" > "$OUT/run-small.txt" 2>&1
python3 "$HERE/analyze.py" "$OUT/run-small.txt" > "$OUT/small.txt"
