# Sourced by the probe's scripts.
#   PROTO  a tree with patches/ applied and built (ant compileAll)      BASE  a built tree without them
#   X      the scratch folder: every cache and every jar that the scripts write lies under it
: "${PROTO:?a built tree with the patches}" "${BASE:=/home/user/fortress}" "${X:=$PROTO/tmp/facts}"
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd) ; REC=$(cd "$HERE/../../../.." && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH
mkdir -p "$X/c" "$X/tmp" ; export TMPDIR=$X/tmp
FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$X/tmp"
JARCMP="python3 -I $REC/explorations/coordinator/tools/byte-oracle/jarcmp.py"
# f TREE CACHES args...: TREE's bin/fortress over the caches folder CACHES of X
f () { local t=$1 c=$X/c/$2 ; shift 2 ; FORTRESS_HOME=$t FORTRESS_CACHES=$c JAVA_FLAGS="$FLAGS $MORE" nice -n 19 "$t/bin/fortress" "$@" ; }
# batch TREE CACHES LIST: compiles the programs that LIST names, in one JVM, from the current folder
batch () { local t=$1 c=$X/c/$2 ; local cp ; cp=$(FORTRESS_HOME=$t FORTRESS_CACHES=$c "$t/bin/fortress_classpath" | tail -1)
  mkdir -p "$X/batch-$2" ; javac -nowarn -cp "$cp" -d "$X/batch-$2" "$REC/explorations/reviews/disk-caches-2026-12-22/scripts/BatchCompile.java"
  FORTRESS_HOME=$t FORTRESS_CACHES=$c nice -n 19 java $(grep -v '^#' "$t/bin/fortress_jvm_flags") $FLAGS -Dfile.encoding=UTF-8 \
     -Dfortress.caches=$c -cp "$X/batch-$2:$cp" BatchCompile "$3" ; }
# library TREE CACHES: the prelude's apis and jars, compiled by TREE into the empty folder CACHES (kept if it is there)
library () { [ -d "$X/c/$2" ] && return ; mkdir -p "$X/c/$2" ; for u in ProjectFortress/LibraryBuiltin/AnyType ProjectFortress/LibraryBuiltin/CompilerBuiltin \
     Library/CompilerLibrary Library/CompilerAlgebra Library/CompilerSystem ; do f "$1" "$2" compile "$1/$u.fss" ; done ; }
