#!/bin/bash
# mg-run.sh <work-dir> <label> [threads] [full]: the three microGPT checks under walk, one after another, each with
# FORTRESS_THREADS=<threads> (default 1), each from an empty private cache (FORTRESS_CACHES) in a fresh folder under <work-dir> (old runs'
# folders stay; clear them by hand), each run from its own directory as its header says, with bin/fortress's own JVM (JAVA_FLAGS -Xmx4g
# -Xss64m).  By default the quick checks, timeout 600 s each: C4's MicroGptFlatQuick and the APL program's MicroGptAplQuick, two
# forward-and-backward passes each, 7 checks against the goldens; and the Fable form of C5's MicroGptQuick (explorations/run-c5/fable/check),
# the same two passes and 7 checks against the same goldens.  MicroGptQuick runs from explorations/run-c5/fable, where the form's paths
# ../../apl and ../../run-c reach the weights, the corpus and the goldens, with FORTRESS_SOURCE_PATH naming the form's model (src) and its
# library candidate (lib), ahead of the configured fortress.source.path (default_repository/configuration); the path's two further entries,
# C4's components (explorations/run-c4/src) and C5's AdamC4 shim (explorations/run-c5/src), serve only check/MicroGptAgainstC4.fss, which no
# mode runs.  With the word full in any position, timeout 5400 s each: the full checks, MicroGptFlatCheck and MicroGptAplCheck, 40 checks
# each, and MicroGptQuick, as the Fable form has no fuller check.
#
# Each program's output goes to <work-dir>/<name>.txt, headed by the machine line (machine.sh) and ended by the program's line, which the
# script also prints as each program ends, one line such as
#   rc=0 secs=32 MicroGptAplQuick total=17 step2=4628ms threads=1 load=4.50 jvms-beside=1 | Intel(R) Xeon(R) Processor @ 2.30GHz 2300.000 MHz
#   family 6 model 173 boot 2026-12-10T12:49Z | last landing (climb-batch-40): secs=57, its line names no host | no ratio
# It gives the exit status and wall seconds; the program's own total and the ms of its second timed step; FORTRESS_THREADS; the 1-minute
# load at its start, in which the program before it counts; the JVMs already running at its start; the host: the CPU's model name, MHz,
# family and model number (/proc/cpuinfo) and the boot time (/proc/stat's btime, UTC); then the last landing's line for the same program.
# That line is read from the last landed gate's summary.txt (last_landed_summary, gate-functions.sh; MG_LAST=<file> names another, and a
# name of no file means none), from its "# microgpt-walk rc=" lines, which the commit stage appends from these files.  A line of this form
# names its program; an older line, "rc=N secs=S", names none and is taken in the order of the files' names: MicroGptAplQuick,
# MicroGptFlatQuick, MicroGptQuick.  The ratio of the secs (and of step2) is printed only where the two lines name the same CPU model name,
# family and model number and the same threads; otherwise "host differs", "threads differ", or that the old line names no host or failed.
# "SLOWER" marks a program whose secs are twice its last or more on the same host; it reports, and changes no exit (P-30).  Last, the script
# prints a line "all N: secs=S passed=K of N", with, for the quick checks, whether S is under P-30's two minutes.
# The exit is 0 when every program's output holds "-- ALL PASS" and ends with rc=0, else 1.
set -u
PROGS="explorations/run-c4/src/MicroGptFlatQuick.fss explorations/apl/mg/MicroGptAplQuick.fss"; LIMIT=600; A=(); FULL=
for a in "$@"; do
  if [ "$a" = full ]; then PROGS="explorations/run-c4/src/MicroGptFlatCheck.fss explorations/apl/mg/MicroGptAplCheck.fss"; LIMIT=5400; FULL=1
  else A+=("$a"); fi
done
set -- "${A[@]}"
cd "$(dirname "$0")/../../.."                               # $FORTRESS_HOME
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_HOME="$(pwd)"
unset JAVA_TOOL_OPTIONS
export FORTRESS_THREADS=${3:-1}
W=$(mkdir -p "${1:?usage}" && cd "$1" && pwd)
L=${2:?usage}
O=(); PASSED=0

cpu () { sed -n "s/^$1[[:space:]]*: //p" /proc/cpuinfo | head -1; }
HOST="$(cpu 'model name') $(cpu 'cpu MHz') MHz family $(cpu 'cpu family') model $(cpu model) boot $(date -u -d "@$(awk '/^btime/ { print $2 }' /proc/stat)" +%FT%H:%MZ)"
hostkey () { printf '%s\n' "$1" | sed -n 's/^\(.*\) [^ ]* MHz family \([^ ]*\) model \([^ ]*\) boot .*/\1|\2|\3/p'; }   # model name|family|model
kv () { printf '%s\n' "$1" | tr ' ' '\n' | sed -n "s/^$2=//p" | head -1; }      # kv <fields> <key>: the key's value

if [ -n "${MG_LAST+x}" ]; then LAST=$MG_LAST
else LAST=$(source explorations/coordinator/tools/gate-functions.sh && last_landed_summary 2>/dev/null); fi
case $LAST in */gate/summary.txt) LANDING=$(basename "$(dirname "$(dirname "$LAST")")") ;; *) LANDING=$LAST ;; esac

