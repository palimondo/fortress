#!/bin/bash
# mg-compiled.sh <work-dir> <label> [threads]: microGPT's three quick checks compiled on the one library and run, one after
# another: C4's MicroGptFlatQuick, the APL program's MicroGptAplQuick (no program hack) and the Fable form of C5's MicroGptQuick,
# the same three programs as the walk check (mg-run.sh), each laid out in a fresh folder under <work-dir> with its own copy of the
# one library's fourteen jars, since two programs' components of one name would share one bytecode_cache jar. All run with
# FORTRESS_LIBRARY=one, FORTRESS_THREADS=<threads> (default 1), JAVA_FLAGS "-Xmx4g -Xss64m" with the folder's own tmp/, each
# command under timeout -k 10 900.  The batch workflow's commit stage runs it after the walk check has ended, never beside it, and
# reports it; it turns nothing red (climb-batch-workflow.md, "Commit, and the push held", step 0b).  Built from the composition
# probe's run3.sh (explorations/compile-ladder/plan-41/probes/composition/) by explorations/compile-ladder/plan-41/gate-step.md.
#
# The jars: <work-dir>/../onelib-jars, the copy of ProjectFortress/test-caches/fast-onelibrary that the gate makes between
# testFast and testSystem, the fourteen components that the landed build's onelibrary track compiled.  Where that folder holds no
# bytecode_cache/fortress.FortressLibrary.jar, the script compiles the fourteen itself into <work-dir>/onelib-jars, by
# FORTRESS_LIBRARY=one FORTRESS_CACHES=<that folder> bin/fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test
# (about 3 minutes on a quiet machine, up to about 7.5 under load), its output in <work-dir>/onelib-jars.log, and says so.
#
# The layouts, each as the probes laid it out:
#   C4         <run>/c4/w/src: explorations/run-c4/src's FlatArrays, FlatData, MicroGptFlat and MicroGptFlatQuick, with
#              <run>/c4/apl and <run>/c4/run-c linked to the tree's; fortress link MicroGptFlatQuick.fss, then fortress run.
#   APL        <run>/apl/x/mg: explorations/apl/mg's .fsi and .fss files, with <run>/apl/x/reference and <run>/apl/run-c linked;
#              fortress link MicroGptAplQuick.fss, then fortress run.
#   C5         <run>/c5/w/src: C4's three components, explorations/run-c5/src's AdamC4 shim, and explorations/run-c5/fable's
#              lib/, src/ and check/, as its walk.sh lays them out; fortress compile ArrayAlgebra.fss, MicroGptData.fss and
#              MicroGpt.fss, then fortress link MicroGptQuick.fss and fortress run.
# The parser directories that the APL program's grammar leaves in a folder's tmp/ are removed after each program.
#
# Each program's output goes to <work-dir>/<name>.txt: the machine line (machine.sh), then each command's output under a line
# "== <step>", then one line in mg-run.sh's form, which the script also prints as each program ends:
#   rc=0 secs=48 MicroGptFlatQuick link=0 total=31 step2=59ms threads=1 load=4.10 jvms-beside=0 | <host> | <last landing>
# rc is the run's exit, or the build's where the build failed and nothing ran; link is the build's exit (C5's three compiles, then
# the link; the first that fails stops it); secs from the build's start to the run's end; total and step2 the program's own total
# and the ms of its second timed step; then the 1-minute load and the JVMs already running at the program's start, the host
# (model name, MHz, family, model, boot, as mg-run.sh writes it) and the last landing's line for the program.  Where the program
# does not pass, a last segment "| wall: <text>" gives the failing step's first message line: for a failed build, the checker's
# or the code generator's first line, with the line after it where that first line is only a place; for a run, its first line
# that holds FAIL, Exception or Error; or that a step timed out.  So a wall reads by its first error.
# The last landing's line is read from the last landed gate's summary.txt (last_landed_summary, gate-functions.sh; MG_LAST=<file>
# names another, and a name of no file means none), from its "# microgpt-compiled rc=" lines, which the commit stage appends from
# these files; at the first landing that has none, the line says "no line for <program>".  The ratio of the secs (and of step2)
# is printed only on the same CPU model name, family and model number and the same threads; "SLOWER" marks a program whose secs
# are twice its last or more there.  Both report, and change no exit.  No text of the line but its first field writes "rc=", since
# the batch script reads "rc=" and a digit other than 0 as a failed program.
# MG_TREE=<a built tree> runs that tree's bin/fortress on that tree's programs, and reads its landed summaries, in place of the tree
# this script is in: a test of the script on a base build.  Every cache and temporary file goes under <work-dir>.
# Last, "all 3: secs=S passed=K of 3".  The exit is 0 when every program's output holds "-- ALL PASS" and ends with rc=0, else 1.
set -u
SELF=$(cd "$(dirname "$0")/../../.." && pwd)
export FORTRESS_HOME=$(cd "${MG_TREE:-$SELF}" && pwd) || exit 2
cd "$FORTRESS_HOME" || exit 2
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES FORTRESS_SOURCE_PATH
export FORTRESS_LIBRARY=one FORTRESS_THREADS=${3:-1}
W=$(mkdir -p "${1:?usage: mg-compiled.sh <work-dir> <label> [threads]}" && cd "$1" && pwd)
L=${2:?usage: mg-compiled.sh <work-dir> <label> [threads]}
LIMIT=900
O=(); PASSED=0

