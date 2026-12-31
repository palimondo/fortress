#!/bin/bash
# plan-versus-table.sh FOLDER [TEST.fss ...]: holds the plan of each class that the code generator writes (ClassPlan)
# against the table of which methods a type has (Members), over the sources of both libraries and the programs named.
#
# For each declaration that a planned type has it asks two questions:
#   DIFFER  the plan says that the type provides the declaration (ClassPlan.provided), and the table that a call can run
#           it (Members.Named.running), and only one of the two is so;
#   WRONG   the declaration that the plan runs in its place is one that the table does not provide.
# It prints how many types and declarations it compared and each such line, and exits 1 if there is one.
#
# It compiles a copy of ClassPlan.java with the questions put in, into FOLDER/classes, which stands before the tree's build
# on the class path, and compiles the libraries from nothing into caches of its own, FOLDER/pre and FOLDER/one. So the tree
# and its caches stay as they are. It needs the tree's build (ant compileAll), and takes about 8 minutes of one processor.
set -eu
OUT=$(mkdir -p "$1" && cd "$1" && pwd) ; shift
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 FORTRESS_HOME=$ROOT FORTRESS_THREADS=1
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
rm -rf "$OUT/classes" "$OUT/src" "$OUT/pre" "$OUT/one" "$OUT/compared.txt" ; mkdir -p "$OUT/classes" "$OUT/src" "$OUT/tmp"
python3 - "$ROOT/ProjectFortress/src/com/sun/fortress/compiler/codegen/ClassPlan.java" "$OUT/src/ClassPlan.java" <<'P'
import sys
s = open(sys.argv[1]).read()
at = "overriddenBy.put(h._2()._1(), h._1()._1());\n"
assert s.count(at) == 1, "the end of ClassPlan's constructor has another form"
open(sys.argv[2], "w").write(s.replace(at, at + '''
        Set<Functional> runs = java.util.Collections.newSetFromMap(new IdentityHashMap<Functional, Boolean>());
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> t : has.inside().running()) runs.add(t._1());
        StringBuilder b = new StringBuilder("TYPE " + type + " declarations " + members.size() + "\\n");
        for (Member m : members) {
            Member p = providedFor(m, at(m));
            if ((p == m) != runs.contains(m.functional))
                b.append("DIFFER " + type + " " + m.functional.name() + " of " + m.owner + ": the plan " + (p == m) + ", for it " + p.owner + "\\n");
            boolean provides = false;
            for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> t :
                     com.sun.fortress.scala_src.useful.Lists.toJavaList(has.inside().named((IdOrOp) p.instance.replaceIn(p.functional.name())).provided()))
                provides |= t._1() == p.functional;
            if (!provides)
                b.append("WRONG " + type + " " + m.functional.name() + " of " + m.owner + " runs that of " + p.owner + "\\n");
        }
        try (java.io.FileOutputStream f = new java.io.FileOutputStream(System.getProperty("plan.versus.table"), true)) { f.write(b.toString().getBytes()); }
        catch (java.io.IOException e) { throw new RuntimeException(e); }
'''))
P
echo written
CP=$(bash "$ROOT/bin/fortress_classpath")
"$JAVA_HOME/bin/javac" -nowarn -d "$OUT/classes" -cp "$CP" "$OUT/src/ClassPlan.java" 2> "$OUT/javac.txt" || { cat "$OUT/javac.txt" ; exit 2 ; }
fortress () {    # fortress <library: pre or one> <arguments>
    local lib=$1 flags ; shift
    flags="$(grep -v '^#' "$ROOT/bin/fortress_jvm_flags") -Xmx4g -Xss64m -Djava.io.tmpdir=$OUT/tmp -Dfile.encoding=UTF-8"
    [ "$lib" = pre ] || export FORTRESS_LIBRARY=one
    FORTRESS_CACHES=$OUT/$lib "$JAVA_HOME/bin/java" $flags -Dfortress.caches="$OUT/$lib" -Dplan.versus.table="$OUT/compared.txt" \
        -cp "$OUT/classes:$CP" com.sun.fortress.Shell "$@" < /dev/null >> "$OUT/$lib.txt" 2>&1 || echo "exit $? of $lib: $*, $OUT/$lib.txt"
    unset FORTRESS_LIBRARY
}
cd "$ROOT/ProjectFortress"
for c in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin ../Library/CompilerLibrary ../Library/CompilerAlgebra ../Library/CompilerSystem ; do
    fortress pre compile $c.fss
done
fortress one junit one_library_tests/OneLibraryComponents.test
for t in "$@" ; do
    case "$t" in *one_library_tests/*) fortress one compile "$t" ;; *) fortress pre compile "$t" ;; esac
done
awk '/^TYPE/ { t++ ; n += $NF } END { print t+0, "types,", n+0, "declarations" }' "$OUT/compared.txt"
! grep -qE '^(DIFFER|WRONG)' "$OUT/compared.txt" || { grep -E '^(DIFFER|WRONG)' "$OUT/compared.txt" | sort | uniq -c ; exit 1 ; }
echo 'no difference'
