import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.stream.*;
import java.util.zip.*;
import org.objectweb.asm.*;
import org.objectweb.asm.tree.*;

/**
 * CastDiff BASE HEAD [CLASSES...]: compares the class files of two folders of the byte oracle (oracle.sh's WORK/base and
 * WORK/head) with the casts left out: CHECKCASTs, and calls of castTo, which cast to an arrow or a tuple type.  For each
 * class whose bytes differ it says whether the two differ by casts and frames alone, and else in which methods.  Of the
 * casts it says which are gone and which are new, by the class cast to, and before which instruction each new one stands.
 * An interface needs no cast for the JVM's verifier, which takes any object at one.  CLASSES are folders and jars of the
 * run time's own classes, read to tell the interfaces.
 */
public class CastDiff implements Opcodes {
    static final Map<String, Boolean> isInterface = new HashMap<>();

    static Map<String, byte[]> read(Path root) throws IOException {
        Map<String, byte[]> out = new TreeMap<>();
        List<Path> files;
        try (Stream<Path> s = Files.walk(root)) { files = s.collect(Collectors.toList()); }
        for (Path p : files) {
            String rel = root.relativize(p).toString();
            if (rel.contains("analyzed_cache/") || rel.contains(".parts/") || !Files.isRegularFile(p)) continue;
            if (rel.endsWith(".class")) out.put(rel, Files.readAllBytes(p));
            else if (rel.endsWith(".jar"))
                try (ZipInputStream z = new ZipInputStream(Files.newInputStream(p))) {
                    for (ZipEntry e; (e = z.getNextEntry()) != null; )
                        if (e.getName().endsWith(".class")) out.put(rel + "!" + e.getName(), z.readAllBytes());
                }
        }
        return out;
    }

    static void note(byte[] b) {
        ClassReader r = new ClassReader(b);
        isInterface.put(r.getClassName(), (r.getAccess() & ACC_INTERFACE) != 0);
    }

    /** The class that an instruction casts to, or null where it is no cast. */
    static String castTo(AbstractInsnNode i) {
        if (i.getOpcode() == CHECKCAST) return ((TypeInsnNode) i).desc;
        return i instanceof MethodInsnNode && ((MethodInsnNode) i).name.equals("castTo") ? "castTo " + ((MethodInsnNode) i).owner : null;
    }

    /** A method's instructions as text, without casts, frames and line numbers, and the casts before each. */
    static final class Code {
        final List<String> insns = new ArrayList<>();
        final Map<Integer, List<String>> casts = new TreeMap<>();
        Code(MethodNode m) {
            Map<LabelNode, Integer> at = new HashMap<>();
            int n = 0;
            for (AbstractInsnNode i : m.instructions) {
                if (i instanceof LabelNode) at.put((LabelNode) i, n);
                else if (i.getOpcode() >= 0 && castTo(i) == null) n++;
            }
            for (AbstractInsnNode i : m.instructions) {
                int op = i.getOpcode();
                if (op < 0) continue;
                if (castTo(i) != null) {
                    casts.computeIfAbsent(insns.size(), k -> new ArrayList<>()).add(castTo(i));
                    continue;
                }
                String s = "" + op;
                if (i instanceof IntInsnNode) s += " " + ((IntInsnNode) i).operand;
                else if (i instanceof VarInsnNode) s += " v" + ((VarInsnNode) i).var;
                else if (i instanceof TypeInsnNode) s += " " + ((TypeInsnNode) i).desc;
                else if (i instanceof FieldInsnNode) { FieldInsnNode f = (FieldInsnNode) i; s += " " + f.owner + "." + f.name + " " + f.desc; }
                else if (i instanceof MethodInsnNode) { MethodInsnNode f = (MethodInsnNode) i; s += " " + f.owner + "." + f.name + f.desc + f.itf; }
                else if (i instanceof InvokeDynamicInsnNode) { InvokeDynamicInsnNode f = (InvokeDynamicInsnNode) i; s += " " + f.name + f.desc + f.bsm + Arrays.toString(f.bsmArgs); }
                else if (i instanceof JumpInsnNode) s += " @" + at.get(((JumpInsnNode) i).label);
                else if (i instanceof LdcInsnNode) s += " " + ((LdcInsnNode) i).cst;
                else if (i instanceof IincInsnNode) s += " v" + ((IincInsnNode) i).var + " " + ((IincInsnNode) i).incr;
                else if (i instanceof TableSwitchInsnNode) { TableSwitchInsnNode t = (TableSwitchInsnNode) i; s += " " + t.min + " " + t.max + " @" + at.get(t.dflt) + t.labels.stream().map(at::get).collect(Collectors.toList()); }
                else if (i instanceof LookupSwitchInsnNode) { LookupSwitchInsnNode t = (LookupSwitchInsnNode) i; s += " " + t.keys + " @" + at.get(t.dflt) + t.labels.stream().map(at::get).collect(Collectors.toList()); }
                else if (i instanceof MultiANewArrayInsnNode) s += " " + ((MultiANewArrayInsnNode) i).desc;
                insns.add(s);
            }
            for (TryCatchBlockNode t : m.tryCatchBlocks)
                insns.add("try " + at.get(t.start) + " " + at.get(t.end) + " " + at.get(t.handler) + " " + t.type);
        }
    }

