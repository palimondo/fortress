#!/bin/bash
# two-ways.sh TREE CACHES : the same small cases over one built tree, with a private copy of the caches folder CACHES.
# Run once on the team's cache code (main at 54323c51ee) and once on rung S's patches over it.
# X names a scratch folder outside every tree.
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH
T=$1 ; X=${X:?} ; mkdir -p $X/jtmp ; rm -rf $X/c $X/s ; cp -a $2 $X/c ; mkdir -p $X/s
export FORTRESS_HOME=$T FORTRESS_CACHES=$X/c FORTRESS_THREADS=1 TMPDIR=$X/jtmp JAVA_FLAGS="-Xmx3g -Xss64m -Djava.io.tmpdir=$X/jtmp"
f () { echo "\$ fortress $*" ; $T/bin/fortress "$@" 2>&1 | grep -v 'JAVA_OPT\|^\s*at ' | cut -c1-200 | head -4 ; }
p () { printf 'component Step\nexport Executable\nrun(): () = println("%s")\nend\n' "$1" ; }
jar () { stat -c %y $X/c/bytecode_cache/$1.jar ; }
echo "== 1. edit, typecheck, compile, run (R-757)"
mkdir $X/s/1 ; cd $X/s/1 ; p "before the edit" > Step.fss ; f compile Step.fss ; f run Step
sleep 1 ; p "after the edit" > Step.fss ; f typecheck Step.fss ; f compile Step.fss ; f run Step
echo "== 2. two programs of one name in two folders (R-1612)"
mkdir -p $X/s/a $X/s/b ; for d in a b ; do p "the program of folder $d" | sed s/Step/Twin/ > $X/s/$d/Twin.fss ; done
cd $X/s/a ; f compile Twin.fss ; cd $X/s/b ; f compile Twin.fss ; cd $X/s/a ; f compile Twin.fss ; f run Twin
echo "== 3. an older file in the place of a newer one (R-1613)"
mkdir $X/s/3 ; cd $X/s/3 ; o () { p "$1" | sed s/Step/Older/ ; } ; o "the older text" > Old ; touch -d 2026-01-01 Old
o "the newer text" > Older.fss ; f compile Older.fss ; f run Older ; cp -p Old Older.fss ; f compile Older.fss ; f run Older ; cd $X/s/1
echo "== 4. half a tree, as a killed run leaves it (R-1616)"
t=$(ls $X/c/analyzed_cache/Step-*.tfs) ; head -c 900 $t > $X/half ; cat $X/half > $t ; f compile Step.fss ; f run Step
echo "== 5. touch, with the same text: is the jar written again?"
rm -f $t $t.rec ; f compile Step.fss ; j=$(jar Step) ; sleep 1 ; touch Step.fss ; f compile Step.fss
[ "$j" = "$(jar Step)" ] && echo "the jar is the same" || echo "the jar was written again"
echo "== what the folder holds for Step" ; ls $X/c/analyzed_cache | grep '^Step' ; [ -f $t.rec ] && cut -c1-150 $t.rec
exit 0
