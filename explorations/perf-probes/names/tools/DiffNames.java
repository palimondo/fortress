/* DiffNames <old class path> <new class path> <jar> ...: sets the readers and writers of compiled names of two builds
 * against each other.  Every name in the constant pools of the jars' class files, and every entry's name, goes through
 * each function of both builds, and every difference is printed.  Each name that the new build reads must also come
 * back as it was: its text, and its spelling in the class file. */
import java.io.*;
import java.lang.reflect.*;
import java.net.*;
import java.util.*;
import java.util.jar.*;

public class DiffNames {
    static Class<?>[] load(String cp, String... names) throws Exception {
        List<URL> urls = new ArrayList<URL>();
        for (String p : cp.split(":")) urls.add(new File(p).toURI().toURL());
        ClassLoader l = new URLClassLoader(urls.toArray(new URL[0]), ClassLoader.getPlatformClassLoader());
        Class<?>[] cs = new Class<?>[names.length];
        System.clearProperty("I_can_haz_classloader");
        for (int i = 0; i < names.length; i++) cs[i] = Class.forName(names[i], true, l);
        return cs;
    }
    static Object call(Method m, Object on, Object... args) throws Exception {
        try { return m.invoke(on, args); }
        catch (InvocationTargetException e) { return "!" + e.getCause().getClass().getSimpleName(); }
    }
    static final String RT = "com.sun.fortress.runtimeSystem.";
    static int differences = 0, compared = 0;
    static Map<String, Integer> perCheck = new TreeMap<String, Integer>();
    static void same(String what, String name, Object a, Object b) {
        compared++;
        if (!Objects.equals(a, b)) {
            differences++;
            Integer n = perCheck.get(what); perCheck.put(what, n == null ? 1 : n + 1);
            if (n == null || n < 12) System.out.println("DIFFERENT " + what + "\n  name " + name + "\n  old  " + a + "\n  new  " + b);
        }
    }

