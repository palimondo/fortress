import java.io.*; import java.util.*; import java.util.zip.*;
import org.objectweb.asm.*; import org.objectweb.asm.tree.*; import org.objectweb.asm.util.*;
/* TaskDiff <base folder> <head folder> < lines "jar<TAB>class": each pair of classes, the head's body() put back into the
   base's compute() with its two instructions of setTask and its access, compared as text without frames, labels and lines. */
public class TaskDiff {
    static ClassNode read(String jar, String cls) throws IOException {
        try (ZipFile z = new ZipFile(jar)) {
            ClassNode n = new ClassNode();
            new ClassReader(z.getInputStream(z.getEntry(cls))).accept(n, ClassReader.SKIP_FRAMES);
            return n;
        }
    }
    static String text(ClassNode n) {
        StringWriter w = new StringWriter();
        n.accept(new TraceClassVisitor(null, new Textifier(), new PrintWriter(w)));
        return w.toString().replaceAll("(?m)^ *(MAXSTACK|MAXLOCALS) = .*\n", "");
    }
    public static void main(String[] a) throws Exception {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        int same = 0, other = 0, tasks = 0, roots = 0;
        for (String l; (l = in.readLine()) != null; ) {
            String[] p = l.split("\t");
            ClassNode b = read(a[0] + "/" + p[0], p[1]), h = read(a[1] + "/" + p[0], p[1]);
            boolean task = p[1].contains("$task@");
            boolean ok = b.superName.equals("com/sun/fortress/runtimeSystem/BaseTask") && b.superName.equals(h.superName);
            for (MethodNode m : h.methods) if (m.name.equals("body") && m.desc.equals("()V")) {
                m.name = "compute"; m.access = m.access & ~Opcodes.ACC_PROTECTED | Opcodes.ACC_PUBLIC;
                AbstractInsnNode first = m.instructions.getFirst();
                InsnList set = new InsnList();
                set.add(new VarInsnNode(Opcodes.ALOAD, 0));
                set.add(new MethodInsnNode(Opcodes.INVOKESTATIC, "com/sun/fortress/runtimeSystem/BaseTask", "setTask", "(Lcom/sun/fortress/runtimeSystem/BaseTask;)V", false));
                AbstractInsnNode at = first; while (at instanceof LineNumberNode) at = at.getNext();
                m.instructions.insertBefore(at, set);
            }
            ok &= text(b).equals(text(h));
            if (ok) { same++; if (task) tasks++; else roots++; } else { other++; System.out.println("OTHER " + l + " super " + b.superName); }
        }
        System.out.println("classes " + (same + other) + ": alike but for the task's method " + same + " (task classes " + tasks + ", components " + roots + "), other " + other);
    }
}
