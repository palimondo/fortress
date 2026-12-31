"""shadow-uid.py <nodes_util/UIDObject.java> <out folder>: the base class of the syntax tree's nodes, with one thing
added: each node knows the place in the compiler that made it (UIDObject.writer). A visitor that copies a node because a
part of it changed is not the node's writer, so a copy takes the writer of the last node of its class and span."""
import os
import sys

source, out = sys.argv[1:3]
text = open(source, encoding="utf-8").read()

CONSTRUCTOR = "        uid = next();\n"
assert text.count(CONSTRUCTOR) == 1, "UIDObject's constructor is not the one that this script knows"
text = text.replace(CONSTRUCTOR, CONSTRUCTOR + "        if (OF.stream().anyMatch(c -> c.isInstance(this))) made();\n")

ADDED = '''
    /** The nodes whose writer is asked for: a type and a name are written far too often to look at the stack for each. */
    private static final java.util.List<Class<?>> OF = java.util.List.of(
        com.sun.fortress.nodes.Expr.class, com.sun.fortress.nodes.Binding.class, com.sun.fortress.nodes.Decl.class,
        com.sun.fortress.nodes.TypecaseClause.class, com.sun.fortress.nodes.CatchClause.class);

    private transient String writer = "?";
    private static UIDObject pending = null;
    private static java.util.Map<java.util.List<Object>, String> writers = new java.util.HashMap<>();

    /** One place, by its class, in whose span nodes are compared. */
    private static final class Same {
        final Object o;
        Same(Object o) { this.o = o; }
        public int hashCode() { return System.identityHashCode(o); }
        public boolean equals(Object x) { return x instanceof Same && ((Same) x).o == o; }
    }

    private static void settle() {
        UIDObject p = pending;
        pending = null;
        if (!(p instanceof AbstractNode)) return;
        com.sun.fortress.nodes.ASTNodeInfo info = ((AbstractNode) p).getInfo();
        if (info == null) return;
        java.util.List<Object> key = java.util.List.of(p.getClass(), new Same(info.getSpan()));
        if (p.writer == null) p.writer = writers.getOrDefault(key, "a copy");
        else writers.put(key, p.writer);
    }

    private void made() {
        synchronized (lock) {
            settle();
            writer = StackWalker.getInstance().walk(frames -> {
                java.util.Iterator<StackWalker.StackFrame> i = frames.iterator();
                while (i.hasNext()) {
                    StackWalker.StackFrame f = i.next();
                    String c = f.getClassName();
                    if (c.startsWith("com.sun.fortress.nodes.NodeUpdateVisitor") || c.startsWith("com.sun.fortress.scala_src.nodes.Walker")) return null;
                    if (!c.startsWith("com.sun.fortress.") || c.startsWith("com.sun.fortress.nodes.") || c.startsWith("com.sun.fortress.scala_src.nodes.") ||
                        c.startsWith("com.sun.fortress.nodes_util.") || c.startsWith("com.sun.fortress.scala_src.useful.SExprUtil") ||
                        c.startsWith("com.sun.fortress.scala_src.useful.SNodeUtil")) continue;
                    String m = f.getMethodName();
                    if (m.startsWith("$anonfun$")) m = m.substring(9).replaceAll("\\\\$.*", "");
                    return c.substring(c.lastIndexOf('.') + 1).replaceAll("\\\\$.*", "") + "." + m + ":" + f.getLineNumber();
                }
                return "?";
            });
            pending = this;
        }
    }

    /** The class, the method and the line that made the node. */
    public static String writer(UIDObject node) {
        synchronized (lock) {
            settle();
            return node.writer;
        }
    }

    public static void forgetWriters() {
        synchronized (lock) {
            pending = null;
            writers.clear();
        }
    }
}
'''
text = text.rstrip()
assert text.endswith("}")
text = text[:-1] + ADDED

target = os.path.join(out, "com/sun/fortress/nodes_util")
os.makedirs(target, exist_ok=True)
open(os.path.join(target, "UIDObject.java"), "w", encoding="utf-8").write(text)
