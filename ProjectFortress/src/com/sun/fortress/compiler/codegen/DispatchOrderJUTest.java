package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A dispatch method tests arms that no edge orders, as objects that exclude each other, in one order on every compile: by their parameter types' names, whatever the identity hashes. */
public class DispatchOrderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "DispatchOrderArms";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait K end\n" +
        "object Ka extends K end\n" +
        "object Kb extends K end\n" +
        "object Kc extends K end\n" +
        "object Kd extends K end\n" +
        "object Ke extends K end\n" +
        "f1(x: Ka): ZZ32 = 1\n" +
        "f1(x: K): ZZ32 = 0\n" +
        "f1(x: Kb): ZZ32 = 2\n" +
        "f1(x: Kc): ZZ32 = 3\n" +
        "f1(x: Kd): ZZ32 = 4\n" +
        "f1(x: Ke): ZZ32 = 5\n" +
        "f2(x: Ke): ZZ32 = 5\n" +
        "f2(x: Kd): ZZ32 = 4\n" +
        "f2(x: K): ZZ32 = 0\n" +
        "f2(x: Kc): ZZ32 = 3\n" +
        "f2(x: Kb): ZZ32 = 2\n" +
        "f2(x: Ka): ZZ32 = 1\n" +
        "f3(x: Kc): ZZ32 = 3\n" +
        "f3(x: Ka): ZZ32 = 1\n" +
        "f3(x: Ke): ZZ32 = 5\n" +
        "f3(x: K): ZZ32 = 0\n" +
        "f3(x: Kb): ZZ32 = 2\n" +
        "f3(x: Kd): ZZ32 = 4\n" +
        "f4(x: Kb): ZZ32 = 2\n" +
        "f4(x: Kd): ZZ32 = 4\n" +
        "f4(x: Ka): ZZ32 = 1\n" +
        "f4(x: Ke): ZZ32 = 5\n" +
        "f4(x: K): ZZ32 = 0\n" +
        "f4(x: Kc): ZZ32 = 3\n" +
        "f5(x: Kd): ZZ32 = 4\n" +
        "f5(x: Ke): ZZ32 = 5\n" +
        "f5(x: Kb): ZZ32 = 2\n" +
        "f5(x: Kc): ZZ32 = 3\n" +
        "f5(x: Ka): ZZ32 = 1\n" +
        "f5(x: K): ZZ32 = 0\n" +
        "f6(x: K): ZZ32 = 0\n" +
        "f6(x: Ka): ZZ32 = 1\n" +
        "f6(x: Kc): ZZ32 = 3\n" +
        "f6(x: Ke): ZZ32 = 5\n" +
        "f6(x: Kd): ZZ32 = 4\n" +
        "f6(x: Kb): ZZ32 = 2\n" +
        "pick(n: ZZ32): K = if n = 0 then Ka else Kd end\n" +
        "run(): () = println(f1(pick(1)) + f2(pick(0)) + f3(pick(1)) + f4(pick(0)) + f5(pick(1)) + f6(pick(0)))\n" +
        "end\n";

    private static Map<String, List<String>> tests;

    private static synchronized Map<String, List<String>> testsByDispatchMethod() throws Throwable {
        if (tests != null) return tests;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "DispatchOrderJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final Map<String, List<String>> found = new HashMap<String, List<String>>();
        final String dispatchDesc = "(L" + COMPONENT + "$K;)";
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, final String name, String desc,
                                                 String signature, String[] exceptions) {
                    if (!name.startsWith("f") || !desc.startsWith(dispatchDesc)) return null;
                    final List<String> seen = new ArrayList<String>();
                    found.put(name, seen);
                    return new MethodVisitor(Opcodes.ASM9) {
                        public void visitTypeInsn(int op, String type) {
                            if (op == Opcodes.INSTANCEOF && type.startsWith(COMPONENT + "$"))
                                seen.add(type.substring(COMPONENT.length() + 1));
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        tests = found;
        return tests;
    }

    private static void assertArmsInOrder(String f) throws Throwable {
        List<String> seen = testsByDispatchMethod().get(f);
        assertNotNull("the dispatch method " + f + " in the component's class", seen);
        assertEquals("the tests of " + f + "'s dispatch method, in order",
                     Arrays.asList("Ka", "Kb", "Kc", "Kd", "Ke"), seen);
    }

    public void testArmsWrittenInOrder() throws Throwable { assertArmsInOrder("f1"); }
    public void testArmsWrittenReversed() throws Throwable { assertArmsInOrder("f2"); }
    public void testArmsWrittenShuffledA() throws Throwable { assertArmsInOrder("f3"); }
    public void testArmsWrittenShuffledB() throws Throwable { assertArmsInOrder("f4"); }
    public void testArmsWrittenShuffledC() throws Throwable { assertArmsInOrder("f5"); }
    public void testArmsWrittenShuffledD() throws Throwable { assertArmsInOrder("f6"); }
}