cpu () { sed -n "s/^$1[[:space:]]*: //p" /proc/cpuinfo | head -1; }
HOST="$(cpu 'model name') $(cpu 'cpu MHz') MHz family $(cpu 'cpu family') model $(cpu model) boot $(date -u -d "@$(awk '/^btime/ { print $2 }' /proc/stat)" +%FT%H:%MZ)"
hostkey () { printf '%s\n' "$1" | sed -n 's/^\(.*\) [^ ]* MHz family \([^ ]*\) model \([^ ]*\) boot .*/\1|\2|\3/p'; }   # model name|family|model
kv () { printf '%s\n' "$1" | tr ' ' '\n' | sed -n "s/^$2=//p" | head -1; }      # kv <fields> <key>: the key's value

if [ -n "${MG_LAST+x}" ]; then LAST=$MG_LAST
else LAST=$(source "$SELF/explorations/coordinator/tools/gate-functions.sh" && last_landed_summary 2>/dev/null); fi
case $LAST in */gate/summary.txt) LANDING=$(basename "$(dirname "$(dirname "$LAST")")") ;; *) LANDING=$LAST ;; esac

# last_line <program>: the program's line in $LAST, without its "# microgpt-compiled " prefix
last_line () {
  [ -f "$LAST" ] || return 0
  awk -v t="$1" '
    /^# microgpt-compiled rc=/ {
      s = substr($0, 21); split(s, seg, / \| /); m = split(seg[1], f, " "); name = ""
      for (i = 1; i <= m; i++) if (f[i] !~ /=/) { name = f[i]; break }
      if (name == t) { print s; exit }
    }' "$LAST"
}

# compare <program> <secs> <step2>: the last landing's line for the program, and the ratio where the host and threads match.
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

# clean <text>: one line for the program's line: printable ASCII only, no directories before a source file's name, no " | ",
# no "rc=", at most 220 characters.
clean () { printf '%s' "$1" | tr '\t' ' ' | LC_ALL=C tr -c ' -~' '?' | sed 's#[^ "]*/\([^/ "]*\.fs[si]\)#\1#g; s/ | / \/ /g; s/rc=/rc =/g; s/  */ /g' | cut -c1-220; }
NOISE='^Picked up \|^Rats! \|^Processing \|^Note: \|^[[:space:]]*at \|^[[:space:]]*$'
# build_error <log>: the first message line of a failed build step, with the line after it where the first ends in a colon (a place)
build_error () { grep -v "$NOISE" "$1" | awk 'NR == 1 { l = $0; if (l ~ /:$/ && (getline n) > 0) { sub(/^[ \t]+/, "", n); l = l " " n }; print l; exit }'; }
run_error () { grep -v "$NOISE" "$1" | grep -m1 'FAIL\|Exception\|Error'; }

