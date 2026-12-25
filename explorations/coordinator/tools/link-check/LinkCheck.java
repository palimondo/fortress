import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.regex.Pattern;
import java.util.zip.*;
import org.objectweb.asm.*;
import org.objectweb.asm.tree.*;
import org.objectweb.asm.tree.analysis.*;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.Naming;

/**
 * Reads class files, loads none, and lists what the JVM would refuse if a program came to it: a call or a field that
 * leads nowhere, a class of which an object can be made and that has no body for a method of its interfaces, and a
 * method that the JVM's verifier refuses. README.md beside this file says what each kind of finding means;
 * link-check.sh runs it.
 *
 * LinkCheck [-o FILE] [-known FILE] TO-CHECK... -- MAY-CALL...
 *
 * An argument is a jar or a folder. The classes before the -- are checked, against all of them, those after the -- and
 * the JDK's. Where two places hold one name, the first counts, as on a class path. -o writes every case to FILE, one on a
 * line: "new" or the row of the -known file that holds it, the finding, the case in words, and the case in the JVM's names.
 */
public class LinkCheck implements Opcodes {

    // ---- The classes ------------------------------------------------------------------------------------------

    /** What a class file declares. */
    static final class C {
        String name, sup;
        String[] itf;
        int acc;
        byte[] bytes;                       // of a class to check
        Set<String> params;                 // of a template: the static parameters, which its code names as classes
        final Map<String, Integer> methods = new HashMap<>(), fields = new HashMap<>();
        boolean isInterface() { return (acc & ACC_INTERFACE) != 0; }
        boolean canBeMade() { return (acc & (ACC_ABSTRACT | ACC_INTERFACE)) == 0; }
    }

    /** By the class's name, and a template also by its file's name, whose brackets are empty: Box⟦⟧ for Box⟦T⟧. */
    static final Map<String, C> classes = new HashMap<>();
    static final List<C> toCheck = new ArrayList<>();
    static final Set<String> notInJdk = new HashSet<>();

    static final char LEFT = Naming.LEFT_OXFORD_CHAR, RIGHT = Naming.RIGHT_OXFORD_CHAR;                   // around static arguments
    static final char OPR_LEFT = Naming.LEFT_HEAVY_ANGLE_CHAR, OPR_RIGHT = Naming.RIGHT_HEAVY_ANGLE_CHAR; // around operators, in a descriptor's name

    static void add(byte[] bytes, String file, boolean check) {
        ClassReader r = new ClassReader(bytes);
        C c = new C();
        c.name = r.getClassName(); c.sup = r.getSuperName(); c.itf = r.getInterfaces(); c.acc = r.getAccess();
        boolean template = file.contains("" + LEFT + RIGHT) || file.contains("" + OPR_LEFT + OPR_RIGHT);
        if (classes.containsKey(template ? file : c.name)) return;
        List<String> twice = new ArrayList<>();
        r.accept(new ClassVisitor(ASM9) {
            public MethodVisitor visitMethod(int a, String n, String d, String s, String[] e) {
                Spelled m = template ? stamped(n, d) : new Spelled(n, d);
                if (c.methods.put(m.name + m.desc, a) != null) twice.add(n);
                return null;
            }
            public FieldVisitor visitField(int a, String n, String d, String s, Object v) {
                Spelled f = template ? stamped(n, d) : new Spelled(n, d);
                if (c.fields.put(f.name + ":" + f.desc, a) != null) twice.add(n);
                return null;
            }
        }, ClassReader.SKIP_CODE);
        if (template) {
            classes.put(file, c);
            c.params = new HashSet<>(arguments(c.name));
        }
        classes.putIfAbsent(c.name, c);
        if (!check) return;
        c.bytes = bytes;
        toCheck.add(c);
        for (String m : twice) found("CLASS FILE", outline(m) + " twice in " + outline(c.name), plain(c.name) + " declares " + plain(m) + " twice", c.name + " : " + m);
    }

    /** A member's name and descriptor. */
    record Spelled(String name, String desc) { }

    /**
     * A member of a template as stamping writes it. The template keeps a union or an intersection in a descriptor, since the
     * type can name a static parameter; stamping makes it Object, and its text a part of the member's name, but for a
     * constructor's (ManglingClassWriter.erases). So no class that the JVM loads holds the member as the template spells it.
     */
    static Spelled stamped(String name, String desc) {
        if (!desc.contains(Naming.UNION + LEFT) && !desc.contains(Naming.INTERSECTION + LEFT)) return new Spelled(name, desc);
        StringBuilder text = new StringBuilder();
        String erased = Naming.mangleMethodSignature(Naming.demangleMethodSignature(desc), text, true);
        return new Spelled(text.length() == 0 || Naming.pointyDelimitedInitMethod(name) ? name : Naming.mangleMemberName(Naming.demangleFortressIdentifier(name) + text), erased);
    }

    /** The types of a frame, or of a stack, likewise. */
    static List<Object> stamped(List<Object> types) {
        if (types != null) types.replaceAll(t -> t instanceof String s && stamped("", "L" + s + ";").desc.equals("Ljava/lang/Object;") ? "java/lang/Object" : t);
        return types;
    }

    static void stamped(ClassNode template) {
        for (MethodNode m : template.methods) {
            Spelled d = stamped(m.name, m.desc);
            m.name = d.name; m.desc = d.desc;
            for (AbstractInsnNode i : m.instructions) {
                if (i instanceof MethodInsnNode x) { Spelled u = stamped(x.name, x.desc); x.name = u.name; x.desc = u.desc; }
                else if (i instanceof FieldInsnNode x) { Spelled u = stamped(x.name, x.desc); x.name = u.name; x.desc = u.desc; }
                else if (i instanceof FrameNode x) { x.local = stamped(x.local); x.stack = stamped(x.stack); }
            }
        }
    }

    /** The class of that name, or null. */
    static C get(String n) {
        C c = classes.get(n);
        if (c != null || n.indexOf(LEFT) >= 0 || notInJdk.contains(n)) return c;
        try (InputStream in = ClassLoader.getPlatformClassLoader().getResourceAsStream(n + ".class")) {
            if (in != null) { add(in.readAllBytes(), n, false); return classes.get(n); }
        } catch (IOException e) { throw new UncheckedIOException(e); }
        notInJdk.add(n);
        return null;
    }

