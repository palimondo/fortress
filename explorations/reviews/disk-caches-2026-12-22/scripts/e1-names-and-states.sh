#!/bin/bash
# e1-names-and-states.sh: programs whose run depends on what the caches folder held before.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-260 | head -${H:-12} ; }
echo "=== 1. two programs of one name, in two folders"
fresh s1 "$X/c/warm" ; cd "$P/twin"
( cd a ; q s1 compile Twin.fss ) ; ( cd a ; q s1 run Twin ) ; ( cd b ; q s1 compile Twin.fss ) ; ( cd a ; q s1 compile Twin.fss ) ; ( cd a ; q s1 run Twin )
( cd "$X/c/s1" && ls analyzed_cache/Twin* bytecode_cache/Twin* )
echo "=== 2. an edit, then typecheck, then compile, then run"
fresh s2 "$X/c/warm" ; rm -rf "$X/step" ; mkdir -p "$X/step" ; cd "$X/step"
cp "$P/step/Step1.txt" Step.fss ; q s2 compile Step.fss ; q s2 run Step
sleep 1 ; cp "$P/step/Step2.txt" Step.fss ; q s2 typecheck Step.fss ; q s2 compile Step.fss ; q s2 run Step
echo "=== 3. a source replaced by an older file, as mv or cp -p leaves it"
fresh s3 "$X/c/warm" ; cp "$P/step/Step1.txt" Old.txt ; touch -d '2026-01-01' Old.txt
cp "$P/step/Step2.txt" Step.fss ; q s3 compile Step.fss ; q s3 run Step ; cp -p Old.txt Step.fss ; q s3 compile Step.fss ; q s3 run Step
echo "=== 4. an earlier phase's entries read by a compile: disambiguate, then compile"
fresh s4 "$X/c/warm" ; cd "$P/alias" ; q s4 compile Lengths.fss ; q s4 compile UseLengths.fss ; q s4 run UseLengths
fresh s4b "$X/c/warm" ; q s4b disambiguate UseLengths.fss ; q s4b compile Lengths.fss ; q s4b compile UseLengths.fss ; q s4b run UseLengths
fresh s4c "$X/c/warm" ; q s4c disambiguate Lengths.fsi ; q s4c compile Lengths.fss ; q s4c compile UseLengths.fss ; q s4c run UseLengths
echo "=== 5. the caches folder named by the property alone, as default_repository/configuration advises"
rm -rf "$X/c/s5" ; cp -a "$X/c/warm" "$X/c/s5" ; cd "$X/step"
( export FORTRESS_HOME=$BASE JAVA_FLAGS="$FLAGS -Dfortress.caches=$X/c/s5" ; unset FORTRESS_CACHES
  "$BASE/bin/fortress" compile Step.fss 2>&1 | grep -v JAVA_OPT ; echo "[exit ${PIPESTATUS[0]}]" ; ls "$X/c/s5/bytecode_cache" | grep Step
  "$BASE/bin/fortress" run Step 2>&1 | grep -v "JAVA_OPT\|^\s*at " | head -3 ; echo "[exit ${PIPESTATUS[0]}]" )