# last_line <program>: the program's line in $LAST, without its "# microgpt-walk " prefix
last_line () {
  [ -f "$LAST" ] || return 0
  awk -v t="$1" -v order="MicroGptAplQuick MicroGptFlatQuick MicroGptQuick" '
    BEGIN { n = split(order, ord, " ") }
    /^# microgpt-walk rc=/ {
      s = substr($0, 17); split(s, seg, / \| /); m = split(seg[1], f, " "); name = ""
      for (i = 1; i <= m; i++) if (f[i] !~ /=/) { name = f[i]; break }
      if (name == "") { u++; if (u <= n) name = ord[u] }
      if (name == t) { print s; exit }
    }' "$LAST"
}

# compare <program> <secs> <step2>: the last landing's line for the program, and the ratio where the host and threads match.
# It never writes "rc=": the batch script reads "rc=" and a digit other than 0 in these lines as a failed program.
compare () {
  local l f h was ws wst wth wrc
  [ -f "$LAST" ] || { echo "last landing: no landed gate summary to read${LAST:+ ($LAST)} | no ratio"; return; }
  l=$(last_line "$1")
  [ -n "$l" ] || { echo "last landing ($LANDING): no line for $1 | no ratio"; return; }
  f=${l%% | *}; ws=$(kv "$f" secs); wst=$(kv "$f" step2); wth=$(kv "$f" threads); wrc=$(kv "$f" rc)
  case $l in *' | '*) h=${l#* | }; h=${h%% | *} ;; *) h= ;; esac
  was="last landing ($LANDING): secs=$ws${wst:+ step2=$wst}${wth:+ threads=$wth}"
  [ "$wrc" = 0 ] || { echo "$was, failed there (exit $wrc) | no ratio"; return; }
  [ -n "$h" ] || { echo "$was, its line names no host | no ratio"; return; }
  was="$was on $h"
  [ -n "$(hostkey "$h")" ] && [ "$(hostkey "$h")" = "$(hostkey "$HOST")" ] || { echo "$was | host differs: no ratio"; return; }
  [ "$wth" = "$FORTRESS_THREADS" ] || { echo "$was | threads differ: no ratio"; return; }
  awk -v was="$was" -v s="$2" -v ws="$ws" -v st="$3" -v wst="$wst" 'BEGIN {
    if (ws + 0 <= 0) { print was " | same host: no ratio"; exit }
    r = "same host: x" sprintf("%.2f", s / ws) " secs"
    if (st + 0 > 0 && wst + 0 > 0) r = r ", x" sprintf("%.2f", st / wst) " step2"
    if (s + 0 >= 2 * ws) r = r " | SLOWER: twice its last time or more"
    print was " | " r }'
}

# run <run folder> <program, from the run folder> [<folders put ahead of the configured source path, ;-separated, from the run folder>]
run () {
  local t o R C T load jv start rc secs total step2 ms line
  t=$(basename "$2" .fss); o="$W/$t.txt"; O+=("$o")
  R=$(mktemp -d "$W/run-$t-XXXX"); C="$R/caches"; T="$R/tmp"; mkdir -p "$C" "$T"   # a fresh folder per run; nothing is deleted
  printf '\0\0\0\0' > "$C/global.map"
  load=$(cut -d' ' -f1 /proc/loadavg); jv=$(pgrep -x java | wc -l)
  {
    bash explorations/compile-ladder/rung-flat-tower/machine.sh "$L $t"
    start=$(date +%s)
    ( cd "$1" || exit
      [ -n "${3:-}" ] && export FORTRESS_SOURCE_PATH=";$3;$(sed -n 's/^fortress\.source\.path=;*//p' "$FORTRESS_HOME/default_repository/configuration")"
      FORTRESS_CACHES="$C" JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T" \
        timeout -k 10 $LIMIT "$FORTRESS_HOME/bin/fortress" "$2" < /dev/null )
    rc=$?; secs=$(( $(date +%s) - start ))
  } > "$o" 2>&1
  total=$(sed -n 's/^total \([0-9]*\) s$/\1/p' "$o" | tail -1)
  step2=$(sed -n 's/^batch 1 step 2 loss .*(\([0-9]*\) ms): .*/\1/p' "$o" | head -1); ms=${step2:+${step2}ms}
  line="rc=$rc secs=$secs $t total=${total:--} step2=${ms:--} threads=$FORTRESS_THREADS load=$load jvms-beside=$jv | $HOST | $(compare "$t" "$secs" "$step2")"
  echo "$line" >> "$o"; echo "$line"
  grep -q -- '-- ALL PASS' "$o" && [ "$rc" = 0 ] && PASSED=$((PASSED + 1))
}

T0=$(date +%s)
for f in $PROGS; do run "$(dirname "$f")" "$(basename "$f")"; done
run explorations/run-c5/fable check/MicroGptQuick.fss "src;lib;../../run-c4/src;../src"
S=$(( $(date +%s) - T0 ))
lim=; [ -z "$FULL" ] && { [ "$S" -lt 120 ] && lim=" | under P-30's two minutes" || lim=" | OVER P-30's two minutes (120 s)"; }
echo "all ${#O[@]}: secs=$S passed=$PASSED of ${#O[@]}$lim"
rc=0
for o in "${O[@]}"; do grep -q -- '-- ALL PASS' "$o" && grep -q '^rc=0 ' "$o" || rc=1; done
exit $rc
