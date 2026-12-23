#!/bin/bash
# (the scratch folder tmp/ of the branch is not kept: tmp/new was the build and the two libraries of the patched compiler)
# fresh.sh <list> <out> <workers>: each program of the list compiled against the one library in a JVM of its own, by the
# command line of bin/fortress compile on the build and the caches of tmp/new, its files kept as CompileSuite.java keeps them
W=/home/user/fortress-step7 ; LIST=$1 O=$2 N=$3 ; D=$W/tmp/new
export FORTRESS_HOME=$W FORTRESS_AUTOHOME=$W FORTRESS_THREADS=1 FORTRESS_LIBRARY=one ; mkdir -p $O/claims $O/raw $O/files
one () { local C=$O/w$1/caches i=0 c f rc a b ; mkdir -p $O/w$1/tmp ; rm -rf $C ; cp -a $D/caches-one $C ; export FORTRESS_CACHES=$C
  local CP=$($W/bin/fortress_classpath | tail -1 | sed "s|$W/ProjectFortress/build-one|$D/build-one|;s|$W/ProjectFortress/build:|$D/build:|") ; cd $W/ProjectFortress
  while IFS=$'\t' read -r c f ; do i=$((i+1)) ; mkdir $O/claims/$i 2>/dev/null || continue ; mkdir -p $O/raw/$c ; a=${EPOCHREALTIME/./}
    timeout -k 5 600 java $(grep -v '^#' $W/bin/fortress_jvm_flags) -Xmx2g -Xss64m -Dfile.encoding=UTF-8 -Dfortress.caches=$C -Djava.io.tmpdir=$O/w$1/tmp -cp $CP com.sun.fortress.Shell compile $c/$f > $O/raw/$c/$f.compile 2>&1 < /dev/null ; rc=$?
    b=${EPOCHREALTIME/./} ; printf '%s/%s\t%s\t%s\n' $c $f $rc $(((b-a)/1000)) >> $O/results-w$1.tsv ; python3 -I $W/tmp/tools/collect.py $C $D/caches-one $O/files/$f
  done < $LIST ; rm -rf $O/w$1 ; }
t0=$(date +%s) ; for i in $(seq $N) ; do one $i & done ; wait ; echo "fresh: $(cat $O/results-w*.tsv | wc -l) programs in $(($(date +%s)-t0)) s"
