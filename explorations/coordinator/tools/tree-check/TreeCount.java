import java.io.BufferedReader;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileReader;
import java.io.PrintStream;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.TreeCheck;
import com.sun.fortress.nodes.AbstractNode;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.UIDObject;

/**
 * Compiles each program of a list, in one JVM, and counts what compiler/TreeCheck.java answers of each tree (run.sh
 * beside this file). A line of the list is a source file's path. The columns of the table are:
 * stage, rule, kind, writer, nodes that hold the rule, nodes that break it, files with such a node, an example.
 * A line that begins #open names a kind that a compile does not refuse.
 */
public class TreeCount {

    static final class Tally {
        long holds, breaks;
        final Set<String> files = new HashSet<String>();
        final List<String> examples = new ArrayList<String>();
    }

    static final Map<String, Tally> tallies = new TreeMap<String, Tally>();
    static final Set<String> units = new HashSet<String>();
    static String program = "";

    static String file(Node n) {
        return n instanceof AbstractNode ? new File(NodeUtil.getSpan((AbstractNode) n).getBegin().getFileName()).getName() : "?";
    }

    public static void main(String[] args) throws Throwable {
        PrintStream out = System.out, err = System.err;
        int compiled = 0, refused = 0, died = 0;
        Shell.useCompilerLibraries();   // before the first class that holds the names of the library's types
        TreeCheck.setListener((stage, rule, kind, node, holds, detail) -> {
            String key = stage + "\t" + rule + "\t" + kind + "\t" + (holds ? "" : UIDObject.writer((UIDObject) node));
            synchronized (tallies) {
                Tally t = tallies.computeIfAbsent(key, k -> new Tally());
                units.add(stage + "\t" + program + "\t" + file(node));
                if (holds) t.holds++;
                else {
                    t.breaks++;
                    if (t.files.add(program + " " + file(node)) && t.examples.size() < 4)
                        t.examples.add(node.at().replace(System.getenv("FORTRESS_HOME") + "/", "") + ": "
                                       + detail.replaceAll("\\s+", " ").substring(0, Math.min(300, detail.replaceAll("\\s+", " ").length())));
                }
            }
        });
        PrintWriter log = new PrintWriter(args[2]);
        List<String> programs = new ArrayList<String>();
        try (BufferedReader r = new BufferedReader(new FileReader(args[0]))) {
            for (String line; (line = r.readLine()) != null; ) if (!line.isBlank()) programs.add(line.trim());
        }
        for (String p : programs) {
            Shell.useCompilerLibraries();
            program = p;
            UIDObject.forgetWriters();
            ByteArrayOutputStream said = new ByteArrayOutputStream();
            PrintStream to = new PrintStream(said, true, "UTF-8");
            System.setOut(to);
            System.setErr(to);
            String end;
            try {
                int rc = Shell.subMain(new String[] { "compile", p });
                end = rc == 0 ? "compiled" : "refused";
                if (rc == 0) compiled++; else refused++;
            } catch (Throwable t) {
                end = "died: " + t.toString().trim().replaceAll("\\s+", " ") + " at " + (t.getStackTrace().length > 0 ? t.getStackTrace()[0] : "?");
                for (int i = 1; i < 8 && i < t.getStackTrace().length; i++) to.println("    " + t.getStackTrace()[i]);
                died++;
            } finally {
                System.setOut(out);
                System.setErr(err);
            }
            log.println("== " + p + " " + end);
            if (!end.equals("compiled")) log.println(said.toString("UTF-8"));
            log.flush();
        }
        log.close();
        long checked = units.stream().filter(u -> u.startsWith("CHECKED")).count(), desugared = units.size() - checked;
        try (PrintWriter w = new PrintWriter(args[1])) {
            w.println("#programs\t" + programs.size() + "\tcompiled " + compiled + "\trefused " + refused + "\tdied " + died
                      + "\ttrees after the check " + checked + "\tafter the desugaring " + desugared);
            for (String open : TreeCheck.open()) w.println("#open\t" + open);
            for (Map.Entry<String, Tally> e : tallies.entrySet()) {
                Tally t = e.getValue();
                w.println(e.getKey() + "\t" + t.holds + "\t" + t.breaks + "\t" + t.files.size() + "\t" + String.join(" || ", t.examples));
            }
        }
        System.out.println(programs.size() + " programs, " + compiled + " compiled, " + refused + " refused, " + died + " died");
        System.exit(0);
    }
}