    public static void main(String[] args) throws Exception {
        PrintStream out = new PrintStream(System.out, true, "UTF-8"); System.setOut(out);
        String[] names = { RT + "Naming", RT + "InstantiationMap", RT + "InstantiatingClassloader", RT + "Flatten",
                           "com.sun.fortress.compiler.nativeInterface.SignatureParser", RT + "RTHelpers" };
        Class<?>[] o = load(args[0], names), n = load(args[1], names);
        Class<?> cn = Class.forName(RT + "CompiledName", true, n[0].getClassLoader());
        Set<String> classNames = new TreeSet<String>(), members = new TreeSet<String>(), descs = new TreeSet<String>(), strings = new TreeSet<String>();
        for (int i = 2; i < args.length; i++) read(new File(args[i]), classNames, members, descs, strings);
        System.out.println(classNames.size() + " class names, " + members.size() + " member names, " + descs.size() + " descriptors, " + strings.size() + " strings");

        Class<?> S = String.class;
        String[] spelled = { "mangleFortressIdentifier", "demangleFortressIdentifier", "mangleMemberName" };
        Method[] om = new Method[3], nm = new Method[3];
        for (int i = 0; i < 3; i++) { om[i] = o[0].getMethod(spelled[i], S); nm[i] = n[0].getMethod(spelled[i], S); }
        Method odm = o[0].getMethod("demangleMethodSignature", S), ndm = n[0].getMethod("demangleMethodSignature", S);
        Method omm = o[0].getMethod("mangleMethodSignature", S), nmm = n[0].getMethod("mangleMethodSignature", S);
        Method ome = o[0].getMethod("mangleMethodSignature", S, StringBuilder.class, boolean.class), nme = n[0].getMethod("mangleMethodSignature", S, StringBuilder.class, boolean.class);
        Method readName = cn.getMethod("read", S), text = cn.getMethod("text"), kind = cn.getMethod("kind"), argTexts = cn.getMethod("argumentTexts"),
               brackets = cn.getMethod("hasBrackets"), isDesc = cn.getMethod("isDescriptorClass"), ofClass = cn.getMethod("ofClass", S);
        Method oldTemplate = o[2].getMethod("genericTemplateName", S, char.class, char.class, ArrayList.class);
        Method oldFunction = o[2].getDeclaredMethod("functionTemplateName", S, ArrayList.class); oldFunction.setAccessible(true);
        Method newTemplate = n[2].getMethod("templateName", cn);
        Object oldLoader = o[2].getField("ONLY").get(null);
        Method oldArgs = o[5].getMethod("extractStringParameters", S);
        String[] flat = { "tupleParameter", "spreadParameter", "parameterCount" };

        // several sets of static arguments, among them a tuple, (), a size and an operator
        String RR64 = "com/sun/fortress/compiler/runtimeValues/FRR64", ZZ32 = "com/sun/fortress/compiler/runtimeValues/FZZ32";
        String[] params = { "T", "E", "R", "I", "F", "G", "U", "L", "s0", "s1", "b0", "b1", "n", "m", "k", "\u261d", "L1", "L2", "A", "B", "K", "X", "ODOT", "OPLUS" };
        List<Map<String, String>> maps = new ArrayList<Map<String, String>>();
        String[] sizes = { "0", "3", "17" };
        String[] types = { RR64, "Tuple\u27e6" + ZZ32 + "," + ZZ32 + "\u27e7", "\u2603", "fortress/FortressLibrary$Maybe\u27e6Arrow\u27e6" + ZZ32 + ",\u2603\u27e7\u27e7", "List$List\u27e6X\u27e7" };
        for (int v = 0; v < types.length; v++) {
            Map<String, String> m = new HashMap<String, String>();
            for (int p = 0; p < params.length; p++)
                m.put(params[p], p >= 8 && p <= 14 ? sizes[(v + p) % 3] : p >= 22 ? "+" : types[(v + p) % types.length]);
            maps.add(m);
        }
        List<Object> omaps = new ArrayList<Object>(), nmaps = new ArrayList<Object>();
        for (Map<String, String> m : maps) { omaps.add(o[1].getConstructor(Map.class).newInstance(m)); nmaps.add(n[1].getConstructor(Map.class).newInstance(m)); }

        Map<String, Integer> kinds = new TreeMap<String, Integer>();
        for (String s : classNames) {
            String p = (String) om[1].invoke(null, s);
            same("demangle", s, p, nm[1].invoke(null, s));
            same("mangle", s, om[0].invoke(null, p), nm[0].invoke(null, p));
            same("mangled back", s, s, nm[0].invoke(null, p));
            Object c = readName.invoke(null, p);
            same("read back", s, p, text.invoke(c));
            String dotted = s.replace('/', '.');
            same("read from the JVM's name", s, p, text.invoke(ofClass.invoke(null, dotted)));
            String k = kind.invoke(c).toString();
            Integer q = kinds.get(k); kinds.put(k, q == null ? 1 : q + 1);
            // the loader's choice, as it was made on the dotted name
            same("the loader's choice", s, oldChoice(dotted, p), newChoice(k, (Boolean) isDesc.invoke(c)));
            boolean ox = p.indexOf('\u27e6') >= 0, angle = p.indexOf('\u276e') >= 0;
            if (k.equals("GENERIC_FUNCTION")) {
                ArrayList<String> a = new ArrayList<String>();
                same("a generic function's template", s, oldFunction.invoke(oldLoader, p, a), newTemplate.invoke(null, c));
                same("a generic function's arguments", s, a.equals(Arrays.asList("")) ? new ArrayList<String>() : a, argTexts.invoke(c));
            } else if (!k.equals("CLOSURE") && (ox || angle)) {
                ArrayList<String> a = new ArrayList<String>();
                same("a template", s, oldTemplate.invoke(null, p, ox ? '\u27e6' : '\u276e', ox ? '\u27e7' : '\u276f', a), newTemplate.invoke(null, c));
                same("the arguments", s, a.equals(Arrays.asList("")) ? new ArrayList<String>() : a, argTexts.invoke(c));
            } else if (k.equals("CLOSURE")) {
                same("a closure's arguments", s, oldArgs.invoke(null, p), argTexts.invoke(c));
            }
            for (int v = 0; v < maps.size(); v++) {
                same("getTypeName", s, map(omaps.get(v), "getTypeName", s), map(nmaps.get(v), "getTypeName", s));
                same("getFieldDesc", s, map(omaps.get(v), "getFieldDesc", "L" + s + ";"), map(nmaps.get(v), "getFieldDesc", "L" + s + ";"));
            }
        }
        Set<String> cuts = new TreeSet<String>();
        for (String s : members) {
            String p = (String) om[1].invoke(null, s);
            same("a member demangled", s, p, nm[1].invoke(null, s));
            same("a member mangled", s, om[2].invoke(null, p), nm[2].invoke(null, p));
            for (int v = 0; v < maps.size(); v++) {
                same("getMethodName", s, map(omaps.get(v), "getMethodName", s), map(nmaps.get(v), "getMethodName", s));
                // the old reader cut a name at a comma outside its brackets, as an overloaded set's has one
                Object cut = map(omaps.get(v), "getName", s), whole = map(nmaps.get(v), "getName", s);
                if (!cut.equals(whole) && cut.equals(p.substring(0, Math.max(p.indexOf(','), 0))) && whole.equals(p)) cuts.add(s);
                else same("getName", s, cut, whole);
            }
        }
        for (String s : descs) {
            boolean method = s.startsWith("(");
            String p = (String) odm.invoke(null, s);
            same("a descriptor demangled", s, p, ndm.invoke(null, s));
            same("a descriptor mangled", s, omm.invoke(null, p), nmm.invoke(null, p));
            StringBuilder oe = new StringBuilder(), ne = new StringBuilder();
            same("a descriptor erased", s, ome.invoke(null, p, oe, true), nme.invoke(null, p, ne, true));
            same("the erased unions", s, oe.toString(), ne.toString());
            for (int v = 0; v < maps.size(); v++) {
                String f = method ? "getMethodDesc" : "getFieldDesc";
                same(f, s, map(omaps.get(v), f, s), map(nmaps.get(v), f, s));
                if (method) {
                    Object d = map(omaps.get(v), f, s);
                    for (String fl : flat)
                        same(fl, (String) d, call(o[3].getMethod(fl, S), null, d), call(n[3].getMethod(fl, S), null, d));
                }
            }
            if (method) {
                same("the parameters", s, sp(o[4], p, "getJVMArguments"), sp(n[4], p, "getJVMArguments"));
                same("the result", s, sp(o[4], p, "getJVMResult"), sp(n[4], p, "getJVMResult"));
            }
        }
        int inStrings = 0;
        for (String s : strings) {
            if (s.indexOf('\u27e6') < 0) continue;
            inStrings++;
            same("a string read back", s, s, text.invoke(readName.invoke(null, s)));
        }
        System.out.println("kinds of the class names: " + kinds + "; names in string constants: " + inStrings + "; sets' names that only the old reader cuts at a comma: " + cuts.size());
        System.out.println("TOTAL " + compared + " comparisons, " + differences + " differences " + perCheck);
        System.exit(differences == 0 ? 0 : 1);
    }
    static Object map(Object m, String f, String s) throws Exception { return call(m.getClass().getMethod(f, String.class), m, s); }
    static Object sp(Class<?> c, String d, String f) throws Exception {
        try { return c.getMethod(f).invoke(c.getConstructor(String.class).newInstance(d)).toString(); }
        catch (InvocationTargetException e) { return "refused"; }
    }

