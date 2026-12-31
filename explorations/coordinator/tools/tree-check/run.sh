#!/bin/bash
# run.sh <out-folder> <scratch> [prelude|one]... [P.fss]...: counts what the tree check (compiler/TreeCheck.java) answers of the
# trees of every program that the compiled path is tested on, without stopping a compile. Run it in a built tree.
#
# The programs, each compiled once in one JVM for each library, with caches that start empty, so that each library's own
# components are checked too:
#   prelude  the prelude's five components, and the programs that a .test file of prelude_tests names
#   one      the one library's fourteen components, the three model programs with their quick checks, laid out as
#            mg-compiled.sh lays them out, and the programs that a .test file of compiler_tests, parser_tests,
#            library_tests, other_compiler_tests and one_library_tests names
# To each come the programs of the interpreter's suite that the gate compiles against that library
# (explorations/compile-ladder/gate/suite-compiled.tsv).
# With files named, the library's components and those files alone, against the library named, or the prelude.
# A program that the compiler refuses has no tree to look at: its refusal is in the log, and most are what their tests expect.
#
# Writes into <out-folder>, for each library L: L.tsv, one line for each stage, rule, kind and writer (TreeCount.java's
# header gives the columns), and L.log, the end of each compile. table.py makes the report's tables from L.tsv.
# The writer of a node is the place in the compiler that made it: shadow-uid.py adds it to a copy of UIDObject, which
# comes before the tree's on the class path.
# On a machine that three others share, about a quarter of an hour for the one library's programs, measured
# while those of compiler_tests/ still counted to the prelude.
set -u
SELF=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$SELF/../../../.." && pwd)
[ $# -ge 2 ] || { echo "usage: run.sh <out-folder> <scratch> [prelude|one]... [P.fss]..." >&2; exit 2; }
mkdir -p "$1" "$2" || exit 2
OUT=$(cd "$1" && pwd) W=$(cd "$2" && pwd); shift 2
LIBRARIES=() FILES=()
for a in "$@"; do case $a in *.fss) FILES+=("$(realpath "$a")") || exit 2 ;; *) LIBRARIES+=("$a") ;; esac; done
[ ${#LIBRARIES[@]} -gt 0 ] || { [ ${#FILES[@]} -gt 0 ] && LIBRARIES=(prelude) || LIBRARIES=(prelude one); }
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_HOME=$ROOT FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES FORTRESS_LIBRARY FORTRESS_SOURCE_PATH JAVA_FLAGS
P=$ROOT/ProjectFortress

programs () {   # programs <test folder>...: the sources that the folders' .test files name
  python3 -I - "$@" <<'PY'
import glob, os, re, sys
seen = set()
for d in sys.argv[1:]:
    for t in sorted(glob.glob(d + "/*.test")):
        text = re.sub(r"\\\n", " ", open(t, encoding="utf-8").read())
        for line in re.findall(r"(?m)^tests=(.*)$", text):
            for name in line.split():
                f = os.path.normpath(os.path.join(d, name if name.endswith(".fss") else name + ".fss"))
                if f not in seen and os.path.exists(f):
                    seen.add(f)
                    print(f)
PY
}
suite () {   # suite <library>: the programs of the interpreter's suite that pass against it on the compiled path
  awk -F'\t' -v L="$1" -v P="$P" '!/^#/ && $2 == L { print P "/" $1 }' "$ROOT/explorations/compile-ladder/gate/suite-compiled.tsv"
}
models () {
  local E=$ROOT/explorations M=$W/models
  rm -rf "$M"; mkdir -p "$M/c4/w/src" "$M/apl/x/mg" "$M/c5/w/src"
  ln -s "$E/apl" "$M/c4/apl"; ln -s "$E/run-c" "$M/c4/run-c"
  ln -s "$E/apl/reference" "$M/apl/x/reference"; ln -s "$E/run-c" "$M/apl/run-c"
  ln -s "$E/apl" "$M/c5/apl"; ln -s "$E/run-c" "$M/c5/run-c"
  cp "$E"/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$E/run-c4/src/MicroGptFlatQuick.fss" "$M/c4/w/src/"
  cp "$E"/apl/mg/*.fsi "$E"/apl/mg/*.fss "$M/apl/x/mg/"
  cp "$E"/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$E"/run-c5/src/AdamC4.fs[si] "$M/c5/w/src/"
  cp "$E"/run-c5/fable/lib/*.fs[si] "$E"/run-c5/fable/src/*.fs[si] "$E"/run-c5/fable/check/*.fss "$M/c5/w/src/"
  ls "$M"/c4/w/src/*.fss "$M"/apl/x/mg/*.fss "$M"/c5/w/src/*.fss
}

for L in "${LIBRARIES[@]}"; do
  case $L in
    prelude) unset FORTRESS_LIBRARY
         { for c in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin ../Library/CompilerLibrary ../Library/CompilerAlgebra ../Library/CompilerSystem; do realpath "$P/$c.fss"; done
           [ ${#FILES[@]} -gt 0 ] && printf '%s\n' "${FILES[@]}" ||
             { programs "$P/prelude_tests"; suite "$L"; }; } > "$W/$L.list" ;;
    one) export FORTRESS_LIBRARY=one
         { programs "$P/one_library_tests" | grep -xF -f <(sed -n 's/^tests=//p' "$P/one_library_tests/OneLibraryComponents.test" | tr ' ' '\n' | sed "s#^#$P/one_library_tests/#; s#\$#.fss#" | xargs realpath -m)
           [ ${#FILES[@]} -gt 0 ] && printf '%s\n' "${FILES[@]}" ||
             { models; programs "$P"/{compiler,parser,library,other_compiler,one_library}_tests; suite "$L"; }; } | awk '!seen[$0]++' > "$W/$L.list" ;;
    *) echo "run.sh: no library $L" >&2; exit 2 ;;
  esac
  CP=$("$ROOT/bin/fortress_classpath" | tail -1)
  rm -rf "$W/classes" "$W/caches" "$W/jtmp"; mkdir -p "$W/classes" "$W/caches" "$W/jtmp"
  python3 -I "$SELF/shadow-uid.py" "$P/src/com/sun/fortress/nodes_util/UIDObject.java" "$W/src" &&
    javac -nowarn -cp "$CP" -d "$W/classes" "$SELF/TreeCount.java" "$W/src/com/sun/fortress/nodes_util/UIDObject.java" 2> "$W/javac.txt" || { cat "$W/javac.txt" >&2; exit 1; }
  ( cd "$P" && java $(grep -v '^#' "$ROOT/bin/fortress_jvm_flags") -Xmx4g -Xss64m -Djava.io.tmpdir="$W/jtmp" -Dfortress.caches="$W/caches" \
      -cp "$W/classes:$CP" TreeCount "$W/$L.list" "$OUT/$L.tsv" "$OUT/$L.log" ) 2> "$W/$L.err" | sed "s/^/$L: /" || exit 1
done
rm -rf "$W/caches" "$W/jtmp" "$W/models"
