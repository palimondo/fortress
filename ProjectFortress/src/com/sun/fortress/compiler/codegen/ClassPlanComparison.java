package com.sun.fortress.compiler.codegen;

import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.tree.AbstractInsnNode;
import org.objectweb.asm.tree.ClassNode;
import org.objectweb.asm.tree.FieldInsnNode;
import org.objectweb.asm.tree.LdcInsnNode;
import org.objectweb.asm.tree.MethodInsnNode;
import org.objectweb.asm.tree.MethodNode;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.index.TraitIndex;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.TraitDecl;
import com.sun.fortress.nodes.TraitObjectDecl;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.runtimeSystem.CompiledName;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.ManglingClassWriter;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.useful.STypesUtil;

/**
 * Compares the classes that the code generator has written for a trait or an object with
 * their plan (ClassPlan): reads each method back from the class file, says what stands in it
 * in the plan's own words, and appends each difference to the file that the property
 * fortress.class.plan names.  Without the property nothing of this runs.
 */
final class ClassPlanComparison {

    private final StringBuilder out = new StringBuilder();
    private int slots, inherited, differences;

    static synchronized void compare(TraitObjectDecl decl, ClassNameBundle cnb, TypeAnalyzer inside,
                                     TypeAnalyzer outside, String payload, Map<String, TraitIndex> exported, APIName api) {
        ClassPlanComparison c = new ClassPlanComparison();
        try {
            c.run(decl, cnb, inside, outside, payload, exported, api);
        } catch (RuntimeException | Error e) {
            c.differences++;
            java.io.StringWriter w = new java.io.StringWriter();
            e.printStackTrace(new java.io.PrintWriter(w));
            c.out.append("  NOPLAN ").append(w.toString().replace("\n", "\n      ")).append('\n');
        }
        append((c.differences == 0 ? "SAME " : "DIFFER ") + NodeUtil.getSpan(decl) + " " + cnb.className +
            " slots " + c.slots + " inherited " + c.inherited + " differences " + c.differences + " harmless " + c.harmless + "\n" + c.out);
    }

