// E2 of explorations/reviews/valhalla-state-2026-12-14.md, section 8: turn a compiled Fortress value object's
// class, or its superclass, into a JDK 28 preview value class with the JDK's own class-file API
// (java.lang.classfile), and print every change made, since that list is what a later code generator must emit.
//
//   java ToValue final    IN.class OUT.class <class path>   a concrete value class (the program's CC64)
//   java ToValue abstract IN.class OUT.class <class path>   an abstract value class (its superclass)
//   (-Dtovalue.skip=strict or =reorder leaves that change out)
//   java ToValue loadable IN.class OUT.class <class path> C...  raise an identity class to 72.65535 and list the
//                                                                classes C (internal names) in LoadableDescriptors
//
// <class path> is where the stack-map generator finds the classes it must join (a ':'-separated list of jars and
// folders): the class files are parsed, not loaded. The frames of every rewritten method are recomputed by the
// API (StackMapsOption.GENERATE_STACK_MAPS), not copied from the code generator's.
import java.lang.classfile.*;
import java.lang.classfile.attribute.*;
import java.lang.classfile.constantpool.*;
import java.lang.classfile.instruction.*;
import java.lang.constant.*;
import java.net.URL;
import java.net.URLClassLoader;
import java.nio.file.*;
import java.util.*;

public class ToValue {
    static final int ACC_IDENTITY = 0x0020, ACC_FINAL = 0x0010, ACC_ABSTRACT = 0x0400, ACC_STRICT_INIT = 0x0800,
                     ACC_STATIC = 0x0008, ACC_SYNCHRONIZED = 0x0020, ACC_VOLATILE = 0x0040;
    static final int MAJOR = 72, MINOR = 0xFFFF;

    static void say(String s) { System.out.println("  change: " + s); }
    // -Dtovalue.skip=strict,reorder leaves out one change, to show that the JVM needs it
    static final java.util.Set<String> SKIP = java.util.Set.of(System.getProperty("tovalue.skip", "-").split(","));

