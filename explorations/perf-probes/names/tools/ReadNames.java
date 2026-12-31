/* ReadNames < text: writes the text again with each compiled name in it, as the JVM prints it in a stack trace, an error or a
 * dump, in the spelling that the compiler computes with: !Sum☝m☝✖~{&{T,#},*} as fortress/FortressLibrary$Sum☝m☝✖Arrow⟦Tuple⟦T,...
 * On the class path: the build.  A word that is no name of the kind stays as it is. */
import java.io.*;
import com.sun.fortress.runtimeSystem.Naming;

public class ReadNames {
    public static void main(String[] a) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in, "UTF-8"));
        PrintStream out = new PrintStream(System.out, true, "UTF-8");
        for (String line; (line = in.readLine()) != null; ) {
            StringBuilder b = new StringBuilder();
            for (String word : line.split("(?<=\\s)|(?=\\s)")) b.append(isName(word) ? name(word) : word);
            out.println(b);
        }
    }

    static boolean isName(String w) { return w.indexOf('{') > 0 || w.indexOf('\\') >= 0 || w.indexOf('\u2716') > 0; }

    /* CLASS, or CLASS.member(where), or CLASS.member(descriptor)result */
    static String name(String w) {
        try {
            int open = w.indexOf('('), dot = open < 0 ? -1 : w.lastIndexOf('.', open);
            if (dot < 0) return read(w);
            String rest = w.substring(open);
            return read(w.substring(0, dot)) + "." + Naming.demangleFortressIdentifier(w.substring(dot + 1, open)) + (rest.endsWith(")") ? rest : read(rest));
        } catch (RuntimeException | Error e) {
            return w;
        }
    }

    static String read(String c) { return Naming.demangleFortressIdentifier(Naming.dotToSep(c)); }
}
