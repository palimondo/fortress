#!/bin/bash
# aot.sh <tree> <pristine caches> <scratch> <marks classes> <train.fss> <program.fss> ...
# Way H of REPORT.md, a feasibility run: the build's classes in jars, since the JDK's AOT cache takes no class
# folder, a cache trained by one compile of <train.fss>, then each program compiled without the cache and with it.
set -u
HERE=$(cd "$(dirname "$0")" && pwd) ; source "$HERE/setup.sh" "$1" ; PRISTINE=$2 A=$3 MARKS=$4 TRAIN=$5 ; shift 5
mkdir -p "$A/tmp"
( cd "$TREE/ProjectFortress/build-one" && jar cf "$A/one.jar" . ) ; ( cd "$TREE/ProjectFortress/build" && jar cf "$A/build.jar" . ) ; ( cd "$MARKS" && jar cf "$A/marks.jar" . )
export FORTRESS_CACHES=$A/caches
JARS=$("$TREE/bin/fortress_classpath" | tail -1 | tr ':' '\n' | grep '\.jar$' | grep -v tools.jar | tr '\n' ':' | sed 's/:$//')
run () { local o=$1 p=$2 s ; shift 2 ; rm -rf "$A/caches" ; cp -a "$PRISTINE" "$A/caches" ; s=$(date +%s.%N)
    ( cd "$TREE/ProjectFortress" && one_jvm java -XX:+UseCompactObjectHeaders -Xmx2g -Xss64m -Djava.io.tmpdir="$A/tmp" -Dfile.encoding=UTF-8 -Dfortress.autohome="$TREE" \
        -Dfortress.caches="$A/caches" "$@" -cp "$A/marks.jar:$A/one.jar:$A/build.jar:$JARS" com.sun.fortress.Shell compile "$p" ) > "$A/$o.txt" 2>&1
    echo "$o rc=$? $(echo "$(date +%s.%N) - $s" | bc | cut -c1-5) s; checker $(awk -F'\t' '$1=="@@PHASE" && $3=="TypeCheckPhase"{t=$4" "$5} END{print t}' "$A/$o.txt")" ; }
run train "$TRAIN" -XX:AOTCacheOutput="$A/x.aot"
for p in "$@" ; do n=$(basename "$p" .fss) ; run "$n-plain" "$p" ; run "$n-aot" "$p" -XX:AOTCache="$A/x.aot" ; done
