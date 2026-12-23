import com.sun.fortress.Shell;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.*;
import com.sun.fortress.repository.*;
import com.sun.fortress.scala_src.linker.HygienicRenamer;
import com.sun.fortress.compiler.phases.PhaseOrder;

/** Asks the team's HygienicRenamer, as it stands, for the names of Ralph's and Blargh's parts inside the compound component Gary. */
public class TryRenamer {
  static APIName unit(String s) { return NodeFactory.makeAPIName(NodeFactory.shellSpan, s); }
  static Id id(String api, String s) { return api == null ? NodeFactory.makeId(NodeFactory.shellSpan, s) : NodeFactory.makeId(NodeFactory.shellSpan, unit(api), s); }
  public static void main(String[] a) throws Throwable {
    Shell.useCompilerLibraries(); Shell.setTypeChecking(true); Shell.setPhaseOrder(PhaseOrder.typecheckPhaseOrder);
    GraphRepository r = Shell.specificRepository(ProjectProperties.SOURCE_PATH);
    for (String c : new String[] { "Ralph", "Blargh" }) {
      Component before = (Component) r.getComponent(unit(c)).ast();
      HygienicRenamer h = new HygienicRenamer(unit(c), unit("Gary"), r);
      System.out.println("constituent " + c + ": exported " + h.constituentExported() + ", imported " + h.constituentImported());
      for (Id n : new Id[] { id(null, "helper"), id(null, "greet"), id("Greeter", "greet"), id(null, "run") })
        System.out.println("  " + n + ": at a declaration " + h.replaceAtDecl(n) + ", at a use " + h.replaceAtUse(n));
      Object after = h.walk(before);
      System.out.println("  walk(" + c + ") gives the same tree: " + before.equals(after) + "; it holds a '?': " + after.toString().contains("Gary?"));
    }
  }
}
