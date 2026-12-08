#!/bin/bash
# one.sh MODE NAME: run one probe of this folder, one JVM, its output in $OUT/MODE-NAME.txt.
#   walk: bin/fortress walk/NAME.fss (walk);
#   chkc: FORTRESS_LIBRARY=one bin/fortress compile chk/NAMEC.fss (the checker after the numeral fold;
#         its probe lines make it stop with errors that name each untyped place's static type);
#   comp: FORTRESS_LIBRARY=one bin/fortress compile walk/NAME.fss, then bin/fortress run NAME.
# W is a built tree whose caches-one holds the one library's jars (default: the tree this folder is in);
# OUT defaults to $W/tmp/numeral-places-audit-out.
here=$(cd "$(dirname "$0")" && pwd)
W=${W:-$(git -C "$here" rev-parse --show-toplevel)}
OUT=${OUT:-$W/tmp/numeral-places-audit-out}
mkdir -p "$OUT" "$W/tmp"
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$W FORTRESS_THREADS=1 TMPDIR=$W/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp"
unset JAVA_TOOL_OPTIONS
m=$1; n=$2; o=$OUT/$m-$n.txt
case $m in
  walk) (cd "$here/walk" && nice -n 19 timeout 300 $W/bin/fortress walk $n.fss) > $o 2>&1; echo "rc=$?" >> $o ;;
  chkc) (cd "$here/chk" && FORTRESS_LIBRARY=one nice -n 19 timeout 300 $W/bin/fortress compile ${n}C.fss) > $o 2>&1; echo "rc=$?" >> $o ;;
  comp) (cd "$here/walk" && FORTRESS_LIBRARY=one nice -n 19 timeout 300 $W/bin/fortress compile $n.fss) > $o 2>&1; echo "compile rc=$?" >> $o
        (cd "$here/walk" && FORTRESS_LIBRARY=one nice -n 19 timeout 300 $W/bin/fortress run $n) >> $o 2>&1; echo "run rc=$?" >> $o ;;
esac
