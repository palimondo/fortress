import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.zip.*;
import org.objectweb.asm.*;
import org.objectweb.asm.util.*;

/**
 * SameMethods OLD NEW: compares the classes of the jars of two folders, jar by jar, by what they declare and not by the order
 * in which they declare it: for each class its header, its fields, and each method, by its name, descriptor and code.
 * It prints each class that one side lacks, and each method that is only in one (GONE, ADDED), has other code (CHANGED) or other
 * access flags alone (FLAGS), and a count of all.
 */
public class SameMethods {
    static Map<String, Map<String, String>> read(Path jar) throws IOException {
        Map<String, Map<String, String>> out = new TreeMap<>();
        try (ZipFile z = new ZipFile(jar.toFile())) {
            for (Enumeration<? extends ZipEntry> e = z.entries(); e.hasMoreElements();) {
                ZipEntry x = e.nextElement();
                byte[] b = z.getInputStream(x).readAllBytes();
                Map<String, String> parts = new TreeMap<>();
                out.put(x.getName(), parts);
                if (!x.getName().endsWith(".class")) { parts.put("bytes", Arrays.toString(b)); continue; }
                new ClassReader(b).accept(new ClassVisitor(Opcodes.ASM9) {
                    public void visit(int v, int a, String n, String s, String su, String[] i) { parts.put("header", v + " " + a + " " + n + " " + su + " " + Arrays.toString(i)); }
                    public FieldVisitor visitField(int a, String n, String d, String s, Object v) { parts.put("field " + n, a + " " + d + " " + v); return null; }
                    public MethodVisitor visitMethod(int a, String n, String d, String s, String[] ex) {
                        Textifier t = new Textifier();
                        return new MethodVisitor(Opcodes.ASM9, new TraceMethodVisitor(t)) {
                            public void visitEnd() {
                                super.visitEnd();
                                StringWriter w = new StringWriter(); PrintWriter p = new PrintWriter(w); t.print(p); p.flush();
                                if (parts.put("method " + n + d, a + "\n" + w) != null) System.out.println("TWICE " + n + d);
                            }
                        };
                    }
                }, ClassReader.SKIP_DEBUG | ClassReader.SKIP_FRAMES);
            }
        }
        return out;
    }

    static void jars(Path at, Path root, Map<String, Path> out) throws IOException {
        try (DirectoryStream<Path> d = Files.newDirectoryStream(at)) {
            for (Path p : d) {
                if (Files.isDirectory(p) && !Files.isSymbolicLink(p)) jars(p, root, out);
                else if (p.toString().endsWith(".jar") && p.getParent().getFileName().toString().equals("bytecode_cache") || p.endsWith("expanded.jar")) out.put(root.relativize(p).toString(), p);
            }
        }
    }

    public static void main(String[] a) throws IOException {
        Map<String, Path> olds = new TreeMap<>(), news = new TreeMap<>();
        jars(Paths.get(a[0]), Paths.get(a[0]), olds);
        jars(Paths.get(a[1]), Paths.get(a[1]), news);
        int classes = 0, methods = 0, differ = 0;
        for (String j : olds.keySet()) if (!news.containsKey(j)) { System.out.println("ONLY OLD " + j); differ++; }
        for (String j : news.keySet()) {
            if (!olds.containsKey(j)) { System.out.println("ONLY NEW " + j); differ++; continue; }
            if (Files.size(olds.get(j)) == 0 && Files.size(news.get(j)) == 0) continue;
            Map<String, Map<String, String>> o = read(olds.get(j)), n = read(news.get(j));
            for (String c : o.keySet()) if (!n.containsKey(c)) { System.out.println("ONLY OLD " + j + " " + c); differ++; }
            for (String c : n.keySet()) {
                classes++;
                if (!o.containsKey(c)) { System.out.println("ONLY NEW " + j + " " + c); differ++; continue; }
                Map<String, String> x = o.get(c), y = n.get(c);
                for (String k : x.keySet()) if (!y.containsKey(k)) { System.out.println("GONE " + c + " " + k); differ++; }
                for (String k : y.keySet()) {
                    methods++;
                    if (!x.containsKey(k)) { System.out.println("ADDED " + c + " " + k); differ++; }
                    else if (!x.get(k).equals(y.get(k))) {
                        boolean flags = k.startsWith("method ") && x.get(k).substring(x.get(k).indexOf('\n')).equals(y.get(k).substring(y.get(k).indexOf('\n')));
                        System.out.println((flags ? "FLAGS " : "CHANGED ") + c + " " + k);
                        differ++;
                    }
                }
            }
        }
        System.out.println("TOTAL jars " + news.size() + ", classes " + classes + ", methods and fields " + methods + ", differences " + differ);
    }
}