    static String shape(ClassNode c) {
        return c.access + " " + c.name + " " + c.superName + " " + c.interfaces + " " + c.signature + " " +
            c.fields.stream().map(f -> f.access + f.name + f.desc + f.value).collect(Collectors.toList());
    }

    static ClassNode node(byte[] b) {
        ClassNode c = new ClassNode();
        new ClassReader(b).accept(c, ClassReader.SKIP_FRAMES);
        return c;
    }

    static String kind(String target) {
        if (target.startsWith("castTo ")) return "an arrow or a tuple type";
        Boolean b = isInterface.get(target);
        return b == null ? "unknown" : b ? "interface" : "class";
    }

    static void tell(String what, Map<String, Integer> m) {
        Map<String, int[]> byKind = new TreeMap<>();
        for (Map.Entry<String, Integer> e : m.entrySet()) {
            int[] n = byKind.computeIfAbsent(kind(e.getKey()), k -> new int[2]);
            n[0] += e.getValue(); n[1]++;
        }
        byKind.forEach((k, n) -> System.out.println("casts " + what + " to a target that is " + k + ": " + n[0] + ", targets " + n[1]));
        m.entrySet().stream().sorted((x, y) -> y.getValue() - x.getValue())
            .filter(e -> !kind(e.getKey()).equals("interface")).limit(60)
            .forEach(e -> System.out.println("   " + e.getValue() + " " + kind(e.getKey()) + " " + e.getKey()));
    }

    public static void main(String[] a) throws IOException {
        Map<String, byte[]> base = read(Paths.get(a[0])), head = read(Paths.get(a[1]));
        for (int i = 2; i < a.length; i++) {
            Path p = Paths.get(a[i]);
            for (byte[] b : read(p).values()) note(b);
        }
        for (byte[] b : head.values()) note(b);
        Map<String, Integer> gone = new TreeMap<>(), added = new TreeMap<>();
        int same = 0, castsOnly = 0, other = 0;
        Set<String> names = new TreeSet<>(base.keySet()); names.addAll(head.keySet());
        for (String n : names) {
            byte[] x = base.get(n), y = head.get(n);
            if (x == null || y == null) { System.out.println((x == null ? "ONLY-HEAD " : "ONLY-BASE ") + n); continue; }
            if (Arrays.equals(x, y)) { same++; continue; }
            ClassNode p = node(x), q = node(y);
            List<String> diffs = new ArrayList<>();
            if (!shape(p).equals(shape(q))) diffs.add("the class's own lines");
            Map<String, MethodNode> pm = new LinkedHashMap<>(), qm = new LinkedHashMap<>();
            p.methods.forEach(m -> pm.put(m.name + m.desc, m)); q.methods.forEach(m -> qm.put(m.name + m.desc, m));
            if (!new ArrayList<>(pm.keySet()).equals(new ArrayList<>(qm.keySet()))) diffs.add("the methods' names or order");
            for (String m : pm.keySet()) {
                if (!qm.containsKey(m)) continue;
                Code c = new Code(pm.get(m)), d = new Code(qm.get(m));
                if (!c.insns.equals(d.insns)) {
                    int k = 0;
                    while (k < c.insns.size() && k < d.insns.size() && c.insns.get(k).equals(d.insns.get(k))) k++;
                    diffs.add("method " + m + " at " + k + ": " + (k < c.insns.size() ? c.insns.get(k) : "end") + " | " + (k < d.insns.size() ? d.insns.get(k) : "end"));
                    continue;
                }
                if (pm.get(m).maxLocals != qm.get(m).maxLocals) diffs.add("method " + m + ": locals");
                Set<Integer> places = new TreeSet<>(c.casts.keySet()); places.addAll(d.casts.keySet());
                for (int k : places) {
                    List<String> u = new ArrayList<>(c.casts.getOrDefault(k, List.of())), v = new ArrayList<>(d.casts.getOrDefault(k, List.of()));
                    for (Iterator<String> it = u.iterator(); it.hasNext(); ) if (v.remove(it.next())) it.remove();
                    for (String s : u) gone.merge(s, 1, Integer::sum);
                    for (String s : v) {
                        added.merge(s, 1, Integer::sum);
                        System.out.println("NEW " + s + " before " + (k < d.insns.size() ? d.insns.get(k) : "end") + " in " + n + " " + m);
                    }
                }
            }
            if (diffs.isEmpty()) castsOnly++;
            else { other++; System.out.println("OTHER " + n); for (String s : diffs) System.out.println("   " + (s.length() > 700 ? s.substring(0, 700) : s)); }
        }
        System.out.println("classes the same " + same + ", differing by casts and frames alone " + castsOnly + ", otherwise " + other);
        tell("gone", gone); tell("new", added);
    }
}
