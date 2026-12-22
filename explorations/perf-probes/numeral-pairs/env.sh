# Sourced by the scripts here: JDK 25, one thread, the base build and old-fortress.sh (which never writes into the build).
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_THREADS=1 JAVA_FLAGS="${JAVA_FLAGS:--Xmx1500m -Xss64m}" ; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
BASE=${BASE:-/home/user/fortress-base42d}
OF=${OF:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../../coordinator/tools/old-fortress.sh}
one()  { FORTRESS_LIBRARY=one timeout 230 nice -n 19 "$OF" "$BASE" "$OUT/caches-one" "$@" ; }  # against the one library
pre()  { env -u FORTRESS_LIBRARY timeout 230 nice -n 19 "$OF" "$BASE" "$OUT/caches" "$@" ; }    # walk, or against the prelude
