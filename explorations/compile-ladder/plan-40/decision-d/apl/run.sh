#!/bin/bash
# run.sh <tree> [walk] [check] [compiled] [expanded]: decision D's sized APL program (this folder's ten files
# over the tree's explorations/apl/mg) laid out as explorations/apl/mg is, in <tree>/tmp/decision-d-apl/x/mg, with ../reference and ../../run-c
# reaching the tree's weights, corpus and goldens; then, as asked (all four by default):
#   walk      the quick check MicroGptAplQuick and the five training steps MicroGptApl under walk, each from
#             an empty private cache;
#   check     F-58's count command over FlatArrays2, FlatData2, AplMg, AplMgSyntax, MicroGptApl and
#             MicroGptAplQuick, counted by plan-39/probes/static-hyperparameters/sites.py;
#   compiled  FORTRESS_LIBRARY=one: fortress link, then fortress run, of MicroGptAplQuick, with a private
#             copy of the tree's default_repository/caches-one;
#   expanded  the same layout with probes/expanded/MicroGptApl.fss in place of the program (its APL written
#             out as the templates expand it, its bindings as bindings): F-58's count, and the compiled link
#             and run of MicroGptAplQuick and MicroGptApl.
# Outputs under <tree>/tmp/decision-d-apl/out, each ended by rc=.
set -u
T=$(cd "$1" && pwd) || exit 2; shift; WHAT="${*:-walk check compiled expanded}"
HERE=$(cd "$(dirname "$0")" && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=${FORTRESS_THREADS:-1} TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
R=$T/tmp/decision-d-apl; O=$R/out; mkdir -p "$O"
ln -sfn "$T/explorations/run-c" "$R/run-c"
lay () {   # lay <dir>: the tree's explorations/apl/mg sources, this folder's ten files over them, and the
           # expanded program in place of MicroGptApl.fss if $2 = expanded
  rm -rf "$R/$1"; mkdir -p "$R/$1/mg"; ln -sfn "$T/explorations/apl/reference" "$R/$1/reference"
  cp "$T"/explorations/apl/mg/*.fsi "$T"/explorations/apl/mg/*.fss "$R/$1/mg/"
  cp "$HERE"/*.fsi "$HERE"/*.fss "$R/$1/mg/"
  [ "${2:-}" = expanded ] && cp "$HERE/probes/expanded/MicroGptApl.fss" "$R/$1/mg/"
  echo "$R/$1/mg"
}
check () {  # check <dir> <label> <targets...>
  local S=$1 L=$2; shift 2; rm -rf "$O/check-$L"
  ( cd "$T" && bash explorations/compile-ladder/plan-31/probes/model-closure/run.sh check "$O/check-$L" "$S" \
      "$T/Library/FortressLibrary.fss" "$@" ) > "$O/check-$L.txt" 2>&1
  python3 "$T/explorations/compile-ladder/plan-39/probes/static-hyperparameters/sites.py" "$O/check-$L/run.txt" > "$O/sites-$L.txt"
  echo "crashes $(grep -c DECL-CRASH "$O/check-$L/run.txt")" >> "$O/sites-$L.txt"
}
compiled () {  # compiled <dir> <label> <programs...>
  local S=$1 L=$2; shift 2; local C=$R/caches-one-$L; rm -rf "$C"; cp -a "$T/default_repository/caches-one" "$C"
  for P in "$@"; do
    ( cd "$S" && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" timeout -k 10 1200 "$T/bin/fortress" link "$P.fss" ) > "$O/link-$L-$P.txt" 2>&1
    echo "rc=$?" >> "$O/link-$L-$P.txt"
    ( cd "$S" && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" timeout -k 10 1200 "$T/bin/fortress" run "$P" ) > "$O/run-$L-$P.txt" 2>&1
    echo "rc=$?" >> "$O/run-$L-$P.txt"
  done
}
S=$(lay x)
for w in $WHAT; do case $w in
  walk) for P in MicroGptAplQuick MicroGptApl; do
          C=$(mktemp -d "$R/caches-XXXX"); printf '\0\0\0\0' > "$C/global.map"; start=$(date +%s)
          ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 900 "$T/bin/fortress" "$P.fss" < /dev/null ) > "$O/walk-$P.txt" 2>&1
          echo "rc=$? secs=$(( $(date +%s) - start ))" >> "$O/walk-$P.txt"; rm -rf "$C"
        done ;;
  check) check "$S" sized FlatArrays2.fss FlatData2.fss AplMg.fss AplMgSyntax.fss MicroGptApl.fss MicroGptAplQuick.fss ;;
  compiled) compiled "$S" sized MicroGptAplQuick ;;
  expanded) E=$(lay e expanded)
        check "$E" expanded FlatArrays2.fss FlatData2.fss AplMg.fss MicroGptApl.fss MicroGptAplQuick.fss
        compiled "$E" expanded MicroGptAplQuick MicroGptApl ;;
esac; done
rm -rf "$R"/tmp "$T"/tmp/fortress*rats 2>/dev/null
