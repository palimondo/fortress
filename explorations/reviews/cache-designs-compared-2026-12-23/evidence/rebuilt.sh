#!/bin/bash
# T=TREE X=SCRATCH rebuilt.sh : the compiler is changed and built again.  The private folder that the old one filled is never
# emptied: which later command is right?  Then the change is taken back.  T is a scratch worktree with its patches staged: this
# script edits and builds it.  The change: every string literal of a program gets a "!", and the Java helper under println has
# another name, in the library's component too.  FROM=built goes on after the first build.
. "$(dirname "$0")/lib.sh" ; F=$T/ProjectFortress
stamp () { echo "   the compiler's stamp: $(cut -c1-12 "$F/build/implementation.stamp")" ; }
build () { ( cd "$T" ; JAVA_FLAGS= TMPDIR=$T/tmp ant compileAll > "$X/ant.txt" 2>&1 ) ; built ; }
built () { grep 'BUILD\|/caches kept\|/caches started' "$X/ant.txt" | sed "s|$T|TREE|;s/^/   /" ; grep -q 'BUILD SUCCESSFUL' "$X/ant.txt" || { grep -A3 'error:' "$X/ant.txt" | head -20 ; exit 1 ; } ; stamp ; }
j () { python3 -I "$HERE/judge_run.py" "$FORTRESS_CACHES" "$1" "$F/build/implementation.stamp" ; }
if [ "$FROM" != built ] ; then
D r ; C r ; echo "TREE $(basename "$T")" ; stamp ; p Step "Step" ; p Other "Other" ; p Linked "Linked" ; f link Step.fss ; q link Linked.fss ; q compile Other.fss ; f run Step
( export FORTRESS_CACHES=$T/default_repository/caches ; q link Step.fss ; say "and in the tree's own folder" ; f run Step )
sed -i 's/mv.visitLdcInsn(x.getText());/mv.visitLdcInsn(x.getText() + "!");/' "$F/src/com/sun/fortress/compiler/codegen/CodeGen.java"
sed -i 's/void nativePrintln(/void nativePrintlnNew(/' "$F/src/com/sun/fortress/nativeHelpers/simplePrintln.java" ; sed -i 's/simplePrintln.nativePrintln /simplePrintln.nativePrintlnNew /' "$F/LibraryBuiltin/CompilerBuiltin.fss"
say "the compiler is changed and built" ; build
else built ; cd "$X/s/r" ; fi
( export FORTRESS_CACHES=$T/default_repository/caches ; say "in the tree's own folder, the program that was linked there" ; f run Step )
export FORTRESS_CACHES=$X/c/r ; say "the private folder that the old compiler filled, not emptied" ; j Other ; f run Other ; f run Linked ; f compile Step.fss ; j Step ; f run Step ; f walk Step.fss ; f link Step.fss ; j Step ; f run Step ; j Other ; f run Other ; f run Linked
echo ; say "the compiler is put back and built" ; ( cd "$T" ; git diff --name-only | xargs git checkout -q -- ; echo "   changed: $(git diff --name-only | wc -l) files" ) ; build
f link Step.fss ; j Step ; f run Step ; f compile Other.fss ; f run Other
exit 0
