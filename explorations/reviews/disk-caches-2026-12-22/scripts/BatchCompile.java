import com.sun.fortress.Shell;
import java.nio.file.*;

/** BatchCompile LIST: compiles each program that the file LIST names, in one JVM, and prints each exit code. */
public class BatchCompile {
    public static void main(String[] a) throws Throwable {
        for (String p : Files.readAllLines(Paths.get(a[0]))) {
            int rc;
            try { rc = Shell.subMain(new String[] { "compile", p }); }
            catch (Throwable t) { System.err.println(t); rc = 99; }
            System.out.println("RC " + rc + " " + p);
        }
    }
}
