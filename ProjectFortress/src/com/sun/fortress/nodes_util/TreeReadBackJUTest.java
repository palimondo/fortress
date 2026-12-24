package com.sun.fortress.nodes_util;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;

import edu.rice.cs.plt.tuple.Option;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.phases.PhaseOrder;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.ASTNode;
import com.sun.fortress.nodes.CompilationUnit;
import com.sun.fortress.nodes.ExprInfo;
import com.sun.fortress.nodes.TemplateGap;
import com.sun.fortress.repository.CacheBasedRepository;
import com.sun.fortress.repository.GraphRepository;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/**
 * A tree that is written as an entry of the caches, and read back, is the tree that was written: every field of every node,
 * but a node's number and its kept hash.  The trees are those of apis after walk's phases: a grammar, whose
 * templates write gaps in parentheses, and every api that it depends on, the library's among them.
 */
public class TreeReadBackJUTest extends TestCaseWrapper {

    /** Each kind of difference, with its count and its first case. */
    private final Map<String, String> differences = new TreeMap<String, String>();
    private final Map<String, Integer> counts = new TreeMap<String, Integer>();
    private int gapsInParentheses = 0;

    private void differ(String unit, String where, Object written, Object read) {
        counts.merge(where, 1, Integer::sum);
        differences.putIfAbsent(where, "in " + unit + ", " + written + " is read back as " + read);
    }

    /** The fields of the class and of the classes above it that hold its tree. */
    private static List<Field> fields(Class<?> c) {
        List<Field> found = new ArrayList<Field>();
        for (; c != null && c != Object.class; c = c.getSuperclass())
            for (Field f : c.getDeclaredFields()) {
                String name = f.getName();
                if (Modifier.isStatic(f.getModifiers()) || name.equals("uid") || name.equals("_hashCode") || name.equals("_hasHashCode"))
                    continue;
                f.setAccessible(true);
                found.add(f);
            }
        return found;
    }

    private static boolean ofTheTree(Class<?> c) {
        String name = c.getName();
        return !c.isEnum() && (name.startsWith("com.sun.fortress.nodes.") || name.startsWith("com.sun.fortress.nodes_util."));
    }

    private void compare(String unit, String where, Object written, Object read) throws IllegalAccessException {
        if (written == read) return;
        if (written == null || read == null) {
            differ(unit, where, written, read);
        } else if (written instanceof List && read instanceof List) {
            List<?> a = (List<?>) written, b = (List<?>) read;
            if (a.size() != b.size()) {
                differ(unit, where + ", its length", a.size(), b.size());
                return;
            }
            Iterator<?> j = b.iterator();
            for (Object x : a) compare(unit, where, x, j.next());
        } else if (written instanceof Map && read instanceof Map) {
            Map<?, ?> a = (Map<?, ?>) written, b = (Map<?, ?>) read;
            if (!a.keySet().equals(b.keySet())) differ(unit, where + ", its keys", a.keySet(), b.keySet());
            else for (Object key : a.keySet()) compare(unit, where, a.get(key), b.get(key));
        } else if (written instanceof Option && read instanceof Option) {
            Option<?> a = (Option<?>) written, b = (Option<?>) read;
            if (a.isSome() && b.isSome()) compare(unit, where, a.unwrap(), b.unwrap());
            else if (a.isSome() != b.isSome()) differ(unit, where, a, b);
        } else if (written instanceof Span && read instanceof Span) {
            if (!written.toString().equals(read.toString())) differ(unit, where, written, read);
        } else if (written.getClass() != read.getClass()) {
            differ(unit, where + ", its class", written.getClass().getName(), read.getClass().getName());
        } else if (ofTheTree(written.getClass())) {
            if (written instanceof TemplateGap && ((ASTNode) written).getInfo() instanceof ExprInfo
                && ((ExprInfo) ((ASTNode) written).getInfo()).isParenthesized())
                gapsInParentheses++;
            for (Field f : fields(written.getClass()))
                compare(unit, written.getClass().getSimpleName() + "." + f.getName(), f.get(written), f.get(read));
        } else if (!written.equals(read)) {
            differ(unit, where, written, read);
        }
    }

    public void testATreeReadBackIsTheTreeThatWasWritten() throws Throwable {
        Shell.useInterpreterLibraries();
        Shell.setTypeChecking(false);
        Shell.setPhaseOrder(PhaseOrder.interpreterPhaseOrder);
        File grammar = new File(ProjectProperties.BASEDIR + "syntax_abstraction_tests", "For.fsi");
        APIName name = NodeUtil.apiName(grammar.getPath());
        // An empty store of its own: a tree out of a filled one was read back already, and what it lost there shows no more.
        CacheBasedRepository store = new CacheBasedRepository(Files.createTempDirectory("TreeReadBackJUTest").toString());
        GraphRepository repository = new GraphRepository(Shell.sourcePath(grammar.getPath(), name), store);
        Shell.setCurrentInterpreterRepository(repository);
        repository.getApi(name);
        Set<String> units = new TreeSet<String>();
        for (Map.Entry<APIName, ApiIndex> api : repository.apis().entrySet()) {
            CompilationUnit written = api.getValue().ast();
            String unit = written.getName().getText();
            units.add(unit);
            ByteArrayOutputStream entry = new ByteArrayOutputStream();
            ASTIO.writeJavaAst(written, unit, entry);
            compare(unit, "the api", written, ASTIO.readJavaAst(unit, new ByteArrayInputStream(entry.toByteArray())).unwrap());
        }
        assertTrue("the grammar and the library's apis are compared: " + units, units.contains("For") && units.contains("FortressLibrary"));
        assertTrue("a template of " + grammar + " writes a gap in parentheses", gapsInParentheses > 0);
        assertTrue("a tree loses in the caches " + counts + ", as " + differences, differences.isEmpty());
    }
}
