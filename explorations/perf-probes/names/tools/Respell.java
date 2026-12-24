/* Respell [-Dslash=true] [-Dsets=true] <the old build and its ASM, as a class path> <a folder of old jars> <the same folder of
 * the new build>: takes each jar of a bytecode_cache and each expanded.jar of the first folder, at any depth, spells each name in its class
 * files as the Naming class on the class path does, entry by entry, and compares the result, byte by byte, with the class
 * files of the new build.  Equal bytes show that the change of the spelling changed nothing else.  A text that is no name
 * stays, but for the two rewritings that a property switches on (rewritten). */
import java.io.*;
import java.util.*;
import java.util.jar.*;
import java.util.regex.*;
import com.sun.fortress.runtimeSystem.*;

public class Respell {
    static java.lang.reflect.Method oldDemangle, oldDemangleSig;
    static String cls(String s) throws Exception { return s.startsWith("[") ? s : Naming.mangleFortressIdentifier(rewritten((String) oldDemangle.invoke(null, s))); }
    static String mem(String s) throws Exception { return s.startsWith("<") ? s : Naming.mangleMemberName(rewritten((String) oldDemangle.invoke(null, s))); }
    /* The class loader spells a local variable's name once more when it stamps a class (MethodInstantiater.visitLocalVariable). */
    static String local(String s) throws Exception {
        String t = (String) oldDemangle.invoke(null, s);
        return t.startsWith("\\") ? Naming.mangleMemberName(mem(t)) : mem(s);
    }
    static String desc(String s) throws Exception { return Naming.mangleMethodSignature(rewritten((String) oldDemangleSig.invoke(null, s))); }
    /* -Dslash=true: the name of a generic function that holds a slash is escaped in memory (R-1636), C\u2699$\\=a\\|b\u27e6T\u27e7...
     * -Dsets=true: a set with a generic member no longer parts its members by a middle dot, nor writes a dot in them as a
     * star: f{a\u00b7b\u2726fss} is f{a,b.fss}. */
    static final Pattern FUNCTION = Pattern.compile("(\u2699\\$(?:[^\u261d\u27e6]*\u261d)?)([^\u27e6\u2709\u261d]*/[^\u27e6\u2709\u261d]*)\u27e6"), SET = Pattern.compile("\\{[^{}]*\u00b7[^{}]*\\}");
    static String rewritten(String s) {
        if (Boolean.getBoolean("slash")) s = FUNCTION.matcher(s).replaceAll(m -> Matcher.quoteReplacement(m.group(1) + Naming.mangleIdentifier(m.group(2)) + "\u27e6"));
        if (Boolean.getBoolean("sets")) s = SET.matcher(s).replaceAll(m -> Matcher.quoteReplacement(m.group().replace('\u00b7', ',').replace('\u2726', '.')));
        return s;
    }

    public static void main(String[] a) throws Exception {
        System.setOut(new PrintStream(System.out, true, "UTF-8"));
        List<java.net.URL> u = new ArrayList<java.net.URL>();
        for (String p : a[0].split(":")) u.add(new File(p).toURI().toURL());
        Class<?> old = Class.forName("com.sun.fortress.runtimeSystem.Naming", true, new java.net.URLClassLoader(u.toArray(new java.net.URL[0]), ClassLoader.getPlatformClassLoader()));
        oldDemangle = old.getMethod("demangleFortressIdentifier", String.class); oldDemangleSig = old.getMethod("demangleMethodSignature", String.class);
        int jars = 0, classes = 0, differ = 0, only = 0;
        List<String> fs = new ArrayList<String>();
        java.nio.file.Path top = new File(a[1]).toPath();
        try (java.util.stream.Stream<java.nio.file.Path> all = java.nio.file.Files.walk(top)) {
            all.map(p -> top.relativize(p).toString()).filter(p -> p.endsWith("expanded.jar") || p.matches("(.*/)?bytecode_cache/[^/]*\\.jar")).sorted().forEach(fs::add);
        }
        for (String path : fs) {
            File f = new File(a[1], path), g = new File(a[2], path);
            if (!g.exists()) { System.out.println("NO JAR " + g); differ++; continue; }
            jars++;
            JarFile x = new JarFile(f), y = new JarFile(g);
            Set<String> seen = new HashSet<String>();
            int d = 0, n = 0;
            for (Enumeration<JarEntry> es = x.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                String name = e.getName();
                int dot = name.lastIndexOf('.');
                String other = cls(name.substring(0, dot)) + name.substring(dot);
                seen.add(other);
                JarEntry o = y.getJarEntry(other);
                n++;
                if (o == null) { only++; if (only < 9) System.out.println("   not in the other jar: " + other); continue; }
                byte[] b = x.getInputStream(e).readAllBytes(), c = y.getInputStream(o).readAllBytes();
                if (name.endsWith(".class")) b = respell(b);
                if (!Arrays.equals(b, c)) { d++; if (d < 4) System.out.println("   differs: " + other + " " + b.length + " " + c.length); }
            }
            for (Enumeration<JarEntry> es = y.entries(); es.hasMoreElements(); ) { String s = es.nextElement().getName(); if (!seen.contains(s)) { only++; if (only < 9) System.out.println("   only in the other jar: " + s); } }
            System.out.println((d == 0 ? "same   " : "DIFFER ") + path + ": " + n + " entries, " + d + " differ; the jar " + f.length() + " -> " + g.length() + " bytes");
            classes += n; differ += d;
        }
        System.out.println("TOTAL " + jars + " jars, " + classes + " entries, " + differ + " differ, " + only + " in one only");
    }