# The one library's jars.
JARS=$(cd "$W/.." && pwd)/onelib-jars
if [ ! -f "$JARS/bytecode_cache/fortress.FortressLibrary.jar" ]; then
  JARS=$W/onelib-jars
  if [ ! -f "$JARS/bytecode_cache/fortress.FortressLibrary.jar" ]; then
    echo "onelib-jars: no $(cd "$W/.." && pwd)/onelib-jars from the gate: compiling the one library's fourteen jars into $JARS (about 3 minutes, up to 7.5 under load)"
    rm -rf "$JARS"; mkdir -p "$JARS" "$W/onelib-tmp"; t0=$(date +%s)
    ( cd "$W" && FORTRESS_CACHES="$JARS" TMPDIR="$W/onelib-tmp" JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/onelib-tmp" \
        timeout -k 10 1800 "$FORTRESS_HOME/bin/fortress" junit "$FORTRESS_HOME/ProjectFortress/one_library_tests/OneLibraryComponents.test" < /dev/null ) > "$W/onelib-jars.log" 2>&1
    echo "onelib-jars: exit $? after $(( $(date +%s) - t0 )) s; $(grep -m1 '^OK (\|^Tests run:' "$W/onelib-jars.log"); $(ls "$JARS/bytecode_cache" 2>/dev/null | grep -c '\.jar$') jars in $JARS/bytecode_cache; output in $W/onelib-jars.log"
    rm -rf "$W/onelib-tmp"
  fi
fi

# prog <program> <layout: c4|apl|c5> <compiles...>: one program laid out, built and run, and its line.
prog () {
  local t=$1 k=$2 R C T S o load jv start lrc=0 rc fail= secs total step2 ms wall line s g
  shift 2
  o="$W/$t.txt"; O+=("$o")
  R=$(mktemp -d "$W/run-$t-XXXX"); C="$R/caches"; T="$R/tmp"; mkdir -p "$T"   # a fresh folder per run; nothing is deleted
  case $k in
    c4)  S=$R/c4/w/src; mkdir -p "$S"; ln -sfn "$FORTRESS_HOME/explorations/apl" "$R/c4/apl"; ln -sfn "$FORTRESS_HOME/explorations/run-c" "$R/c4/run-c"
         cp "$FORTRESS_HOME"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$FORTRESS_HOME/explorations/run-c4/src/$t.fss" "$S/" ;;
    apl) S=$R/apl/x/mg; mkdir -p "$S"; ln -sfn "$FORTRESS_HOME/explorations/apl/reference" "$R/apl/x/reference"; ln -sfn "$FORTRESS_HOME/explorations/run-c" "$R/apl/run-c"
         cp "$FORTRESS_HOME"/explorations/apl/mg/*.fsi "$FORTRESS_HOME"/explorations/apl/mg/*.fss "$S/" ;;
    c5)  S=$R/c5/w/src; mkdir -p "$S"; ln -sfn "$FORTRESS_HOME/explorations/apl" "$R/c5/apl"; ln -sfn "$FORTRESS_HOME/explorations/run-c" "$R/c5/run-c"
         cp "$FORTRESS_HOME"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$FORTRESS_HOME"/explorations/run-c5/src/AdamC4.fs[si] "$S/"
         cp "$FORTRESS_HOME"/explorations/run-c5/fable/lib/*.fs[si] "$FORTRESS_HOME"/explorations/run-c5/fable/src/*.fs[si] "$FORTRESS_HOME"/explorations/run-c5/fable/check/*.fss "$S/" ;;
  esac
  cp -a "$JARS" "$C"
  load=$(cut -d' ' -f1 /proc/loadavg); jv=$(pgrep -x java | wc -l)
  bash "$SELF/explorations/compile-ladder/rung-flat-tower/machine.sh" "$L $t compiled" > "$o" 2>&1
  # step <name> <fortress arguments>: one command in the program's folder, its output in $R/<name>.log and in $o
  step () {
    s=$1; shift; g="$R/$s.log"
    ( cd "$S" && FORTRESS_CACHES="$C" TMPDIR="$T" JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T" \
        timeout -k 10 $LIMIT "$FORTRESS_HOME/bin/fortress" "$@" < /dev/null ) > "$g" 2>&1
    local e=$?
    { echo "== $s ($*): exit $e"; cat "$g"; } >> "$o"
    return $e
  }
  start=$(date +%s)
  for c in "$@"; do step "compile-$c" compile "$c.fss"; lrc=$?; [ "$lrc" = 0 ] || { fail="$R/compile-$c.log"; break; }; done
  if [ "$lrc" = 0 ]; then step link link "$t.fss"; lrc=$?; [ "$lrc" = 0 ] || fail="$R/link.log"; fi
  if [ "$lrc" = 0 ]; then step run run "$t"; rc=$?; else rc=$lrc; fi
  secs=$(( $(date +%s) - start ))
  rm -rf "$T"/fortress*rats 2>/dev/null
  total=$(sed -n 's/^total \([0-9]*\) s$/\1/p' "$o" | tail -1)
  step2=$(sed -n 's/^batch 1 step 2 loss .*(\([0-9]*\) ms): .*/\1/p' "$o" | head -1); ms=${step2:+${step2}ms}
  wall=
  if [ "$rc" = 0 ] && grep -q -- '-- ALL PASS' "$o"; then PASSED=$((PASSED + 1))
  elif [ -n "$fail" ]; then
    if [ "$lrc" = 124 ] || [ "$lrc" = 137 ]; then wall="$(basename "$fail" .log) timed out after $LIMIT s"
    else wall="$(basename "$fail" .log): $(clean "$(build_error "$fail")")"; fi
  elif [ "$rc" = 124 ] || [ "$rc" = 137 ]; then wall="run timed out after $LIMIT s"
  else wall="run: $(clean "$(run_error "$R/run.log")")"; [ "$wall" = "run: " ] && wall="run: exit $rc, no -- ALL PASS"
  fi
  line="rc=$rc secs=$secs $t link=$lrc total=${total:--} step2=${ms:--} threads=$FORTRESS_THREADS load=$load jvms-beside=$jv | $HOST | $(compare "$t" "$secs" "$step2")${wall:+ | wall: $wall}"
  echo "$line" >> "$o"; echo "$line"
}

T0=$(date +%s)
prog MicroGptFlatQuick c4
prog MicroGptAplQuick apl
prog MicroGptQuick c5 ArrayAlgebra MicroGptData MicroGpt
S=$(( $(date +%s) - T0 ))
echo "all ${#O[@]}: secs=$S passed=$PASSED of ${#O[@]}"
rc=0
for o in "${O[@]}"; do grep -q -- '-- ALL PASS' "$o" && grep -q '^rc=0 ' "$o" || rc=1; done
exit $rc
