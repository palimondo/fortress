import java.io.*; import java.lang.reflect.*; import java.nio.file.*; import java.util.*;
/**
 * Sweep &lt;small.fss&gt; &lt;list&gt;: what the compiler's loaded classes keep in their static fields, and in the fields of
 * Scala's objects, after the small program's compile, and after the list's programs and the small one again, all in one JVM.
 * CHANGED lines are fields that a neighbour changed, NEW ones those of classes that the first compile did not load. A LEVEL
 * line says that a compile left Formula.stackLevel raised. The command that ran it is in REPORT.md, "The sweep".
 */
public class Sweep {
    static PrintStream log = System.out;
    static String show(Object o) {
        if (o == null) return "null";
        if (o instanceof Collection) return o.getClass().getSimpleName() + " of " + ((Collection<?>) o).size();
        if (o instanceof Map) return o.getClass().getSimpleName() + " of " + ((Map<?,?>) o).size();
        if (o instanceof scala.collection.Iterable) return o.getClass().getSimpleName() + " of " + ((scala.collection.Iterable<?>) o).size();
        if (o.getClass().isArray()) return o.getClass().getSimpleName() + " of " + Array.getLength(o) + " " + (o instanceof int[] ? Arrays.toString((int[]) o) : "");
        if (o instanceof Number || o instanceof Boolean || o instanceof String || o instanceof Character || o instanceof Enum) return String.valueOf(o);
        return o.getClass().getName() + "@" + Integer.toHexString(System.identityHashCode(o));
    }
    static void fields(Class<?> c, Object on, Map<String, String> to) {
        for (Field f : c.getDeclaredFields()) try {
            boolean st = Modifier.isStatic(f.getModifiers());
            if (on == null && !st) continue;
            f.setAccessible(true);
            Object v = f.get(st ? null : on);
            to.put(c.getName() + "." + f.getName(), show(v));
            if (v != null && v.getClass().getName().startsWith("com.sun.fortress") && !(v instanceof Enum) && !v.getClass().getName().contains(".nodes."))
                for (Class<?> k = v.getClass(); k != null && k.getName().startsWith("com.sun.fortress"); k = k.getSuperclass())
                    for (Field g : k.getDeclaredFields()) if (!Modifier.isStatic(g.getModifiers())) { g.setAccessible(true); to.put(c.getName() + "." + f.getName() + "." + g.getName(), show(g.get(v))); }
        } catch (Throwable t) { to.put(c.getName() + "." + f.getName(), "unread " + t); }
    }
    static Map<String, String> snap(List<String> names) throws Exception {
        Method found = ClassLoader.class.getDeclaredMethod("findLoadedClass", String.class);
        found.setAccessible(true);
        Map<String, String> m = new TreeMap<>();
        for (String n : names) {
            Class<?> c = (Class<?>) found.invoke(Sweep.class.getClassLoader(), n);
            if (c == null) continue;
            fields(c, null, m);
            if (n.endsWith("$")) try { Field mod = c.getDeclaredField("MODULE$"); Object o = mod.get(null); if (o != null) fields(c, o, m); } catch (NoSuchFieldException e) { }
        }
        return m;
    }
    static int compile(String cmd, String f) {
        PrintStream o = System.out, e = System.err; ByteArrayOutputStream b = new ByteArrayOutputStream(); PrintStream p = new PrintStream(b, true);
        System.setOut(p); System.setErr(p);
        int rc;
        try { rc = com.sun.fortress.Shell.subMain(new String[] { cmd, f }); } catch (Throwable t) { rc = 99; } finally { System.setOut(o); System.setErr(e); }
        said = b.toString();
        return rc;
    }
    static String said;
    static int level() throws Exception {
        for (Class<?> c : new Class<?>[] { Class.forName("com.sun.fortress.scala_src.typechecker.Formula$") }) { Field f = c.getDeclaredField("stackLevel"); f.setAccessible(true); return f.getInt(Modifier.isStatic(f.getModifiers()) ? null : c.getField("MODULE$").get(null)); }
        return -1;
    }
    public static void main(String[] a) throws Throwable {
        List<String> names = new ArrayList<>();
        Path b = Paths.get(System.getenv("FORTRESS_HOME"), "ProjectFortress/build");
        try (var s = Files.walk(b.resolve("com/sun/fortress"))) { s.filter(p -> p.toString().endsWith(".class")).forEach(p -> names.add(b.relativize(p).toString().replace(".class", "").replace('/', '.'))); }
        String small = a[0];
        compile("compile", small); compile("compile", small);
        Map<String, String> before = snap(names);
        int n = 0, last = 0; long t0 = System.currentTimeMillis();
        for (String f : Files.readAllLines(Paths.get(a[1]))) {
            if (System.currentTimeMillis() - t0 > 540000) { log.println("stopped by the clock after " + n); break; }
            int rc = compile("compile", f); n++;
            int l = level();
            if (l != last) { log.println("LEVEL " + last + " -> " + l + " by " + f + " rc " + rc + ": " + said.replaceAll("\\s+", " ").substring(0, Math.min(300, said.replaceAll("\\s+", " ").length()))); last = l; }
        }
        compile("compile", small);
        Map<String, String> after = snap(names);
        log.println(n + " programs, " + before.size() + " fields before, " + after.size() + " after");
        for (var e : after.entrySet()) { String was = before.get(e.getKey()); if (was != null && !was.equals(e.getValue())) log.println("CHANGED " + e.getKey() + ": " + was + " -> " + e.getValue()); }
        for (var e : after.entrySet()) if (!before.containsKey(e.getKey()) && !e.getValue().equals("null") && !e.getValue().contains("@")) log.println("NEW " + e.getKey() + ": " + e.getValue());
        System.exit(0);
    }
}
