# Sourced by linker.sh and component-system.sh. T: a built tree, whose own caches folder they write; X: a scratch folder.
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH FORTRESS_CACHES
export FORTRESS_HOME=${T:?} FORTRESS_THREADS=1 ; X=${X:?} ; mkdir -p $X/jtmp
export TMPDIR=$X/jtmp JAVA_FLAGS="-Xmx3g -Xss64m -Djava.io.tmpdir=$X/jtmp"
export PATH=$T/bin:$T/bin/comp:$PATH
BC=$T/default_repository/caches/bytecode_cache ; P=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/programs
f () { echo "\$ fortress $*" ; $T/bin/fortress "$@" 2>&1 | grep -v 'JAVA_OPT\|^\s*at ' | cut -c1-200 | head -${N:-12} ; echo "[exit ${PIPESTATUS[0]}]" ; }
c () { echo "\$ $*"; "$@" 2>&1 | grep -v "JAVA_OPT\|^\s*at " | grep -v '^$' | cut -c1-200 | head -${N:-30}; }
