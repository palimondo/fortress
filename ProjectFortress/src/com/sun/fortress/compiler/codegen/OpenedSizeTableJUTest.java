package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A compiled call of a generic function at a size that the checker opened makes no table of the callee's instances, and reads one from a static field of its class. */
public class OpenedSizeTableJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "OpenedSizeTable";
    private static final String TABLE = "com/sun/fortress/runtimeSystem/BAlongTree";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait NatParamT comprises { Nt[\\n\\] } where [\\nat n\\]\n" +
        "end\n" +
        "value object Nt[\\nat n\\] extends NatParamT end\n" +
        "mk(): NatParamT = Nt[\\3\\]\n" +
        "size[\\nat n\\](x: Nt[\\n\\]): ZZ32 = n\n" +
        "opened(): ZZ32 = size(mk())\n" +
        "run(): () = println(opened() + opened())\n" +
        "end\n";

    private static int[] counts;

    private static synchronized int[] tablesInOpened() throws Throwable {
        if (counts != null) return counts;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "OpenedSizeTableJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final int[] found = { -1, -1 };
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, String name, String desc,
                                                 String signature, String[] exceptions) {
                    if (!name.equals("opened")) return null;
                    found[0] = 0;
                    found[1] = 0;
                    return new MethodVisitor(Opcodes.ASM9) {
                        public void visitTypeInsn(int op, String type) {
                            if (op == Opcodes.NEW && type.equals(TABLE)) found[0]++;
                        }
                        public void visitFieldInsn(int op, String owner, String name, String d) {
                            if (op == Opcodes.GETSTATIC && d.equals("L" + TABLE + ";")) found[1]++;
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        assertTrue("the method opened in the component's class", found[0] >= 0);
        counts = found;
        return counts;
    }

    public void testTheCallMakesNoTable() throws Throwable {
        assertEquals("tables that the call of size makes, each time it runs", 0, tablesInOpened()[0]);
    }

    public void testTheCallReadsItsTableFromAStaticField() throws Throwable {
        assertEquals("tables that the call of size reads from a static field", 1, tablesInOpened()[1]);
    }
}
