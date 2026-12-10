package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A class writes the bridges by which its own method narrows the inherited declarations of its name in one order on every compile: by the inherited declarations' places, whatever the identity hashes. */
public class NarrowingBridgeOrderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "NarrowingBridgeOrder";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait Ka m(): Ka end\n" +
        "trait Kb m(): Kb end\n" +
        "trait Kc m(): Kc end\n" +
        "trait Kd m(): Kd end\n" +
        "trait Ke m(): Ke end\n" +
        "object O extends { Kc, Ka, Ke, Kb, Kd }\n" +
        "  m(): O = O\n" +
        "end\n" +
        "trait U extends { Kd, Kb, Ka, Ke, Kc }\n" +
        "  m(): U = self\n" +
        "end\n" +
        "object P extends U end\n" +
        "run(): () = do\n" +
        "  a: Ka = O\n" +
        "  b: Kb = P\n" +
        "  println(a.m() === O)\n" +
        "  println(b.m() === P)\n" +
        "end\n" +
        "end\n";

    private static List<String> objectBridges;
    private static List<String> traitBridges;

    private static List<String> bridgesOf(JarFile jf, String cls) throws Throwable {
        final List<String> found = new ArrayList<String>();
        final String prefix = "()L" + COMPONENT + "$";
        JarEntry e = jf.getJarEntry(cls);
        assertNotNull("the class " + cls, e);
        InputStream in = jf.getInputStream(e);
        new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
            public MethodVisitor visitMethod(int access, String name, String desc,
                                             String signature, String[] exceptions) {
                if ((access & Opcodes.ACC_STATIC) == 0 && name.equals("m") && desc.startsWith(prefix)) {
                    String ret = desc.substring(prefix.length(), desc.length() - 1);
                    if (ret.startsWith("K")) found.add(ret);
                }
                return null;
            }
        }, 0);
        in.close();
        return found;
    }

    private static synchronized void compile() throws Throwable {
        if (objectBridges != null) return;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "NarrowingBridgeOrderJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        JarFile jf = new JarFile(jar);
        try {
            objectBridges = bridgesOf(jf, COMPONENT + "$O.class");
            traitBridges = bridgesOf(jf, COMPONENT + "$U$DefaultTraitMethods.class");
        } finally {
            jf.close();
        }
    }

    public void testObjectBridgesByPlace() throws Throwable {
        compile();
        assertEquals("the object's bridges of m, in the order of the declarations they bridge",
                     Arrays.asList("Ka", "Kb", "Kc", "Kd", "Ke"), objectBridges);
    }

    public void testTraitBridgesByPlace() throws Throwable {
        compile();
        assertEquals("the trait's bridges of m, in the order of the declarations they bridge",
                     Arrays.asList("Ka", "Kb", "Kc", "Kd", "Ke"), traitBridges);
    }
}
