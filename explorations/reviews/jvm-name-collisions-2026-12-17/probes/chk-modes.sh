#!/bin/bash
# chk-modes.sh <worktree> <probe-name> [run]
# Compiles probes/<probe-name>.fss of the checker reviewer under the default identity hashes, -XX:hashCode=0 and
# -XX:hashCode=3, each in a JVM of its own with a fresh copy of <worktree>'s default_repository/caches in
# <worktree>/tmp; runs each compile's program if asked; compares the jars entry by entry (names and bytes).
W=$1; P=$2
cd "$W" && mkdir -p tmp
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$W FORTRESS_THREADS=1 TMPDIR=$W/tmp
unset JAVA_TOOL_OPTIONS
cd "$W/explorations/reviews/jvm-name-collisions-2026-12-17/probes"
for mode in def h0 h3; do
  case $mode in def) HF="";; h0) HF="-XX:+UnlockExperimentalVMOptions -XX:hashCode=0";; h3) HF="-XX:+UnlockExperimentalVMOptions -XX:hashCode=3";; esac
  C=$W/tmp/m-$P-$mode; rm -rf "$C"; cp -a "$W/default_repository/caches" "$C"
  export FORTRESS_CACHES=$C
  JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp -Dfortress.caches=$C $HF" nice -n 19 "$W/bin/fortress" compile $P.fss > "$C.compile.txt" 2>&1
  echo "$mode compile exit $? $(grep -v _JAVA_OPTIONS "$C.compile.txt" | head -3 | tr '\n' ' ')"
  [ "$3" = run ] && echo "$mode run: $(nice -n 19 "$W/bin/fortress" run $P 2>&1 | grep -v _JAVA_OPTIONS | grep -v '^\s*at ' | head -3 | tr '\n' ' ')"
done
for mode in h0 h3; do
  python3 -I - "$W/tmp/m-$P-def/bytecode_cache/$P.jar" "$W/tmp/m-$P-$mode/bytecode_cache/$P.jar" <<'PY'
import sys, zipfile
def load(p):
    z = zipfile.ZipFile(p); return {n: z.read(n) for n in z.namelist()}
a, b = load(sys.argv[1]), load(sys.argv[2])
diff = [n for n in a if n in b and a[n] != b[n]]
print("%s: entries %d/%d, classes %d, %d differ, %d in one only" % (sys.argv[1].split('/')[-1], len(a), len(b),
      len([n for n in a if n.endswith('.class')]), len(diff), len(set(a) ^ set(b))))
for n in diff[:5]: print("   differs:", n)
PY
done
