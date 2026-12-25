import java.io.*;
import java.nio.file.*;

/** AllPrograms LIST: compiles each program that LIST names, a path to a line, in this one JVM, as the test harness does. */
public class AllPrograms {
    public static void main(String[] a) throws Throwable {
        PrintStream out = System.out, err = System.err;
        int n = 0, refused = 0;
        for (String program : Files.readAllLines(Paths.get(a[0]))) {
            n++;
            ByteArrayOutputStream said = new ByteArrayOutputStream();
            PrintStream p = new PrintStream(said, true, "UTF-8");
            System.setOut(p);
            System.setErr(p);
            String why = "";
            try {
                int code = com.sun.fortress.Shell.subMain(new String[] { "compile", program });
                if (code != 0) why = "exit " + code;
            } catch (Throwable t) {
                why = t.toString();
            } finally {
                System.setOut(out);
                System.setErr(err);
            }
            if (!why.isEmpty()) {
                refused++;
                String line = (why + " " + said.toString("UTF-8")).replace("\n", " ");
                out.println("NOT COMPILED " + program + ": " + line.substring(0, Math.min(300, line.length())));
            }
        }
        out.println("programs " + n + ", not compiled " + refused);
    }
}
