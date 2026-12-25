package com.sun.fortress.runtimeSystem;

import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.tree.AbstractInsnNode;
import org.objectweb.asm.tree.ClassNode;
import org.objectweb.asm.tree.FieldInsnNode;
import org.objectweb.asm.tree.FieldNode;
import org.objectweb.asm.tree.LdcInsnNode;
import org.objectweb.asm.tree.MethodInsnNode;
import org.objectweb.asm.tree.MethodNode;

import junit.framework.TestCase;

/* Stamping makes the class file of an instance from its template's class file and the static arguments, with no class loader. */
public class StampingJUTest extends TestCase implements Opcodes {

    private static final String OBJECT = "java/lang/Object";
    private static final String BOOK = "Shelf$Book", READER = "Shelf$Reader";

    private static String at(String stem, String... arguments) {
        return stem + Naming.LEFT_OXFORD + String.join(Naming.GENERIC_SEPARATOR, arguments) + Naming.RIGHT_OXFORD;
    }

    private static String desc(String type) {
        return "L" + type + ";";
    }

    /* The name of the descriptor's class of an object at an operator, before its suffix. */
    private static String atOperator(String operator) {
        return "Shelf$Row" + Naming.LEFT_HEAVY_ANGLE + operator + Naming.RIGHT_HEAVY_ANGLE;
    }

    /* The static parameters of the template: a type T, a size n and an operator OP. */
    private static final String BOX = at("Shelf$Box", "T", "n", "OP");

    /* A union of two types, one of them the static parameter. */
    private static final String EITHER = at(Naming.UNION, "T", READER);

    private static Naming.XlationData parameters(String tag) {
        Naming.XlationData data = new Naming.XlationData(tag);
        data.addKindAndNameToStaticParams(Naming.XL_TYPE, "T");
        data.addKindAndNameToStaticParams(Naming.XL_NAT, "n");
        data.addKindAndNameToStaticParams(Naming.XL_OPR, "OP");
        return data;
    }

    private static void call(MethodVisitor mv, int opcode, String owner, String name, String desc) {
        mv.visitVarInsn(ALOAD, 0);
        mv.visitMethodInsn(opcode, owner, name, desc, opcode == INVOKEINTERFACE);
        mv.visitInsn(POP);
    }

    private static void end(MethodVisitor mv, int returns) {
        mv.visitInsn(returns);
        mv.visitMaxs(0, 0);
        mv.visitEnd();
    }