    /* What InstantiatingClassloader.loadClassHoldingLock did with a class of this name before CompiledName. */
    static String oldChoice(String name, String dename) {
        boolean ox = between(name, '\u27e6', '\u27e7'), angle = between(name, '\u276e', '\u276f');
        if (name.startsWith("Tuple*")) return "TUPLE_DESCRIPTOR";
        if (name.startsWith("Arrow*")) return "ARROW_DESCRIPTOR";
        if (name.contains("\u2699")) return "GENERIC_FUNCTION";
        if (name.contains("\u2709")) return "CLOSURE";
        if (ox || angle) {
            String stem = dename.substring(0, dename.indexOf(ox ? '\u27e6' : '\u276e'));
            String[][] t = { { "Arrow", "ARROW" }, { "AbstractArrow", "ABSTRACT_ARROW" }, { "WrappedArrow", "WRAPPED_ARROW" }, { "Tuple", "TUPLE" },
                             { "ConcreteTuple", "CONCRETE_TUPLE" }, { "AnyTuple", "ANY_TUPLE" }, { "AnyConcreteTuple", "ANY_CONCRETE_TUPLE" }, { "Union", "UNION" } };
            for (String[] x : t) if (x[0].equals(stem)) return x[1];
            return "INSTANCE";
        }
        return name.endsWith("$RTTIc") ? "descriptor" : "plain";
    }
    static boolean between(String s, char l, char r) { int i = s.indexOf(l), j = s.indexOf(r); return i != -1 && j != -1 && i < j; }
    static String newChoice(String k, boolean descriptor) {
        if (k.equals("INTERSECTION")) return "INSTANCE";
        if (k.equals("CLASS") || k.equals("WORD") || k.equals("VOID") || k.equals("SIZE") || k.equals("OPEN_SIZE")) return descriptor ? "descriptor" : "plain";
        return k;
    }

    static void read(File jar, Set<String> classNames, Set<String> members, Set<String> descs, Set<String> strings) throws IOException {
        JarFile jf = new JarFile(jar);
        for (Enumeration<JarEntry> es = jf.entries(); es.hasMoreElements(); ) {
            JarEntry e = es.nextElement();
            if (!e.getName().endsWith(".class")) continue;
            classNames.add(e.getName().substring(0, e.getName().length() - 6));
            DataInputStream in = new DataInputStream(new BufferedInputStream(jf.getInputStream(e)));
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
            for (int k = 1; k < n; k++) {
                if (tag[k] == 7) { String s = (String) cp[(Integer) cp[k]]; if (!s.startsWith("[")) classNames.add(s); }
                else if (tag[k] == 8) strings.add((String) cp[(Integer) cp[k]]);
                else if (tag[k] == 12) { int[] a = (int[]) cp[k]; members.add((String) cp[a[0]]); descs.add((String) cp[a[1]]); }
            }
            in.readUnsignedShort(); in.readUnsignedShort(); in.readUnsignedShort();
            for (int i = in.readUnsignedShort(); i > 0; i--) in.readUnsignedShort();
            for (int kind = 0; kind < 2; kind++)
                for (int m = in.readUnsignedShort(); m > 0; m--) {
                    in.readUnsignedShort();
                    members.add((String) cp[in.readUnsignedShort()]);
                    descs.add((String) cp[in.readUnsignedShort()]);
                    for (int a = in.readUnsignedShort(); a > 0; a--) { in.readUnsignedShort(); in.skipBytes(in.readInt()); }
                }
            in.close();
        }
        jf.close();
    }
}
