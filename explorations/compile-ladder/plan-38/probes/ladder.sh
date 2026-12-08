#!/bin/bash
# ladder.sh <tree> [<Program>...]: runs the ladder of plan-38/probes/ladder.md on a built tree: each program of
# ladder/ (all of them, in order, when none is named) under walk, then linked under FORTRESS_LIBRARY=one (`fortress link`, which also compiles the component behind each api the program imports; `compile` alone left that component without a jar, and the run died with R-537's message, plan-39/probes/owed-rows/REPORT.md section 1) and run
# with the JVM's verifier on, and again with it off where a class fails to load; prints one verdict line per program and the first lines of the first failure.
# Run after the setup lines of the fortress-repo skill's build-and-caches.md, in a tree whose
# default_repository/caches-one holds the one library's fourteen jars (one_library_tests/OneLibraryComponents.test).
# Scratch goes to <tree>/tmp/ladder: P.walk.txt, P.compile.txt, P.run.txt for each program, and verdicts.txt.
T=$(cd "$1" && pwd) || exit 2; shift
HERE=$(cd "$(dirname "$0")" && pwd)
J=$T/default_repository/caches-one/bytecode_cache
[ -s "$J/fortress.FortressLibrary.jar" ] || { echo "no one-library jars in $J"; exit 2; }
export FORTRESS_HOME=$T
W=$T/tmp/ladder; mkdir -p "$W"; cp "$HERE"/ladder/*.fss "$HERE"/ladder/*.fsi "$HERE"/ladder/*.txt "$W"/ 2>/dev/null; cd "$W"
if [ $# -eq 0 ]; then set -- $(cd "$HERE/ladder" && grep -l '^export Executable' *.fss | sed 's/\.fss$//'); fi
first () {  # the cause of a Java exception with its place, else the first line that names an error, else the first line
  if grep -q '^Caused by:' "$1"; then
    grep -m1 '^Caused by:' "$1" | cut -c1-400
    grep -m1 -A1 '^  Location:' "$1" | tail -1 | cut -c1-400
    grep -m1 '^	at .*\.fss:[0-9]' "$1" | cut -c1-300
  else
    grep -m1 -E "Error|Exception|error|Can't|cannot|not |undefined|FAIL" "$1" | cut -c1-300 || head -1 "$1" | cut -c1-300
  fi
}
rm -f verdicts.txt
for p in "$@"; do
  unset FORTRESS_LIBRARY
  timeout 600 "$T/bin/fortress" $p.fss > $p.walk.txt 2>&1; wrc=$?
  export FORTRESS_LIBRARY=one
  rm -f "$J/$p.jar"
  timeout 600 "$T/bin/fortress" link $p.fss > $p.compile.txt 2>&1; crc=$?
  [ $crc -eq 0 ] && [ ! -s "$J/$p.jar" ] && crc=99      # exit 0 with no jar (R-757's form)
  if [ $crc -eq 0 ]; then
    timeout 600 "$T/bin/fortress" run $p > $p.run.txt 2>&1; rrc=$?
    if [ $wrc -eq 0 ] && [ $rrc -eq 0 ] && cmp -s $p.walk.txt $p.run.txt; then same=yes; else same=no; fi
  else rrc=-; same=-; : > $p.run.txt; fi
  if [ $crc -ne 0 ]; then
    if grep -qE "Can't compile|CompilerError|Exception|Error:|at com\.sun" $p.compile.txt; then stage=codegen-or-crash; else stage=checker; fi
  elif [ "$rrc" != 0 ]; then
    if grep -qE "VerifyError|ClassFormatError|NoClassDefFoundError|ClassCircularityError" $p.run.txt; then stage=classload; else stage=run; fi
  elif [ $same = no ]; then stage=output-differs; else stage=passes; fi
  off=""
  if [ $stage = classload ]; then   # what stands behind a load wall: the same run with the JVM's verifier off
    JAVA_FLAGS="$JAVA_FLAGS -XX:+UnlockDiagnosticVMOptions -XX:-BytecodeVerificationRemote" \
      timeout 600 "$T/bin/fortress" run $p > $p.off.txt 2>&1; orc=$?
    if [ $orc -eq 0 ] && cmp -s $p.walk.txt $p.off.txt; then off=" verifier-off=passes"; else off=" verifier-off=fails"; fi
  fi
  line="$p walk=$wrc compile=$crc run=$rrc same=$same stage=$stage$off"
  echo "$line" | tee -a verdicts.txt
  case $stage in
    passes) ;;
    checker|codegen-or-crash) echo "    $(first $p.compile.txt)" ;;
    classload|run) echo "    $(first $p.run.txt)" ;;
    output-differs) diff $p.walk.txt $p.run.txt | head -6 | sed 's/^/    /' ;;
  esac
  [ "$off" = " verifier-off=fails" ] && echo "    verifier off: $(first $p.off.txt | head -1)"
  [ $wrc -ne 0 ] && echo "    walk: $(first $p.walk.txt)"
done