    /* The template's class file, as the code generator writes one: names with their static parameters, mangled, and unions as they are. */
    private static byte[] template() {
        ManglingClassWriter cw = new ManglingClassWriter(ClassWriter.COMPUTE_MAXS | ClassWriter.COMPUTE_FRAMES) {
            @Override protected boolean erases() {
                return false;
            }
        };
        cw.visit(V25, ACC_PUBLIC + ACC_SUPER, BOX, null, OBJECT, new String[] { at("Shelf$Holder", "T") });
        cw.visitField(ACC_PUBLIC, "held", desc("T"), null, null).visitEnd();

        MethodVisitor mv = cw.visitMethod(ACC_PUBLIC, "OP", "(" + desc("T") + ")" + desc("T"), null, null);
        mv.visitCode();
        mv.visitVarInsn(ALOAD, 1);
        end(mv, ARETURN);

        mv = cw.visitMethod(ACC_PUBLIC, "calls", "()V", null, null);
        mv.visitCode();
        call(mv, INVOKEINTERFACE, BOX, "own", "()" + desc(OBJECT));
        call(mv, INVOKEINTERFACE, at("Shelf$Holder", "T"), "held", "()" + desc(OBJECT));
        call(mv, INVOKEINTERFACE, "T", "title", "()" + desc(OBJECT));
        call(mv, INVOKEINTERFACE, atOperator("OP") + Naming.RTTI_INTERFACE_SUFFIX, "at", "()" + desc(OBJECT));
        call(mv, INVOKEINTERFACE, atOperator("OP") + Naming.RTTI_CLASS_SUFFIX, "at", "()" + desc(OBJECT));
        end(mv, RETURN);

        mv = cw.visitMethod(ACC_PUBLIC, "either", "()" + desc(EITHER), null, null);
        mv.visitCode();
        mv.visitVarInsn(ALOAD, 0);
        mv.visitMethodInsn(INVOKEVIRTUAL, BOX, "either", "()" + desc(EITHER), false);
        end(mv, ARETURN);

        mv = cw.visitMethod(ACC_PUBLIC + ACC_STATIC, "size", "()" + desc(OBJECT), null, null);
        mv.visitCode();
        mv.visitMethodInsn(INVOKESTATIC, Naming.magicInterpClass, Naming.natMethod + "." + at("", "n"),
                           "()" + desc(OBJECT), false);
        end(mv, ARETURN);

        mv = cw.visitMethod(ACC_PUBLIC + ACC_STATIC, "descriptor", "()" + Naming.RTTI_CONTAINER_DESC, null, null);
        mv.visitCode();
        mv.visitFieldInsn(GETSTATIC, Naming.stemClassToRTTIclass(BOX), Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
        end(mv, ARETURN);
        cw.visitEnd();
        return cw.toByteArray();
    }

    private static byte[] plainClass(String name, int access) {
        ClassWriter cw = new ClassWriter(0);
        cw.visit(V25, ACC_PUBLIC + access, name, null, OBJECT, null);
        cw.visitEnd();
        return cw.toByteArray();
    }

    /* What the template's names lead to: an object's template and a trait's, and the files of classes and interfaces. */
    private static final Stamping.ClassFiles SHELF = new Stamping.ClassFiles() {
        private final Map<String, byte[]> files = new HashMap<String, byte[]>();
        {
            files.put(BOOK + ".class", plainClass(BOOK, ACC_SUPER));
            files.put(READER + ".class", plainClass(READER, ACC_INTERFACE + ACC_ABSTRACT));
            String i = atOperator("") + Naming.RTTI_INTERFACE_SUFFIX, c = atOperator("") + Naming.RTTI_CLASS_SUFFIX;
            files.put(i + ".class", plainClass(i, ACC_INTERFACE + ACC_ABSTRACT));
            files.put(c + ".class", plainClass(c, ACC_SUPER));
        }
        public Naming.XlationData xlationForGeneric(String instance) {
            if (instance.startsWith("Shelf$Box")) return parameters(Naming.OBJECT_GENERIC_TAG);
            assertTrue(instance, instance.startsWith("Shelf$Holder"));
            return new Naming.XlationData(Naming.TRAIT_GENERIC_TAG);
        }
        public InputStream getResourceAsStream(String file) {
            byte[] bytes = files.get(file);
            return bytes == null ? null : new ByteArrayInputStream(bytes);
        }
    };

    private static ClassNode stamped(String... arguments) {
        byte[] instance = Stamping.stamp(template(), parameters(Naming.OBJECT_GENERIC_TAG), at("Shelf$Box", arguments),
                                         Arrays.asList(arguments), SHELF);
        ClassNode c = new ClassNode();
        new ClassReader(instance).accept(c, ClassReader.SKIP_FRAMES);
        return c;
    }

    private static MethodNode method(ClassNode c, String name) {
        for (MethodNode m : c.methods) if (Naming.demangleFortressIdentifier(m.name).equals(name)) return m;
        fail("no method " + name);
        return null;
    }

    /* The calls, the field reads and the constants of a method, demangled. */
    private static List<String> code(ClassNode c, String name) {
        List<String> code = new ArrayList<String>();
        for (AbstractInsnNode i : method(c, name).instructions) {
            if (i instanceof MethodInsnNode) {
                MethodInsnNode m = (MethodInsnNode) i;
                String how = m.getOpcode() == INVOKEINTERFACE ? "interface" : m.getOpcode() == INVOKEVIRTUAL ? "virtual" : "static";
                assertEquals("the call of an interface's method says so", m.getOpcode() == INVOKEINTERFACE, m.itf);
                code.add(how + " " + Naming.demangleFortressIdentifier(m.owner) + "." + m.name);
            } else if (i instanceof FieldInsnNode) {
                code.add("read " + Naming.demangleFortressIdentifier(((FieldInsnNode) i).owner) + "." + ((FieldInsnNode) i).name);
            } else if (i instanceof LdcInsnNode) {
                code.add("constant " + ((LdcInsnNode) i).cst);
            }
        }
        return code;
    }

    public void testTheNamesAndTypes() {
        ClassNode c = stamped(BOOK, "3", "+");
        assertEquals(at("Shelf$Box", BOOK, "3", "+"), Naming.demangleFortressIdentifier(c.name));
        assertEquals(Arrays.asList(at("Shelf$Holder", BOOK)),
                     Arrays.asList(Naming.demangleFortressIdentifier(c.interfaces.get(0))));
        assertEquals(desc(BOOK), ((FieldNode) c.fields.get(0)).desc);
        assertEquals("the method that the operator names", "(" + desc(BOOK) + ")" + desc(BOOK), method(c, "+").desc);
    }

    public void testACallIsVirtualOnAClass() {
        assertEquals(Arrays.asList("virtual " + at("Shelf$Box", BOOK, "3", "+") + ".own",
                                   "interface " + at("Shelf$Holder", BOOK) + ".held",
                                   "virtual " + BOOK + ".title",
                                   "interface " + atOperator("+") + Naming.RTTI_INTERFACE_SUFFIX + ".at",
                                   "virtual " + atOperator("+") + Naming.RTTI_CLASS_SUFFIX + ".at"),
                     code(stamped(BOOK, "3", "+"), "calls"));
        assertEquals("interface " + READER + ".title", code(stamped(READER, "3", "+"), "calls").get(2));
    }

    public void testAUnionIsErasedAtItsArguments() {
        ClassNode c = stamped(BOOK, "3", "+");
        String either = "either" + at(Naming.UNION, BOOK, READER);
        assertEquals("()" + desc(OBJECT), method(c, either).desc);
        assertEquals("the call names the method as its declaration does",
                     Arrays.asList("virtual " + at("Shelf$Box", BOOK, "3", "+") + "." + method(c, either).name), code(c, either));
    }

    public void testTheSizeAndTheDescriptor() {
        ClassNode c = stamped(BOOK, "3", "+");
        assertEquals(Arrays.asList("constant 3", "static " + Naming.RT_VALUES_PKG + "FZZ32.make"), code(c, "size"));
        assertEquals(Arrays.asList("read " + Naming.stemClassToRTTIclass(BOOK) + "." + Naming.RTTI_SINGLETON,
                                   "constant 3", "static " + Naming.SIZE_RTTI_CONTAINER_TYPE + "." + Naming.SIZE_RTTI_FACTORY,
                                   "static " + Naming.stemClassToRTTIclass("Shelf$Box" + Naming.LEFT_HEAVY_ANGLE + "+" + Naming.RIGHT_HEAVY_ANGLE)
                                       + "." + Naming.RTTI_FACTORY),
                     code(c, "descriptor"));
    }

    public void testASizeOutsideItsKindIsRefused() {
        try {
            stamped(BOOK, "-1", "+");
        } catch (Error e) {
            assertTrue(e.getMessage(), e.getMessage().startsWith(at("Shelf$Box", BOOK, "-1", "+")));
            return;
        }
        fail("a nat of -1 is stamped");
    }

    public void testNoLoaderIsMade() {
        String before = System.getProperty("I_can_haz_classloader");
        stamped(BOOK, "3", "+");
        assertEquals(before, System.getProperty("I_can_haz_classloader"));
    }
}
