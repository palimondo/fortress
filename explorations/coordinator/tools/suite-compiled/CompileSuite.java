import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * CompileSuite &lt;list&gt; &lt;out&gt;: the compiles of the gate's step 7 in one JVM, one program after another
 * (run.sh beside this file, compile_all).  The list holds a line "corpus TAB file" for each program, as
 * ProjectFortress/corpus/file; the caches are fortress.caches'.  Each program is compiled as "fortress compile" compiles
 * it, by Shell.subMain, and what one leaves in the JVM or in the caches changes nothing for the next
 * (NeighbourCompilesJUTest; ComponentStoreJUTest).
 *
 * Writes, for each program: what it printed, to &lt;out&gt;/raw/corpus/file.compile; and a row of
 * &lt;out&gt;/compiles.tsv: corpus, file, exit code, milliseconds, note.  A program that has a row is not compiled again, so a
 * JVM that ended is followed by another that goes on with the rest; &lt;out&gt;/current names the program in the compiler.
 *
 * suite.limit, 120 by default, is the seconds that a program may take.  A JVM cannot stop one of its threads, so at the
 * limit the program gets exit code 124, as timeout gives it, and the JVM ends.  It ends also after a program that
 * overflowed the stack; a full heap ends it by itself (run.sh passes ExitOnOutOfMemoryError).  A program past half the
 * limit gets a SLOW line on the standard output.
 */
public class CompileSuite {
    private static Path out;
    private static String program = null;
    private static long started;

    public static void main(String[] args) throws Exception {
        List<String> list = Files.readAllLines(Paths.get(args[0]));
        out = Paths.get(args[1]);
        final long limit = Long.getLong("suite.limit", 120) * 1000;
        Path rows = out.resolve("compiles.tsv");
        Set<String> done = new HashSet<String>();
        if (Files.exists(rows))
            for (String row : Files.readAllLines(rows)) done.add(row.split("\t")[0] + "\t" + row.split("\t")[1]);
        PrintStream log = System.out, err = System.err;

        Thread clock = new Thread(() -> {
            while (true) {
                synchronized (CompileSuite.class) {
                    long ms = System.currentTimeMillis() - started;
                    if (program != null && ms > limit) {
                        row(124, ms, "the limit of " + limit / 1000 + " s: its JVM ended, a new one goes on");
                        memory(log);
                        Runtime.getRuntime().halt(124);
                    }
                }
                try { Thread.sleep(200); } catch (InterruptedException e) { return; }
            }
        });
        clock.setDaemon(true);
        clock.start();

        for (String line : list) {
            if (line.trim().isEmpty() || done.contains(line)) continue;
            String[] f = line.split("\t");
            Path raw = out.resolve("raw").resolve(f[0]).resolve(f[1] + ".compile");
            Files.createDirectories(raw.getParent());
            Files.writeString(out.resolve("current"), line);
            PrintStream said = new PrintStream(new FileOutputStream(raw.toFile()), true, "UTF-8");
            int rc;
            synchronized (CompileSuite.class) { program = line; started = System.currentTimeMillis(); }
            System.setOut(said);
            System.setErr(said);
            try {
                rc = com.sun.fortress.Shell.subMain(new String[] { "compile", f[0] + "/" + f[1] }) & 0xff;
            } catch (Throwable t) {
                said.print("Exception in thread \"main\" ");
                t.printStackTrace(said);
                rc = 1;
            } finally {
                System.setOut(log);
                System.setErr(err);
                said.close();
            }
            boolean overflow = Files.readString(raw, StandardCharsets.ISO_8859_1).contains("java.lang.StackOverflowError");
            synchronized (CompileSuite.class) {
                long ms = System.currentTimeMillis() - started;
                if (ms > limit / 2)
                    log.printf("SLOW\t%s/%s\tcompiled in %d s, past half of the limit of %d%n", f[0], f[1], ms / 1000, limit / 1000);
                row(rc, ms, overflow ? "the compiler's stack overflowed: its JVM ended, a new one goes on" : "");
                program = null;
            }
            if (overflow) {
                memory(log);
                Runtime.getRuntime().halt(3);
            }
            Files.deleteIfExists(out.resolve("current"));
        }
        memory(log);
        System.exit(0);
    }

    /** Says the largest memory of this JVM so far, in MiB. */
    private static void memory(PrintStream log) {
        try {
            for (String l : Files.readAllLines(Paths.get("/proc/self/status")))
                if (l.startsWith("VmHWM:")) log.println("MEMORY\t" + (Long.parseLong(l.replaceAll("[^0-9]", "")) >> 10));
        } catch (IOException e) {
            log.println("MEMORY\t0");
        }
    }

    private static void row(int rc, long ms, String note) {
        try {
            Files.writeString(out.resolve("compiles.tsv"), program + "\t" + rc + "\t" + ms + "\t" + note + "\n",
                              StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
