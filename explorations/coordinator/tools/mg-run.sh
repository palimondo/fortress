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
# prints a line "all N: secs=S passed=K of N", S the sum of the N programs' secs, with, for the quick checks, whether S is under P-30's two
# minutes.  The exit is 0 when every program's output holds "-- ALL PASS" and ends with rc=0, else 1.
#
# MG_BASE=<a built tree>, such as the batch's base build: before each program, the same program of that tree runs, by its own bin/fortress
# (FORTRESS_HOME=<that tree>) from its own folder, exactly as above (its own empty private cache, the same threads, JAVA_FLAGS and timeout),
# and the program of this tree follows it at once, with nothing of the script's between them but reading the base's output and this tree's
# machine line (one java -version): a pair taken on one host in one session, the base first so that this tree's line, written as its run
# ends, holds the ratio.  The base's output goes to <work-dir>/base/<name>.txt, ended by its own line, which no "<work-dir>/*.txt" reads;
# the line of this tree's program gains, after its host, a segment such as
#   base on this host (fortress-base41 at 734c73269f): secs=38 total=25 step2=6545ms load=0.94 jvms-beside=0 | x0.87 secs, x0.55 step2
# the base's figures, with the load and the JVMs at its start as for this tree's run, and the ratios of this tree's secs and step2 to the
# base's, with "SLOWER: twice its base time or more" by the rule above; or why there is no ratio: the base is not a built tree, or holds
# no such program, or its run did not pass.  The base's runs change no exit and count in no "secs=S" of P-30's limit; the "all N" line
# ends "| base: secs=S passed=K of N, wall W s", their sum, and the script's whole time with them.  The base's runs write under
# <work-dir> only, which must lie outside the base (as tools/old-fortress.sh);
# in the base, the parser makes and deletes its error logs beside each file it parses (old-fortress.sh's header), and nothing stays.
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
O=(); PASSED=0; SUM=0; BN=0; BPASSED=0; BSUM=0

# The base (MG_BASE): BASE its path where it is a built tree and <work-dir> lies outside it; else BWHY says why it runs nothing.
BASE=; BWHY=; BID=
if [ -n "${MG_BASE:-}" ]; then
  BASE=$(cd "$MG_BASE" 2>/dev/null && pwd)
  if [ -z "$BASE" ] || [ ! -x "$BASE/bin/fortress" ] || [ ! -e "$BASE/ProjectFortress/build/com/sun/fortress/Shell.class" ]; then
    BWHY="base: $MG_BASE is not a built tree | no ratio"; BASE=
  else case "$W/" in "$BASE"/*) BWHY="base: the work folder $W is inside the base $BASE | no ratio"; BASE= ;; esac; fi
  [ -n "$BASE" ] && BID=$(basename "$BASE") && h=$(git -C "$BASE" rev-parse --short=10 HEAD 2>/dev/null) && BID="$BID at $h"
fi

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

# run <tree> <output folder> <label> <run folder> <program, from the run folder> [<folders put ahead of the configured source path,
# ;-separated, from the run folder>]: the program of <tree>, by <tree>'s bin/fortress from <tree>/<run folder>, its output in
# <output folder>/<name>.txt, <label> added to its machine line; sets t, o, rc, secs, total, step2 (ms, or empty), load, jv, pass (1
# where it passed) and line (up to the host)
run () {
  local h=$1 d=$2 lab=$3 R C T start ms
  shift 3
  t=$(basename "$2" .fss); o="$d/$t.txt"
  R=$(mktemp -d "$d/run-$t-XXXX"); C="$R/caches"; T="$R/tmp"; mkdir -p "$C" "$T"   # a fresh folder per run; nothing is deleted
  printf '\0\0\0\0' > "$C/global.map"
  load=$(cut -d' ' -f1 /proc/loadavg); jv=$(pgrep -x java | wc -l)
  {
    bash explorations/compile-ladder/rung-flat-tower/machine.sh "$L $t$lab"
    start=$(date +%s)
    ( cd "$h/$1" || exit
      [ -n "${3:-}" ] && export FORTRESS_SOURCE_PATH=";$3;$(sed -n 's/^fortress\.source\.path=;*//p' "$h/default_repository/configuration")"
      FORTRESS_HOME="$h" FORTRESS_CACHES="$C" JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T" \
        timeout -k 10 $LIMIT "$h/bin/fortress" "$2" < /dev/null )
    rc=$?; secs=$(( $(date +%s) - start ))
  } > "$o" 2>&1
  total=$(sed -n 's/^total \([0-9]*\) s$/\1/p' "$o" | tail -1)
  step2=$(sed -n 's/^batch 1 step 2 loss .*(\([0-9]*\) ms): .*/\1/p' "$o" | head -1); ms=${step2:+${step2}ms}
  line="rc=$rc secs=$secs $t total=${total:--} step2=${ms:--} threads=$FORTRESS_THREADS load=$load jvms-beside=$jv | $HOST"
  pass=; grep -q -- '-- ALL PASS' "$o" && [ "$rc" = 0 ] && pass=1
}

