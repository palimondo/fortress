import java.io.*;
/** Many MODE P...: runs `fortress MODE P.fss` for each P in this one JVM, as the test harness does; prints what each said. */
public class Many {
    public static void main(String[] a) throws Throwable {
        PrintStream out = System.out, err = System.err;
        for (int i = 1; i < a.length; i++) {
            ByteArrayOutputStream said = new ByteArrayOutputStream();
            PrintStream p = new PrintStream(said, true, "UTF-8");
            System.setOut(p); System.setErr(p);
            String why = "";
            long t = System.nanoTime();
            try {
                int code = com.sun.fortress.Shell.subMain(new String[] { a[0], a[i] + ".fss" });
                if (code != 0) why = "exit " + code;
            } catch (Throwable e) {
                StringWriter w = new StringWriter(); e.printStackTrace(new PrintWriter(w)); why = w.toString();
                String[] l = why.split("\n"); why = String.join("\n", java.util.Arrays.copyOf(l, Math.min(l.length, 12)));
            } finally { System.setOut(out); System.setErr(err); }
            out.println("=== " + a[0] + " " + a[i] + (why.isEmpty() ? " ok" : " FAILED") + " " + (System.nanoTime() - t) / 1000000000 + " s");
            String[] s = said.toString("UTF-8").split("\n");
            int n = 0;
            for (String x : s) { if (x.isBlank() || x.startsWith("\tat ") || x.startsWith("Picked up")) continue; if (n++ < 400) out.println(x.length() > 500 ? x.substring(0, 500) : x); }
            if (!why.isEmpty()) out.println(why);
        }
        System.exit(0);
    }
}
