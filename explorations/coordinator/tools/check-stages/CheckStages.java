// The static check of one or more files by the compiler as it is, with a line for everything that its checker finds. The
// distance stage (../distance/run.sh) and the checker-count stage (../checker-count/run.sh) read these lines.
//
//     java -Dfortress.library=one -cp <fortress classpath>:<classes> CheckStages <file.fss|file.fsi>...
//
// The settings are those of the command typecheck (Shell.useSettingsOf): the compiler's phases as far as its check. The
// library is the one that the property names. The files are checked one after the other in this JVM, each as a command of its
// own. The lines come from the checker's listener (StaticChecker.Listener), so they also hold the errors that the programmer
// is not shown, because an earlier one can have made them. Tab-separated; <unit> is "api X" or "component X":
//
//     ### target <file>                    the check of the file starts
//     @@SC STAGE <unit> <stage> errors=<n>          a stage of the unit's check came to its end
//     @@SC ERR <unit> <stage> <error on one line>   each error that it found
//     @@SC CRASH <unit> <stage> <exception> <frame> <message>             the stage died
//     @@TC DECL-CRASH <kind> <place> <exception> <frame> <message>        the type check died on that declaration alone
//     @@SC UNIT <unit> shown=<n>           the unit's check ended, and shows the programmer n errors
//     ### target-crash <file> <exception>  the command died, not in a stage
//     ### done <file> rc=<rc> seconds=<s>  its exit status; 99 if it died
//     ### all seconds=<s> rc=<the worst>
//
// Between them stands what the command prints, as its errors and "File X.fss has N errors.".
import com.sun.fortress.Shell;
import com.sun.fortress.compiler.StaticChecker;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.Api;
import com.sun.fortress.nodes.CompilationUnit;
import com.sun.fortress.nodes.Decl;
import com.sun.fortress.nodes_util.NodeUtil;
import edu.rice.cs.plt.tuple.Option;
import java.util.Collections;
import java.util.List;

public class CheckStages implements StaticChecker.Listener {

    /* What the checker has told of: it is no death of the command's own. */
    private Throwable told = null;

    public static void main(String[] files) throws Throwable {
        CheckStages lines = new CheckStages();
        Shell.useSettingsOf("typecheck");
        StaticChecker.setListener(lines);
        int worst = 0;
        long start = System.nanoTime();
        for (String file : files) {
            System.out.println("### target " + file);
            long s = System.nanoTime();
            int rc;
            try {
                rc = Math.abs(Shell.compilerPhases(Collections.singletonList(file), Option.<String>none(), "typecheck"));
            } catch (Throwable t) {
                if (t != lines.told) System.out.println("### target-crash " + file + " " + oneLine(t));
                rc = 99;
            }
            worst = Math.max(worst, rc);
            System.out.println("### done " + file + " rc=" + rc + " seconds=" + (System.nanoTime() - s) / 1000000000L);
        }
        System.out.println("### all seconds=" + (System.nanoTime() - start) / 1000000000L + " rc=" + worst);
        System.exit(worst);
    }

    public void found(CompilationUnit unit, String stage, List<StaticError> errors) {
        line("@@SC STAGE", name(unit), stage, "errors=" + errors.size());
        for (StaticError e : errors) line("@@SC ERR", name(unit), stage, e);
    }

    public void died(CompilationUnit unit, String stage, Option<Decl> on, Throwable t) {
        if (told == null) told = t;
        if (on.isNone()) line("@@SC CRASH", name(unit), stage, t.getClass().getName(), frame(t), t.getMessage());
        else line("@@TC DECL-CRASH", on.unwrap().getClass().getSimpleName(), NodeUtil.getSpan(on.unwrap()),
                  t.getClass().getName(), frame(t), t.getMessage());
    }

    public void checked(CompilationUnit unit, List<StaticError> shown) {
        line("@@SC UNIT", name(unit), "shown=" + shown.size());
    }

    private static String name(CompilationUnit unit) {
        return (unit instanceof Api ? "api " : "component ") + unit.getName().getText();
    }

    /* The first frame that is not of the helpers that throw for others. */
    private static String frame(Throwable t) {
        for (StackTraceElement at : t.getStackTrace())
            if (!at.getClassName().matches(".*(\\.exceptions\\..*|\\.useful\\.NI)")) return at.toString();
        return "?";
    }

    private static void line(Object... fields) {
        StringBuilder s = new StringBuilder();
        for (Object f : fields) s.append(s.length() == 0 ? "" : "\t").append(oneLine(f));
        System.out.println(s);
    }

    private static String oneLine(Object o) {
        return String.valueOf(o).replace('\n', ' ').replace('\t', ' ');
    }
}
