#!/bin/bash
# both.sh TREE BASE-BUILD FOLDER GENERATOR SEED COUNT [one|prelude]: checks the calls that a generator of this folder (scopes, misc, lib or ill) writes with the base
# build's checker and with the tree's, and compares: the texts of all refusals; for ill, the refusals that one text lacks (lost.py); for the others, the checked trees
# of the calls that are not refused (../kept-against-fresh/trees.py). FOLDER, under TREE/tmp, gets the components, the texts and a private caches folder for each code.
# Both codes run with one FORTRESS_AUTOHOME and one library, the tree's, since a declaration's name holds its file's path below that home. One to three minutes.
HERE=$(cd "$(dirname "$0")" && pwd); T=$(cd "$1" && pwd); B=$(cd "$2" && pwd); mkdir -p "$3"; cd "$3" || exit 2; G=$4; SEED=$5; COUNT=$6; L=${7:-one}; N=$G$SEED; N=${N^}
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 FORTRESS_THREADS=1 TMPDIR=$T/tmp FORTRESS_AUTOHOME=$T
C=caches; if [ "$L" = one ]; then export FORTRESS_LIBRARY=one; C=caches-one; else unset FORTRESS_LIBRARY; fi
export PATH=$JAVA_HOME/bin:$PATH; unset JAVA_TOOL_OPTIONS
typecheck () { # component, old or new, the tree whose classes run
    export FORTRESS_CACHES=$PWD/$L-$2; [ -d "$FORTRESS_CACHES" ] || cp -a "$T/default_repository/$C" "$FORTRESS_CACHES"
    local cp; cp=$(FORTRESS_HOME=$3 "$3/bin/fortress_classpath" | tail -1)
    FORTRESS_HOME=$T timeout -k 5 600 java -Xmx4g -Xss64m -Djava.io.tmpdir="$TMPDIR" -Dfile.encoding=UTF-8 -Dfortress.caches="$FORTRESS_CACHES" \
        -cp "$cp" com.sun.fortress.Shell typecheck $1.fss 2>&1 | grep -v _JAVA_OPT > $1.$2.txt
}
both () {
    typecheck $1 old "$B"; typecheck $1 new "$T"
    if cmp -s $1.old.txt $1.new.txt; then echo "$1: the texts are the same: $(tail -1 $1.old.txt)"
    else echo "$1: THE TEXTS DIFFER: $(tail -1 $1.old.txt) $(tail -1 $1.new.txt)"; [ $G = ill ] || diff $1.old.txt $1.new.txt | head -12 | cut -c1-260; fi
}
refused () { for l in $(cat $1.old.txt $1.new.txt | grep -o "$1\.fss:[0-9]*:" | cut -d: -f2 | sort -un); do sed -n "${l}s/^  call\([0-9]*\)[(\[].*/\1/p; ${l}s/.*(\* \([0-9]*\) \*)$/\1/p" $1.fss; done; }
python3 "$HERE/$G.py" $N $SEED $COUNT; both $N
[ $G = ill ] && { python3 "$HERE/lost.py" $N; exit; }
{ echo x; refused $N; } > $N.skip
for again in 1 2 3 4; do
    python3 "$HERE/$G.py" ${N}Ok $SEED $COUNT $N.skip; both ${N}Ok
    [ -s ${N}Ok.old.txt ] || [ -s ${N}Ok.new.txt ] || break
    refused ${N}Ok >> $N.skip
done
tree () { ls -t $L-$1/analyzed_cache/${N}Ok-*.tfs 2>/dev/null | head -1; }
python3 "$HERE/../kept-against-fresh/trees.py" "$(tree old)" "$(tree new)" ${N}Ok
