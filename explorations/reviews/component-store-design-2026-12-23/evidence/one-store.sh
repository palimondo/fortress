#!/bin/bash
# one-store.sh TREE1 TREE2 : one caches folder used by two worktrees of one content, each with a build of its own.
#   1. TREE1 links a program from an empty folder; TREE2 links and walks another over the same folder: what is made again?
#   2. both link at the same moment, from an empty folder; then both programs run.
# X names a scratch folder outside every tree.
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH ; X=${X:?} ; mkdir -p "$X/tmp" "$X/a" "$X/b"
export JAVA_FLAGS="-Xmx3g -Xss64m -Djava.io.tmpdir=$X/tmp" TMPDIR=$X/tmp
for t in $1 $2 ; do echo "$(cat $t/ProjectFortress/build/implementation.stamp)  the stamp of $(basename $t)" ; done
p () { printf 'component %s\nexport Executable\nrun(): () = do x: RR64 = %s\n  println(x) end\nend\n' $2 $3 > $X/$1/$2.fss ; }
f () { local t=$1 ; shift ; FORTRESS_HOME=$t FORTRESS_CACHES=$C $t/bin/fortress "$@" 2>&1 | grep -v JAVA_OPT ; }
p a One 1 ; p b Two 2
C=$X/c1 ; rm -rf $C ; mkdir $C
echo "== 1. $(basename $1) links One" ; ( cd $X/a ; f $1 link -debug repository 1 One.fss | grep -c 'Shell.analyze for' | sed 's/$/ components made/' ; f $1 walk One.fss )
echo "== $(basename $2) links and walks Two over the same folder"
( cd $X/b ; f $2 link -debug repository 1 Two.fss | grep 'Not in the store' | sed 's/.*store: //' ; f $2 run Two ; f $2 walk -debug repository 1 Two.fss | grep 'Not in the store\|^2' | sed 's/.*store: /walk: /' )
echo "== 2. both at one moment, from an empty folder" ; C=$X/c2 ; rm -rf $C ; mkdir $C
( cd $X/a ; f $1 link One.fss ; echo "One: link ended" ) & ( cd $X/b ; f $2 link Two.fss ; echo "Two: link ended" ) & wait
( cd $X/a ; f $1 run One ) ; ( cd $X/b ; f $2 run Two )
echo "parts of files left: $(find $C -name '*.part' | wc -l) ; names that mean nothing: $(find $C/bytecode_cache -xtype l | wc -l)"
exit 0
