# Sourced by the scripts beside it.  T : a built tree.  X : a scratch folder outside every tree.  P : the programs of the
# caches review of 2026-12-22.  One JVM at a time.  Every caches folder that a case writes lies under X.
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH FORTRESS_CACHES
echo 1000 > /proc/self/oom_score_adj 2> /dev/null
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd) ; REC=$(cd "$HERE/../../../.." && pwd)
P=$REC/explorations/reviews/disk-caches-2026-12-22/programs
: "${T:?a built tree}" "${X:?a scratch folder outside every tree}" ; mkdir -p "$X/s" "$X/c" "$X/tmp"
export FORTRESS_HOME=$T TMPDIR=$X/tmp ; FLAGS="-Xmx3g -Xss64m -Djava.io.tmpdir=$X/tmp" ; export JAVA_FLAGS=$FLAGS
# D NAME: an empty folder for the case's sources.  C NAME: a private caches folder, a copy of the tree's own.  E NAME: an empty one.
D () { rm -rf "$X/s/$1" ; mkdir -p "$X/s/$1" ; cd "$X/s/$1" ; }
C () { rm -rf "$X/c/$1" ; cp -a "$T/default_repository/caches" "$X/c/$1" ; export FORTRESS_CACHES=$X/c/$1 ; }
E () { rm -rf "$X/c/$1" ; mkdir -p "$X/c/$1" ; export FORTRESS_CACHES=$X/c/$1 ; }
short () { grep -v 'JAVA_OPT\|^\s*at \|^$' | sed "s|$X|X|g;s|$T|TREE|g" | cut -c1-150 | head -${H:-4} ; }
# f ARGS: one fortress command, what it printed, its exit code where it is not 0, and what it wrote into the caches folder.
f () { local o r ; python3 -I "$HERE/made.py" snap "$FORTRESS_CACHES" "$X/tmp/snap"
  o=$("$T/bin/fortress" "$@" 2>&1) ; r=$? ; echo "\$ fortress $*" | sed "s|$X|X|g;s|$T|TREE|g"
  echo "$o" | short ; [ $r = 0 ] || echo "   [exit $r]"
  case $1 in run) ;; *) python3 -I "$HERE/made.py" diff "$FORTRESS_CACHES" "$X/tmp/snap" ;; esac ; }
q () { "$T/bin/fortress" "$@" > "$X/tmp/q" 2>&1 || { echo "quiet command failed: $*" ; short < "$X/tmp/q" ; } ; }
p () { printf 'component %s\nexport Executable\nrun(): () = println("%s")\nend\n' "$1" "$2" > "${3:-$1.fss}" ; }
say () { echo "-- $*" ; }
t () { [ -n "$ONLY" ] && case " $ONLY " in *" $1 "*) ;; *) return 1 ;; esac ; echo ; echo "== $1. $2" ; }
# lib NAME: a copy of the library's sources, which every command reads from now on in place of the tree's.
lib () { rm -rf "$X/s/$1" ; mkdir -p "$X/s/$1" ; cp -a "$T/Library" "$X/s/$1/Library" ; cp -a "$T/ProjectFortress/LibraryBuiltin" "$X/s/$1/LibraryBuiltin"
  L=$X/s/$1 ; export FORTRESS_SOURCE_PATH=";.;$L/LibraryBuiltin;$L/Library" ; }
