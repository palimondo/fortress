import java.io.*;
import java.lang.reflect.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import java.util.stream.*;

/** OneJvm <list> <claims> <caches> <clean caches> <out>: compiles the programs of the list, "corpus TAB file" a line,
 *  one after another in this JVM, as "fortress compile" compiles each (Shell.subMain). A program is claimed by making a
 *  numbered folder, so several such JVMs share one list. After each program the files that it added to the caches go to
 *  <out>/files/<program>/, and one that it changed is put back from the clean copy, so the folder is as it was. Writes
 *  <out>/raw/<corpus>/<file>.compile and a line to <out>/results-<pid>.tsv. Properties: onejvm.limit, the seconds a
 *  program may take, after which the JVM ends (a JVM cannot stop one of its threads); onejvm.clear=true, drop from the
 *  compiler's memory, after each program, every component and every api but those that any program's compile loads; onejvm.probe=<file>,
 *  write what of the static state changed after each program; onejvm.link=true, "link" in place of "compile". */
public class OneJvm {
    static volatile String current; static volatile long since;
    static Path caches, clean, out; static PrintStream log;

    static Map<String, long[]> scan(Path d) throws IOException {
        Map<String, long[]> m = new TreeMap<>();
        Files.walkFileTree(d, new SimpleFileVisitor<Path>() {
            public FileVisitResult visitFile(Path f, BasicFileAttributes a) {
                m.put(d.relativize(f).toString(), new long[]{a.lastModifiedTime().toMillis(), a.size()});
                return FileVisitResult.CONTINUE; } });
        return m;
    }

    public static void main(String[] a) throws Exception {
        List<String> list = Files.readAllLines(Paths.get(a[0]));
        Path claims = Paths.get(a[1]); caches = Paths.get(a[2]); clean = Paths.get(a[3]); out = Paths.get(a[4]);
        long limit = Long.getLong("onejvm.limit", 120) * 1000;
        String command = Boolean.getBoolean("onejvm.link") ? "link" : "compile";
        boolean clear = Boolean.getBoolean("onejvm.clear"); String probe = System.getProperty("onejvm.probe");
        PrintStream so = System.out, se = System.err;
        log = new PrintStream(new FileOutputStream(out.resolve("results-" + ProcessHandle.current().pid() + ".tsv").toFile(), true), true, "UTF-8");
        Map<String, long[]> before = scan(caches);
        Thread w = new Thread(() -> { while (true) { try { Thread.sleep(200); } catch (InterruptedException e) { return; }
            String c = current; long s = since;
            if (c != null && System.currentTimeMillis() - s > limit) { row(c, 124, System.currentTimeMillis() - s); Runtime.getRuntime().halt(124); } } });
        w.setDaemon(true); w.start();
        Set<String> roots = new HashSet<>();   // the apis that every program's repository loads
        if (clear) {
            com.sun.fortress.Shell.useCompilerLibraries();
            for (Object n : com.sun.fortress.Shell.specificRepository(com.sun.fortress.repository.ProjectProperties.SOURCE_PATH).apis().keySet()) roots.add(n.toString());
            log.println("#roots\t" + new TreeSet<>(roots));
        }
        PrintStream pr = probe == null ? null : new PrintStream(new FileOutputStream(probe), true, "UTF-8");
        Map<String, String> state = null;
        for (int i = 0; i < list.size(); i++) {
            try { Files.createDirectory(claims.resolve("" + (i + 1))); } catch (FileAlreadyExistsException e) { continue; }
            String[] f = list.get(i).split("\t"); String p = f[0] + "/" + f[1];
            Path raw = out.resolve("raw").resolve(p + ".compile"); Files.createDirectories(raw.getParent());
            PrintStream to = new PrintStream(new FileOutputStream(raw.toFile()), true);
            Files.writeString(claims.resolve((i + 1) + "/pid"), "" + ProcessHandle.current().pid());
            since = System.currentTimeMillis(); current = p; long n0 = System.nanoTime(); int rc;
            System.setOut(to); System.setErr(to);
            try { rc = com.sun.fortress.Shell.subMain(new String[]{command, p}) & 255; }
            catch (Throwable t) { to.print("Exception in thread \"main\" "); t.printStackTrace(to); rc = 1; }
            finally { System.setOut(so); System.setErr(se); to.close(); }
            long ms = (System.nanoTime() - n0) / 1000000; current = null;
            row(p, rc, ms);
            Path keep = out.resolve("files").resolve(f[1]);
            for (Map.Entry<String, long[]> e : scan(caches).entrySet()) {
                String r = e.getKey(); long[] was = before.get(r);
                if (was != null && Arrays.equals(was, e.getValue())) continue;
                Path from = caches.resolve(r), k = keep.resolve((was == null ? "added/" : "changed/") + r);
                Files.createDirectories(k.getParent());
                Files.move(from, k, StandardCopyOption.REPLACE_EXISTING);
                if (was != null) Files.copy(clean.resolve(r), from, StandardCopyOption.COPY_ATTRIBUTES);
            }
            if (clear) {
                Field df = com.sun.fortress.Shell.class.getDeclaredField("defaultCache"); df.setAccessible(true);
                com.sun.fortress.repository.CacheBasedRepository c = (com.sun.fortress.repository.CacheBasedRepository) df.get(null);
                for (Object n : new ArrayList<Object>(c.apis().keySet())) if (!roots.contains(n.toString())) c.deleteApi((com.sun.fortress.nodes.APIName) n);
                for (Object n : new ArrayList<Object>(c.components().keySet())) c.deleteComponent((com.sun.fortress.nodes.APIName) n);
            }
            if (pr != null) {
                Map<String, String> now = statics();
                pr.println("== " + p + " rc=" + rc + ", heap after gc " + heap() + " MiB");
                if (state != null) for (Map.Entry<String, String> e : now.entrySet())
                    if (state.containsKey(e.getKey()) && !e.getValue().equals(state.get(e.getKey()))) pr.println("  " + e.getKey() + ": " + state.get(e.getKey()) + " -> " + e.getValue());
                state = now;
            }
        }
        log.println("#heap\t" + heap() + "\tcompile-cpu-ms\t" + ProcessHandle.current().info().totalCpuDuration().map(d -> d.toMillis()).orElse(-1L));
        System.exit(0);
    }
    static long heap() { System.gc(); Runtime r = Runtime.getRuntime(); return (r.totalMemory() - r.freeMemory()) >> 20; }
    static synchronized void row(String p, int rc, long ms) { log.println(p + "\t" + rc + "\t" + ms); }

