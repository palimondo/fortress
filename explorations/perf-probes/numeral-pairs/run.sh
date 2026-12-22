#!/bin/bash
# run.sh OUT [CACHES]: every measurement of explorations/reviews/numerals-beside-typed-values-2026-12-22.md, one JVM at a time.
#   CACHES   a caches folder that the base build filled with the one library's fourteen components (their jars are needed to run a
#            compiled program); it is copied to OUT/caches-one. Without it the programs are checked and not run, and the first
#            check reads the library's interfaces, about a minute more.
#   PARTS    which parts, in the environment; default "programs matrix". "proto" builds the prototype's classes from
#            prototype.patch and runs the programs with the rule; "library" makes the library without mixed = in OUT/home
#            and runs twenty walk tests and two programs with the rule, with both, and with the library alone; it needs "proto".
# BASE names the build (default /home/user/fortress-base42d). Nothing is written into it.
set -u
HERE=$(cd "$(dirname "$0")" && pwd) ; export OUT=$(realpath -m "${1:?usage: run.sh OUT [CACHES]}") ; mkdir -p "$OUT" ; cd "$OUT"
. "$HERE/env.sh"
[ -n "${2:-}" ] && [ ! -d caches-one ] && cp -a "$2" caches-one
cp "$HERE"/*.fss . ; PROGS=${PROGS:-NumeralOwn NumeralValues GenericInPlaceOfPairs OwnNumber EqCost}
for part in ${PARTS:-programs matrix} ; do case $part in
programs) for p in $PROGS ; do [ $p = EqCost ] || { echo "== $p, walk" ; pre $p.fss 2>&1 | grep -v ^Naive ; }   # EqCost times JIT code
            echo "== $p, compiled against the one library" ; one compile $p.fss
            [ -e caches-one/bytecode_cache/fortress.FortressLibrary.jar ] && one run $p ; done ;;
matrix)   for m in "MxA ZZ64,NN32,RR64,ZZ8" "MxB ZZ32,NN64,RR32,ZZ16" "MxC ZZ,QQ,NN8,NN16" "Edges $HERE/edges.txt" ; do set -- $m
            python3 "$HERE/matrix.py" gen $1 $2 . ; one compile $1.fss > $1.log 2>&1 || {     # leave out what the checker refuses
              python3 "$HERE/matrix.py" errors $1.fss $1.log ; python3 "$HERE/matrix.py" gen $1 $2 . $1.log ; one compile $1.fss ; }
            python3 "$HERE/matrix.py" read $1.fss caches-one/analyzed_cache/$1-*.tfs ; done ;;
proto)    rm -rf proto ; mkdir -p proto/classes proto/src ; F=ProjectFortress/src/com/sun/fortress
            for f in scala_src/typechecker/impls/Functionals.scala interpreter/evaluator/values/{OverloadedFunction,Coercions}.java ; do
              install -D "$BASE/$F/$f" "proto/src/$F/$f" ; done
            patch -s -p1 -d proto/src < "$HERE/prototype.patch" ; CP=$("$BASE/bin/fortress_classpath" 2>/dev/null | tail -1)
            nice -n 19 javac -nowarn -cp "$CP" -d proto/classes proto/src/$F/interpreter/evaluator/values/*.java
            nice -n 19 java -Xmx1200m -Xss16m -cp "$CP" scala.tools.nsc.Main -classpath "$CP" -d proto/classes -encoding UTF-8 \
              proto/src/$F/scala_src/typechecker/impls/Functionals.scala
            [ -d p-one ] || cp -a "${2:-caches-one}" p-one ; [ -d p-walk ] || cp -a caches p-walk
            for p in NumeralOwn NumeralValues GenericInPlaceOfPairs ; do R=-Dnumeral.pairs=true
              rm -f p-one/analyzed_cache/$p-* p-one/bytecode_cache/$p.jar      # an unchanged source is not compiled again
              echo "== $p with the rule, walk" ; "$HERE/proto.sh" walk "$OUT/p-walk" "$OUT/proto/classes" $R $p.fss 2>&1 | grep -v ^Naive
              echo "== $p with the rule, compiled" ; "$HERE/proto.sh" one "$OUT/p-one" "$OUT/proto/classes" $R compile $p.fss
              FORTRESS_LIBRARY=one "$OF" "$BASE" "$OUT/p-one" run $p ; done ;;
library)  if [ ! -d home ] ; then mkdir -p home/ProjectFortress home/default_repository      # links to the build, own library files
              for x in "$BASE"/* ; do n=$(basename "$x") ; case $n in Library|ProjectFortress|default_repository) ;; *) ln -s "$x" home/$n ;; esac ; done
              for x in "$BASE"/ProjectFortress/* ; do n=$(basename "$x") ; [ $n = LibraryBuiltin ] || ln -s "$x" home/ProjectFortress/$n ; done
              cp -a "$BASE/Library" home/ ; cp -a "$BASE/ProjectFortress/LibraryBuiltin" home/ProjectFortress/
              cp -a "$BASE/default_repository/configuration" home/default_repository/ ; python3 "$HERE/unpair.py" home ; fi
            for m in rule both library ; do bash "$HERE/walktests.sh" "$OUT" $m $(cat "$HERE/walktests.txt") ; done
            # the checker's work on that library: FORTRESS_AUTOHOME=OUT/home perf-probes/checker-library-growth/tools/run-probe.sh
            for p in NumeralValues OwnNumber ; do echo "== $p with both, walk" ; FORTRESS_AUTOHOME=$OUT/home BASE=$OUT/home "$HERE/proto.sh" walk "$OUT/w-both/caches" \
              "$OUT/proto/classes" -Dnumeral.pairs=true $p.fss 2>&1 | grep -v ^Naive ; done ;;
esac ; done
