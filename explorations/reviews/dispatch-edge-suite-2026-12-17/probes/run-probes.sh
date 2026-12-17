#!/bin/bash
# run-probes.sh <tree> <work-dir> <file.fss>...: runs each probe under walk, then compiled on the compiler's
# prelude, then compiled with FORTRESS_LIBRARY=one, from a copy of its folder in <work-dir>, with <tree>'s
# bin/fortress and caches. Writes <work-dir>/out/<P>.<walk|prelude|one>.txt, each ending "rc=<exit>", and prints
# for each run its last lines that are not blank. Set up the call as the fortress-repo skill says first
# (JAVA_HOME, FORTRESS_HOME=<tree>, FORTRESS_THREADS=1, TMPDIR, JAVA_FLAGS). A probe that imports components
# of its own folder is run from the copy of that whole folder. Probe paths may be relative to the folder the script
# starts in.
T=$1 ; W=$2 ; shift 2
S=$PWD
mkdir -p "$W/out"
for f in "$@" ; do
  cd "$S" || exit 2
  d=$(cd "$(dirname "$f")" && pwd) ; p=$(basename "$f" .fss)
  c="$W/src/$(echo "$d" | md5sum | cut -c1-8)" ; mkdir -p "$c" ; cp -a "$d"/*.fss "$d"/*.fsi "$c"/ 2>/dev/null
  cd "$c" || continue
  o="$W/out/$p"
  { timeout -k 5 300 "$T/bin/fortress" "$p.fss" ; echo "rc=$?" ; } > "$o.walk.txt" 2>&1
  { timeout -k 5 300 "$T/bin/fortress" compile "$p.fss" ; r=$? ; echo "compile rc=$r"
    [ $r -eq 0 ] && { timeout -k 5 120 "$T/bin/fortress" run "$p" ; echo "rc=$?" ; } ; } > "$o.prelude.txt" 2>&1
  { export FORTRESS_LIBRARY=one ; timeout -k 5 300 "$T/bin/fortress" compile "$p.fss" ; r=$? ; echo "compile rc=$r"
    [ $r -eq 0 ] && { timeout -k 5 120 "$T/bin/fortress" run "$p" ; echo "rc=$?" ; } ; unset FORTRESS_LIBRARY ; } > "$o.one.txt" 2>&1
  for m in walk prelude one ; do
    echo "== $p $m" ; grep -v '^\s*$' "$o.$m.txt" | grep -v '^\s*at \|^Context:\|^Hint:\|^\s*\.\.\.' | tail -6 | cut -c1-300
  done
done
