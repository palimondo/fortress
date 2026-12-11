package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A dispatch method that infers a static parameter from several invariant places compares their run-time types in one order on every compile: the parameters' order, whatever the identity hashes. */
public class DispatchInferenceOrderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "DispatchInferenceOrder";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait Box[\\T extends Object\\] end\n" +
        "object B[\\T extends Object\\] extends Box[\\T\\] end\n" +
        "f[\\T extends Object\\](a: Box[\\T\\], b: Box[\\T\\], c: Box[\\T\\], d: Box[\\T\\], e: Box[\\T\\]): ZZ32 = 1\n" +
        "f(a: Any, b: Any, c: Any, d: Any, e: Any): ZZ32 = 2\n" +
        "run(): () = println(f(B[\\ZZ32\\], B[\\ZZ32\\], B[\\ZZ32\\], B[\\ZZ32\\], B[\\ZZ32\\]))\n" +
        "end\n";

    /* The two locals of each run-time subtype test, in the method's order. */
    private static List<int[]> pairs;

    private static synchronized List<int[]> comparedLocals() throws Throwable {
        if (pairs != null) return pairs;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "DispatchInferenceOrderJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final List<int[]> found = new ArrayList<int[]>();
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, String name, String desc,
                                                 String signature, String[] exceptions) {
                    return new MethodVisitor(Opcodes.ASM9) {
                        int last = -1, beforeLast = -1;
                        public void visitVarInsn(int opcode, int var) {
                            beforeLast = last;
                            last = opcode == Opcodes.ALOAD ? var : -1;
                        }
                        public void visitInsn(int opcode) { beforeLast = last = -1; }
                        public void visitFieldInsn(int opcode, String owner, String fname, String fdesc) { beforeLast = last = -1; }
                        public void visitTypeInsn(int opcode, String type) { beforeLast = last = -1; }
                        public void visitJumpInsn(int opcode, org.objectweb.asm.Label label) { beforeLast = last = -1; }
                        public void visitLdcInsn(Object value) { beforeLast = last = -1; }
                        public void visitMethodInsn(int opcode, String owner, String mname, String mdesc, boolean itf) {
                            if (mname.equals("runtimeSupertypeOf") && beforeLast >= 0 && last >= 0)
                                found.add(new int[] { beforeLast, last });
                            beforeLast = last = -1;
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        pairs = found;
        return pairs;
    }

    public void testInvariantPlacesComparedInParameterOrder() throws Throwable {
        List<int[]> seen = comparedLocals();
        TreeSet<Integer> locals = new TreeSet<Integer>();
        for (int[] p : seen) { locals.add(p[0]); locals.add(p[1]); }
        assertEquals("the five invariant places of T, each in a local", 5, locals.size());
        List<Integer> order = new ArrayList<Integer>(locals);
        StringBuilder expected = new StringBuilder();
        for (int k = 1; k < order.size(); k++)
            expected.append(" ").append(order.get(0)).append(",").append(order.get(k))
                    .append(" ").append(order.get(k)).append(",").append(order.get(0));
        StringBuilder actual = new StringBuilder();
        for (int[] p : seen) actual.append(" ").append(p[0]).append(",").append(p[1]);
        assertEquals("the first place's type against each other place's, in the parameters' order",
                     expected.toString(), actual.toString());
    }
}