    private static void append(String s) {
        try (FileOutputStream f = new FileOutputStream(ClassPlan.COMPARE_INTO, true)) {
            f.write(s.getBytes(StandardCharsets.UTF_8));
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    /** Prints the plan of a type of the component, for which nothing need be written yet. */
    static synchronized void show(TraitObjectDecl decl, TypeAnalyzer outside, Map<String, TraitIndex> exported, APIName api) {
        StringBuilder b = new StringBuilder();
        TraitType type = STypesUtil.declToTraitType(decl);
        b.append("PLAN ").append(type).append(' ').append(NodeUtil.getSpan(decl)).append('\n');
        try {
            boolean isTrait = decl instanceof TraitDecl;
            String code = NamingCzar.jvmTypeDesc(type, api, Flatten.Role.INTERFACE) + (isTrait ? NamingCzar.springBoard : "");
            ClassPlan plan = new ClassPlan(type, isTrait, STypesUtil.analyzerInside(decl.getHeader(), outside), api, code);
            if (isTrait) show(b, "interface", plan.interfaceEntries(exported, NodeUtil.getExtendsClause(decl), outside));
            show(b, isTrait ? "class" : "object", plan.classEntries(ClassPlan.ofFirstSupertrait(NodeUtil.getExtendsClause(decl), outside, api), exported));
            for (String clash : plan.clashes) b.append("  CLASH ").append(clash).append('\n');
        } catch (RuntimeException e) {
            b.append("  NOPLAN ").append(e).append('\n');
        }
        append(b.toString());
    }

    private static void show(StringBuilder b, String what, Map<String, ClassPlan.Entry> entries) {
        for (ClassPlan.Entry e : entries.values())
            if (!e.inherited)
                b.append("  ").append(what).append(' ').append(ClassPlanComparison.show(e.key())).append("\n      asked ").append(e.asked)
                    .append("\n      answer ").append(e.answer).append("\n      ").append(show(e.content())).append('\n');
    }

    private void run(TraitObjectDecl decl, ClassNameBundle cnb, TypeAnalyzer inside, TypeAnalyzer outside,
                     String payload, Map<String, TraitIndex> exported, APIName api) {
        boolean isTrait = decl instanceof TraitDecl;
        TraitType type = STypesUtil.declToTraitType(decl);
        String code = isTrait ? cnb.className + NamingCzar.springBoard : cnb.className;
        ClassPlan plan = new ClassPlan(type, isTrait, inside, api, code);
        if (isTrait) {
            Map<String, ClassPlan.Entry> known = plan.interfaceEntries(exported, NodeUtil.getExtendsClause(decl), outside);
            Map<String, ClassPlan.Entry> unexported = ClassPlan.takeUnexported(known);
            against("interface", plan, known, null, cnb.fileName);
            /* What such a method calls can stand in the like interface of a supertrait, compared there. */
            if (!unexported.isEmpty())
                against("unexported", plan, unexported, plan.slots(null), cnb.fileName + NamingCzar.unexportedMethods);
        }
        ClassPlan first = payload != null ? null
            : ClassPlan.ofFirstSupertrait(NodeUtil.getExtendsClause(decl), outside, api);
        against(isTrait ? "class" : "object", plan, plan.classEntries(first, exported), isTrait ? plan.slots(null) : null, isTrait ? cnb.fileName + NamingCzar.springBoard : cnb.fileName);
        if (isTrait)
            for (Map.Entry<ClassPlan.Member, ClassPlan.Member> h : plan.hiddenBesideKnown(exported).entrySet()) {
                differences++;
                out.append("  HIDDEN trait ").append(h.getKey().slot()).append("\n      ").append(h.getKey()).append("\n      beside ").append(h.getValue()).append('\n');
            }
        for (String clash : plan.clashes) {
            differences++;
            out.append("  CLASH ").append(clash).append('\n');
        }
    }

    private Map<String, MethodNode> written;
    private String writtenName;
    private ClassPlan thePlan;
    private Map<String, ClassPlan.Entry> planned, reached;

    private static String mangledKey(ClassPlan.Entry e) {
        return Naming.mangleMemberName(e.name) + Naming.mangleMethodSignature(e.desc);
    }

    /** Compares the class file with the entries of plan; elsewhere, or null, has those that the class can reach in another class. */
    private void against(String what, ClassPlan plan, Map<String, ClassPlan.Entry> entries, Map<String, ClassPlan.Entry> elsewhere, String file) {
        byte[] bytes = ManglingClassWriter.file(Naming.mangleFortressIdentifier(file) + ".class");
        if (bytes == null) throw new RuntimeException("no class file " + file);
        ClassNode node = new ClassNode();
        new ClassReader(bytes).accept(node, ClassReader.SKIP_DEBUG | ClassReader.SKIP_FRAMES);
        written = new TreeMap<String, MethodNode>();
        writtenName = node.name;
        thePlan = plan;
        planned = new TreeMap<String, ClassPlan.Entry>();
        for (MethodNode m : node.methods)
            if (!m.name.startsWith("<") && !m.name.equals(Naming.RTTI_GETTER) &&
                /* A static method that makes the value of one of the class's static fields. */
                !((m.access & Opcodes.ACC_STATIC) != 0 && m.desc.startsWith("()")) &&
                /* An object that is held as a Java number has a static method that makes it from one. */
                !(what.equals("object") && (m.access & Opcodes.ACC_STATIC) != 0 && m.name.equals("make")))
                written.put(m.name + m.desc, m);
        for (ClassPlan.Entry e : entries.values()) planned.put(mangledKey(e), e);
        reached = new TreeMap<String, ClassPlan.Entry>(planned);
        if (elsewhere != null)
            for (ClassPlan.Entry e : elsewhere.values())
                if (!reached.containsKey(mangledKey(e))) reached.put(mangledKey(e), e);
        slots += planned.size();
        for (Map.Entry<String, ClassPlan.Entry> k : planned.entrySet()) {
            ClassPlan.Entry e = k.getValue();
            if (e.inherited) inherited++;
            MethodNode m = written.get(k.getKey());
            String words = mangled(e);
            if (m == null) {
                if (!e.inherited) report(what, "MISSING", e, words, null);
                continue;
            }
            String there = content(m, writtenName);
            boolean same = there.equals(words);
            if (e.kind == ClassPlan.Kind.ABSTRACT || (m.access & Opcodes.ACC_ABSTRACT) != 0) {
                if (!same) report(what, "OTHER", e, words, there);
                continue;
            }
            /* The code of a declaration can be anything but a choice among others. */
            if (e.kind == ClassPlan.Kind.BODY) {
                if (there.startsWith("dispatch")) report(what, "OTHER", e, words, there);
                continue;
            }
            /* A finder of an interface calls the choice in the class beside it, compared there. */
            if (same && what.equals("unexported")) continue;
            Map<String, String> effect = new LinkedHashMap<String, String>();
            for (Map.Entry<String, String> x : plan.effect(e.answer).entrySet())
                effect.put(mangledEffectKey(x.getKey()), mangledCode(x.getValue()));
            Map<String, String> now = effect(k.getKey(), new java.util.HashSet<String>());
            if (!alone(effect).equals(alone(now))) {
                report(what, "OTHER", e, words, there);
                out.append("      runs ").append(show(alone(now).toString())).append("\n      not  ").append(show(alone(effect).toString())).append('\n');
            } else if (!same) {
                words(what, "WORDS");
            }
            List<String> order = new ArrayList<String>();
            if (now.size() > 1) {
                Map<String, String> unmangled = new LinkedHashMap<String, String>();
                Iterator<String> keys = effect.keySet().iterator();
                for (String p : plan.effect(e.answer).keySet()) unmangled.put(keys.next(), p);
                for (String p : now.keySet()) if (unmangled.containsKey(p)) order.add(unmangled.get(p));
                List<String> wrong = plan.outOfOrder(e, order);
                if (!wrong.isEmpty()) {
                    report(what, "ORDER", e, words, there);
                    out.append("      order ").append(wrong).append('\n');
                }
            }
            if (e.inherited) words(what, "AGAIN");
        }
        for (Map.Entry<String, MethodNode> k : written.entrySet()) {
            if (planned.containsKey(k.getKey())) continue;
            String there = content(k.getValue(), writtenName);
            String kind = there.startsWith("dispatch") && k.getValue().desc.equals(Naming.mangleMethodSignature(CodeGen.genericMethodClosureFinderSig)) ? "UNPLANNED-FINDER"
                : there.startsWith("dispatch") ? "UNPLANNED-DISPATCH"
                : k.getValue().name.endsWith(Naming.mangleMemberName(NamingCzar.ownName("", true))) ? "UNPLANNED-OWN" : "UNPLANNED";
            differences++;
            out.append("  ").append(kind).append(' ').append(what).append(' ').append(show(k.getKey())).append("\n      there ")
               .append(show(there)).append('\n');
        }
    }

    /** Counts the methods that run what their plan says in other words, or though they could be inherited. */
    private final Map<String, Integer> harmless = new TreeMap<String, Integer>();
    private void words(String what, String kind) {
        Integer n = harmless.get(kind);
        harmless.put(kind, n == null ? 1 : n + 1);
    }

    private static Map<String, String> alone(Map<String, String> effect) {
        if (effect.size() != 1) return new TreeMap<String, String>(effect);
        return Collections.singletonMap("", effect.values().iterator().next());
    }

    /** What the class that is written runs at one of its slots: by the parameters that lead to it, each code, in the order of the tests. */
    private Map<String, String> effect(String key, java.util.Set<String> open) {
        Map<String, String> effect = new LinkedHashMap<String, String>();
        String params = ClassPlan.params(key.substring(key.indexOf('(')));
        MethodNode m = written.get(key);
        boolean finder = key.endsWith(Naming.mangleMethodSignature(CodeGen.genericMethodClosureFinderSig));
        if (m != null && !open.add(key)) {
            effect.put(params, "itself without end " + key);
            return effect;
        }
        if (m == null) {
            ClassPlan.Entry e = reached.get(key);
            if (e == null) effect.put(params, "abstract " + key.replace(Naming.mangleMemberName(NamingCzar.ownName("", true)) + "(", "("));
            else for (Map.Entry<String, String> x : thePlan.effect(e.answer).entrySet())
                     effect.put(mangledEffectKey(x.getKey()), mangledCode(x.getValue()));
            return effect;
        }
        String there = content(m, writtenName);
        ClassPlan.Entry own = planned.get(key);
        if (own != null && own.kind == ClassPlan.Kind.BODY && !there.startsWith("dispatch ")) there = "body";
        if (there.startsWith("bridge ")) {
            effect.putAll(effect(there.substring(7), open));
        } else if (there.startsWith("dispatch ")) {
            for (String arm : arms(m)) {
                if (arm.startsWith("table ") || arm.startsWith("forward ")) effect.put(arm, arm);
                else for (Map.Entry<String, String> x : effect(arm, open).entrySet())
                         if (!effect.containsKey(x.getKey())) effect.put(x.getKey(), x.getValue());
            }
        } else if (finder) {
            String suffix = Naming.mangleMemberName(Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT);
            String name = there.startsWith("forward ") ? there.substring(8, there.lastIndexOf("(J")) : writtenName + "." + m.name;
            if (name.startsWith(writtenName + ".") && name.endsWith(suffix) && written.containsKey(name.substring(writtenName.length() + 1) + m.desc) && !m.name.endsWith(suffix)) {
                effect.putAll(effect(name.substring(writtenName.length() + 1) + m.desc, open));
            } else {
                if (name.endsWith(suffix)) name = name.substring(0, name.length() - suffix.length());
                String table = "table " + name.substring(0, name.lastIndexOf('.') + 1) + Naming.cacheTableName(name.substring(name.lastIndexOf('.') + 1));
                effect.put(table, table);
            }
        } else if (there.equals("body")) {
            effect.put(params, "own " + key);
        } else {
            effect.put(params, there);
        }
        open.remove(key);
        return effect;
    }

    /** The class or interface by whose name a method of the class owner calls another of its value. */
    private static String receiver(String owner) {
        for (String beside : new String[] { NamingCzar.springBoard, NamingCzar.unexportedMethods })
            if (owner.endsWith(beside)) return owner.substring(0, owner.length() - beside.length());
        return owner;
    }

    private static String mangledParams(String params) {
        String s = Naming.mangleMethodSignature(params + "V");
        return s.substring(0, s.length() - 1);
    }

    private static String mangledEffectKey(String key) {
        return key.startsWith("table ") || key.startsWith("forward ") ? mangledCode(key) : mangledParams(key);
    }

    private static String mangledCode(String s) {
        if (s.startsWith("table ")) return mangledTable(s.substring(6));
        int space = s.indexOf(' ');
        if (!s.startsWith("forward ")) return s.substring(0, space + 1) + mangledCall(s.substring(space + 1));
        int dot = s.indexOf(NamingCzar.springBoard + ".") + NamingCzar.springBoard.length();
        return "forward " + Naming.mangleFortressIdentifier(s.substring(space + 1, dot)) + "." + mangledCall(s.substring(dot + 1));
    }

    private void report(String what, String kind, ClassPlan.Entry e, String planned, String there) {
        differences++;
        out.append("  ").append(kind).append(' ').append(what).append(' ').append(e.key()).append("\n      asked ").append(e.asked)
           .append("\n      answer ").append(e.answer).append("\n      plan ").append(show(planned)).append('\n');
        if (there != null) out.append("      there ").append(show(there)).append('\n');
    }

    private static String show(String s) {
        return s.replace("com/sun/fortress/compiler/runtimeValues/", "");
    }

    /* The plan's words, with the names as a class file spells them. */

    private static String mangledCall(String s) {
        int paren = s.indexOf('(');
        return Naming.mangleMemberName(s.substring(0, paren)) + Naming.mangleMethodSignature(s.substring(paren));
    }

    private static String mangled(ClassPlan.Entry e) {
        switch (e.kind) {
        case BRIDGE: return "bridge " + mangledCall(e.toName + e.toDesc);
        case FORWARD: return "forward " + Naming.mangleFortressIdentifier(e.toClass) + "." + mangledCall(e.toName + e.toDesc);
        case DISPATCH: {
            List<String> arms = new ArrayList<String>();
            for (String a : e.arms)
                arms.add(a.startsWith("table ") || a.startsWith("forward ") ? mangledCode(a) : mangledCall(a));
            Collections.sort(arms);
            return "dispatch " + arms;
        }
        default: return e.content();
        }
    }

    private static String mangledTable(String s) {
        int dot = s.indexOf(NamingCzar.springBoard + ".");
        int at = dot < 0 ? s.indexOf('.') : dot + NamingCzar.springBoard.length();
        return "table " + Naming.mangleFortressIdentifier(s.substring(0, at)) + "." + Naming.mangleMemberName(s.substring(at + 1));
    }

    /** What stands in the method m of the class owner. */
    private static String content(MethodNode m, String owner) {
        if ((m.access & Opcodes.ACC_ABSTRACT) != 0) return "abstract";
        String receiver = receiver(owner);
        List<MethodInsnNode> calls = new ArrayList<MethodInsnNode>();
        boolean fails = false, branches = false;
        String closure = null;
        for (AbstractInsnNode i : m.instructions) {
            if (i instanceof MethodInsnNode) {
                MethodInsnNode c = (MethodInsnNode) i;
                if (c.name.equals(NamingCzar.matchFailure)) fails = true;
                else if (c.name.equals("findGenericMethodClosure")) closure = closure(i);
                else calls.add(c);
            } else if (i.getType() == AbstractInsnNode.JUMP_INSN) branches = true;
        }
        boolean isStatic = (m.access & Opcodes.ACC_STATIC) != 0;
        if (closure != null) return ofClosure(closure, receiver);
        if (fails || endsDead(m)) return dispatch(m, receiver);
        if (isStatic || branches) return "body";
        MethodInsnNode only = null;
        for (MethodInsnNode c : calls) {
            boolean self = c.owner.equals(receiver) && c.getOpcode() != Opcodes.INVOKESTATIC && !c.name.startsWith("<");
            boolean code = c.getOpcode() == Opcodes.INVOKESTATIC && c.owner.endsWith(NamingCzar.springBoard) &&
                (c.desc.startsWith("(L") || c.name.endsWith(Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT));
            if (self || code) {
                if (only != null) return "body";
                only = c;
            }
        }
        if (only == null || !passesOn(m, only)) return "body";
        return only.getOpcode() == Opcodes.INVOKESTATIC ? "forward " + only.owner + "." + only.name + only.desc
                                                         : "bridge " + only.name + only.desc;
    }

    /**
     * Whether m ends in code that no path reaches, which the class writer replaces by an athrow
     * after nops: a dispatch method's last arm takes every call that reaches it, and the
     * failure after it is such code.
     */
    private static boolean endsDead(MethodNode m) {
        AbstractInsnNode last = m.instructions.getLast();
        while (last != null && last.getOpcode() < 0) last = last.getPrevious();
        return last != null && last.getOpcode() == Opcodes.ATHROW && last.getPrevious() != null && last.getPrevious().getOpcode() == Opcodes.NOP;
    }

    /** Whether m loads its parameters in their order, calls c, and returns: whether it only passes the call on. */
    private static boolean passesOn(MethodNode m, MethodInsnNode c) {
        for (AbstractInsnNode i : m.instructions)
            switch (i.getType()) {
            case AbstractInsnNode.LDC_INSN: case AbstractInsnNode.FIELD_INSN: case AbstractInsnNode.IINC_INSN:
                return false;
            default:
            }
        AbstractInsnNode after = c.getNext();
        while (after != null && (after.getOpcode() < 0 || after.getOpcode() == Opcodes.CHECKCAST)) after = after.getNext();
        return after == null || after.getOpcode() == Opcodes.ARETURN || after instanceof MethodInsnNode;
    }

    /** The template's name that a finder hands to findGenericMethodClosure. */
    private static String closure(AbstractInsnNode call) {
        for (AbstractInsnNode i = call.getPrevious(); i != null; i = i.getPrevious())
            if (i instanceof LdcInsnNode && ((LdcInsnNode) i).cst instanceof String) return (String) ((LdcInsnNode) i).cst;
        return null;
    }

    /** A finder's closures: a declaration's own code, or a dispatch among declarations. */
    private static String ofClosure(String template, String receiver) {
        ClassNode c = closureClass(template);
        if (c == null) return "closure not found " + template;
        for (MethodNode m : c.methods)
            for (AbstractInsnNode i : m.instructions)
                if (i instanceof MethodInsnNode && ((MethodInsnNode) i).name.equals(NamingCzar.matchFailure)) return dispatch(m, receiver);
        for (MethodNode m : c.methods)
            if (endsDead(m)) return dispatch(m, receiver);
        return "body";
    }

    private static ClassNode closureClass(String template) {
        byte[] bytes = ManglingClassWriter.file(InstantiatingClassloader.templateName(CompiledName.read(template)) + ".class");
        if (bytes == null) return null;
        ClassNode c = new ClassNode();
        new ClassReader(bytes).accept(c, ClassReader.SKIP_DEBUG | ClassReader.SKIP_FRAMES);
        return c;
    }

    /** The arms of a dispatch, in the order of its tests: a method of the receiver, the code of another type's method, or the table of a generic declaration's closures. */
    private List<String> arms(MethodNode m) {
        String receiver = receiver(writtenName);
        String closure = null;
        for (AbstractInsnNode i : m.instructions)
            if (i instanceof MethodInsnNode && ((MethodInsnNode) i).name.equals("findGenericMethodClosure")) closure = closure(i);
        if (closure == null) return arms(m, receiver);
        ClassNode c = closureClass(closure);
        for (MethodNode a : c.methods) if (!arms(a, receiver).isEmpty()) return arms(a, receiver);
        return Collections.<String>emptyList();
    }

    private static List<String> arms(MethodNode m, String receiver) {
        LinkedHashSet<String> arms = new LinkedHashSet<String>();
        for (AbstractInsnNode i : m.instructions) {
            if (i instanceof MethodInsnNode) {
                MethodInsnNode c = (MethodInsnNode) i;
                if (c.owner.equals(receiver) && c.getOpcode() != Opcodes.INVOKESTATIC) arms.add(c.name + c.desc);
                else if (c.getOpcode() == Opcodes.INVOKESTATIC && c.owner.endsWith(NamingCzar.springBoard)) arms.add("forward " + c.owner + "." + c.name + c.desc);
            } else if (i instanceof FieldInsnNode && ((FieldInsnNode) i).desc.equals(Naming.mangleMethodSignature(Naming.CACHE_TABLE_DESC))) {
                FieldInsnNode f = (FieldInsnNode) i;
                arms.add("table " + f.owner + "." + f.name);
            }
        }
        return new ArrayList<String>(arms);
    }

    private static String dispatch(MethodNode m, String receiver) {
        List<String> arms = arms(m, receiver);
        Collections.sort(arms);
        return "dispatch " + arms;
    }
}
