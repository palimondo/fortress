#!/bin/bash
# compare-compiles.sh <out A> <tree A> <out B> <tree B>: two folders of compile-corpus.sh. The texts, each tree's path
# replaced by one word, and the jars, entry by entry (coordinator/tools/byte-oracle/jarcmp.py). Exit 0 if all are equal.
set -u
HERE=$(cd "$(dirname "$0")" && pwd) ; A=$1 TA=$2 B=$3 TB=$4 ; bad=0 n=0
RATS='s|[^ ]*/fortress[0-9]*rats/|RATS/|g'   # the folder of a generated parser, whose name is random
for f in "$A"/texts/*.txt ; do g=$B/texts/$(basename "$f") ; n=$((n+1))
    if ! cmp -s <(sed "s|$TA|TREE|g;$RATS" "$f") <(sed "s|$TB|TREE|g;$RATS" "$g" 2>/dev/null) ; then bad=$((bad+1)) ; echo "TEXT DIFFERS $(basename "$f" .txt)" ; fi
done
echo "texts $n, differing $bad; refused $(grep -L '^rc=0' "$A"/texts/*.txt | wc -l) and $(grep -L '^rc=0' "$B"/texts/*.txt | wc -l)"
mkdir -p "$A/../cmp-$$" ; ln -s "$A/caches/bytecode_cache" "$A/../cmp-$$/a" ; ln -s "$B/caches/bytecode_cache" "$A/../cmp-$$/b"
python3 -I "$HERE/../../../coordinator/tools/byte-oracle/jarcmp.py" "$A/../cmp-$$/a/" "$A/../cmp-$$/b/" | grep -v '^same' ; J=${PIPESTATUS[0]}
rm -r "$A/../cmp-$$" ; [ $bad = 0 ] && [ $J = 0 ]
