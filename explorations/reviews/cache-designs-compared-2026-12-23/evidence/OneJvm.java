import com.sun.fortress.Shell;
import com.sun.fortress.repository.ProjectProperties;
import java.io.*;
import java.nio.file.*;

/** OneJvm STEPS OUT : takes the steps of the file STEPS in one JVM.  "copy A B" writes the text of A into B.  "COMMAND FILE TAG"
 * is a fortress command: what it printed and its exit code go to OUT/TAG.txt, the program's jar to OUT/TAG.jar. */
public class OneJvm {
    public static void main(String[] a) throws Throwable {
        PrintStream out = System.out, err = System.err;
        for (String line : Files.readAllLines(Paths.get(a[0]))) {
            String[] s = line.split(" ");
            if (s[0].equals("copy")) { Files.write(Paths.get(s[2]), Files.readAllBytes(Paths.get(s[1]))); continue; }
            ByteArrayOutputStream said = new ByteArrayOutputStream();
            PrintStream to = new PrintStream(said, true, "UTF-8");
            System.setOut(to); System.setErr(to);
            int rc;
            try { rc = Shell.subMain(new String[] { s[0], s[1] }); }
            catch (Throwable t) { to.println(t); rc = 99; }
            finally { System.setOut(out); System.setErr(err); }
            Path o = Paths.get(a[1]);
            Files.write(o.resolve(s[2] + ".txt"), ("exit " + rc + "\n" + said.toString("UTF-8")).getBytes("UTF-8"));
            String name = Paths.get(s[1]).getFileName().toString().replace(".fss", "");
            Path jar = Paths.get(ProjectProperties.BYTECODE_CACHE_DIR, name + ".jar");
            if (rc == 0 && s[0].equals("compile") && Files.exists(jar)) Files.write(o.resolve(s[2] + ".jar"), Files.readAllBytes(jar));
        }
        System.exit(0);
    }
}