# pair <run folder> <program, from the run folder> [<source path>]: the base's run of the program where MG_BASE names a base, then at
# once this tree's; this tree's line, with the base's figures and their ratio, and the last landing's.  Like compare, it never writes "rc=".
pair () {
  local b=$BWHY bp= bs bst
  if [ -n "$BASE" ] && [ ! -f "$BASE/$1/$2" ]; then b="base ($BID): no $1/$2 there | no ratio"
  elif [ -n "$BASE" ]; then
    mkdir -p "$W/base"; run "$BASE" "$W/base" " base $BID" "$@"
    echo "$line" >> "$o"; bp=$pass bs=$secs bst=$step2
    BN=$((BN + 1)); BSUM=$((BSUM + secs)); [ -n "$pass" ] && BPASSED=$((BPASSED + 1))
    b="base on this host ($BID): secs=$secs total=${total:--} step2=${step2:--}${step2:+ms} load=$load jvms-beside=$jv"
    [ -n "$pass" ] || b="$b, failed there (exit $rc; $o) | no ratio"
  fi
  run "$FORTRESS_HOME" "$W" "" "$@"
  O+=("$o"); SUM=$((SUM + secs)); [ -n "$pass" ] && PASSED=$((PASSED + 1))
  if [ -n "$bp" ]; then
    b=$(awk -v was="$b" -v s="$secs" -v bs="$bs" -v st="$step2" -v bst="$bst" 'BEGIN {
      if (bs + 0 <= 0) { print was " | no ratio"; exit }
      r = "x" sprintf("%.2f", s / bs) " secs"
      if (st + 0 > 0 && bst + 0 > 0) r = r ", x" sprintf("%.2f", st / bst) " step2"
      if (s + 0 >= 2 * bs) r = r " | SLOWER: twice its base time or more"
      print was " | " r }')
  fi
  line="$line${b:+ | $b} | $(compare "$t" "$secs" "$step2")"
  echo "$line" >> "$o"; echo "$line"
}

T0=$(date +%s)
for f in $PROGS; do pair "$(dirname "$f")" "$(basename "$f")"; done
pair explorations/run-c5/fable check/MicroGptQuick.fss "src;lib;../../run-c4/src;../src"
lim=; [ -z "$FULL" ] && { [ "$SUM" -lt 120 ] && lim=" | under P-30's two minutes" || lim=" | OVER P-30's two minutes (120 s)"; }
echo "all ${#O[@]}: secs=$SUM passed=$PASSED of ${#O[@]}$lim${BASE:+ | base: secs=$BSUM passed=$BPASSED of $BN, wall $(( $(date +%s) - T0 )) s}"
rc=0
for o in "${O[@]}"; do grep -q -- '-- ALL PASS' "$o" && grep -q '^rc=0 ' "$o" || rc=1; done
exit $rc
