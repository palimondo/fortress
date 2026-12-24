import java.io.*;
import java.lang.reflect.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.jar.*;

/**
 * Repeat &lt;list&gt; &lt;times&gt; &lt;out&gt;: compiles each program of the list so many times in one JVM, its own entries deleted before each,
 * and names what a compile gives otherwise than the program's second one: the exit code, the messages, the analyzed trees or a
 * class file. A FIRST line alone is most often the tree of an api that the first compile wrote and the later ones found in
 * memory. What differs lies in &lt;out&gt;. -Dcmd=link for another command, -Dshow=true to print the messages.
 *
 * A set that goes by identity hashes shows here, since the JVM draws other hashes for each compile. SKEPTIC.md, "Repeat",
 * gives the command and what it found.
 */
public class Repeat {
    private static final Path CACHES = Paths.get(System.getProperty("fortress.caches"));
    private static final String COMMAND = System.getProperty("cmd", "compile");

    /** What the command prints, after its exit code. */
    private static String[] run(String file) {
        PrintStream out = System.out, err = System.err;
        ByteArrayOutputStream said = new ByteArrayOutputStream();
        PrintStream to = new PrintStream(said, true);
        int rc;
        System.setOut(to);
        System.setErr(to);
        try {
            rc = com.sun.fortress.Shell.subMain(new String[] { COMMAND, file });
        } catch (Throwable t) {
            t.printStackTrace(to);
            rc = 99;
        } finally {
            System.setOut(out);
            System.setErr(err);
        }
        return new String[] { "" + rc, said.toString().replaceAll("(?m)^\\s+at .*\\R?", "") };
    }

    /** Before rung C the numbers of the opened types go on over the JVM: they start again here, as C starts them. */
    private static void startOpened() throws Exception {
        for (String[] x : new String[][] { { "Formula$", "openedSizes" }, { "staticenv.KindEnv$", "opened" } }) {
            Class<?> c = Class.forName("com.sun.fortress.scala_src.typechecker." + x[0]);
            Field f = c.getDeclaredField(x[1]);
            f.setAccessible(true);
            Object v = f.get(Modifier.isStatic(f.getModifiers()) ? null : c.getField("MODULE$").get(null));
            if (v instanceof java.util.concurrent.atomic.AtomicInteger) ((java.util.concurrent.atomic.AtomicInteger) v).set(0);
            else ((Map<?, ?>) v).clear();
        }
    }

    private static File[] entries(String component) {
        File[] es = CACHES.resolve("analyzed_cache").toFile().listFiles((d, n) -> n.startsWith(component + "-"));
        return es == null ? new File[0] : es;
    }

    private static Map<String, String> made(String file) throws Exception {
        String component = Paths.get(file).getFileName().toString().replaceFirst("\\.fs[si]$", "");
        for (File e : entries(component)) e.delete();
        Path jar = CACHES.resolve("bytecode_cache").resolve(component + ".jar");
        Files.deleteIfExists(jar);
        startOpened();
        Map<String, String> m = new TreeMap<>();
        String[] r = run(file);
        m.put(" rc", r[0]);
        m.put(" said", r[1]);
        for (File e : entries(component))
            if (e.isFile()) m.put("tree " + e.getName(), Files.readString(e.toPath(), StandardCharsets.ISO_8859_1));
        if (Files.exists(jar) && Files.size(jar) > 0)
            try (JarFile j = new JarFile(jar.toFile())) {
                for (Enumeration<JarEntry> es = j.entries(); es.hasMoreElements(); ) {
                    JarEntry e = es.nextElement();
                    m.put("class " + e.getName(), new String(j.getInputStream(e).readAllBytes(), StandardCharsets.ISO_8859_1));
                }
            }
        return m;
    }

    public static void main(String[] args) throws Exception {
        int times = Integer.parseInt(args[1]), programs = 0, differ = 0;
        Path out = Files.createDirectories(Paths.get(args[2]));
        for (String file : Files.readAllLines(Paths.get(args[0]))) {
            if (file.isBlank()) continue;
            programs++;
            List<Map<String, String>> got = new ArrayList<>();
            for (int k = 0; k < times; k++) got.add(made(file));
            Map<String, String> second = got.get(1);
            if (Boolean.getBoolean("show")) System.out.println("=== " + file + " " + second.get(" rc") + "\n" + second.get(" said"));
            Set<String> what = new TreeSet<>();
            for (int k = 0; k < times; k++) {
                Set<String> keys = new TreeSet<>(second.keySet());
                keys.addAll(got.get(k).keySet());
                for (String key : keys) {
                    if (Objects.equals(second.get(key), got.get(k).get(key))) continue;
                    what.add((k == 0 ? "FIRST " : "") + key);
                    if (key.startsWith("class")) continue;
                    String name = file.replace('/', '_') + (key.startsWith("tree") ? ".tree." : ".said.");
                    Files.writeString(out.resolve(name + 2), "" + second.get(key), StandardCharsets.UTF_8);
                    Files.writeString(out.resolve(name + (k + 1)), "" + got.get(k).get(key), StandardCharsets.UTF_8);
                }
            }
            if (!what.isEmpty()) {
                differ++;
                System.out.println("DIFFER " + file + " " + what);
            }
        }
        System.out.println("DONE " + programs + " programs, " + times + " times each, " + differ + " differ");
        System.exit(0);
    }
}
