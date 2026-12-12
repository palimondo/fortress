#!/bin/bash
# libs.sh <tree> <scratch>: the offset-cost probe's libraries and shadow (REPORT.md beside this file), one after
# another, each the one library compiled again by run.sh's lib mode with its patches applied to <tree> for the
# compile, then laid over the programs' caches (overlay); and the shadow LHB, the sized-bounds probe's shadow LH
# with boolean-canon.patch's FBoolean.  <scratch> holds copies of the sized-bounds probe's lib-base, lib-O, lib-Z,
# shadow-LH, c4 and c5 (its tmp/sb).  FortressLibrary is named for every compile, since a patch of Java alone
# touches no component (run.sh's lib mode compiles only the components that a patch touches or that it is given).
T=$(cd "$1" && pwd); export OCR=$(cd "$2" && pwd); H=$(cd "$(dirname "$0")" && pwd); R=$H/run.sh
U=explorations/perf-probes/unboxing-slice2/unbox.patch; O=explorations/perf-probes/sized-bounds/offset-unchecked.patch
L=$H/offset-plain.patch; C=$H/codegen-cmp.patch
ZP="-Dfortress.probe.unbox.z=true"; CP="-Dfortress.probe.cmp.z=true -Dfortress.probe.cmp.trace=true"
lib () { echo "== $(date -u +%H:%M:%S) lib $1"; UBPROPS="$3" $R $T lib $1 $2 Library/FortressLibrary; echo "lib $1 rc=$?"; }
lib L "$L" ""
lib ZO "$U,$O" "$ZP"
lib ZL "$U,$L" "$ZP"
lib C "$C" "$CP"
lib CO "$C,$O" "$CP"
lib ZC "$U,$C" "$ZP $CP"
lib ZCO "$U,$C,$O" "$ZP $CP"
for v in L ZO ZL C CO ZC ZCO; do for p in c4 c5; do $R $T overlay $p $v | tail -2; done; done
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH; unset JAVA_TOOL_OPTIONS
F=ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java; B=$OCR/shadow-src-LHB
rm -rf "$OCR/shadow-LHB" "$B"; cp -a "$OCR/shadow-LH" "$OCR/shadow-LHB"; mkdir -p "$B/$(dirname $F)"; cp "$T/$F" "$B/$F"
( cd "$B" && patch -p1 < "$H/boolean-canon.patch" ) && javac -nowarn -g -encoding UTF-8 \
    -cp "$T/ProjectFortress/build-one:$T/ProjectFortress/build" -d "$OCR/shadow-LHB/classes" "$B/$F"
echo "== $(date -u +%H:%M:%S) done"
