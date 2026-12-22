import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.ASTIO;
import com.sun.fortress.compiler.FactsPublisher;
import com.sun.fortress.repository.ComponentFacts;
import java.io.File;
/** Facts TREE OUT: the facts of the component whose tree the entry TREE of a caches folder holds, written to OUT. */
public class Facts {
    public static void main(String[] a) throws Throwable {
        Component c = (Component) ASTIO.readJavaAst(a[0]).unwrap();
        long t = System.nanoTime();
        ComponentFacts f = FactsPublisher.facts(c);
        f.write(new File(a[1]));
        int[] n = new int[2];
        for (Decl d : c.getDecls()) {
            if (d instanceof FnDecl) n[0]++;
            if (d instanceof TraitObjectDecl) for (Decl m : ((TraitObjectDecl) d).getHeader().getDecls()) if (m instanceof FnDecl) n[1]++;
        }
        int lines = 0, open = 0; for (String k : f.keys()) for (String s : f.get(k)) { lines++; if (!s.endsWith(" ?)") && !s.endsWith(" -)")) open++; }
        System.out.println(c.getName().getText() + ": functions " + n[0] + ", methods " + n[1] + "; groups " + f.keys().size()
            + ", facts " + lines + ", with a body " + open + "; tree " + new File(a[0]).length() + " bytes, facts " + new File(a[1]).length() + " bytes");
    }
}
