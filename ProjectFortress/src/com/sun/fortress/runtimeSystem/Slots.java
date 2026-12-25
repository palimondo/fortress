/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.runtimeSystem;

import java.util.List;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.Type;

/**
 * In which of a method's locals each of its JVM parameters lies, the receiver of an instance
 * method first: one after another from local 0, a long and a double in two locals each, and
 * every other value in one.
 */
public final class Slots {

    private static final String RECEIVER = "Ljava/lang/Object;";

    /* The parameters' descriptors, the receiver's among them, and the local of each. */
    private final String[] descs;
    private final int[] locals;
    private final int end;

    private Slots(boolean receiver, List<String> parameters) {
        int first = receiver ? 1 : 0;
        descs = new String[first + parameters.size()];
        locals = new int[descs.length];
        int next = 0;
        for (int i = 0; i < descs.length; i++) {
            descs[i] = i < first ? RECEIVER : parameters.get(i - first);
            locals[i] = next;
            next += words(descs[i]);
        }
        end = next;
    }

    /** The parameters of a static method of the signature, mangled or not. */
    public static Slots ofStatic(String signature) {
        return new Slots(false, Flatten.parameters(signature));
    }

    /** The receiver and the parameters of an instance method of the signature, mangled or not. */
    public static Slots ofInstance(String signature) {
        return new Slots(true, Flatten.parameters(signature));
    }

    /** How many parameters there are, the receiver among them. */
    public int count() {
        return descs.length;
    }

    /** The local of the parameter i, from 0. */
    public int local(int i) {
        return locals[i];
    }

    /** The first local after the parameters. */
    public int end() {
        return end;
    }

    /** Pushes the parameter i, from 0. */
    public void load(MethodVisitor mv, int i) {
        mv.visitVarInsn(opcode(Opcodes.ILOAD, descs[i]), locals[i]);
    }

    /** Pushes the parameters from first on, in order. */
    public void loadFrom(MethodVisitor mv, int first) {
        for (int i = first; i < descs.length; i++) load(mv, i);
    }

    /** Pushes every parameter but the one at left, in order. */
    public void loadAllBut(MethodVisitor mv, int left) {
        for (int i = 0; i < descs.length; i++)
            if (i != left) load(mv, i);
    }

    /** How many locals, or words of the operand stack, a value of the descriptor takes. */
    public static int words(String desc) {
        return type(desc).getSize();
    }

    /** ILOAD, ISTORE or IRETURN, as intOpcode says, for a value of the descriptor. */
    public static int opcode(int intOpcode, String desc) {
        return type(desc).getOpcode(intOpcode);
    }

    /* A class's name may be one that no Java class has, and every object is loaded alike. */
    private static Type type(String desc) {
        char kind = desc.charAt(0);
        return kind == 'L' || kind == '[' ? Type.getType(RECEIVER) : Type.getType(desc);
    }
}
