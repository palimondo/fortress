#!/bin/bash
# many.sh LIB SEED FROM TO KIND...: random hierarchies of overloaded methods, each with the answer to every call of it, run on
# the compiled path and under walk. They were made by the reader of climb batch 46's plan of a class's methods, and found six
# faults that no test, no comparison of class files and no gate had seen.
#
#   LIB       prelude or one: the library of the compiled runs
#   SEED      gen or gen2: gen.py makes traits and objects with plain methods in chains, also at instances of their types where
#             two meet; gen2.py mixes generic methods with plain ones, over fruits and boxes
#   FROM TO   the seeds, TO left out, as 0 40
#   KIND...   what the generator's head names: func, two, split, split3, meet, gen for gen.py; func, nogen, split for gen2.py
#
# It works in the tree that it lies in, which has to be built with that library, under tmp/hierarchies/, with a caches folder of
# its own. One JVM compiles all the programs, one walks them, and each compiled one then runs in its own. judge.py says at the
# end which programs answered wrongly, and on which path. Walk refuses more hierarchies than the compiler does, as two generic
# methods whose parameters do not exclude each other (F-252), or an instance at which two methods meet (review-queue item 720):
# those are counted, and only their compiled run is judged.
set -u
lib=${1:?the library} g=${2:?gen or gen2} from=${3:?from} to=${4:?to} ; shift 4
HERE=$(cd "$(dirname "$0")" && pwd) ; export FORTRESS_HOME=$(cd "$HERE/../../../.." && pwd)
W=$FORTRESS_HOME/tmp/hierarchies ; mkdir -p "$W/classes" "$W/tmp"
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_THREADS=1 TMPDIR=$W/tmp JAVA_FLAGS="-Xmx2g -Xss64m -Djava.io.tmpdir=$W/tmp" FORTRESS_CACHES=$W/caches-$lib
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY
from_caches=caches ; [ "$lib" = one ] && { export FORTRESS_LIBRARY=one ; from_caches=caches-one ; }
[ -d "$FORTRESS_CACHES" ] || cp -a "$FORTRESS_HOME/default_repository/$from_caches" "$FORTRESS_CACHES"
CP=$("$FORTRESS_HOME/bin/fortress_classpath" 2>/dev/null | tail -1)
javac -nowarn -cp "$CP" -d "$W/classes" "$HERE/Many.java" 2>&1 | grep -v 'Picked up'
F="$(grep -v '^#' "$FORTRESS_HOME/bin/fortress_jvm_flags") $JAVA_FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches=$FORTRESS_CACHES"
P=() ; cd "$W" || exit 2
for s in $(seq "$from" $((to - 1))) ; do
    n=H$g$s ; python3 "$HERE/$g.py" "$s" "$W" "$n" "$@" > /dev/null 2>&1 && [ -f "$n.fss" ] && P+=("$n")
done
{ java $F -cp "$W/classes:$CP" Many compile "${P[@]}"
  rest=("${P[@]}")          # a program that walk refuses as it loads ends the JVM, so the next one starts another
  while [ ${#rest[@]} -gt 0 ] ; do
      FORTRESS_LIBRARY= java $F -Dfortress.caches="$W/caches-walk" -cp "$W/classes:$CP" Many walk "${rest[@]}" > "$W/walk.txt" 2>&1 ; cat "$W/walk.txt"
      n=$(grep -c '^=== walk ' "$W/walk.txt") ; [ "$n" -ge ${#rest[@]} ] && break
      echo "=== walk ${rest[$n]} REFUSED" ; rest=("${rest[@]:$((n + 1))}")
  done
  for p in "${P[@]}" ; do echo "=== run $p" ; timeout -k 5 120 "$FORTRESS_HOME/bin/fortress" run "$p" 2>&1 | cut -c1-400 | head -400 ; done
} > "$W/said.txt" 2>&1
python3 "$HERE/judge.py" "$W/said.txt"
