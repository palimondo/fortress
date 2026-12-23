#!/bin/bash
# check.sh TREE FOLDER NAME FAMILIES SEED: checks the calls that calls.py writes twice against the one library, with the checker's kept answers and
# with fortress.analyzer.answers.cache=false, and compares: first the texts of all refusals, then the checked trees of the calls that are not refused.
# AHEAD, if set, is a folder of classes to put before the build's, as an older form of the checker. FOLDER, under TREE/tmp, gets the components, the texts and two caches folders. TREE is built and holds the one library's jars. One to five minutes.
HERE=$(cd "$(dirname "$0")" && pwd); T=$(cd "$1" && pwd); mkdir -p "$2"; cd "$2" || exit 2; N=$3; F=$4; SEED=$5
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 FORTRESS_HOME=$T FORTRESS_THREADS=1 FORTRESS_LIBRARY=one TMPDIR=$T/tmp
export PATH=$JAVA_HOME/bin:$PATH; unset JAVA_TOOL_OPTIONS
typecheck () { # component, true or false
    export FORTRESS_CACHES=$PWD/caches-$2; [ -d "$FORTRESS_CACHES" ] || cp -a "$T/default_repository/caches-one" "$FORTRESS_CACHES"
    timeout -k 5 900 java -Xmx4g -Xss64m -Djava.io.tmpdir="$TMPDIR" -Dfile.encoding=UTF-8 -Dfortress.analyzer.answers.cache=$2 \
        -Dfortress.caches="$FORTRESS_CACHES" -cp "${AHEAD:+$AHEAD:}$("$T/bin/fortress_classpath" | tail -1)" com.sun.fortress.Shell typecheck $1.fss 2>&1 |
        grep -v _JAVA_OPT > $1.$2.txt
}
tree () { ls -t caches-$2/analyzed_cache/$1-*.tfs 2>/dev/null | head -1; }
python3 "$HERE/calls.py" $N $F $SEED
typecheck $N true; typecheck $N false
if cmp -s $N.true.txt $N.false.txt; then echo "$N: the texts are the same: $(tail -1 $N.true.txt)"
else echo "$N: THE TEXTS DIFFER"; diff $N.true.txt $N.false.txt | head -12 | cut -c1-260; fi
# The calls that are not refused: a refusal of a later stage of the checker is met only once the earlier stage finds none, so the refused
# calls are left out until none is.
refused () { for l in $(cat $1.true.txt $1.false.txt | grep -o "$1\.fss:[0-9]*:" | cut -d: -f2 | sort -un); do sed -n "${l}s/^  call\([0-9]*\)().*/\1/p" $1.fss; done; }
refused $N > $N.skip
for again in 1 2 3; do
    python3 "$HERE/calls.py" ${N}Ok $F $SEED $N.skip
    typecheck ${N}Ok true; typecheck ${N}Ok false
    cmp -s ${N}Ok.true.txt ${N}Ok.false.txt || { echo "${N}Ok: THE TEXTS DIFFER"; diff ${N}Ok.true.txt ${N}Ok.false.txt | head -12; }
    [ -s ${N}Ok.true.txt ] || [ -s ${N}Ok.false.txt ] || break
    refused ${N}Ok >> $N.skip
done
python3 "$HERE/trees.py" "$(tree ${N}Ok true)" "$(tree ${N}Ok false)" ${N}Ok
