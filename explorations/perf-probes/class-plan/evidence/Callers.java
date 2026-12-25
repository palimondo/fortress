import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.Enumeration;
import java.util.HashMap;
import java.util.Map;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

/**
 * Callers JAR...: reads methods from standard input, one a line, the name and then the descriptor as differences.py -v prints them,
 * and prints each that some class of the jars calls, with one caller, and how many of those asked are called. It reads each
 * descriptor without its static arguments, since a caller names a template's types at an instance or by static parameters of its own.
 */
public class Callers {
    /** The method s, its descriptor without what stands in white square brackets, however deep. */
    static String erased(String s) {
        s = s.replace("com/sun/fortress/compiler/runtimeValues/", "");
        StringBuilder b = new StringBuilder(s.substring(0, s.indexOf('(')));
        int depth = 0;
        for (char c : s.substring(s.indexOf('(')).toCharArray()) {
            if (c == '\u27e6') depth++;
            if (depth == 0) b.append(c);
            if (c == '\u27e7') depth--;
        }
        return b.toString();
    }

    public static void main(String[] jars) throws Exception {
        final Map<String, String> calls = new HashMap<>();
        for (String jar : jars) try (ZipFile z = new ZipFile(jar)) {
            for (Enumeration<? extends ZipEntry> e = z.entries(); e.hasMoreElements();) {
                ZipEntry x = e.nextElement();
                if (!x.getName().endsWith(".class")) continue;
                new ClassReader(z.getInputStream(x).readAllBytes()).accept(new ClassVisitor(Opcodes.ASM9) {
                    String c;
                    public void visit(int v, int a, String n, String s, String su, String[] i) { c = n; }
                    public MethodVisitor visitMethod(int a, String n, String d, String s, String[] ex) {
                        return new MethodVisitor(Opcodes.ASM9) {
                            public void visitMethodInsn(int op, String o, String m, String md, boolean itf) {
                                calls.putIfAbsent(erased(m + md), c + "." + n + " calls " + o + "." + m + md);
                            }
                        };
                    }
                }, 0);
            }
        }
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in, "UTF-8"));
        int asked = 0, called = 0;
        for (String l; (l = in.readLine()) != null; asked++) {
            String by = calls.get(erased(l));
            if (by != null) { called++; System.out.println("CALLED " + l + " <- " + by); }
        }
        System.out.println("asked " + asked + ", called " + called);
    }
}