    /** What stands between the first brackets of a name, X⟦A,B⟧..., or ❮ ❯ where it has no ⟦ ⟧. */
    static List<String> arguments(String n) {
        List<String> out = new ArrayList<>();
        boolean opr = n.indexOf(LEFT) < 0;
        char open = opr ? OPR_LEFT : LEFT, close = opr ? OPR_RIGHT : RIGHT;
        int left = n.indexOf(open), depth = 0, start = left + 1;
        for (int i = left; i >= 0 && i < n.length(); i++) {
            char ch = n.charAt(i);
            if (ch == open) depth++;
            if (ch == close && --depth == 0) { if (i > start) out.add(n.substring(start, i)); break; }
            if (ch == ',' && depth == 1) { out.add(n.substring(start, i)); start = i + 1; }
        }
        return out;
    }

    static final Map<String, Optional<String>> templateFiles = new HashMap<>();
    /**
     * The name of the file of the template from which the class loader makes the class n, or null where n has no static
     * arguments: what genericTemplateName and functionTemplateName of InstantiatingClassloader answer.
     */
    static String templateFile(String n) {
        return templateFiles.computeIfAbsent(n, k -> {
            String d = Naming.demangleFortressIdentifier(k);
            boolean opr = d.indexOf(LEFT) < 0;
            int left = d.indexOf(opr ? OPR_LEFT : LEFT);
            int right = d.contains(Naming.GEAR) ? d.indexOf(Naming.ENVELOPE) - 1 : d.lastIndexOf(opr ? OPR_RIGHT : RIGHT);
            if (left < 0 || right < left) return Optional.empty();
            return Optional.of(Naming.mangleFortressIdentifier(d.substring(0, left + 1) + d.substring(right)));
        }).orElse(null);
    }

    static final Set<String> WRITTEN_BY_THE_LOADER = Set.of("Arrow", "AbstractArrow", "WrappedArrow", "Tuple", "ConcreteTuple", "AnyTuple", "AnyConcreteTuple", "Union");

    /** Whether the class loader writes the class n from its name alone. */
    static boolean writtenByTheLoader(String n) {
        if (n.startsWith(Naming.TUPLE_RTTI_TAG) || n.startsWith(Naming.ARROW_RTTI_TAG)) return true;
        if (n.contains(Naming.ENVELOPE) && !n.contains(Naming.GEAR)) return true;
        String t = templateFile(n);
        return t != null && t.indexOf(LEFT) > 0 && WRITTEN_BY_THE_LOADER.contains(Naming.demangleFortressIdentifier(t.substring(0, t.indexOf(LEFT))));
    }

    // ---- What the JVM does with a name ------------------------------------------------------------------------

    /** Where a member that code names is declared, or why no place is given. */
    record Member(C owner, int acc) { }
    static final Member NONE = new Member(null, 0), NOT_KNOWN = new Member(null, 1);

    static Member findField(String n, String key) {
        C c = get(n);
        if (c == null) return NOT_KNOWN;
        Integer a = c.fields.get(key);
        if (a != null) return new Member(c, a);
        boolean unknown = false;
        List<String> above = new ArrayList<>(List.of(c.itf));
        if (c.sup != null) above.add(c.sup);
        for (String i : above) { Member m = findField(i, key); if (m.owner != null) return m; unknown |= m == NOT_KNOWN; }
        return unknown ? NOT_KNOWN : NONE;
    }

    static Member findMethod(String n, String key) {
        boolean unknown = false;
        for (String k = n; k != null; ) {
            C c = get(k);
            if (c == null) { unknown = true; break; }
            Integer a = c.methods.get(key);
            if (a != null) return new Member(c, a);
            k = c.sup;
        }
        Member some = NONE;
        for (String i : interfaces(n)) {
            C c = get(i);
            if (c == null) { unknown = true; continue; }
            Integer a = c.methods.get(key);
            if (a == null || (a & (ACC_PRIVATE | ACC_STATIC)) != 0) continue;
            if (some == NONE || (a & ACC_ABSTRACT) == 0) some = new Member(c, a);
        }
        return some != NONE ? some : unknown ? NOT_KNOWN : NONE;
    }

    static final Map<String, Set<String>> interfacesOf = new HashMap<>();
    /** Every interface above n, through its superclasses too. */
    static Set<String> interfaces(String n) {
        Set<String> known = interfacesOf.get(n);
        if (known != null) return known;
        Set<String> out = new LinkedHashSet<>();
        interfacesOf.put(n, out);                                   // a circle ends here
        C c = get(n);
        if (c == null) return out;
        for (String i : c.itf) { out.add(i); out.addAll(interfaces(i)); }
        if (c.sup != null) out.addAll(interfaces(c.sup));
        return out;
    }

    /** What the JVM says when the abstract method key is called on an object of class n; "" where it finds a body. */
    static String selected(String n, String key) {
        for (String k = n; k != null; ) {
            C c = get(k);
            if (c == null) return "";
            Integer a = c.methods.get(key);
            if (a != null && (a & (ACC_PRIVATE | ACC_STATIC)) == 0) return (a & ACC_ABSTRACT) == 0 ? "" : "AbstractMethodError";
            k = c.sup;
        }
        List<String> with = new ArrayList<>();
        for (String i : interfaces(n)) {
            C c = get(i);
            if (c == null) continue;
            Integer a = c.methods.get(key);
            if (a != null && (a & (ACC_PRIVATE | ACC_STATIC)) == 0) with.add(i);
        }
        int bodies = 0;
        for (String i : with) {
            boolean below = false;                                  // another interface of the list extends this one
            for (String j : with) below |= !j.equals(i) && interfaces(j).contains(i);
            if (!below && (get(i).methods.get(key) & ACC_ABSTRACT) == 0) bodies++;
        }
        return bodies == 1 ? "" : bodies == 0 ? "AbstractMethodError" : "IncompatibleClassChangeError";
    }

    // ---- The findings -----------------------------------------------------------------------------------------

    /** One place where a finding was met, in Fortress's words and in the JVM's. */
    record Case(String text, String raw) { }

    /** One kind of finding at one member, and its cases. */
    static final class Finding {
        final String key;
        final List<Case> cases = new ArrayList<>();
        Finding(String key) { this.key = key; }
    }
    static final Map<String, Finding> findings = new TreeMap<>();
    /** What is right as it is, by its rule, and how often it was met. */
    static final Map<String, Integer> asItIs = new TreeMap<>();
    static final Set<String> notHere = new TreeSet<>();
    static int calls, notMade, verified, canBeMade;

