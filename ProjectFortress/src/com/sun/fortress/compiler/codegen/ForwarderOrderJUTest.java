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

/** A trait's class writes the forwarders of a method's overloads in one order on every compile: by their parameter types' names, whatever the identity hashes. */
public class ForwarderOrderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "ForwarderOrderMethods";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait K end\n" +
        "object Ka extends K end\n" +
        "object Kb extends K end\n" +
        "object Kc extends K end\n" +
        "object Kd extends K end\n" +
        "object Ke extends K end\n" +
        "trait T\n" +
        "  m1(x: Kc): ZZ32 = 3\n" +
        "  m1(x: Ka): ZZ32 = 1\n" +
        "  m1(x: Ke): ZZ32 = 5\n" +
        "  m1(x: Kb): ZZ32 = 2\n" +
        "  m1(x: Kd): ZZ32 = 4\n" +
        "  m2(x: Ke): ZZ32 = 5\n" +
        "  m2(x: Kd): ZZ32 = 4\n" +
        "  m2(x: Kc): ZZ32 = 3\n" +
        "  m2(x: Kb): ZZ32 = 2\n" +
        "  m2(x: Ka): ZZ32 = 1\n" +
        "  m3(x: Kb): ZZ32 = 2\n" +
        "  m3(x: Kd): ZZ32 = 4\n" +
        "  m3(x: Ka): ZZ32 = 1\n" +
        "  m3(x: Ke): ZZ32 = 5\n" +
        "  m3(x: Kc): ZZ32 = 3\n" +
        "  m4(x: Kd): ZZ32 = 4\n" +
        "  m4(x: Ke): ZZ32 = 5\n" +
        "  m4(x: Kb): ZZ32 = 2\n" +
        "  m4(x: Kc): ZZ32 = 3\n" +
        "  m4(x: Ka): ZZ32 = 1\n" +
        "end\n" +
        "object O extends T end\n" +
        "run(): () = println(O.m1(Ka) + O.m2(Kb) + O.m3(Kc) + O.m4(Kd))\n" +
        "end\n";

    private static Map<String, List<String>> forwarders;

    private static synchronized Map<String, List<String>> forwardersByName() throws Throwable {
        if (forwarders != null) return forwarders;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "ForwarderOrderJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final Map<String, List<String>> found = new HashMap<String, List<String>>();
        final String prefix = "(L" + COMPONENT + "$";
        JarFile jf = new JarFile(jar);
        try {
            String cls = COMPONENT + "$T$DefaultTraitMethods.class";
            JarEntry e = jf.getJarEntry(cls);
            assertNotNull("the trait's class " + cls + " in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, String name, String desc,
                                                 String signature, String[] exceptions) {
                    if ((access & Opcodes.ACC_STATIC) == 0 && name.matches("m[0-9]") && desc.startsWith(prefix)) {
                        List<String> seen = found.get(name);
                        if (seen == null) found.put(name, seen = new ArrayList<String>());
                        seen.add(desc.substring(prefix.length(), desc.indexOf(';')));
                    }
                    return null;
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        forwarders = found;
        return forwarders;
    }

    private static void assertForwardersInOrder(String m) throws Throwable {
        List<String> seen = forwardersByName().get(m);
        assertNotNull("the forwarders of " + m + " in the trait's class", seen);
        assertEquals("the forwarders of " + m + "'s overloads, in order",
                     Arrays.asList("Ka", "Kb", "Kc", "Kd", "Ke"), seen);
    }

    public void testOverloadsWrittenShuffledA() throws Throwable { assertForwardersInOrder("m1"); }
    public void testOverloadsWrittenReversed() throws Throwable { assertForwardersInOrder("m2"); }
    public void testOverloadsWrittenShuffledB() throws Throwable { assertForwardersInOrder("m3"); }
    public void testOverloadsWrittenShuffledC() throws Throwable { assertForwardersInOrder("m4"); }
}