    /** Every static field of the loaded classes of com.sun.fortress and what it holds, sizes for collections. */
    static Map<String, String> statics() throws Exception {
        Map<String, String> m = new TreeMap<>();
        Method find = ClassLoader.class.getDeclaredMethod("findLoadedClass", String.class); find.setAccessible(true);
        ClassLoader l = OneJvm.class.getClassLoader();
        for (String root : System.getProperty("java.class.path").split(":")) {
            if (!root.endsWith("/build") && !root.endsWith("/build-one")) continue;
            Path r = Paths.get(root, "com/sun/fortress"); if (!Files.isDirectory(r)) continue;
            try (Stream<Path> s = Files.walk(r)) {
                for (Path q : (Iterable<Path>) s.filter(x -> x.toString().endsWith(".class"))::iterator) {
                    String n = Paths.get(root).relativize(q).toString().replace('/', '.'); n = n.substring(0, n.length() - 6);
                    Class<?> c = (Class<?>) find.invoke(l, n); if (c == null) continue;
                    Field[] fs; try { fs = c.getDeclaredFields(); } catch (Throwable t) { continue; }
                    for (Field f : fs) { if (!Modifier.isStatic(f.getModifiers())) continue;
                        try { f.setAccessible(true); describe(n + "." + f.getName(), f.get(null), f.getType(), 0, m, Collections.newSetFromMap(new IdentityHashMap<>())); } catch (Throwable t) { m.put(n + "." + f.getName(), "?" + t.getClass()); } }
                } }
        }
        return m;
    }
    static void describe(String name, Object v, Class<?> t, int depth, Map<String, String> m, Set<Object> seen) {
        if (v == null) { m.put(name, "null"); return; }
        if (t.isPrimitive() || v instanceof Number || v instanceof String || v instanceof Boolean || v instanceof Enum) { m.put(name, v.toString()); return; }
        if (v.getClass().isArray()) { m.put(name, "array of " + Array.getLength(v)); return; }
        String c = v.getClass().getName();
        try { if (v instanceof Map) { m.put(name, "map of " + ((Map<?, ?>) v).size()); return; }
              if (v instanceof Collection) { m.put(name, "collection of " + ((Collection<?>) v).size()); return; }
              if (c.startsWith("scala.collection")) { Method z = v.getClass().getMethod("size"); z.setAccessible(true); m.put(name, "scala collection of " + z.invoke(v)); return; }
              if (v instanceof java.util.concurrent.atomic.AtomicInteger || v instanceof java.util.concurrent.atomic.AtomicLong) { m.put(name, v.toString()); return; }
        } catch (Throwable x) { m.put(name, "?" + x); return; }
        m.put(name, "object " + System.identityHashCode(v));
        if (depth < 3 && c.startsWith("com.sun.fortress") && !c.startsWith("com.sun.fortress.nodes.") && seen.add(v))
            for (Class<?> k = v.getClass(); k != null && k.getName().startsWith("com.sun.fortress"); k = k.getSuperclass())
                for (Field f : k.getDeclaredFields()) if (!Modifier.isStatic(f.getModifiers()))
                    try { f.setAccessible(true); describe(name + "." + f.getName(), f.get(v), f.getType(), depth + 1, m, seen); } catch (Throwable x) { }
    }
}
