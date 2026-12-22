#!/bin/bash
# e4-walk.sh: walk's refusal of a program by the state of its caches folder (ledger R-342).
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-260 | head -${H:-5} ; }
cd "$P/walk"
echo "=== over the base build's filled folder" ; fresh w1 ; q w1 walk Coins.fss
echo "=== over an empty folder, twice" ; rm -rf "$X/c/w2" ; mkdir -p "$X/c/w2" ; q w2 walk Coins.fss ; q w2 walk Coins.fss
