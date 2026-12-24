/* Sizes <the old build and its ASM, as a class path> [-show] <jar> ...: with the spelling of the Naming class on the class path,
 * reads every name of the jars' class files, whose spelling is today's, spells it again, reads it back, and counts the bytes. */
import java.io.*;
import java.util.*;
import java.util.jar.*;
import com.sun.fortress.runtimeSystem.*;

public class Sizes {
    static Class<?> old;
    static java.lang.reflect.Method oldDemangle, oldDemangleSig;
    static long classBytes = 0; static long[] before = new long[4], after = new long[4];
    static int names = 0, bad = 0, longest = 0, longestOld = 0, over255 = 0, over255Old = 0, entries = 0;
    static long entryBefore = 0, entryAfter = 0;
    static Map<String, String> back = new HashMap<String, String>();
    static final String[] KIND = { "class", "descriptor", "member", "string" };
    static int u(String s) { int n = 0; for (int i = 0; i < s.length(); i++) { char c = s.charAt(i); n += c >= 1 && c < 0x80 ? 1 : c < 0x800 ? 2 : 3; } return n; }
    static String check(String p, String e, String d, boolean member) {
        names++;
        if (!p.equals(d)) { if (bad++ < 10) System.out.println("NOT READ BACK\n  " + p + "\n  " + e + "\n  " + d); }
        String q = back.put((member ? "m " : "c ") + e, p);
        if (q != null && !q.equals(p)) { bad++; System.out.println("TWO NAMES ONE SPELLING " + e); }
        for (int i = 0; i < e.length(); i++) if (".;[".indexOf(e.charAt(i)) >= 0 || member && "/<>".indexOf(e.charAt(i)) >= 0) { if (bad++ < 10) System.out.println("ILLEGAL " + e); break; }
        return e;
    }
    static String cls(String s) throws Exception {
        String p = (String) oldDemangle.invoke(null, s), e = Naming.mangleFortressIdentifier(p);
        return check(p, e, Naming.demangleFortressIdentifier(e), false);
    }
    static String mem(String s) throws Exception {
        if (s.startsWith("<")) return s;
        String p = (String) oldDemangle.invoke(null, s), e = Naming.mangleMemberName(p);
        return check(p, e, Naming.demangleFortressIdentifier(e), true);
    }
    static String desc(String s) throws Exception {
        String p = (String) oldDemangleSig.invoke(null, s), e = Naming.mangleMethodSignature(p);
        names++;
        if (!Naming.demangleMethodSignature(e).equals(p) && bad++ < 10) System.out.println("NOT READ BACK " + p + "\n  " + e);
        return e;
    }
    public static void main(String[] a) throws Exception {
        System.setOut(new PrintStream(System.out, true, "UTF-8"));
        List<java.net.URL> u = new ArrayList<java.net.URL>();
        for (String p : a[0].split(":")) u.add(new File(p).toURI().toURL());
        old = Class.forName("com.sun.fortress.runtimeSystem.Naming", true, new java.net.URLClassLoader(u.toArray(new java.net.URL[0]), ClassLoader.getPlatformClassLoader()));
        oldDemangle = old.getMethod("demangleFortressIdentifier", String.class); oldDemangleSig = old.getMethod("demangleMethodSignature", String.class);
        boolean show = false;
        for (int i = 1; i < a.length; i++) {
            if (a[i].equals("-show")) { show = true; continue; }
            JarFile jf = new JarFile(a[i]);
            for (Enumeration<JarEntry> es = jf.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                if (!e.getName().endsWith(".class")) continue;
                entries++;
                String en = e.getName().substring(0, e.getName().length() - 6), ne = cls(en);
                entryBefore += u(en); entryAfter += u(ne);
                longest = Math.max(longest, u(ne) + 7); longestOld = Math.max(longestOld, u(en) + 7);
                if (u(ne.substring(ne.lastIndexOf('/') + 1)) + 7 > 255) over255++; if (u(en.substring(en.lastIndexOf('/') + 1)) + 7 > 255) over255Old++;
                if (show && entries % 97 == 0) System.out.println("    " + ne);
                byte[] b = jf.getInputStream(e).readAllBytes();
                classBytes += b.length;
                read(new DataInputStream(new ByteArrayInputStream(b)));
            }
            jf.close();
        }
        long tb = 0, ta = 0;
        for (int k = 0; k < 4; k++) { tb += before[k]; ta += after[k]; System.out.printf("  %-11s %9d -> %9d  %5.1f%%%n", KIND[k], before[k], after[k], 100.0 * after[k] / Math.max(1, before[k])); }
        System.out.printf("  names %d (%.1f%% of the class bytes) -> %d, %.1f%%; class bytes %d -> %d, %.1f%%%n", tb, 100.0 * tb / classBytes, ta, 100.0 * ta / tb, classBytes, classBytes - tb + ta, 100.0 * (classBytes - tb + ta) / classBytes);
        System.out.printf("  %d entries: names %d -> %d bytes; the longest %d -> %d; over 255 bytes %d -> %d%n", entries, entryBefore, entryAfter, longestOld, longest, over255Old, over255);
        System.out.println("  " + names + " names read back, " + bad + " wrong");
    }
    static void read(DataInputStream in) throws Exception {
        in.readInt(); in.readInt();
        int n = in.readUnsignedShort();
        Object[] cp = new Object[n]; int[] tag = new int[n];
        for (int k = 1; k < n; k++) {
            int t = tag[k] = in.readUnsignedByte();
            switch (t) {
            case 1: cp[k] = in.readUTF(); break;
            case 3: case 4: in.readInt(); break;
            case 5: case 6: in.readLong(); k++; break;
            case 7: case 8: case 16: case 19: case 20: cp[k] = in.readUnsignedShort(); break;
            case 9: case 10: case 11: case 17: case 18: in.readInt(); break;
            case 12: cp[k] = new int[] { in.readUnsignedShort(), in.readUnsignedShort() }; break;
            case 15: in.readUnsignedByte(); in.readUnsignedShort(); break;
            default: throw new IOException("tag " + t);
            }
        }
        int[] use = new int[n]; // 1 class 2 desc 3 member 4 string
        for (int k = 1; k < n; k++) {
            if (tag[k] == 7) use[(Integer) cp[k]] = 1;
            else if (tag[k] == 12) { int[] a = (int[]) cp[k]; if (use[a[0]] == 0) use[a[0]] = 3; use[a[1]] = 2; }
            else if (tag[k] == 8 && use[(Integer) cp[k]] == 0) use[(Integer) cp[k]] = 4;
        }
        in.readUnsignedShort(); in.readUnsignedShort(); in.readUnsignedShort();
        for (int i = in.readUnsignedShort(); i > 0; i--) in.readUnsignedShort();
        for (int kind = 0; kind < 2; kind++)
            for (int m = in.readUnsignedShort(); m > 0; m--) {
                in.readUnsignedShort();
                int x = in.readUnsignedShort(); if (use[x] == 0 || use[x] == 4) use[x] = 3;
                use[in.readUnsignedShort()] = 2;
                for (int a = in.readUnsignedShort(); a > 0; a--) {
                    String an = (String) cp[in.readUnsignedShort()]; int l = in.readInt();
                    if (!an.equals("Code")) { in.skipBytes(l); continue; }
                    in.readUnsignedShort(); in.readUnsignedShort(); in.skipBytes(in.readInt());
                    in.skipBytes(8 * in.readUnsignedShort());
                    for (int c = in.readUnsignedShort(); c > 0; c--) {
                        String cn = (String) cp[in.readUnsignedShort()]; int cl = in.readInt();
                        if (!cn.equals("LocalVariableTable")) { in.skipBytes(cl); continue; }
                        for (int q = in.readUnsignedShort(); q > 0; q--) { in.readUnsignedShort(); in.readUnsignedShort(); in.readUnsignedShort(); use[in.readUnsignedShort()] = 2; in.readUnsignedShort(); }
                    }
                }
            }
        for (int k = 1; k < n; k++) {
            if (use[k] == 0 || tag[k] != 1) continue;
            String s = (String) cp[k], e;
            if (use[k] == 1) e = s.startsWith("[") ? s : cls(s);
            else if (use[k] == 2) e = desc(s);
            else if (use[k] == 3) e = mem(s);
            else { if (s.indexOf('\u27e6') < 0) continue; e = s; }
            before[use[k] - 1] += u(s); after[use[k] - 1] += u(e);
        }
    }
}
