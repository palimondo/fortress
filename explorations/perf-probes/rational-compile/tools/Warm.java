import com.sun.fortress.Shell;

/* Warm <program.fss> ...: compiles each program in turn in one JVM, as `fortress compile` does one, so that a later
 * copy of a program is compiled by code that the JVM has already compiled. With the classes of marks.py ahead of the
 * build, each phase's CPU time is printed; this adds a line for each program. */
public class Warm {
    public static void main(String[] a) throws Throwable {
        for (String f : a) {
            long t = System.nanoTime();
            int rc = Shell.subMain(new String[] {"compile", f});
            System.err.println("@@WARM\t" + f.substring(f.lastIndexOf('/') + 1) + "\trc " + rc + "\twall-ms " + (System.nanoTime() - t) / 1000000);
        }
        System.exit(0);
    }
}