    public static void main(String[] a) throws Exception {
        String mode = a[0];
        Path in = Path.of(a[1]), out = Path.of(a[2]);
        List<URL> urls = new ArrayList<>();
        for (String p : a[3].split(":")) if (!p.isEmpty()) urls.add(Path.of(p).toUri().toURL());
        ClassLoader cpl = new URLClassLoader(urls.toArray(new URL[0]), null);
        ClassHierarchyResolver res = ClassHierarchyResolver.defaultResolver()
            .orElse(ClassHierarchyResolver.ofResourceParsing(cpl));
        // -Dtovalue.frames=keep copies the frames of untouched methods (STACK_MAPS_WHEN_REQUIRED); else all are recomputed
        ClassFile cf = ClassFile.of(ClassFile.ClassHierarchyResolverOption.of(res),
                                    "keep".equals(System.getProperty("tovalue.frames"))
                                        ? ClassFile.StackMapsOption.STACK_MAPS_WHEN_REQUIRED
                                        : ClassFile.StackMapsOption.GENERATE_STACK_MAPS);
        ClassModel cm = cf.parse(Files.readAllBytes(in));
        String self = cm.thisClass().asInternalName();
        System.out.println(mode + " " + self + " (was " + cm.majorVersion() + "." + cm.minorVersion()
            + ", flags 0x" + Integer.toHexString(cm.flags().flagsMask()) + ", super "
            + cm.superclass().map(ClassEntry::asInternalName).orElse("-") + ")");
        List<String> loadable = mode.equals("loadable") ? Arrays.asList(a).subList(4, a.length) : List.of();

        byte[] bytes = cf.transformClass(cm, (cb, ce) -> {
            switch (ce) {
                case ClassFileVersion v -> {
                    cb.withVersion(MAJOR, MINOR);
                    say("version " + v.majorVersion() + "." + v.minorVersion() + " -> " + MAJOR + "." + MINOR);
                }
                case AccessFlags af when !mode.equals("loadable") -> {
                    int f = af.flagsMask(), g = f & ~ACC_IDENTITY;
                    g |= mode.equals("final") ? ACC_FINAL : ACC_ABSTRACT;
                    cb.withFlags(g);
                    say("class flags 0x" + Integer.toHexString(f) + " -> 0x" + Integer.toHexString(g)
                        + ((f & ACC_IDENTITY) != 0 ? " (ACC_SUPER, now read as ACC_IDENTITY, cleared)" : "")
                        + ((f & ACC_FINAL) == 0 && mode.equals("final") ? " (ACC_FINAL set)" : "")
                        + ((f & ACC_ABSTRACT) == 0 && mode.equals("abstract") ? " (ACC_ABSTRACT set)" : ""));
                }
                case AccessFlags af -> {
                    int f = af.flagsMask(), g = f | ACC_IDENTITY;
                    cb.withFlags(g);
                    if (f != g) say("class flags 0x" + Integer.toHexString(f) + " -> 0x" + Integer.toHexString(g) + " (ACC_IDENTITY kept set: an identity class)");
                }
                case FieldModel fm when (fm.flags().flagsMask() & ACC_STATIC) == 0 && !mode.equals("loadable") && !SKIP.contains("strict") -> {
                    int f = fm.flags().flagsMask(), g = f | ACC_FINAL | ACC_STRICT_INIT;
                    if ((f & ACC_VOLATILE) != 0) throw new IllegalStateException("volatile field " + fm.fieldName());
                    cb.transformField(fm, (fb, fe) -> { if (fe instanceof AccessFlags) fb.withFlags(g); else fb.with(fe); });
                    say("field " + fm.fieldName() + " " + fm.fieldType() + " flags 0x" + Integer.toHexString(f) + " -> 0x" + Integer.toHexString(g) + " (ACC_STRICT_INIT"
                        + ((f & ACC_FINAL) == 0 ? ", ACC_FINAL" : "") + ")");
                }
                case MethodModel mm when mm.methodName().equalsString("<init>") && !mode.equals("loadable") && !SKIP.contains("reorder") -> {
                    if ((mm.flags().flagsMask() & ACC_SYNCHRONIZED) != 0) throw new IllegalStateException("synchronized <init>");
                    cb.transformMethod(mm, (mb, me) -> {
                        if (me instanceof CodeModel code) {
                            List<Instruction> ins = new ArrayList<>();
                            int dropped = 0;
                            for (CodeElement e : code) { if (e instanceof Instruction i) ins.add(i); else dropped++; }
                            List<Instruction> re = reorder(self, cm.superclass().get().asInternalName(), ins, mm.methodType().stringValue());
                            mb.withCode(cob -> { for (Instruction i : re) cob.with(i); });
                            if (re != ins) say("<init>" + mm.methodType().stringValue() + ": field writes moved before the super <init> call ("
                                + dropped + " labels and line/variable entries dropped; frames recomputed)");
                            else say("<init>" + mm.methodType().stringValue() + ": no field write after the super <init> call, code unchanged (frames recomputed)");
                        } else mb.with(me);
                    });
                }
                case MethodModel mm when (mm.flags().flagsMask() & ACC_SYNCHRONIZED) != 0 && !mode.equals("loadable") ->
                    throw new IllegalStateException("synchronized method " + mm.methodName() + " in a value class");
                default -> cb.with(ce);
            }
        });
        if (!loadable.isEmpty()) {
            // add LoadableDescriptors: the descriptors "LC;" of the named classes
            ClassModel cm2 = cf.parse(bytes);
            bytes = cf.transformClass(cm2, ClassTransform.endHandler(cb -> {
                List<Utf8Entry> ds = new ArrayList<>();
                for (String c : loadable) ds.add(cb.constantPool().utf8Entry("L" + c + ";"));
                cb.with(LoadableDescriptorsAttribute.of(ds));
                say("LoadableDescriptors attribute added: " + loadable);
            }));
        }
        Files.createDirectories(out.toAbsolutePath().getParent());
        Files.write(out, bytes);
        // check: parse again and verify with the API's own verifier (the JVM's verifier runs at load)
        List<VerifyError> errs = cf.verify(bytes);
        System.out.println("  class-file API verify: " + (errs.isEmpty() ? "no errors" : errs));
    }

    // In <init>: [aload_0, (args of the super call), invokespecial Super.<init>, W..., return] where each W is a
    // write of this class's own field from a parameter or constant (loads, constants, stack shuffles such as the
    // code generator's `aload_1 aload_0 swap putfield`, and putfield on this class). Answers [W..., aload_0, (args), invokespecial,
    // return]. Refuses any other shape: that would need a hand rewrite.
    static List<Instruction> reorder(String self, String sup, List<Instruction> ins, String desc) {
        int s = -1;
        for (int i = 0; i < ins.size(); i++)
            if (ins.get(i) instanceof InvokeInstruction inv && inv.opcode() == Opcode.INVOKESPECIAL
                && inv.name().equalsString("<init>") && inv.owner().asInternalName().equals(sup)) { s = i; break; }
        if (s < 0) throw new IllegalStateException("<init>" + desc + ": no super <init> call");
        List<Instruction> before = ins.subList(0, s + 1), after = ins.subList(s + 1, ins.size());
        if (after.isEmpty() || after.get(after.size() - 1).opcode() != Opcode.RETURN)
            throw new IllegalStateException("<init>" + desc + ": does not end in return after the super call");
        List<Instruction> writes = after.subList(0, after.size() - 1);
        if (writes.isEmpty()) return ins;
        for (Instruction i : writes) {
            boolean ok = i instanceof LoadInstruction || i instanceof ConstantInstruction || i instanceof StackInstruction
                || (i instanceof FieldInstruction f && f.opcode() == Opcode.PUTFIELD && f.owner().asInternalName().equals(self));
            if (!ok) throw new IllegalStateException("<init>" + desc + ": after the super call, " + i + " is not a field write; rewrite by hand");
        }
        List<Instruction> re = new ArrayList<>(writes);
        re.addAll(before);
        re.add(after.get(after.size() - 1));
        return re;
    }
}
