// Two nodes of the syntax tree that differ only in their place are equal, so a HashMap keyed by a node confuses them
// and an IdentityHashMap does not. The evidence of the fact on it in FACTS.md, handed over by
// unused-files-harvest-2026-12-23.md, section 4. On a built tree, from the repository's root:
//   java -cp "$(FORTRESS_HOME=$PWD bin/fortress_classpath | tail -1)" explorations/reviews/evidence/node-equality/NodeEq.java
// It printed, on main's build of 2026-12-23:
//   spans one.fss:3:5-6 and two.fss:90:1-2; same object false
//   equals true, hashCode equal true
//   HashMap: 1 entry, x1 -> two; IdentityHashMap: 2 entries, x1 -> one
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.*;
import java.util.*;
public class NodeEq {
  public static void main(String[] a) {
    Span s1 = NodeFactory.makeSpan("one.fss", 3, 5, 6);
    Span s2 = NodeFactory.makeSpan("two.fss", 90, 1, 2);
    Expr x1 = ExprFactory.makeVarRef(s1, NodeFactory.makeId(s1, "x"));
    Expr x2 = ExprFactory.makeVarRef(s2, NodeFactory.makeId(s2, "x"));
    System.out.println("spans " + NodeUtil.getSpan(x1) + " and " + NodeUtil.getSpan(x2) + "; same object " + (x1 == x2));
    System.out.println("equals " + x1.equals(x2) + ", hashCode equal " + (x1.hashCode() == x2.hashCode()));
    Map<Expr,String> m = new HashMap<>(); m.put(x1, "one"); m.put(x2, "two");
    Map<Expr,String> i = new IdentityHashMap<>(); i.put(x1, "one"); i.put(x2, "two");
    System.out.println("HashMap: " + m.size() + " entry, x1 -> " + m.get(x1) + "; IdentityHashMap: " + i.size() + " entries, x1 -> " + i.get(x1));
  }
}
