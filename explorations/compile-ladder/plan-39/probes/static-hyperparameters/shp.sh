#!/bin/bash
# shp.sh <tree> <Program>...: runs the static-hyperparameter probes beside this script (plan-39) on a built
# tree: each program under walk, then compiled under FORTRESS_LIBRARY=one and run with the JVM's verifier on, and
# again with it off where a class fails to load; prints one verdict line per program and the first lines of each
# failure. The ladder's driver (plan-38/probes/ladder.sh) with another folder, the PASS line as the verdict, and
# each program's analysis removed before its compile (a typecheck or an earlier compile leaves one, and a compile
# that finds it writes no jar: ledger R-757).
# Run after the setup lines of the fortress-repo skill, in a tree whose default_repository/caches-one holds the
# one library's fourteen jars. Scratch goes to <tree>/tmp/shp: P.walk.txt, P.compile.txt and P.run.txt for each
# program, and verdicts.txt.
T=$(cd "$1" && pwd) || exit 2; shift
HERE=$(cd "$(dirname "$0")" && pwd)
J=$T/default_repository/caches-one/bytecode_cache
[ -s "$J/fortress.FortressLibrary.jar" ] || { echo "no one-library jars in $J"; exit 2; }
export FORTRESS_HOME=$T
W=$T/tmp/shp; mkdir -p "$W"; cp "$HERE"/*.fss "$W"/ 2>/dev/null; cp "$HERE"/*.fsi "$W"/ 2>/dev/null; cd "$W"
first () {  # the cause of a Java exception with its place, else the first line that names an error, else the first line
  if grep -q '^Caused by:' "$1"; then
    grep -m1 '^Caused by:' "$1" | cut -c1-400
    grep -m1 -A1 '^  Location:' "$1" | tail -1 | cut -c1-400
    grep -m1 '^	at .*\.fss:[0-9]' "$1" | cut -c1-300
  else
    grep -m1 -E "Error|Exception|error|Can't|cannot|not |undefined|FAIL" "$1" | cut -c1-300 || head -1 "$1" | cut -c1-300
  fi
}
for p in "$@"; do
  unset FORTRESS_LIBRARY
  timeout 600 "$T/bin/fortress" $p.fss > $p.walk.txt 2>&1; wrc=$?
  export FORTRESS_LIBRARY=one
  rm -f "$J/$p.jar" "$T"/default_repository/caches-one/analyzed_cache/$p-*.tfs
  timeout 600 "$T/bin/fortress" compile $p.fss > $p.compile.txt 2>&1; crc=$?
  [ $crc -eq 0 ] && [ ! -s "$J/$p.jar" ] && crc=99      # exit 0 with no jar (R-757's form)
  if [ $crc -eq 0 ]; then
    timeout 600 "$T/bin/fortress" run $p > $p.run.txt 2>&1; rrc=$?
  else rrc=-; : > $p.run.txt; fi
  if [ $crc -ne 0 ]; then
    if grep -qE "Can't compile|CompilerError|Exception|Error:|at com\.sun" $p.compile.txt; then stage=codegen-or-crash; else stage=checker; fi
  elif [ "$rrc" != 0 ]; then
    if grep -qE "VerifyError|ClassFormatError|NoClassDefFoundError|ClassCircularityError" $p.run.txt; then stage=classload; else stage=run; fi
  elif grep -q PASS $p.run.txt; then stage=passes; else stage=no-PASS; fi
  off=""
  if [ $stage = classload ]; then   # what stands behind a load wall: the same run with the JVM's verifier off
    JAVA_FLAGS="$JAVA_FLAGS -XX:+UnlockDiagnosticVMOptions -XX:-BytecodeVerificationRemote" \
      timeout 600 "$T/bin/fortress" run $p > $p.off.txt 2>&1; orc=$?
    if [ $orc -eq 0 ] && grep -q PASS $p.off.txt; then off=" verifier-off=passes"; else off=" verifier-off=fails"; fi
  fi
  wpass=no; [ $wrc -eq 0 ] && grep -q PASS $p.walk.txt && ! grep -q FAIL $p.walk.txt && wpass=yes
  line="$p walk=$wrc walk-PASS=$wpass compile=$crc run=$rrc stage=$stage$off"
  echo "$line" | tee -a verdicts.txt
  case $stage in
    passes) ;;
    checker|codegen-or-crash) echo "    $(first $p.compile.txt)" ;;
    classload|run|no-PASS) echo "    $(first $p.run.txt)" ;;
  esac
  [ "$off" = " verifier-off=fails" ] && echo "    verifier off: $(first $p.off.txt | head -1)"
  [ $wpass = no ] && echo "    walk: $(first $p.walk.txt)"
done
