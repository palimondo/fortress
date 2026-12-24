package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.util.Enumeration;
import java.util.Map;
import java.util.TreeMap;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A source gives the same class files wherever it sits, also in a folder whose path begins with the text of the tree's own path. */
public class SiblingFolderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "SiblingFolder";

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
        String own = "SiblingFolderJUTest-" + System.nanoTime();
        Map<String, String> inside = compiledIn(new File(tree + "/ProjectFortress/" + own));
        Map<String, String> beside = compiledIn(new File(tree + "-" + own));
        assertSame(inside, beside);
    }
}
