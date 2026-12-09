#!/bin/bash
# mg-run.sh <work-dir> <label> [threads] [full]: the three microGPT checks under walk, each from an empty
# private cache (FORTRESS_CACHES) in a fresh folder under <work-dir> (old runs' folders stay; clear them by hand), each run from its own directory as its header says, all three at once,
# with bin/fortress's own JVM (JAVA_FLAGS -Xmx4g -Xss64m) and FORTRESS_THREADS=<threads> (default 1).
# By default the quick checks, timeout 600 s: C4's MicroGptFlatQuick and the APL program's MicroGptAplQuick, two forward-and-backward passes
# each, 7 checks against the goldens; and the Fable form of C5's MicroGptQuick (explorations/run-c5/fable/check), the same two passes and
# 7 checks against the same goldens.  MicroGptQuick runs from explorations/run-c5/fable, where the form's paths ../../apl and
# ../../run-c reach the weights, the corpus and the goldens, with FORTRESS_SOURCE_PATH naming the form's model (src) and its library candidate
# (lib), ahead of the configured fortress.source.path (default_repository/configuration); the path's two further entries, C4's components
# (explorations/run-c4/src) and C5's AdamC4 shim (explorations/run-c5/src), serve only check/MicroGptAgainstC4.fss, which no mode runs.  With the word full in any position, timeout 5400 s: the full checks,
# MicroGptFlatCheck and MicroGptAplCheck, 40 checks each, and MicroGptQuick, as the Fable form has no fuller check.
# Output to <work-dir>/<name>.txt, headed by the machine line (machine.sh) and ended by rc=.  The exit is 0 when every program's output
# holds "-- ALL PASS" and ends with rc=0, else 1.
set -u
PROGS="explorations/run-c4/src/MicroGptFlatQuick.fss explorations/apl/mg/MicroGptAplQuick.fss"; LIMIT=600; A=()
for a in "$@"; do
  if [ "$a" = full ]; then PROGS="explorations/run-c4/src/MicroGptFlatCheck.fss explorations/apl/mg/MicroGptAplCheck.fss"; LIMIT=5400
  else A+=("$a"); fi
done
set -- "${A[@]}"
cd "$(dirname "$0")/../../.."                               # $FORTRESS_HOME
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_HOME="$(pwd)"
unset JAVA_TOOL_OPTIONS
export FORTRESS_THREADS=${3:-1}
W=$(mkdir -p "${1:?usage}" && cd "$1" && pwd)
L=${2:?usage}
O=()
# run <run folder> <program, from the run folder> [<folders put ahead of the configured source path, ;-separated, from the run folder>]
run () {
  local o="$W/$(basename "$2" .fss).txt"; O+=("$o")
  (
    t=$(basename "$2" .fss)
    R=$(mktemp -d "$W/run-$t-XXXX"); C="$R/caches"; T="$R/tmp"; mkdir -p "$C" "$T"   # a fresh folder per run; nothing is deleted
    printf '\0\0\0\0' > "$C/global.map"
    {
      bash explorations/compile-ladder/rung-flat-tower/machine.sh "$L $t"
      start=$(date +%s)
      ( cd "$1" || exit
        [ -n "${3:-}" ] && export FORTRESS_SOURCE_PATH=";$3;$(sed -n 's/^fortress\.source\.path=;*//p' "$FORTRESS_HOME/default_repository/configuration")"
        FORTRESS_CACHES="$C" JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T" \
          timeout -k 10 $LIMIT "$FORTRESS_HOME/bin/fortress" "$2" < /dev/null )
      echo "rc=$? secs=$(( $(date +%s) - start ))"
    } > "$o" 2>&1
  ) &
}
for f in $PROGS; do run "$(dirname "$f")" "$(basename "$f")"; done
run explorations/run-c5/fable check/MicroGptQuick.fss "src;lib;../../run-c4/src;../src"
wait
rc=0
for o in "${O[@]}"; do grep -q -- '-- ALL PASS' "$o" && grep -q '^rc=0 ' "$o" || rc=1; done
exit $rc
