package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.FieldVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.TestCaseWrapper;

/** A component class writes the closure tables of the generic declarations that a dispatch of theirs chooses in one order on every compile: by name, then in the order the declarations are written, whatever the identity hashes. */
public class ClosureTableOrderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "ClosureTableOrder";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait K end\n" +
        "object Ka extends K end\n" +
        "object Kb extends K end\n" +
        "object Kc extends K end\n" +
        "object Kd extends K end\n" +
        "object Ke extends K end\n" +
        "h1[\\T extends Object\\](x: T, k: K): ZZ32 = 0\n" +
        "h1[\\T extends Object\\](x: T, k: Ka): ZZ32 = 1\n" +
        "h1[\\T extends Object\\](x: T, k: Kb): ZZ32 = 2\n" +
        "h1[\\T extends Object\\](x: T, k: Kc): ZZ32 = 3\n" +
        "h1[\\T extends Object\\](x: T, k: Kd): ZZ32 = 4\n" +
        "h1[\\T extends Object\\](x: T, k: Ke): ZZ32 = 5\n" +
        "h2[\\T extends Object\\](x: T, k: K): ZZ32 = 0\n" +
        "h2[\\T extends Object\\](x: T, k: Ke): ZZ32 = 5\n" +
        "h2[\\T extends Object\\](x: T, k: Kd): ZZ32 = 4\n" +
        "h2[\\T extends Object\\](x: T, k: Kc): ZZ32 = 3\n" +
        "h2[\\T extends Object\\](x: T, k: Kb): ZZ32 = 2\n" +
        "h2[\\T extends Object\\](x: T, k: Ka): ZZ32 = 1\n" +
        "h3[\\T extends Object\\](x: T, k: K): ZZ32 = 0\n" +
        "h3[\\T extends Object\\](x: T, k: Kc): ZZ32 = 3\n" +
        "h3[\\T extends Object\\](x: T, k: Ka): ZZ32 = 1\n" +
        "h3[\\T extends Object\\](x: T, k: Ke): ZZ32 = 5\n" +
        "h3[\\T extends Object\\](x: T, k: Kb): ZZ32 = 2\n" +
        "h3[\\T extends Object\\](x: T, k: Kd): ZZ32 = 4\n" +
        "h4[\\T extends Object\\](x: T, k: K): ZZ32 = 0\n" +
        "h4[\\T extends Object\\](x: T, k: Kb): ZZ32 = 2\n" +
        "h4[\\T extends Object\\](x: T, k: Kd): ZZ32 = 4\n" +
        "h4[\\T extends Object\\](x: T, k: Ka): ZZ32 = 1\n" +
        "h4[\\T extends Object\\](x: T, k: Ke): ZZ32 = 5\n" +
        "h4[\\T extends Object\\](x: T, k: Kc): ZZ32 = 3\n" +
        "each(k: K): ZZ32 = h1(0, k) + h2(0, k) + h3(0, k) + h4(0, k)\n" +
        "run(): () = println(each(Ka) + each(Kb))\n" +
        "end\n";

    private static final Pattern LINE = Pattern.compile("\\.fss:(\\d+):");

    private static List<Integer> lines;

    private static synchronized List<Integer> tableLines() throws Throwable {
        if (lines != null) return lines;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "ClosureTableOrderJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final List<Integer> found = new ArrayList<Integer>();
        final List<String> unread = new ArrayList<String>();
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public FieldVisitor visitField(int access, String name, String desc,
                                               String signature, Object value) {
                    if (!desc.equals(Naming.CACHE_TABLE_DESC)) return null;
                    String plain = Naming.demangleFortressIdentifier(name);
                    Matcher m = LINE.matcher(plain);
                    if (m.find()) found.add(Integer.valueOf(m.group(1)));
                    else unread.add(plain);
                    return null;
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        assertEquals("closure-table fields whose source line the test cannot read", new ArrayList<String>(), unread);
        lines = found;
        return lines;
    }

    private static void assertTablesInOrder(int first, int last) throws Throwable {
        List<Integer> seen = new ArrayList<Integer>();
        for (Integer l : tableLines())
            if (l >= first && l <= last) seen.add(l);
        List<Integer> expected = new ArrayList<Integer>();
        for (int l = first; l <= last; l++) expected.add(l);
        assertEquals("the closure tables of the declarations at lines " + first + " to " + last + ", in the class's order",
                     expected, seen);
    }

    public void testTablesOfH1() throws Throwable { assertTablesInOrder(9, 14); }
    public void testTablesOfH2() throws Throwable { assertTablesInOrder(15, 20); }
    public void testTablesOfH3() throws Throwable { assertTablesInOrder(21, 26); }
    public void testTablesOfH4() throws Throwable { assertTablesInOrder(27, 32); }
    public void testTablesByName() throws Throwable {
        List<Integer> expected = new ArrayList<Integer>();
        for (int l = 9; l <= 32; l++) expected.add(l);
        assertEquals("every closure table of the component, in the class's order", expected, tableLines());
    }
}
