# Sourced by the probe's scripts. Runs the base build with private caches folders; writes nothing into it.
#   BASE  the base build            W  the tree that this script is in         X  the scratch folder, under tmp/
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH
BASE=${BASE:-/home/user/fortress-base42d}
W=${W:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)}
X=$W/tmp/x ; P=$W/explorations/reviews/disk-caches-2026-12-22/programs
mkdir -p "$X/c" "$X/jtmp"
export TMPDIR=$X/jtmp
FLAGS="-Xmx3g -Xss64m -Djava.io.tmpdir=$X/jtmp"
# fresh NAME [FROM]: the private caches folder NAME, a copy of the base build's caches or of FROM
fresh () { rm -rf "$X/c/$1" ; cp -a "${2:-$BASE/default_repository/caches}" "$X/c/$1" ; }
# f CACHES args...: bin/fortress of the base build over the caches folder CACHES
f () { local c=$X/c/$1 ; shift
       FORTRESS_HOME=$BASE FORTRESS_CACHES=$c JAVA_FLAGS="$FLAGS $MORE" nice -n 19 "$BASE/bin/fortress" "$@" 2>&1 \
         | grep -v '^\s*at ' ; echo "[exit ${PIPESTATUS[0]}]" ; }
# The folder "warm", from which most scripts start: the base build's caches and the api Executable's entry, which each
# program needs and the base build lacks. With it, a compile parses no file of the base build's own folders.
if [ ! -d "$X/c/warm" ] ; then
  fresh warm ; mkdir -p "$X/mk" ; cp "$P/twin/a/Twin.fss" "$X/mk/" ; ( cd "$X/mk" && f warm compile Twin.fss > /dev/null )
  find "$X/c/warm" -name '*Twin*' -delete ; rm -rf "$X/mk"
fi
