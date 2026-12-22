#!/bin/bash
# e8-torn.sh: entries cut in half, as a killed writer, or a reader beside a writer, meets them; and a real kill.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-260 | head -${H:-6} ; }
half () { local g=$(ls $1) ; truncate -s $(( $(stat -c %s "$g") / 2 )) "$g" ; echo "-- cut in half: $(basename "$g" | sed 's/-[0-9a-f]*\././')" ; }
mkdir -p "$X/step" ; cd "$X/step" ; cp "$P/step/Step1.txt" Step.fss
echo "=== compile, an api's entry" ; fresh t1 "$X/c/warm" ; half "$X/c/t1/analyzed_cache/CompilerLibrary-*.tfi" ; q t1 compile Step.fss ; q t1 compile Step.fss ; ls -la "$X"/c/t1/analyzed_cache/CompilerLibrary-*.tfi | cut -d' ' -f5
echo "=== compile, the program's own entry" ; fresh t2 "$X/c/warm" ; q t2 compile Step.fss ; half "$X/c/t2/analyzed_cache/Step-*.tfs" ; q t2 compile Step.fss ; q t2 compile Step.fss
echo "=== compile, the library component's tree that the numeral fold reads" ; fresh t3 "$X/c/warm" ; half "$X/c/t3/analyzed_cache/CompilerBuiltin-*.tfs" ; cp "$W/explorations/reviews/architecture-debt-2026-12-22/programs/NumeralPlaces.fss" . ; q t3 compile NumeralPlaces.fss
javap -c -p -cp "$X/c/t3/bytecode_cache/NumeralPlaces.jar" 'NumeralPlaces$total' 2>/dev/null | grep -A6 'static {}' | cut -c1-150
echo "=== walk, the library's parsed tree" ; fresh t4 ; half "$X/c/t4/interpreter_parsed_cache/FortressLibrary-*.tfs" ; q t4 walk Step.fss ; q t4 walk Step.fss
echo "=== walk, the library's rewritten tree" ; fresh t5 ; half "$X/c/t5/interpreter_cache/FortressLibrary-*.tfs" ; q t5 walk Step.fss ; q t5 walk Step.fss
echo "=== run, the library's jar" ; fresh t6 "$X/c/warm" ; q t6 compile Step.fss ; half "$X/c/t6/bytecode_cache/fortress.CompilerBuiltin.jar" ; q t6 run Step
echo "=== run, the program's jar empty, as a refused compile leaves it" ; fresh t7 "$X/c/warm" ; q t7 compile Step.fss ; : > "$X/c/t7/bytecode_cache/Step.jar" ; q t7 compile Step.fss ; q t7 run Step
echo "=== walk killed (SIGKILL) while it writes the library's api entry" ; rm -rf "$X/c/k" ; mkdir -p "$X/c/k"
( FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/k JAVA_FLAGS="$FLAGS" setsid "$BASE/bin/fortress" walk Step.fss > "$X/k.out" 2>&1 & echo $! > "$X/k.pid" )
for i in $(seq 1 6000) ; do g=$(ls "$X"/c/k/interpreter_parsed_cache/FortressLibrary-*.tfi 2>/dev/null) ; [ -n "$g" ] && [ "$(stat -c %s "$g")" -gt 0 ] && break ; sleep 0.01 ; done
kill -9 -- -$(cat "$X/k.pid") 2>/dev/null ; sleep 1 ; ls -la "$X"/c/k/interpreter_parsed_cache | awk '{print $5, $9}' | sed 's/-[0-9a-f]*\././' | tail -n +4
q k walk Step.fss ; q k walk Step.fss