    static void found(String kind, String what, String text, String raw) {
        String key = kind + ": " + what;
        findings.computeIfAbsent(key, Finding::new).cases.add(new Case(text, raw));
    }

    static final String LIBRARIES = "fortress/(FortressLibrary|FortressBuiltin|CompilerLibrary|CompilerBuiltin|AnyType)\\$";

    /** A name without the escapes that the JVM's names need. */
    static String spelled(String n) {
        String escapes = "|,?%^_}{!-", signs = "/.;$<>][:\\";       // Naming.SF_ESCAPES and SF_TRANSLATES
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < n.length(); i++) {
            char ch = n.charAt(i);
            if (ch == '\\' && i + 1 < n.length()) {
                char e = n.charAt(++i);
                if (e != '=') b.append(escapes.indexOf(e) >= 0 ? signs.charAt(escapes.indexOf(e)) : "\\" + e);
            } else b.append(ch);
        }
        return b.toString();
    }

    /** The name of a class or a member in Fortress's words. */
    static String plain(String n) {
        return spelled(n).replace(Naming.RT_VALUES_PKG + "F", "").replaceAll(LIBRARIES, "")
                .replaceAll("[A-Za-z0-9/]+" + Naming.GEAR + "\\$([A-Za-z0-9]+\\$)?", "").replaceAll(Naming.ENVELOPE + "\\$.*", "")
                .replace("" + LEFT, "[\\").replace("" + RIGHT, "\\]").replace(",", ", ");
    }

    static String plain(Type t) { return plain(t.getClassName().replace('.', '/')); }

    static String plain(String method, String desc) {
        StringJoiner j = new StringJoiner(", ", plain(method) + "(", "): " + plain(Type.getReturnType(desc)));
        for (Type t : Type.getArgumentTypes(desc)) j.add(plain(t));
        return j.toString();
    }

    /** A name in Fortress's words without its static arguments. */
    static String outline(String n) {
        StringBuilder b = new StringBuilder();
        int depth = 0;
        for (char ch : n.toCharArray()) {
            if (ch == LEFT || ch == OPR_LEFT) depth++;
            if (depth == 0) b.append(ch);
            if (ch == RIGHT || ch == OPR_RIGHT) depth--;
        }
        return plain(b.toString());
    }

    // ---- One class --------------------------------------------------------------------------------------------

    static final String COERCION = "coerce" + Naming.GENERATED;     // coerce✎T, a coercion into T
    static final String NATIVE = "native/";                         // before the name of a wrapper of a Java class (nativewrapper_cache/)
    static final String PAWN = "\u2659";                            // m♙, a declaration's own method beside the dispatch method m

    /** A call of a method by one of its own name: a dispatch method's of a declaration's own method (♙), or a forwarder's. */
    record Same(int op, String owner, String key) { }
    static final Map<String, List<Same>> sameName = new HashMap<>();
    /** The classes of which code of another name calls each abstract method, and the templates of which code calls a method, by its name and its number of parameters; each with a caller. */
    static final Map<String, Map<String, String>> calledOf = new HashMap<>(), calledOfTemplate = new HashMap<>();
    /** Code of the method of c that names the class name. */
    record Named(C c, String method, String desc, String name) { }
    /** The templates that read a number of a numeral's coercion as if it were an object: its own class, or a task's. And who names each template. */
    static final Set<String> numberAsObject = new TreeSet<>();
    static final Map<String, List<Named>> namedBy = new HashMap<>();

    /** The code outside a numeral's coercion that names the template t, straight or through the coercion's own class. */
    static List<Named> users(String t, Set<String> seen) {
        List<Named> out = new ArrayList<>();
        if (seen.add(t)) for (Named n : namedBy.getOrDefault(t, List.of())) {
            String by = templateFile(n.c.name);
            if (by != null && n.c.name.contains(COERCION)) out.addAll(users(by, seen)); else out.add(n);
        }
        return out;
    }

    static String at(C c, String method, String desc) { return "\tin " + c.name + "." + method + desc; }
    static String in(C c, String method) { return ", in " + (method.equals(Naming.APPLIED_METHOD) ? "" : plain(method) + " of ") + plain(c.name); }

    static void check(C c) {
        ClassNode n = new ClassNode();
        try { new ClassReader(c.bytes).accept(n, ClassReader.EXPAND_FRAMES); }
        catch (RuntimeException e) { found("CLASS FILE", outline(c.name), plain(c.name) + " cannot be read: " + e, c.name + " : " + e); return; }
        if (c.params != null) stamped(n);
        C s = c.sup == null ? null : named(c, "its header", "", c.sup);
        if (s != null && (s.isInterface() || (s.acc & ACC_FINAL) != 0))
            found("CLASS FILE", outline(c.name) + " extends " + outline(s.name), plain(c.name) + " extends " + plain(s.name) + (s.isInterface() ? ", an interface" : ", which is final"), c.name + " extends " + s.name);
        for (String i : c.itf) {
            C t = named(c, "its header", "", i);
            if (t != null && !t.isInterface()) found("CLASS FILE", outline(c.name) + " implements " + outline(i), plain(c.name) + " implements " + plain(i) + ", a class", c.name + " implements " + i);
        }
        for (MethodNode m : n.methods) {
            never = neverReached(m);
            for (AbstractInsnNode i : m.instructions) reference(c, m, i);
            for (TryCatchBlockNode t : m.tryCatchBlocks) if (t.type != null) named(c, m.name, m.desc, t.type);
            if ((m.access & (ACC_ABSTRACT | ACC_NATIVE)) != 0) continue;
            verified++;
            String refused = new Verifier(c, m).verify();
            if (refused != null) found("VERIFIER", outline(m.name) + " of " + outline(c.name), plain(m.name, m.desc) + " of " + plain(c.name) + ": " + refused, refused + at(c, m.name, m.desc));
        }
    }

    /** The abstract methods above c for which an object of c finds no body. */
    static void bodies(C c) {
        if (!c.canBeMade() || c.params != null) return;
        canBeMade++;
        Map<String, C> open = new TreeMap<>();
        for (String i : interfaces(c.name)) abstracts(get(i), open);
        for (C k = c; k != null; k = k.sup == null ? null : get(k.sup)) abstracts(k, open);
        for (Map.Entry<String, C> e : open.entrySet()) {
            String s = selected(c.name, e.getKey());
            if (s.isEmpty()) continue;
            String m = e.getKey().substring(0, e.getKey().indexOf('(')), d = e.getKey().substring(m.length());
            String by = caller(c.name, m, d);
            String rule = by != null ? null : m.endsWith(PAWN) ? "abstract methods of a name with " + PAWN + " that nothing read calls"
                        : atElements(c.name, m, d) ? "abstract methods at a tuple's elements, beside the method at the tuple, that nothing read calls" : null;
            if (rule != null) { asItIs.merge(rule, 1, Integer::sum); continue; }
            found("NO BODY", outline(m) + " of " + outline(e.getValue().name),
                  plain(c.name) + " has no " + plain(m, d) + (by == null ? ", which nothing read calls" : ", called in " + plain(by)) + (s.startsWith("Abs") ? "" : "; it inherits two"),
                  c.name + " : " + e.getKey() + " of " + e.getValue().name + (by == null ? " not called " : " called in " + by + " ") + s);
        }
    }

    /** Whether an interface above n declares the method m also at one tuple, whose elements desc takes one by one (runtimeSystem.Flatten). */
    static boolean atElements(String n, String m, String desc) {
        for (String i : interfaces(n)) if (get(i) != null) for (String k : get(i).methods.keySet()) if (k.startsWith(m + "(")) {
            String d = Naming.demangleFortressDescriptor(k.substring(m.length()));
            if (Flatten.tupleParameter(d) != null && Naming.mangleFortressDescriptor(Flatten.spreadParameter(d)).equals(desc)) return true;
        }
        return false;
    }

    static void abstracts(C c, Map<String, C> out) {
        if (c != null) for (Map.Entry<String, Integer> m : c.methods.entrySet()) if ((m.getValue() & ACC_ABSTRACT) != 0) out.put(m.getKey(), c);
    }

    static String own(String method) { return method.endsWith(PAWN) ? method.substring(0, method.length() - 1) : method; }

    /** Code that calls the method on an object of class n, or null. */
    static String caller(String n, String method, String desc) {
        Set<String> above = new LinkedHashSet<>(interfaces(n));
        for (String k = n; k != null; k = get(k) == null ? null : get(k).sup) above.add(k);
        Map<String, String> by = calledOf.getOrDefault(method + desc, Map.of()), byTemplate = calledOfTemplate.getOrDefault(method + Flatten.parameterCount(desc), Map.of());
        for (String o : above) if (by.containsKey(o)) return by.get(o);
        if (!byTemplate.isEmpty()) for (String o : above) { String t = templateFile(o); if (t != null && byTemplate.containsKey(t)) return byTemplate.get(t); }
        return calledByItsName(n, method, method + desc);
    }

    record Body(C of, String key) { }

    /** Among the methods that n has under this name, and those of the name that they call in turn, one that calls the method key; or null. */
    static String calledByItsName(String n, String method, String key) {
        Deque<Body> todo = new ArrayDeque<>();
        Set<String> found = new HashSet<>();
        for (C k = get(n); k != null; k = k.sup == null ? null : get(k.sup))
            for (Map.Entry<String, Integer> m : k.methods.entrySet())
                if (m.getKey().startsWith(own(method) + "(") && (m.getValue() & (ACC_ABSTRACT | ACC_STATIC)) == 0 && found.add(m.getKey())) todo.add(new Body(k, m.getKey()));
        Set<Body> seen = new HashSet<>();
        while (!todo.isEmpty()) {
            Body at = todo.poll();
            if (!seen.add(at)) continue;
            for (Same s : sameName.getOrDefault(at.of.name + "." + at.key, List.of())) {
                boolean direct = s.op == INVOKESTATIC || s.op == INVOKESPECIAL;
                if (!direct && s.key.equals(key)) return at.key.substring(0, at.key.indexOf('(')) + " of " + at.of.name;
                Member t = findMethod(direct ? s.owner : n, s.key);
                if (t.owner != null && (t.acc & ACC_ABSTRACT) == 0) todo.add(new Body(t.owner, s.key));
            }
        }
        return null;
    }

    /** What the code generator writes for the loader to replace, which stands for no component. */
    static final Set<String> NO_COMPONENT = Set.of(Naming.magicInterpClass, Naming.INTERSECTION);

    /** The class n that the method of c names, or null where nothing can be said of it. A name of no class is a finding. */
    static C named(C c, String method, String desc, String n) {
        while (n.startsWith("[")) n = n.substring(1);
        if (n.endsWith(";")) n = n.substring(1, n.length() - 1);
        if (n.length() <= 1) return null;                           // an array of the JVM's own numbers
        String t = templateFile(n);
        if (t != null && (n.contains(COERCION) || n.contains("$task")) && !t.equals(templateFile(c.name))) namedBy.computeIfAbsent(t, k -> new ArrayList<>()).add(new Named(c, method, desc, n));
        C k = get(n);
        if (k != null) return k;
        if (c.params != null && (c.params.contains(n) || n.equals(Naming.magicInterpClass))) return null;   // the loader puts a class or a number here
        if (writtenByTheLoader(n)) { notMade++; return null; }
        if (t != null && classes.containsKey(t)) { notMade++; return null; }
        String component = component(n);
        if (get(component) == null && !NO_COMPONENT.contains(component)) { notHere.add(component); return null; }
        found("NO CLASS", outline(n), plain(n) + in(c, method), n + at(c, method, desc));
        return null;
    }

    /** The class of the component to which the class n belongs. */
    static String component(String n) {
        String d = Naming.demangleFortressIdentifier(n);
        int end = d.length();
        for (int i : new int[] { d.indexOf(LEFT), d.indexOf(OPR_LEFT), d.indexOf(Naming.GEAR) }) if (i > 0) end = Math.min(end, i);
        d = d.substring(0, end);
        int dollar = d.indexOf('$', d.lastIndexOf('/') + 1);
        return Naming.mangleFortressIdentifier(dollar > 0 ? d.substring(0, dollar) : d);
    }

    /** The calls of the method being read in an arm that no object reaches. */
    static Set<AbstractInsnNode> never = Set.of();

    static boolean isBelow(String a, String b) {
        for (String k = a; k != null; k = get(k) == null ? null : get(k).sup) if (k.equals(b)) return true;
        return interfaces(a).contains(b);
    }

    /**
     * A dispatch method is a row of arms: each tests its arguments' classes, and calls one declaration. The calls of an arm
     * whose tests hold only where those of an earlier arm hold too. Two declarations with the same parameter types, one of
     * them abstract, give such an arm.
     */
    static Set<AbstractInsnNode> neverReached(MethodNode m) {
        Map<Integer, String> declared = new HashMap<>(), tests = new HashMap<>();
        int at = (m.access & ACC_STATIC) == 0 ? 1 : 0;
        for (Type t : Type.getArgumentTypes(m.desc)) { if (t.getSort() == Type.OBJECT) declared.put(at, t.getInternalName()); at += t.getSize(); }
        List<Map<Integer, String>> earlier = new ArrayList<>();
        List<AbstractInsnNode> calls = new ArrayList<>();
        Set<AbstractInsnNode> out = Collections.newSetFromMap(new IdentityHashMap<>());
        AbstractInsnNode one = null, two = null;                    // the instructions before this one
        boolean plain = true;                                       // whether the arm tests nothing but classes
        for (AbstractInsnNode i : m.instructions) {
            int op = i.getOpcode();
            if (op < 0) continue;
            if (op == IFEQ && one instanceof TypeInsnNode x && x.getOpcode() == INSTANCEOF && two instanceof VarInsnNode v) tests.put(v.var, x.desc);
            else if (i instanceof JumpInsnNode) plain = false;
            else if (i instanceof MethodInsnNode) calls.add(i);
            else if (op == ARETURN) {
                for (Map<Integer, String> e : earlier) {
                    boolean holds = true;
                    for (Map.Entry<Integer, String> t : e.entrySet()) { String k = tests.getOrDefault(t.getKey(), declared.get(t.getKey())); holds &= k != null && isBelow(k, t.getValue()); }
                    if (holds) out.addAll(calls);
                }
                if (plain) earlier.add(tests);
                tests = new HashMap<>(); calls.clear(); plain = true;
            }
            two = one; one = i;
        }
        return out;
    }

    /** The use of a member by the method m of c. */
    record Use(C c, MethodNode m, String owner, String name, String desc) {
        void found(String kind, String why) {
            boolean call = desc.startsWith("(");
            LinkCheck.found(kind, outline(name) + " of " + outline(owner),
                            why + (call ? plain(name, desc) : plain(name) + ": " + plain(Type.getType(desc))) + " of " + plain(owner) + in(c, m.name),
                            owner + "." + name + (call ? "" : ":") + desc + at(c, m.name, m.desc));
        }
    }

    static void reference(C c, MethodNode m, AbstractInsnNode i) {
        if (i instanceof MethodInsnNode x) {
            if (x.owner.startsWith("[")) return;
            calls++;
            int op = x.getOpcode();
            C o = named(c, m.name, m.desc, x.owner);
            boolean same = own(x.name).equals(own(m.name));
            if (same && !never.contains(x)) sameName.computeIfAbsent(c.name + "." + m.name + m.desc, k -> new ArrayList<>()).add(new Same(op, x.owner, x.name + x.desc));
            if (o == null) {
                String t = !same && (op == INVOKEINTERFACE || op == INVOKEVIRTUAL) ? templateFile(x.owner) : null;
                if (t != null) calledOfTemplate.computeIfAbsent(x.name + Flatten.parameterCount(x.desc), k -> new HashMap<>()).putIfAbsent(t, m.name + " of " + c.name);
                return;
            }
            Member t = findMethod(x.owner, x.name + x.desc);
            Use u = new Use(c, m, x.owner, x.name, x.desc);
            if (t == NONE && !x.owner.equals("java/lang/invoke/MethodHandle")) u.found("NO METHOD", "");
            if (t.owner == null) return;
            boolean isStatic = (t.acc & ACC_STATIC) != 0;
            if (!same && (t.acc & ACC_ABSTRACT) != 0 && (op == INVOKEINTERFACE || op == INVOKEVIRTUAL)) calledOf.computeIfAbsent(x.name + x.desc, k -> new HashMap<>()).putIfAbsent(x.owner, m.name + " of " + c.name);
            if (x.itf != o.isInterface()) u.found("WRONG CALL", (o.isInterface() ? "a call for a class, of an interface: " : "a call for an interface, of a class: "));
            if ((op == INVOKESTATIC) != isStatic) u.found("WRONG CALL", (isStatic ? "a call on an object, of a method without one: " : "a call without an object, of an object's method: "));
            if (op == INVOKESPECIAL && (t.acc & ACC_ABSTRACT) != 0) u.found("WRONG CALL", "a direct call of an abstract method: ");
            allowed(u, o, t);
        } else if (i instanceof FieldInsnNode x) {
            calls++;
            int op = x.getOpcode();
            if (c.params != null && op == GETSTATIC && x.name.equals(Naming.RTTI_SINGLETON)) {
                // In a template, the read of a type's descriptor stands for the call that the loader writes (MethodInstantiater.rttiReference).
                String rtti = RIGHT + Naming.RTTI_CLASS_SUFFIX;
                if (x.owner.endsWith(rtti)) { named(c, m.name, m.desc, x.owner.substring(0, x.owner.length() - rtti.length() + 1)); return; }
                if (get(x.owner) == null && c.params.contains(x.owner.substring(x.owner.lastIndexOf('$') + 1))) { numberAsObject.add(templateFile(c.name)); return; }
            }
            C o = named(c, m.name, m.desc, x.owner);
            if (o == null) return;
            Member t = findField(x.owner, x.name + ":" + x.desc);
            Use u = new Use(c, m, x.owner, x.name, x.desc);
            if (t == NONE) u.found("NO FIELD", "");
            if (t.owner == null) return;
            boolean isStatic = op == GETSTATIC || op == PUTSTATIC;
            if (isStatic != ((t.acc & ACC_STATIC) != 0)) u.found("WRONG CALL", (isStatic ? "a use without an object, of an object's field: " : "a use on an object, of a field without one: "));
            if ((op == PUTSTATIC || op == PUTFIELD) && (t.acc & ACC_FINAL) != 0 && !(t.owner.name.equals(c.name) && m.name.equals(isStatic ? "<clinit>" : "<init>"))) u.found("NOT ALLOWED", "a write of a final field: ");
            allowed(u, o, t);
        } else if (i instanceof TypeInsnNode x) {
            C o = named(c, m.name, m.desc, x.desc);
            if (o != null && x.getOpcode() == NEW && !o.canBeMade()) found("WRONG CALL", "new of " + outline(x.desc), "an object made of " + plain(x.desc) + ", which is abstract" + in(c, m.name), x.desc + at(c, m.name, m.desc));
        } else if (i instanceof MultiANewArrayInsnNode x) named(c, m.name, m.desc, x.desc);
        else if (i instanceof LdcInsnNode x && x.cst instanceof Type t && t.getSort() != Type.METHOD) named(c, m.name, m.desc, t.getInternalName());
        else if (i instanceof InvokeDynamicInsnNode x) {
            List<Handle> hs = new ArrayList<>(List.of(x.bsm));
            for (Object a : x.bsmArgs) if (a instanceof Handle h) hs.add(h);
            for (Handle h : hs) {
                calls++;
                C o = named(c, m.name, m.desc, h.getOwner());
                if (o != null && h.getTag() >= H_INVOKEVIRTUAL && findMethod(h.getOwner(), h.getName() + h.getDesc()) == NONE)
                    new Use(c, m, h.getOwner(), h.getName(), h.getDesc()).found("NO METHOD", "");
            }
        }
    }

    static String folder(String n) { int b = n.indexOf(LEFT), s = (b < 0 ? n : n.substring(0, b)).lastIndexOf('/'); return s < 0 ? "" : n.substring(0, s); }

    static void allowed(Use u, C named, Member t) {
        C c = u.c;
        if (c.name.startsWith(NATIVE) && (t.acc & ACC_PUBLIC) == 0) {       // the wrapper wraps every method, and an import java takes the public ones alone
            asItIs.merge("wrappers of a Java method that is not public, which no program can import", 1, Integer::sum);
            return;
        }
        if ((t.acc & ACC_PRIVATE) != 0 && !t.owner.name.equals(c.name)) u.found("NOT ALLOWED", "private: ");
        else if ((t.acc & (ACC_PUBLIC | ACC_PROTECTED | ACC_PRIVATE)) == 0 && !folder(c.name).equals(folder(t.owner.name))) u.found("NOT ALLOWED", "not public, and of another package: ");
        if ((named.acc & ACC_PUBLIC) == 0 && !folder(c.name).equals(folder(named.name))) u.found("NOT ALLOWED", "of a class that is not public, and of another package: ");
    }

    // ---- The JVM's verifier -----------------------------------------------------------------------------------

    /** An object that no constructor has initialized yet: at is the new that made it, or null for this in a constructor. */
    static final class Fresh extends BasicValue {
        final AbstractInsnNode at;
        Fresh(Type t, AbstractInsnNode at) { super(t); this.at = at; }
        @Override public boolean equals(Object o) { return o instanceof Fresh f && f.at == at; }
        @Override public int hashCode() { return 1; }
        @Override public String toString() { return super.toString() + " before its constructor"; }
    }

    /**
     * The check of a method by its types, as the JVM makes it (JVM specification, 4.10.1): one pass over the
     * instructions, which takes the types at the target of each branch from the frames that the class file holds.
     */
    static final class Verifier extends SimpleVerifier {
        final C c;
        final MethodNode m;
        final Type self;
        AbstractInsnNode now;

        Verifier(C c, MethodNode m) {
            super(ASM9, Type.getObjectType(c.name), c.sup == null ? null : Type.getObjectType(c.sup), null, c.isInterface());
            this.c = c; this.m = m; this.self = Type.getObjectType(c.name);
        }

        /** The reason why the JVM refuses the method, or null. */
        String verify() {
            String s;
            try { s = run(); }
            catch (AnalyzerException e) { s = e.getMessage(); }
            catch (IndexOutOfBoundsException e) { s = "a value is taken from an empty stack, or the stack or the locals are too small"; }
            if (s == null) return null;
            int line = -1, n = 0;
            for (AbstractInsnNode i = now; i != null; i = i.getPrevious()) { if (line < 0 && i instanceof LineNumberNode l) line = l.line; if (i.getOpcode() >= 0) n++; }
            return spelled(s) + ", at " + (now instanceof MethodInsnNode x ? "the call of " + plain(x.name, x.desc) + ", " : "") + "instruction " + n + (line < 0 ? "" : ", line " + line);
        }

        record Guard(int start, int end, Frame<BasicValue> frame, BasicValue caught) { }

        String run() throws AnalyzerException {
            Map<AbstractInsnNode, FrameNode> frames = new IdentityHashMap<>();
            for (AbstractInsnNode i : m.instructions) if (i instanceof FrameNode f) frames.put(real(f), f);
            if (frames.containsKey(null)) return "a frame stands past the end of the code";
            List<Guard> guards = new ArrayList<>();
            for (TryCatchBlockNode t : m.tryCatchBlocks) {
                FrameNode h = frames.get(real(t.handler));
                now = real(t.handler);
                if (h == null) return "a handler has no frame";
                guards.add(new Guard(m.instructions.indexOf(t.start), m.instructions.indexOf(t.end), frame(h), new BasicValue(Type.getObjectType(t.type == null ? "java/lang/Throwable" : t.type))));
            }
            Frame<BasicValue> cur = first();
            int index = -1;
            for (AbstractInsnNode i : m.instructions) {
                index++;
                if (i.getOpcode() < 0) continue;
                now = i;
                FrameNode declared = frames.get(i);
                if (declared != null) {
                    Frame<BasicValue> f = frame(declared);
                    String s = cur == null ? null : fits(cur, f);
                    if (s != null) return s;
                    cur = f;
                } else if (cur == null) return "no frame after a jump";
                for (Guard g : guards) if (index >= g.start && index < g.end) {
                    if (g.frame.getStackSize() != 1 || !below(g.caught, g.frame.getStack(0))) return "a handler's frame does not hold what it catches";
                    String s = localsFit(cur, g.frame);
                    if (s != null) return "at a handler, " + s;
                }
                if (i.getOpcode() == RETURN) for (int k = 0; k < cur.getLocals(); k++)
                    if (cur.getLocal(k) instanceof Fresh f && f.at == null) return "a constructor returns before it has called another";
                Fresh made = null;
                if (i instanceof MethodInsnNode x && x.name.equals("<init>")) {
                    if (!(cur.getStack(cur.getStackSize() - 1 - Type.getArgumentTypes(x.desc).length) instanceof Fresh f)) return "a constructor is called on an object that one has initialized";
                    made = f;
                }
                cur.execute(i, this);
                if (made != null) {
                    BasicValue done = new BasicValue(made.getType());
                    for (int k = 0; k < cur.getLocals(); k++) if (made.equals(cur.getLocal(k))) cur.setLocal(k, done);
                    for (int k = 0; k < cur.getStackSize(); k++) if (made.equals(cur.getStack(k))) cur.setStack(k, done);
                }
                int slots = 0;                                      // a long or a double takes two, which Frame does not count
                for (int k = 0; k < cur.getStackSize(); k++) slots += cur.getStack(k).getSize();
                if (slots > m.maxStack) return "the stack is too small";
                List<LabelNode> to = new ArrayList<>();
                if (i instanceof JumpInsnNode j) to.add(j.label);
                if (i instanceof TableSwitchInsnNode s) { to.addAll(s.labels); to.add(s.dflt); }
                if (i instanceof LookupSwitchInsnNode s) { to.addAll(s.labels); to.add(s.dflt); }
                for (LabelNode l : to) {
                    FrameNode f = frames.get(real(l));
                    String s = f == null ? "its target has no frame" : fits(cur, frame(f));
                    if (s != null) return "at a branch, " + s;
                }
                int op = i.getOpcode();
                if (op == GOTO || op == ATHROW || op >= IRETURN && op <= RETURN || op == TABLESWITCH || op == LOOKUPSWITCH) cur = null;
            }
            return cur == null ? null : "the code runs past its end";
        }

        static AbstractInsnNode real(AbstractInsnNode i) { while (i != null && i.getOpcode() < 0) i = i.getNext(); return i; }

        /** The frame at the method's start. */
        Frame<BasicValue> first() {
            Frame<BasicValue> f = new Frame<>(m.maxLocals, m.maxStack);
            int k = 0;
            if ((m.access & ACC_STATIC) == 0) f.setLocal(k++, m.name.equals("<init>") ? new Fresh(self, null) : new BasicValue(self));
            for (Type t : Type.getArgumentTypes(m.desc)) { f.setLocal(k++, newValue(t)); if (t.getSize() == 2) f.setLocal(k++, BasicValue.UNINITIALIZED_VALUE); }
            while (k < m.maxLocals) f.setLocal(k++, BasicValue.UNINITIALIZED_VALUE);
            f.setReturn(newReturnTypeValue(Type.getReturnType(m.desc)));
            return f;
        }

        Frame<BasicValue> frame(FrameNode n) {
            Frame<BasicValue> f = first();
            int k = 0;
            for (Object o : n.local) { BasicValue v = value(o); f.setLocal(k++, v); if (v.getSize() == 2) f.setLocal(k++, BasicValue.UNINITIALIZED_VALUE); }
            while (k < m.maxLocals) f.setLocal(k++, BasicValue.UNINITIALIZED_VALUE);
            for (Object o : n.stack) f.push(value(o));
            return f;
        }

        BasicValue value(Object o) {
            if (o == TOP) return BasicValue.UNINITIALIZED_VALUE;
            if (o == INTEGER) return BasicValue.INT_VALUE;
            if (o == FLOAT) return BasicValue.FLOAT_VALUE;
            if (o == LONG) return BasicValue.LONG_VALUE;
            if (o == DOUBLE) return BasicValue.DOUBLE_VALUE;
            if (o == NULL) return new BasicValue(NULL_TYPE);
            if (o == UNINITIALIZED_THIS) return new Fresh(self, null);
            if (o instanceof LabelNode l) { TypeInsnNode x = (TypeInsnNode) real(l); return new Fresh(Type.getObjectType(x.desc), x); }
            return new BasicValue(Type.getObjectType((String) o));
        }

        String fits(Frame<BasicValue> a, Frame<BasicValue> b) {
            if (a.getStackSize() != b.getStackSize()) return "the stack holds " + a.getStackSize() + " values and the frame there " + b.getStackSize();
            for (int k = 0; k < a.getStackSize(); k++) if (!below(a.getStack(k), b.getStack(k))) return "the stack holds " + a.getStack(k) + " and the frame there " + b.getStack(k);
            return localsFit(a, b);
        }
        String localsFit(Frame<BasicValue> a, Frame<BasicValue> b) {
            for (int k = 0; k < a.getLocals(); k++) if (!below(a.getLocal(k), b.getLocal(k))) return "local " + k + " holds " + a.getLocal(k) + " and the frame there " + b.getLocal(k);
            return null;
        }

        /** Whether a value a can stand where the type is b's. */
        static boolean below(BasicValue a, BasicValue b) {
            if (b == BasicValue.UNINITIALIZED_VALUE) return true;
            if (a == BasicValue.UNINITIALIZED_VALUE) return false;
            if (a instanceof Fresh || b instanceof Fresh) return a.equals(b);
            Type s = a.getType(), t = b.getType();
            if (t.getSort() < Type.ARRAY || s.getSort() < Type.ARRAY) return s.equals(t);
            return s.equals(NULL_TYPE) || !t.equals(NULL_TYPE) && LinkCheck.below(s, t);
        }

        @Override protected boolean isSubTypeOf(BasicValue v, BasicValue expected) { return v instanceof Fresh && expected == BasicValue.REFERENCE_VALUE || below(v, expected); }

        @Override public BasicValue newOperation(AbstractInsnNode i) throws AnalyzerException {
            return i instanceof TypeInsnNode x && x.getOpcode() == NEW ? new Fresh(Type.getObjectType(x.desc), x) : super.newOperation(i);
        }
        @Override public BasicValue unaryOperation(AbstractInsnNode i, BasicValue a) throws AnalyzerException {
            if (i.getOpcode() == ATHROW && !below(a, new BasicValue(Type.getObjectType("java/lang/Throwable")))) throw new AnalyzerException(i, "a throw of " + a);
            return super.unaryOperation(i, a);
        }
        @Override public BasicValue binaryOperation(AbstractInsnNode i, BasicValue a, BasicValue b) throws AnalyzerException {
            if (i.getOpcode() == PUTFIELD && a instanceof Fresh f && f.at == null && ((FieldInsnNode) i).owner.equals(c.name)) a = new BasicValue(self);
            return super.binaryOperation(i, a, b);
        }
        @Override public BasicValue ternaryOperation(AbstractInsnNode i, BasicValue array, BasicValue at, BasicValue v) throws AnalyzerException {
            if (i.getOpcode() != AASTORE) return super.ternaryOperation(i, array, at, v);
            Type t = array.getType();                               // the JVM looks at the element's own type when it stores it
            boolean refs = t != null && (t.equals(NULL_TYPE) || t.getSort() == Type.ARRAY && t.getDescriptor().length() > 2);
            if (!refs || !BasicValue.INT_VALUE.equals(at) || !below(v, BasicValue.REFERENCE_VALUE)) throw new AnalyzerException(i, "a store of " + v + " in " + array);
            return null;
        }
        @Override public BasicValue naryOperation(AbstractInsnNode i, List<? extends BasicValue> vs) throws AnalyzerException {
            if (i instanceof MethodInsnNode x && x.name.equals("<init>")) {
                Fresh f = (Fresh) vs.get(0);
                if (f.at == null ? !(x.owner.equals(c.name) || x.owner.equals(c.sup)) : !f.getType().getInternalName().equals(x.owner)) throw new AnalyzerException(i, "a constructor of another class");
                List<BasicValue> w = new ArrayList<>(vs);
                w.set(0, new BasicValue(Type.getObjectType(x.owner)));
                vs = w;
            }
            return super.naryOperation(i, vs);
        }
    }

    /** Whether the verifier takes a reference of type s for one of type t. What is not known passes. */
    static boolean below(Type s, Type t) {
        if (s.equals(t) || t.getInternalName().equals("java/lang/Object")) return true;
        if (t.getSort() == Type.ARRAY) {
            if (s.getSort() != Type.ARRAY) return false;
            Type a = Type.getType(s.getDescriptor().substring(1)), b = Type.getType(t.getDescriptor().substring(1));
            return a.getSort() < Type.ARRAY || b.getSort() < Type.ARRAY ? a.equals(b) : below(a, b);
        }
        C to = get(t.getInternalName());
        if (to == null || to.isInterface()) return true;            // of an interface, the JVM looks at the call, not here
        if (s.getSort() == Type.ARRAY) return false;
        for (String k = s.getInternalName(); k != null; ) {
            if (k.equals(to.name)) return true;
            C c = get(k);
            if (c == null) return true;
            k = c.sup;
        }
        return false;
    }

    // ---- The run ----------------------------------------------------------------------------------------------

    static void read(String p, boolean check) throws IOException {
        File f = new File(p);
        if (f.isDirectory()) {
            try (var all = Files.walk(f.toPath())) {
                for (Path q : (Iterable<Path>) all.sorted()::iterator) {
                    String n = f.toPath().relativize(q).toString();
                    if (n.endsWith(".class")) add(Files.readAllBytes(q), n.substring(0, n.length() - 6), check);
                }
            }
        } else if (f.length() > 0) try (ZipFile z = new ZipFile(f, StandardCharsets.UTF_8)) {      // a failed compile leaves a jar of no bytes
            for (var e = z.entries(); e.hasMoreElements(); ) {
                ZipEntry x = e.nextElement();
                String n = x.getName();
                if (n.endsWith(".class")) add(z.getInputStream(x).readAllBytes(), n.substring(0, n.length() - 6), check);
            }
        } catch (ZipException e) { found("CLASS FILE", f.getName(), f.getName() + " cannot be read: " + e.getMessage(), p + " : " + e.getMessage()); }
    }

    record Known(String row, Pattern line) { }

    static String times(int n) { return n == 1 ? "once" : String.format("%,d times", n); }

    public static void main(String[] a) throws Exception {
        PrintStream out = new PrintStream(new FileOutputStream(FileDescriptor.out), true, "UTF-8");
        long t0 = System.nanoTime();
        boolean check = true;
        String all = null;
        List<Known> known = new ArrayList<>();
        for (int i = 0; i < a.length; i++) switch (a[i]) {
            case "--" -> check = false;
            case "-o" -> all = a[++i];
            case "-known" -> { for (String l : Files.readAllLines(Path.of(a[++i]))) if (!l.isBlank() && !l.startsWith("#")) known.add(new Known(l.split("\t")[0], Pattern.compile(l.split("\t")[1]))); }
            default -> read(a[i], check);
        }
        if (toCheck.isEmpty()) { out.println("NOTHING READ: no class file in what is to be checked."); return; }
        for (C c : toCheck) check(c);
        for (C c : toCheck) bodies(c);
        for (String t : numberAsObject) {
            List<Named> by = users(t, new HashSet<>());
            if (by.isEmpty()) asItIs.merge("classes of a numeral's coercion that read a number of the numeral as an object, and that nothing read names", 1, Integer::sum);
            for (Named n : by) found("NO CLASS", "a number of the numeral in " + outline(t), plain(n.name) + in(n.c, n.method), n.name + at(n.c, n.method, n.desc));
        }
        Map<String, Integer> met = new TreeMap<>();
        Map<Finding, List<Case>> fresh = new LinkedHashMap<>();
        try (PrintStream f = all == null ? null : new PrintStream(new FileOutputStream(all), false, "UTF-8")) {
            for (Finding x : findings.values()) for (Case d : x.cases) {
                String row = known.stream().filter(y -> y.line.matcher(x.key + "\n" + d.text).find()).map(Known::row).findFirst().orElse(null);
                if (row == null) fresh.computeIfAbsent(x, k -> new ArrayList<>()).add(d); else met.merge(row, 1, Integer::sum);
                if (f != null) f.println(String.join("\t", row == null ? "new" : row, x.key, d.text.replaceAll("\\s", " "), d.raw.replaceAll("\\s", " ")));
            }
        }
        out.printf("%,d classes read, objects can be made of %,d; %,d calls and field accesses, %,d methods by the verifier's rules; %.1f s%n", toCheck.size(), canBeMade, calls, verified, (System.nanoTime() - t0) / 1e9);
        out.println("new: " + (fresh.isEmpty() ? "none" : fresh.size()));
        fresh.forEach((x, cases) -> out.println("  " + x.key + ", " + times(cases.size()) + "\n      " + cases.get(0).text));
        if (!met.isEmpty()) { StringJoiner j = new StringJoiner(", "); met.forEach((r, n) -> j.add(r + " " + times(n))); out.println("known: " + j); }
        asItIs.forEach((r, n) -> out.printf("right as it is: %,d %s%n", n, r));
        if (notMade > 0) out.printf("not checked: %,d uses of classes that the class loader makes when a program runs, and that are not among those read%n", notMade);
        if (!notHere.isEmpty()) out.println("not here: " + String.join(", ", notHere.stream().limit(6).toList()) + (notHere.size() > 6 ? " and " + (notHere.size() - 6) + " more" : ""));
    }
}
