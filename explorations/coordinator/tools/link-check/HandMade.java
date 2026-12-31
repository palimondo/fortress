import java.io.*;
import java.util.zip.*;
import org.objectweb.asm.*;

/**
 * Writes the classes of test_link_check.py, by hand: HandMade FOLDER CASE [mended]. FOLDER becomes a caches folder with one
 * jar. Without "mended", its class T has the one fault that CASE names; with it, the same class has it repaired.
 */
public class HandMade implements Opcodes {
    static ZipOutputStream jar;
    static final String UNION = "Union\u27e6T,X\u27e7";

    static ClassWriter open(int access, String name, String sup, String... itf) {
        ClassWriter w = new ClassWriter(ClassWriter.COMPUTE_MAXS);
        w.visit(V21, access, name, null, sup, itf);
        if ((access & ACC_INTERFACE) == 0) method(w, ACC_PUBLIC, "<init>", "()V", m -> {
            m.visitVarInsn(ALOAD, 0);
            m.visitMethodInsn(INVOKESPECIAL, sup, "<init>", "()V", false);
            m.visitInsn(RETURN);
        });
        return w;
    }
    interface Code { void write(MethodVisitor m); }
    static void method(ClassWriter w, int access, String name, String desc, Code code) {
        MethodVisitor m = w.visitMethod(access, name, desc, null, null);
        if (code != null) { m.visitCode(); code.write(m); m.visitMaxs(0, 0); }
        m.visitEnd();
    }
    static void close(ClassWriter w, String file) throws IOException {
        w.visitEnd();
        jar.putNextEntry(new ZipEntry(file + ".class"));
        jar.write(w.toByteArray());
        jar.closeEntry();
    }

