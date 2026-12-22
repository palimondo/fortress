#!/bin/bash
# e7-both-libraries.sh: one private caches folder used first with the compiler's prelude, then with the one library.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ ${FORTRESS_LIBRARY:+FORTRESS_LIBRARY=$FORTRESS_LIBRARY }fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-300 | head -${H:-10} ; }
cd "$P/both"
echo "=== the one library, in a folder of its own" ; rm -rf "$X/c/b1" ; mkdir -p "$X/c/b1" ; FORTRESS_LIBRARY=one q b1 compile Greeting.fss ; ls "$X/c/b1/bytecode_cache"
echo "=== the prelude, then the one library, in one folder" ; fresh b2 "$X/c/warm" ; q b2 compile Greeting.fss ; cksum < "$X/c/b2/bytecode_cache/Greeting.jar"
FORTRESS_LIBRARY=one q b2 compile Greeting.fss ; cksum < "$X/c/b2/bytecode_cache/Greeting.jar"
echo "=== back to the prelude in that folder" ; q b2 compile Greeting.fss ; cksum < "$X/c/b2/bytecode_cache/Greeting.jar"
echo "=== a program, by the prelude, the one library and the prelude again, then run"
cp "$P/step/Step1.txt" "$X/step/Step.fss" ; cd "$X/step" ; q b2 compile Step.fss ; q b2 run Step ; FORTRESS_LIBRARY=one q b2 compile Step.fss ; q b2 compile Step.fss ; q b2 run Step
