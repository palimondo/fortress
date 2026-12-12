#!/bin/bash
# run3.sh <tree> <label> [threads]: the three quick checks of microGPT compiled on the one library, as the plan-41
# probes ran them one at a time: C4 (run-c4/src), the APL program (apl/mg, no program hack) and the Fable C5
# (run-c5/fable, laid out as its walk.sh lays it out), each in its own folder under <tree>/tmp/c3-<label>/, each with
# a private copy of the tree's default_repository/caches-one, which must hold the fourteen jars; FORTRESS_THREADS
# from [threads], 1 by default. With FULL=1, the full checks in their place: C4's MicroGptFlatCheck and the APL
# program's MicroGptAplCheck (40 checks each), and C5's MicroGptAgainstC4 (14 checks beside C4). Prints each
# program's VERDICT, its losses and every rc= line.
set -u
T=$(cd "$1" && pwd) || exit 2; L=$2; N=${3:-1}
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=$N TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=$T/tmp/c3-$L; rm -rf "$R"; mkdir -p "$R/out"
Q4=MicroGptFlatQuick; QA=MicroGptAplQuick; Q5=MicroGptQuick
[ -n "${FULL:-}" ] && { Q4=MicroGptFlatCheck; QA=MicroGptAplCheck; Q5=MicroGptAgainstC4; }
run () {   # run <name> <src dir> <caches> <compiles...> -- <program>
  local name=$1 src=$2 c=$3; shift 3; local o=$R/out/$name.txt; : > "$o"
  while [ "$1" != "--" ]; do
    echo "== compile $1" >> "$o"
    ( cd "$src" && FORTRESS_CACHES="$c" timeout -k 10 1800 "$T/bin/fortress" compile "$1.fss" ) >> "$o" 2>&1; echo "rc=$?" >> "$o"; shift
  done
  shift; local p=$1; local s=$(date +%s)
  echo "== link $p" >> "$o"
  ( cd "$src" && FORTRESS_CACHES="$c" timeout -k 10 1800 "$T/bin/fortress" link "$p.fss" ) >> "$o" 2>&1; echo "rc=$?" >> "$o"
  echo "== run $p" >> "$o"
  ( cd "$src" && FORTRESS_CACHES="$c" timeout -k 10 1800 "$T/bin/fortress" run "$p" ) >> "$o" 2>&1; echo "rc=$? secs=$(( $(date +%s) - s ))" >> "$o"
}
# C4
S=$R/c4/w/src; mkdir -p "$S"; ln -sfn "$T/explorations/apl" "$R/c4/apl"; ln -sfn "$T/explorations/run-c" "$R/c4/run-c"
cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$T"/explorations/run-c4/src/$Q4.fss "$S/"
cp -a "$T/default_repository/caches-one" "$R/c4/caches"; run c4 "$S" "$R/c4/caches" -- $Q4
# the APL program
S=$R/apl/x/mg; mkdir -p "$S"; ln -sfn "$T/explorations/apl/reference" "$R/apl/x/reference"; ln -sfn "$T/explorations/run-c" "$R/apl/run-c"
cp "$T"/explorations/apl/mg/*.fsi "$T"/explorations/apl/mg/*.fss "$S/"
cp -a "$T/default_repository/caches-one" "$R/apl/caches"; run apl "$S" "$R/apl/caches" -- $QA
# C5
S=$R/c5/w/src; mkdir -p "$S"; ln -sfn "$T/explorations/apl" "$R/c5/apl"; ln -sfn "$T/explorations/run-c" "$R/c5/run-c"
cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$T"/explorations/run-c5/src/AdamC4.fs[si] "$S/"
cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] "$T"/explorations/run-c5/fable/check/*.fss "$S/"
cp -a "$T/default_repository/caches-one" "$R/c5/caches"; run c5 "$S" "$R/c5/caches" ArrayAlgebra MicroGptData MicroGpt -- $Q5
rm -rf "$T"/tmp/fortress*rats 2>/dev/null
for n in c4 apl c5; do echo "## $n"; grep -h 'VERDICT\|step [0-9] loss\|FAIL\|rror\|rc=' "$R/out/$n.txt" | grep -v '^Picked up' | head -20; done
