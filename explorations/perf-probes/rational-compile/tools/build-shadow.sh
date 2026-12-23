#!/bin/bash
# build-shadow.sh <tree> <out-classes> marks|nodes|counters
#
# nodes: marks, and the generated Walker with a count of the nodes it takes, for a commit whose checker the
# counters no longer fit.
# marks: the two Java classes of marks.py, which print the time of each phase and checker stage.
# counters: those, and the checker's Scala with the counters of checker-library-growth's instrument.py and of
# this folder's counters.py, with clg.Probe. The first is for a profile, the second for counts alone.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
source "$HERE/setup.sh" "$1" ; OUT=$2 KIND=$3 GROWTH=$HERE/../../checker-library-growth/tools
CP=$("$TREE/bin/fortress_classpath" | tail -1)
rm -rf "$OUT" "$OUT.src" ; mkdir -p "$OUT"
python3 -I "$HERE/marks.py" "$TREE" "$OUT.src/java" $([ "$KIND" = nodes ] && echo --old)
if [ "$KIND" = nodes ] ; then
    A=scala_src/nodes/FortressAst.scala ; mkdir -p "$OUT.src/scala"
    sed 's|^   def walk(node:Any):Any = walkCases0(node)|   def walk(node:Any):Any = { _root_.clg.Probe.nodes += 1 ; walkCases0(node) }|' \
        "$TREE/ProjectFortress/src/com/sun/fortress/$A" > "$OUT.src/scala/FortressAst.scala"
    grep -q clg.Probe "$OUT.src/scala/FortressAst.scala"
    javac -nowarn -d "$OUT" "$GROWTH/probe-src/clg/Probe.java"
    one_jvm java -Xmx3g -Xss64m -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$OUT:$CP" -d "$OUT" -encoding UTF-8 "$OUT.src/scala/FortressAst.scala"
fi
if [ "$KIND" = counters ] ; then
    python3 -I "$GROWTH/instrument.py" "$TREE" "$OUT.src/scala"
    python3 -I "$HERE/counters.py" "$TREE" "$OUT.src/scala"
    # Probe with a second key: the called name whose resolution is open, beside the cause
    mkdir -p "$OUT.src/probe/clg"
    sed -e 's|C from = cur; cur = cause(s); cur.calls++;|C from = cur; cur = cause(tag == null ? s : s + " @ " + tag); cur.calls++;|' \
        -e 's|^    public static void add(String s, long n) {|    static String tag;\n    public static <T> T tagged(String t, Supplier<T> body) {\n        charge(); C from = cur; String was = tag; tag = t; cur = cause("(rest) @ " + t); cur.calls++;\n        try { return body.get(); } finally { charge(); cur = from; tag = was; }\n    }\n    static final HashMap<Object, Object> answers = new HashMap<>();\n    public static void answer(String s, Object question, Object answer) {\n        Object was = answers.putIfAbsent(question, answer);\n        add(s + (was == null ? ", asked first" : was.equals(answer) ? ", asked again, the same answer" : ", asked again, ANOTHER answer"), 1);\n    }\n&|' \
        "$GROWTH/probe-src/clg/Probe.java" > "$OUT.src/probe/clg/Probe.java"
    grep -q 's + " @ " + tag' "$OUT.src/probe/clg/Probe.java" && grep -q 'T tagged' "$OUT.src/probe/clg/Probe.java"
    javac -nowarn -d "$OUT" "$OUT.src/probe/clg/Probe.java"
    one_jvm java -Xmx3g -Xss64m -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$OUT:$CP" -d "$OUT" -encoding UTF-8 $(find "$OUT.src/scala" -name '*.scala')
fi
one_jvm javac -nowarn -cp "$OUT:$CP" -d "$OUT" $(find "$OUT.src/java" -name '*.java')
