#!/bin/bash
# proto.sh <one|walk|pre> <caches> <classes> <JVM options, or ""> <arguments of fortress>: a run of the base build with the
# prototype's two classes ahead of it on the class path. -Dnumeral.there=true switches the rule on, -Dnumeral.trace=true
# makes walk print each choice at a numeral.
. "$(dirname "$0")/env.sh"
LIB=$1 CACHES=$2 CLS=$3 OPT=$4 ; shift 4
export FORTRESS_HOME=$BASE FORTRESS_CACHES=$CACHES ; [ "$LIB" = one ] && export FORTRESS_LIBRARY=one || unset FORTRESS_LIBRARY
CP=$("$BASE/bin/fortress_classpath" 2>/dev/null | tail -1)
exec nice -n 19 timeout 230 java $(grep -v '^#' "$BASE/bin/fortress_jvm_flags") $JAVA_FLAGS -Dfile.encoding=UTF-8 \
     -Dfortress.caches="$CACHES" $OPT -cp "$CLS:$CP" com.sun.fortress.Shell "$@"
