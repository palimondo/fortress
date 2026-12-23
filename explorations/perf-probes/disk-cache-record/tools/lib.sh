# Sourced by the scripts beside it.
#   BASE  a built tree without the patches      HEAD  a built tree with them
#   X     the scratch folder: every cache and every jar that the scripts write lies under it
: "${BASE:?a built tree without the patches}" "${HEAD:?a built tree with the patches}" "${X:=$HEAD/tmp/x}"
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd) ; REC=$(cd "$HERE/../../../.." && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH FORTRESS_CACHES
mkdir -p "$X/c" "$X/tmp" ; export TMPDIR=$X/tmp
FLAGS="-Xmx2g -Xss64m -Djava.io.tmpdir=$X/tmp"
SCRIPTS=$REC/explorations/reviews/disk-caches-2026-12-22/scripts
JARCMP="python3 -I $REC/explorations/coordinator/tools/byte-oracle/jarcmp.py"
# f TREE CACHES args...: TREE's bin/fortress over the caches folder CACHES of X
f () { local t=$1 c=$X/c/$2 ; shift 2 ; FORTRESS_HOME=$t FORTRESS_CACHES=$c JAVA_FLAGS="$FLAGS $MORE" nice -n 19 $TRACE "$t/bin/fortress" "$@" ; }
# library TREE CACHES: the prelude, compiled by TREE in the library order into the empty folder CACHES (kept if it is there)
library () { [ -d "$X/c/$2" ] && return ; mkdir -p "$X/c/$2" ; local u ; for u in ProjectFortress/LibraryBuiltin/AnyType \
     ProjectFortress/LibraryBuiltin/CompilerBuiltin Library/CompilerLibrary Library/CompilerAlgebra Library/CompilerSystem ; do f "$1" "$2" compile "$1/$u.fss" ; done ; }
# batch TREE CACHES LIST: compiles the programs that LIST names, in one JVM, from the current folder
batch () { local t=$1 c=$X/c/$2 cp ; cp=$(FORTRESS_HOME=$t FORTRESS_CACHES=$c "$t/bin/fortress_classpath" | tail -1)
  mkdir -p "$X/batch-$2" ; javac -J-Xmx500m -nowarn -cp "$cp" -d "$X/batch-$2" "$SCRIPTS/BatchCompile.java"
  FORTRESS_HOME=$t FORTRESS_CACHES=$c nice -n 19 java $(grep -v '^#' "$t/bin/fortress_jvm_flags") $FLAGS -Dfile.encoding=UTF-8 \
     -Dfortress.caches=$c -cp "$X/batch-$2:$cp" BatchCompile "$3" ; }
