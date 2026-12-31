#!/bin/bash
# expected-failures.sh <work-dir>: every expected failure of the gated test folders, each XXX test and the link test that
# makes its jar, run once through the harness, on the build and the libraries that this tree holds.
#
# A red one says that the tree has repaired a defect or lost a refusal, and nobody has said so. The suites would say it too,
# an hour later: the first gate of climb batch 45 was red on R-1084's test alone, which rung V had repaired unseen.
#
# Three JVMs at once, in about 3 minutes on 4 processors: the tests of prelude_tests/, which compile against the prelude,
# those that compile against the one library, and walk's. Each works on a caches folder of its own under <work-dir>, so the tree's caches stay as they
# are. The output of each is <work-dir>/<name>.txt. The last lines give each one's verdict, and a line "red" for each red test.
# Exit 0 if there is none.
set -u
W=$(mkdir -p "${1:?usage: expected-failures.sh <work-dir>}" && cd "$1" && pwd)
export FORTRESS_HOME=$(cd "$(dirname "$0")/../../.." && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_THREADS=4
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
cd "$FORTRESS_HOME/ProjectFortress" || exit 2
# xxx <test folder>: its XXX*.test files, and each other .test file that drives a program of theirs
xxx () (
    shopt -s nullglob ; X=("$1"/XXX*.test)
    { printf '%s\n' "${X[@]}"
      awk '/^[ \t]*tests[ \t]*=/ { sub(/^[^=]*=/, "")
           for (i = 1; i <= NF; i++) if (p == 1) drives[$i] = 1 ; else if ($i in drives) { print FILENAME ; break } }' p=1 "${X[@]}" p=2 "$1"/*.test
    } | sed '/^$/d' | sort -u
)

# compiled <name> <caches folder of the tree> <test folder>...
compiled () {
    local n=$1 c=$2 ; shift 2
    rm -rf "$W/$n" ; mkdir -p "$W/$n/tmp" ; cp -a "$FORTRESS_HOME/default_repository/$c" "$W/$n/caches"
    export FORTRESS_CACHES=$W/$n/caches JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/$n/tmp"
    ../bin/fortress junit $(for d in "$@" ; do xxx "$d" ; done) > "$W/$n.txt" 2>&1
    rm -rf "$W/$n"
}
compiled prelude caches prelude_tests &
FORTRESS_LIBRARY=one compiled one-library caches-one compiler_tests parser_tests library_tests other_compiler_tests one_library_tests &
../explorations/compile-ladder/rung-inference-walk/harness-one.sh "$W/walk" $(ls -d "$PWD"/tests/XXX*) > "$W/walk.txt" 2>&1 &
wait
bad=0
for n in prelude one-library walk ; do
    v=$(grep -m1 '^OK (' "$W/$n.txt") || { v=$(grep -m1 '^Tests run:' "$W/$n.txt" || echo "no verdict: read $W/$n.txt") ; bad=1 ; }
    echo "$n: $v"
    sed -n "s/^[0-9]*) \\([^(]*\\)(.*/red	\\1/p" "$W/$n.txt"
done
exit $bad
