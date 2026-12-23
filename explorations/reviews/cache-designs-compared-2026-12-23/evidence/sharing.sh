#!/bin/bash
# T=TREE1 T2=TREE2 X=SCRATCH sharing.sh : two worktrees of one content, each with a build of its own, that share one caches folder.
. "$(dirname "$0")/lib.sh" ; T1=$T ; : "${T2:?a second tree of the same content, built apart}"
for t in $T1 $T2 ; do echo "TREE $(basename $t), stamp $(cut -c1-12 $t/ProjectFortress/build/implementation.stamp)" ; done
on () { T=$1 ; export FORTRESS_HOME=$1 ; say "$2" ; }
one () { on $T1 "in the first worktree" ; cd "$X/s/sh/one" ; } ; two () { on $T2 "in the second worktree" ; cd "$X/s/sh/two" ; }
pr () { printf 'component %s\nexport Executable\nrun(): () = do\n  ignore(3)\n  println("%s")\nend\nend\n' "$1" "$2" > $1.fss ; }
D sh ; mkdir one two ; E sh ; ( cd one ; pr One "one ran" ; pr Both "the first's program" ) ; ( cd two ; pr Two "two ran" ; pr Both "the second's program" )
echo ; echo "== the same library in both" ; one ; f link One.fss ; f walk One.fss ; two ; f link Two.fss ; f walk Two.fss ; one ; f link One.fss ; f compile One.fss ; f run One ; two ; f run Two
echo ; echo "== a program of one name in each" ; one ; f compile Both.fss ; two ; f compile Both.fss ; one ; f run Both ; f link Both.fss ; two ; f link Both.fss ; one ; f run Both
echo ; echo "== the second changes a body of its library" ; one ; pr Linked "linked ran" ; q link Linked.fss ; q compile One.fss
lib lsh ; sed -i 's/^ignore(_: Any): () = ()/ignore(_: Any): () = println("the second one'"'"'s library")/' "$L/Library/CompilerLibrary.fss" ; two ; f link Two.fss ; f run Two
unset FORTRESS_SOURCE_PATH ; one ; f run One ; f run Linked ; f compile One.fss ; f run One ; f link One.fss ; f run One ; export FORTRESS_SOURCE_PATH=";.;$L/LibraryBuiltin;$L/Library" ; two ; f run Two ; f link Two.fss ; unset FORTRESS_SOURCE_PATH
echo ; echo "== both link at one moment, from an empty folder (two JVMs for this case alone)" ; E sh2
( T=$T1 ; export FORTRESS_HOME=$T1 ; cd "$X/s/sh/one" ; "$T1/bin/fortress" link One.fss > "$X/tmp/l1" 2>&1 ; echo "   the first's link: exit $?" ) & ( export FORTRESS_HOME=$T2 ; cd "$X/s/sh/two" ; "$T2/bin/fortress" link Two.fss > "$X/tmp/l2" 2>&1 ; echo "   the second's link: exit $?" ) & wait
short < "$X/tmp/l1" ; short < "$X/tmp/l2" ; one ; f run One ; two ; f run Two ; echo "   part files left: $(find "$X/c/sh2" -name '*.part' | wc -l)"
exit 0
