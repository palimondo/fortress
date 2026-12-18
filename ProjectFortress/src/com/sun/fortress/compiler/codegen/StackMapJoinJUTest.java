package com.sun.fortress.compiler.codegen;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;
import java.util.jar.JarOutputStream;

import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Label;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.runtimeValues.FZZ32;
import com.sun.fortress.useful.TestCaseWrapper;

/** The stack-map frame of a join names the two classes' common superclass, so that a class written at class-file version 69, which has no fall-back verifier, loads and runs. */
public class StackMapJoinJUTest extends TestCaseWrapper implements Opcodes {

    private static final String FZZ32_NAME = "com/sun/fortress/compiler/runtimeValues/FZZ32";

    /** Defines the given classes, by internal name, as they are asked for. */
    private static final class Loader extends ClassLoader {
        private final Map<String, byte[]> classes;
        Loader(Map<String, byte[]> classes) {
            super(StackMapJoinJUTest.class.getClassLoader());
            this.classes = classes;
        }
        protected Class<?> findClass(String name) throws ClassNotFoundException {
            byte[] b = classes.get(name.replace('.', '/'));
            if (b == null) throw new ClassNotFoundException(name);
            return defineClass(name, b, 0, b.length);
        }
    }

    private static void constructor(ClassVisitorWriter cw, String superName, String desc) {
        MethodVisitor mv = cw.method(ACC_PUBLIC, "<init>", desc);
        mv.visitCode();
        mv.visitVarInsn(ALOAD, 0);
        if (desc.equals("(I)V")) mv.visitVarInsn(ILOAD, 1);
        mv.visitMethodInsn(INVOKESPECIAL, superName, "<init>", desc, false);
        mv.visitInsn(RETURN);
        mv.visitMaxs(0, 0);
        mv.visitEnd();
    }

    /** One of the code generator's writers, seen through the methods that a class needs here. */
    private interface ClassVisitorWriter {
        MethodVisitor method(int access, String name, String desc);
    }

    /** Emits "return flag ? a : b", the join of the values in locals a and b. */
    private static void pick(MethodVisitor mv, int flag, int a, int b) {
        Label second = new Label();
        Label join = new Label();
        mv.visitCode();
        mv.visitVarInsn(ILOAD, flag);
        mv.visitJumpInsn(IFEQ, second);
        mv.visitVarInsn(ALOAD, a);
        mv.visitJumpInsn(GOTO, join);
        mv.visitLabel(second);
        mv.visitVarInsn(ALOAD, b);
        mv.visitLabel(join);
        mv.visitInsn(ARETURN);
        mv.visitMaxs(0, 0);
        mv.visitEnd();
    }

    /** A class that extends a run-time class, as ZZ32's extends FZZ32, joins itself with a value of that class. */
    public void testJoinWithClassUnderConstruction() throws Throwable {
        final ManglingClassWriter cw = new ManglingClassWriter(ClassWriter.COMPUTE_MAXS | ClassWriter.COMPUTE_FRAMES);
        ClassVisitorWriter w = new ClassVisitorWriter() {
            public MethodVisitor method(int access, String name, String desc) {
                return cw.visitNoMangleMethod(access, name, desc, null, null);
            }
        };
        cw.visit(V25, ACC_PUBLIC + ACC_SUPER, "stackmapjoin/Num", null, FZZ32_NAME, null);
        constructor(w, FZZ32_NAME, "(I)V");
        pick(w.method(ACC_PUBLIC, "pick", "(L" + FZZ32_NAME + ";Z)L" + FZZ32_NAME + ";"), 2, 0, 1);
        cw.visitEnd();

        Map<String, byte[]> classes = new HashMap<String, byte[]>();
        classes.put("stackmapjoin/Num", cw.toByteArray());
        Object num;
        Object other;
        java.lang.reflect.Method m;
        try {
            Class<?> c = new Loader(classes).loadClass("stackmapjoin.Num");
            num = c.getConstructor(int.class).newInstance(7);
            other = c.getConstructor(int.class).newInstance(3);
            m = c.getMethod("pick", FZZ32.class, boolean.class);
        } catch (VerifyError e) {
            fail("the class that joins itself with its superclass fails verification: " + e.getMessage());
            return;
        }
        assertSame("the join answers the class itself", num, m.invoke(num, other, true));
        assertSame("the join answers the superclass's value", other, m.invoke(num, other, false));
    }

    /** A component's class joins two of its classes that the jar holds after it, below a third of them. */
    public void testJoinOfClassesWrittenLaterInTheJar() throws Throwable {
        File jar = File.createTempFile("StackMapJoinJUTest", ".jar");
        jar.deleteOnExit();
        final CodeGenClassWriter root = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES,
                                                               new JarOutputStream(new FileOutputStream(jar)));
        root.visit(V25, ACC_PUBLIC + ACC_SUPER, "stackmapjoin/Use", null, "java/lang/Object", null);
        pick(root.visitNoMangleMethod(ACC_PUBLIC + ACC_STATIC, "pick",
                                      "(ZLstackmapjoin/Left;Lstackmapjoin/Right;)Lstackmapjoin/Base;", null, null),
             0, 1, 2);

        String[][] later = { { "stackmapjoin/Base", "java/lang/Object" },
                             { "stackmapjoin/Left", "stackmapjoin/Base" },
                             { "stackmapjoin/Right", "stackmapjoin/Base" } };
        for (String[] cls : later) {
            final CodeGenClassWriter cw = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, root);
            cw.visit(V25, ACC_PUBLIC + ACC_SUPER, cls[0], null, cls[1], null);
            constructor(new ClassVisitorWriter() {
                public MethodVisitor method(int access, String name, String desc) {
                    return cw.visitNoMangleMethod(access, name, desc, null, null);
                }
            }, cls[1], "()V");
            cw.dumpClass(cls[0]);
        }
        root.dumpClass("stackmapjoin/Use");

        Map<String, byte[]> classes = new HashMap<String, byte[]>();
        JarFile jf = new JarFile(jar);
        try {
            for (java.util.Enumeration<JarEntry> es = jf.entries(); es.hasMoreElements();) {
                JarEntry e = es.nextElement();
                InputStream in = jf.getInputStream(e);
                ByteArrayOutputStream bytes = new ByteArrayOutputStream();
                byte[] buf = new byte[4096];
                for (int n; (n = in.read(buf)) > 0;) bytes.write(buf, 0, n);
                in.close();
                classes.put(e.getName().substring(0, e.getName().length() - ".class".length()), bytes.toByteArray());
            }
        } finally {
            jf.close();
        }
        assertEquals("the jar's classes", 4, classes.size());

        Loader loader = new Loader(classes);
        Object left = loader.loadClass("stackmapjoin.Left").getConstructor().newInstance();
        Object right = loader.loadClass("stackmapjoin.Right").getConstructor().newInstance();
        java.lang.reflect.Method m;
        try {
            m = loader.loadClass("stackmapjoin.Use").getMethod("pick", boolean.class, left.getClass(), right.getClass());
            m.invoke(null, true, left, right);
        } catch (VerifyError e) {
            fail("the class that joins two classes below a third fails verification: " + e.getMessage());
            return;
        }
        assertSame("the join answers the first class's value", left, m.invoke(null, true, left, right));
        assertSame("the join answers the second class's value", right, m.invoke(null, false, left, right));
    }
}