    public static void main(String[] a) throws Exception {
        File folder = new File(a[0], "bytecode_cache");
        folder.mkdirs();
        new File(a[0], "nativewrapper_cache").mkdirs();
        boolean beside = a[1].equals("BESIDE A KNOWN ONE");                 // T's fault is NO METHOD, and an expected failure has it too
        String fault = beside ? "NO METHOD" : a[1];
        boolean mended = a.length > 2;
        jar = new ZipOutputStream(new FileOutputStream(new File(folder, "T.jar")));
        final int INSTANCE = ACC_PUBLIC, STATIC = ACC_PUBLIC | ACC_STATIC, ABSTRACT = ACC_PUBLIC | ACC_ABSTRACT;

        // T$Helper, whose method and field T uses; T$Shape, an interface; T$Box⟦⟧, a template in one static parameter X.
        ClassWriter h = open(ACC_PUBLIC, "T$Helper", "java/lang/Object");
        if (mended || !fault.equals("NO METHOD"))
            method(h, fault.equals("NOT ALLOWED") && !mended ? ACC_PRIVATE | ACC_STATIC : fault.equals("WRONG CALL") && !mended ? INSTANCE : STATIC, "help", "()V", m -> m.visitInsn(RETURN));
        if (mended || !fault.equals("NO FIELD")) h.visitField(STATIC, "count", "I", null, null).visitEnd();
        method(h, ACC_PUBLIC, "<init>", "(Ljava/lang/Object;)V", m -> { m.visitVarInsn(ALOAD, 0); m.visitMethodInsn(INVOKESPECIAL, "java/lang/Object", "<init>", "()V", false); m.visitInsn(RETURN); });
        if (mended || !fault.equals("UNION")) method(h, STATIC, "\\=take" + UNION + "-\\_", "(Ljava/lang/Object;)Ljava/lang/Object;", m -> { m.visitVarInsn(ALOAD, 0); m.visitInsn(ARETURN); });
        if (fault.equals("CLASS FILE") && !mended) h.visitField(STATIC, "count", "I", null, null).visitEnd();
        close(h, "T$Helper");
        ClassWriter i = open(ACC_PUBLIC | ACC_ABSTRACT | ACC_INTERFACE, "T$Shape", "java/lang/Object");
        method(i, ABSTRACT, "area", "()I", null);
        method(i, ABSTRACT, "area\u2659", "()I", null);                     // right as it is while nothing calls it
        close(i, "T$Shape");
        ClassWriter s = open(ACC_PUBLIC, "T$Square", "java/lang/Object", "T$Shape");
        if (mended || !fault.equals("NO BODY")) method(s, INSTANCE, "area", "()I", m -> { m.visitInsn(ICONST_1); m.visitInsn(IRETURN); });
        close(s, "T$Square");
        ClassWriter b = open(ACC_PUBLIC, "T$Box\u27e6X\u27e7", "java/lang/Object");
        method(b, STATIC, "of", "(LX;)LX;", m -> {
            m.visitVarInsn(ALOAD, 0);
            m.visitTypeInsn(CHECKCAST, "X");                                // the parameter, no class
            m.visitInsn(ARETURN);
        });
        // A union stands in a template as it is; stamping makes it Object, with its text in the member's name, and -> after the parameters.
        method(b, STATIC, "either", "(LX;L" + UNION + ";)L" + UNION + ";", m -> {
            Label other = new Label();
            m.visitVarInsn(ALOAD, 0);
            m.visitMethodInsn(INVOKESTATIC, "T$Helper", "take", "(L" + UNION + ";)Ljava/lang/Object;", false);
            m.visitInsn(POP);
            m.visitTypeInsn(NEW, "T$Helper");
            m.visitInsn(DUP);
            m.visitVarInsn(ALOAD, 1);
            m.visitMethodInsn(INVOKESPECIAL, "T$Helper", "<init>", "(L" + UNION + ";)V", false);     // a constructor keeps its name
            m.visitInsn(POP);
            m.visitVarInsn(ALOAD, 0);
            m.visitJumpInsn(IFNULL, other);
            m.visitVarInsn(ALOAD, 0);
            m.visitInsn(ARETURN);
            m.visitLabel(other);
            m.visitFrame(F_SAME, 0, null, 0, null);
            m.visitLdcInsn("none");
            m.visitVarInsn(ASTORE, 1);
            m.visitVarInsn(ALOAD, 1);
            m.visitInsn(ARETURN);
        });
        close(b, "T$Box\u27e6\u27e7");

        if (beside) {
            ClassWriter x = open(ACC_PUBLIC, "XXXT", "java/lang/Object");
            method(x, STATIC, "run", "()V", m -> { m.visitMethodInsn(INVOKESTATIC, "T$Helper", "help", "()V", false); m.visitInsn(RETURN); });
            close(x, "XXXT");
        }
        ClassWriter t = open(ACC_PUBLIC, "T", "java/lang/Object");
        method(t, STATIC, "run", "()V", m -> {
            m.visitMethodInsn(INVOKESTATIC, "T$Helper", "help", "()V", false);
            m.visitFieldInsn(GETSTATIC, "T$Helper", "count", "I");
            m.visitInsn(POP);
            // an instance that the class loader would make: not checked, and no finding
            m.visitInsn(ACONST_NULL);
            m.visitTypeInsn(CHECKCAST, "T$Box\u27e6T\u27e7");
            m.visitInsn(POP);
            if (fault.equals("NO CLASS") && !mended) {
                m.visitTypeInsn(NEW, "T$Gone");
                m.visitInsn(POP);
                m.visitInsn(ACONST_NULL);
                m.visitTypeInsn(CHECKCAST, "T$Crate\u27e6T\u27e7");         // an instance of a template that is not there
                m.visitInsn(POP);
            }
            if (fault.equals("PAWN") && !mended) {                          // the abstract method with the pawn, called
                m.visitInsn(ACONST_NULL);
                m.visitTypeInsn(CHECKCAST, "T$Shape");
                m.visitMethodInsn(INVOKEINTERFACE, "T$Shape", "area\u2659", "()I", true);
                m.visitInsn(POP);
            }
            m.visitInsn(RETURN);
        });
        method(t, STATIC, "pick", "(I)Ljava/lang/String;", m -> {
            Label other = new Label();
            m.visitVarInsn(ILOAD, 0);
            m.visitJumpInsn(IFEQ, other);
            if (fault.equals("VERIFIER") && !mended) m.visitFieldInsn(GETSTATIC, "T$Helper", "count", "I");
            else m.visitLdcInsn("one");
            m.visitInsn(ARETURN);
            m.visitLabel(other);
            m.visitFrame(F_SAME, 0, null, 0, null);
            m.visitLdcInsn("none");
            m.visitInsn(ARETURN);
        });
        close(t, "T");
        jar.close();
    }
}
