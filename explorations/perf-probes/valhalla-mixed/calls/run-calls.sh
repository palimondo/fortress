#!/bin/bash
# Runs Calls.java's kernels on JDK 28 EA, each in its own JVM, with the scalarized calling convention on
# (the default) and off (-XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields), and prints each
# run's last three rounds. One more run of the DDIZ kernel with -XX:+PrintCompilation -XX:+PrintInlining
# shows that the step calls stayed out of line in C2.
# Usage: run-calls.sh <jdk28 home> <classes dir> <out dir> <rounds>
set -u
JDK=$1 CLS=$2 OUT=$3 ROUNDS=$4
mkdir -p "$OUT"
BASE=(--enable-preview -Xmx2g -XX:+UnlockDiagnosticVMOptions -XX:CompileCommand=quiet -XX:CompileCommand=dontinline,Calls::step*)
OFF=(-XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields)
for k in B BB SZ ISB DDIZ ZDBIS NDD IDDIZ; do
  nice -n 19 "$JDK/bin/java" "${BASE[@]}" -cp "$CLS" Calls "$k" "$ROUNDS" > "$OUT/on-$k.txt" 2>&1
  nice -n 19 "$JDK/bin/java" "${BASE[@]}" "${OFF[@]}" -cp "$CLS" Calls "$k" "$ROUNDS" > "$OUT/off-$k.txt" 2>&1
  for m in on off; do
    grep -q "^PASS $k" "$OUT/$m-$k.txt" || echo "FAILED $m $k"
    echo "== $m $k"; grep " round " "$OUT/$m-$k.txt" | tail -3
  done
done
nice -n 19 "$JDK/bin/java" "${BASE[@]}" -XX:+PrintCompilation -XX:+PrintInlining -cp "$CLS" Calls DDIZ 10 > "$OUT/inlining-DDIZ.txt" 2>&1
echo "== inlining, DDIZ"; grep -E 'Calls::step|Calls::round' "$OUT/inlining-DDIZ.txt" | sort | uniq -c | head -20
