package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.nio.file.Files;
import java.util.Enumeration;
import java.util.Map;
import java.util.TreeMap;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/**
 * A source gives the same class files wherever it sits, also in a folder whose path begins with the text of the tree's own
 * path, and under walk the same tree but for its place.
 */
public class SiblingFolderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "SiblingFolder";

    /** The start of a folder's name, with the signs that part the names in a name made of several (Naming.withoutFolders). */
    private static final String OWN = "SiblingFolderJUTest,{}-";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait Holder[\\T extends Any\\] end\n" +
        "object NameHolder extends Holder[\\String\\] end\n" +
        "probe[\\T extends Any\\](h: Holder[\\T\\], x: T): String = \"generic\"\n" +
        "probe(h: Any, x: Any): String = \"any\"\n" +
        "run(): () = do\n  h: Any = NameHolder\n  x: Any = \"a\"\n  println(probe(h, x))\nend\n" +
        "end\n";

    /** The files of the source's jar, compiled in this folder, which is made for it. */
    private static Map<String, String> compiledIn(File dir) throws Throwable {
        assertTrue("the folder " + dir, dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        try {
            FileWriter w = new FileWriter(src);
            w.write(SOURCE);
            w.close();
            assertEquals("the compile in " + dir, 0, com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() }));
        } finally {
            src.delete();
            dir.delete();
        }
        return filesOf(COMPONENT);
    }

    /** The files of the jar that the last compile of the component wrote, by their names. */
    static Map<String, String> filesOf(String component) throws Throwable {
        Map<String, String> files = new TreeMap<String, String>();
        JarFile jar = new JarFile(new File(ProjectProperties.BYTECODE_CACHE_DIR, component + ".jar"));
        try {
            for (Enumeration<JarEntry> es = jar.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                files.put(e.getName(), new String(jar.getInputStream(e).readAllBytes(), "ISO-8859-1"));
            }
        } finally {
            jar.close();
        }
        return files;
    }

    static void assertSame(Map<String, String> one, Map<String, String> other) {
        assertEquals("the files of the jar", one.keySet().toString(), other.keySet().toString());
        for (String name : one.keySet())
            assertTrue("the bytes of " + name, one.get(name).equals(other.get(name)));
    }

    public void testAFolderBesideTheTreeWithItsNameAtTheStart() throws Throwable {
        com.sun.fortress.Shell.useCompilerLibraries();
        String tree = new File(ProjectProperties.FORTRESS_AUTOHOME).getCanonicalPath();
        String own = OWN + System.nanoTime();
        Map<String, String> inside = compiledIn(new File(tree + "/ProjectFortress/" + own));
        Map<String, String> beside = compiledIn(new File(tree + "-" + own));
        assertSame(inside, beside);
    }

    private static final String WALKED = "SiblingFolderWalk";

    private static final String WALKED_SOURCE =
        "component " + WALKED + "\n" +
        "export Executable\n" +
        "pair(): (ZZ32, ZZ32) = (1, 2)\n" +
        "(a, b) = pair()\n" +
        "trait Six\n  six(): ZZ32\nend\n" +
        "run(): () = do\n  _ = a + b\n  (c, _) = pair()\n  o = object extends Six\n    six(): ZZ32 = 6\n  end\n  println(c + o.six())\nend\n" +
        "end\n";

    /** What walk prints of the program, in a JVM of its own over this one's caches. */
    private static String walk(File src) throws Exception {
        ProcessBuilder b = new ProcessBuilder(ProjectProperties.FORTRESS_AUTOHOME + "/bin/fortress", "walk", src.getPath()).redirectErrorStream(true);
        b.environment().remove("JAVA_TOOL_OPTIONS");
        b.environment().put("FORTRESS_HOME", ProjectProperties.FORTRESS_AUTOHOME);
        b.environment().put("FORTRESS_CACHES", ProjectProperties.CACHES);
        b.environment().put("JAVA_FLAGS", "-Xmx2g -Xss64m");
        Process p = b.start();
        p.getOutputStream().close();
        return new String(p.getInputStream().readAllBytes(), "UTF-8").replaceAll("(?m)^Picked up .*\\R", "").trim();
    }

    /** The tree of the source that walk keeps, run in this folder, which is made for it.  The place is the folder as a tree writes it. */
    private static String walkedIn(File dir, String place) throws Throwable {
        assertTrue("the folder " + dir, dir.mkdirs());
        File src = new File(dir, WALKED + ".fss"), cache = new File(ProjectProperties.INTERPRETER_CACHE_DIR);
        try {
            Files.writeString(src.toPath(), WALKED_SOURCE);
            assertEquals("walk in " + dir, "7", walk(src));
            File[] trees = cache.listFiles((d, name) -> name.startsWith(WALKED + "-") && name.endsWith(".tfs"));
            assertEquals("the trees of the program", 1, trees.length);
            String tree = Files.readString(trees[0].toPath());
            assertTrue("the place " + place + " in the tree", tree.contains("@\"" + place));
            // A declaration's own name holds the place, as NodeFactory.uaName writes it.
            return tree.replace(place, "FOLDER/").replace(place.replace("$TREE", "_").replaceAll("[/,{}]", "|"), "FOLDER|");
        } finally {
            for (File f : cache.listFiles((d, name) -> name.startsWith(WALKED + "-"))) f.delete();
            src.delete();
            dir.delete();
        }
    }

    public void testTheNamesThatWalkGivesHoldNoFolder() throws Throwable {
        String tree = new File(ProjectProperties.FORTRESS_AUTOHOME).getCanonicalPath();
        String own = OWN + System.nanoTime();
        String inside = walkedIn(new File(tree + "/ProjectFortress/" + own), "$TREE/ProjectFortress/" + own + "/");
        String beside = walkedIn(new File(tree + "-" + own), tree + "-" + own + "/");
        for (String kind : new String[] { "*tuple_", "*underscore_", "*objectexpr_" })
            assertTrue("a name of the kind " + kind + " in the tree", beside.contains("\"" + kind));
        String[] lines = inside.split("\n"), others = beside.split("\n");
        assertEquals("the lines of the program's tree", lines.length, others.length);
        for (int i = 0; i < lines.length; i++)
            assertEquals("line " + (i + 1) + " of the program's tree in the tree's folder and beside it", lines[i], others[i]);
    }
}
