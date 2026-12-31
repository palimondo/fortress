import java.io.*;
import java.util.*;
import java.util.zip.*;
import org.objectweb.asm.*;

/**
 * Plants a fault in a compiled program: Plant JAR CLASS METHOD. In the jar, the class no longer has the method, and
 * whoever calls it is as before: what a code generator leaves that writes a call and forgets the method. Run it with
 * the asm jar of ProjectFortress/third_party/asm on the class path.
 */
public class Plant {
    public static void main(String[] a) throws Exception {
        Map<String, byte[]> all = new LinkedHashMap<>();
        try (ZipFile z = new ZipFile(a[0])) {
            for (var e = z.entries(); e.hasMoreElements(); ) { ZipEntry x = e.nextElement(); all.put(x.getName(), z.getInputStream(x).readAllBytes()); }
        }
        byte[] old = all.get(a[1] + ".class");
        ClassWriter w = new ClassWriter(0);
        int[] gone = { 0 };
        new ClassReader(old).accept(new ClassVisitor(Opcodes.ASM9, w) {
            @Override public MethodVisitor visitMethod(int access, String name, String desc, String signature, String[] exceptions) {
                if (!name.equals(a[2])) return super.visitMethod(access, name, desc, signature, exceptions);
                gone[0]++;
                return null;
            }
        }, 0);
        all.put(a[1] + ".class", w.toByteArray());
        try (ZipOutputStream z = new ZipOutputStream(new FileOutputStream(a[0]))) {
            for (var e : all.entrySet()) { z.putNextEntry(new ZipEntry(e.getKey())); z.write(e.getValue()); z.closeEntry(); }
        }
        System.out.println(gone[0] + " method(s) " + a[2] + " taken out of " + a[1]);
    }
}
