#!/bin/bash
# Runs ML and ML2 on JDK 28 EA with the JVM's layout printers, and summarises ML's output; then ML once
# more with each of three flattening flags switched off, printing the array lines of four classes.
# Usage: run-layouts.sh <jdk28 home> <classes dir> <out dir>
set -u
JDK=$1 CLS=$2 OUT=$3
mkdir -p "$OUT"
J=("$JDK/bin/java" --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED -Xmx4g -XX:+UnlockDiagnosticVMOptions)
PR=(-XX:+PrintValueLayout -XX:+PrintFlatArrayLayout -XX:+PrintFieldLayout)
"${J[@]}" "${PR[@]}" -cp "$CLS" ML > "$OUT/ml-print.txt" 2>&1; grep -q '^PASS ML' "$OUT/ml-print.txt" || echo "FAILED ML"
python3 -I "$(dirname "$0")/summarize.py" "$OUT/ml-print.txt" > "$OUT/ml-summary.txt"
"${J[@]}" "${PR[@]}" -cp "$CLS" ML2 > "$OUT/ml2-print.txt" 2>&1; grep -q '^PASS ML2' "$OUT/ml2-print.txt" || echo "FAILED ML2"
for f in -XX:-UseNullableAtomicValueFlattening -XX:-UseNullFreeAtomicValueFlattening -XX:-UseArrayFlattening; do
  "${J[@]}" -XX:+UnlockExperimentalVMOptions "$f" -cp "$CLS" ML > "$OUT/ml$f.txt" 2>&1
  echo "== $f"; grep -A4 -E '^== (VB|VISB|LDDIZ|VBB) ' "$OUT/ml$f.txt"
done