    static byte[] respell(byte[] b) throws Exception {
        DataInputStream in = new DataInputStream(new ByteArrayInputStream(b));
        in.readInt(); in.readInt();
        int n = in.readUnsignedShort();
        Object[] cp = new Object[n]; int[] tag = new int[n]; int[] at = new int[n + 1];
        for (int k = 1; k < n; k++) {
            at[k] = b.length - in.available();
            int t = tag[k] = in.readUnsignedByte();
            switch (t) {
            case 1: cp[k] = in.readUTF(); break;
            case 3: case 4: in.readInt(); break;
            case 5: case 6: in.readLong(); k++; at[k] = -1; break;
            case 7: case 8: case 16: case 19: case 20: cp[k] = in.readUnsignedShort(); break;
            case 9: case 10: case 11: case 17: case 18: in.readInt(); break;
            case 12: cp[k] = new int[] { in.readUnsignedShort(), in.readUnsignedShort() }; break;
            case 15: in.readUnsignedByte(); in.readUnsignedShort(); break;
            default: throw new IOException("tag " + t);
            }
        }
        int end = b.length - in.available();
        int[] use = new int[n];
        for (int k = 1; k < n; k++) {
            if (tag[k] == 7) use[(Integer) cp[k]] = 1;
            else if (tag[k] == 12) { int[] x = (int[]) cp[k]; if (use[x[0]] == 0) use[x[0]] = 3; use[x[1]] = 2; }
        }
        in.readUnsignedShort(); in.readUnsignedShort(); in.readUnsignedShort();
        for (int i = in.readUnsignedShort(); i > 0; i--) in.readUnsignedShort();
        for (int kind = 0; kind < 2; kind++)
            for (int m = in.readUnsignedShort(); m > 0; m--) {
                in.readUnsignedShort();
                int x = in.readUnsignedShort(); if (use[x] == 0) use[x] = 3;
                use[in.readUnsignedShort()] = 2;
                for (int q = in.readUnsignedShort(); q > 0; q--) {
                    String an = (String) cp[in.readUnsignedShort()]; int l = in.readInt();
                    if (!an.equals("Code")) { in.skipBytes(l); continue; }
                    in.readUnsignedShort(); in.readUnsignedShort(); in.skipBytes(in.readInt());
                    in.skipBytes(8 * in.readUnsignedShort());
                    for (int c = in.readUnsignedShort(); c > 0; c--) {
                        String cn = (String) cp[in.readUnsignedShort()]; int cl = in.readInt();
                        if (!cn.equals("LocalVariableTable")) { in.skipBytes(cl); continue; }
                        for (int r = in.readUnsignedShort(); r > 0; r--) { in.readUnsignedShort(); in.readUnsignedShort(); int v = in.readUnsignedShort(); if (use[v] == 0) use[v] = 4; use[in.readUnsignedShort()] = 2; in.readUnsignedShort(); }
                    }
                }
            }
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        DataOutputStream out = new DataOutputStream(o);
        out.write(b, 0, 10);
        for (int k = 1; k < n; k++) {
            if (at[k] < 0) continue;
            int next = end;
            for (int j = k + 1; j < n; j++) if (at[j] > 0) { next = at[j]; break; }
            if (tag[k] != 1) { out.write(b, at[k], next - at[k]); continue; }
            String s = (String) cp[k];
            out.writeByte(1);
            out.writeUTF(use[k] == 1 ? cls(s) : use[k] == 2 ? desc(s) : use[k] == 3 ? mem(s) : use[k] == 4 ? local(s) : rewritten(s));
        }
        out.write(b, end, b.length - end);
        return o.toByteArray();
    }
}
