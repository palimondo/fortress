import com.sun.fortress.Shell;
import com.sun.fortress.compiler.phases.PhaseOrder;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.*;
import com.sun.fortress.repository.*;
import java.io.*;
import java.lang.reflect.*;
import java.nio.file.*;
import java.util.*;

/**
 * RoundTrip LIST: takes each unit that the file LIST names through the compile command's phases, writes the tree
 * that the phases left as a cache entry is written, reads it back, and compares the two trees field by field, every
 * field of every class of the tree, by reflection, but a node's random number, uid, and a kept hash. Prints each kind of field that differs, with its count.
 */
public class RoundTrip {
    static Map<String, Integer> lost = new TreeMap<>();
    static Map<String, String> example = new HashMap<>();
    static long nodes = 0;
    static void differ(String where, Object a, Object b, String unit) {
        lost.merge(where, 1, Integer::sum);
        example.putIfAbsent(where, unit + ": " + brief(a) + " -> " + brief(b));
    }
    static String brief(Object o) { String s = String.valueOf(o); return s.length() > 90 ? s.substring(0, 90) + "..." : s; }
    static Map<Class<?>, List<Field>> fields = new HashMap<>();
    static List<Field> fieldsOf(Class<?> c) {
        return fields.computeIfAbsent(c, k -> {
            List<Field> l = new ArrayList<>();
            for (Class<?> x = k; x != null && x != Object.class; x = x.getSuperclass())
                for (Field f : x.getDeclaredFields())
                    if (!Modifier.isStatic(f.getModifiers())) { f.setAccessible(true); l.add(f); }
            return l;
        });
    }
    static boolean ours(Class<?> c) { return c.getName().startsWith("com.sun.fortress.nodes.") || c.getName().startsWith("com.sun.fortress.nodes_util."); }
    static void compare(String where, Object a, Object b, String unit) throws Exception {
        if (a == b) return;
        if (a == null || b == null) { differ(where, a, b, unit); return; }
        if (a instanceof List && b instanceof List) {
            List<?> x = (List<?>) a, y = (List<?>) b;
            if (x.size() != y.size()) { differ(where + " (length)", x.size(), y.size(), unit); return; }
            Iterator<?> j = y.iterator();
            for (Object o : x) compare(where, o, j.next(), unit);
            return;
        }
        if (a instanceof edu.rice.cs.plt.tuple.Option && b instanceof edu.rice.cs.plt.tuple.Option) {
            edu.rice.cs.plt.tuple.Option<?> x = (edu.rice.cs.plt.tuple.Option<?>) a, y = (edu.rice.cs.plt.tuple.Option<?>) b;
            if (x.isSome() != y.isSome()) { differ(where + " (present)", x.isSome(), y.isSome(), unit); return; }
            if (x.isSome()) compare(where, x.unwrap(), y.unwrap(), unit);
            return;
        }
        if (a instanceof Span && b instanceof Span) {
            if (!a.toString().equals(b.toString())) differ(where + " (span)", a, b, unit);
            return;
        }
        if (a.getClass() != b.getClass()) { differ(where + " (class " + a.getClass().getSimpleName() + " -> " + b.getClass().getSimpleName() + ")", a, b, unit); return; }
        if (ours(a.getClass()) && !a.getClass().isEnum()) {
            nodes++;
            for (Field f : fieldsOf(a.getClass()))
                if (!f.getName().equals("uid") && !f.getName().toLowerCase().contains("hash"))
                    compare(a.getClass().getSimpleName() + "." + f.getName(), f.get(a), f.get(b), unit);
            return;
        }
        if (!a.equals(b)) differ(where, a, b, unit);
    }
    public static void main(String[] a) throws Throwable {
        Shell.useCompilerLibraries(); Shell.setTypeChecking(true); Shell.setPhaseOrder(PhaseOrder.compilerPhaseOrder);
        int n = 0, refused = 0;
        Set<String> done = new HashSet<>();
        for (String p : Files.readAllLines(Paths.get(a[0]))) {
            CompilationUnit cu;
            GraphRepository r;
            try {
                APIName name = NodeUtil.apiName(p);
                r = Shell.specificRepository(Shell.sourcePath(p, name));
                cu = p.endsWith(".fsi") ? r.getApi(name).ast() : r.getComponent(name).ast();
            } catch (Throwable t) { refused++; continue; }
            List<CompilationUnit> units = new ArrayList<>();
            units.add(cu);
            for (Map.Entry<APIName, com.sun.fortress.compiler.index.ApiIndex> e : r.apis().entrySet())
                units.add(e.getValue().ast());
            for (CompilationUnit u : units) {
                String key = u.getClass().getSimpleName() + " " + u.getName().getText();
                if (!done.add(key)) continue;
                ByteArrayOutputStream o = new ByteArrayOutputStream();
                ASTIO.writeJavaAst(u, key, o);
                CompilationUnit back;
                try { back = ASTIO.readJavaAst(key, new ByteArrayInputStream(o.toByteArray())).unwrap(); }
                catch (Throwable t) { System.out.println("CANNOT READ BACK " + key + ": " + t); continue; }
                compare(key.split(" ")[0], u, back, key); n++;
            }
        }
        System.out.println("units compared " + n + ", refused by the compile " + refused + ", nodes " + nodes + ", kinds of field that differ " + lost.size());
        for (Map.Entry<String, Integer> e : lost.entrySet())
            System.out.println("  " + e.getValue() + "  " + e.getKey() + "   e.g. " + example.get(e.getKey()));
    }
}
