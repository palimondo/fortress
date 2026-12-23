import com.sun.fortress.Shell;
import java.io.*;
import java.nio.file.*;

/* Compiles <out-dir> <list>: compiles each program that <list> names, a line each, one after another in one JVM, as
 * `fortress compile` does one. <out-dir>/<folder>__<program>.txt holds what the compile printed and its exit code.
 * Two builds of the compiler, each run over one list with a caches folder of its own, are then compared by these
 * texts, which are the checker's verdicts and messages, and by the jars in the two caches (compare-compiles.sh).
 * The numbers that name the opened sizes, as E#22, start anew for each program, as in a JVM of its own. */
public class Compiles {
    public static void main(String[] a) throws Throwable {
        PrintStream out = System.out, err = System.err;
        Path dir = Path.of(a[0]); Files.createDirectories(dir);
        java.lang.management.ThreadMXBean mx = java.lang.management.ManagementFactory.getThreadMXBean();
        long all = 0; int n = 0;
        Class<?> formula = Class.forName("com.sun.fortress.scala_src.typechecker.Formula$");
        java.lang.reflect.Field sizes = formula.getDeclaredField("openedSizes"); sizes.setAccessible(true);
        var opened = (java.util.concurrent.atomic.AtomicInteger) sizes.get(formula.getField("MODULE$").get(null));
        for (String f : Files.readAllLines(Path.of(a[1]))) {
            if (f.isBlank()) continue;
            Path p = Path.of(f);
            String name = p.getParent().getFileName() + "__" + p.getFileName().toString().replace(".fss", "");
            ByteArrayOutputStream b = new ByteArrayOutputStream();
            PrintStream s = new PrintStream(b, true, "UTF-8");
            System.setOut(s); System.setErr(s);
            opened.set(0);
            String rc; long t = mx.getCurrentThreadCpuTime();
            try { rc = "" + Shell.subMain(new String[] {"compile", f}); }
            catch (Throwable e) { rc = "threw " + e; }
            t = (mx.getCurrentThreadCpuTime() - t) / 1000000; all += t; n++;
            s.flush(); System.setOut(out); System.setErr(err);
            Files.writeString(dir.resolve(name + ".txt"), b.toString("UTF-8") + "\nrc=" + rc + "\n");
            out.println(name + "\t" + rc + "\t" + t); out.flush();
        }
        out.println("ALL\t" + n + "\tcpu-ms " + all);
        System.exit(0);
    }
}
