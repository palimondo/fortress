/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.runtimeSystem;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.useful.TestCaseWrapper;

/** A method's code finds each JVM parameter in its own locals, where a long or a double before it takes two. */
public class SlotsJUTest extends TestCaseWrapper {

    private static final String BOX = "Lp/Box" + Naming.LEFT_OXFORD + "Lq/A;" + Naming.GENERIC_SEPARATOR + "3" + Naming.RIGHT_OXFORD + ";";
    private static final String SIGNATURE = "(D" + BOX + "JIF[I" + BOX + ")D";

    private static String loaded(java.util.function.Consumer<MethodVisitor> code) {
        final List<String> seen = new ArrayList<String>();
        code.accept(new MethodVisitor(Opcodes.ASM9) {
            public void visitVarInsn(int opcode, int local) {
                String[] kinds = { "I", "J", "F", "D", "A" };
                seen.add(kinds[opcode - Opcodes.ILOAD] + local);
            }
        });
        return seen.toString();
    }

    public void testAStaticMethodsParametersStartAtLocalZero() {
        Slots in = Slots.ofStatic(SIGNATURE);
        assertEquals("[D0, A2, J3, I5, F6, A7, A8]", loaded(mv -> in.loadFrom(mv, 0)));
        assertEquals(9, in.end());
    }

    public void testAnInstanceMethodsReceiverIsTheFirst() {
        Slots in = Slots.ofInstance(SIGNATURE);
        assertEquals("[A0, D1, A3, J4, I6, F7, A8, A9]", loaded(mv -> in.loadFrom(mv, 0)));
        assertEquals(4, in.local(3));
        assertEquals(10, in.end());
    }

    public void testSelfIsLeftOutAndItsLocalKept() {
        Slots in = Slots.ofStatic(SIGNATURE);
        assertEquals("[D0, J3, I5, F6, A7, A8]", loaded(mv -> in.loadAllBut(mv, 1)));
        assertEquals("[]", loaded(mv -> Slots.ofStatic("()V").loadFrom(mv, 0)));
    }

    public void testAMangledSignatureIsReadAsItIs() {
        assertEquals(Arrays.asList("D", Naming.mangleMethodSignature("(" + BOX + ")V").replaceAll("^\\(|\\)V$", ""), "J"),
                     Flatten.parameters(Naming.mangleMethodSignature("(D" + BOX + "J)V")));
    }

    public void testTheOpcodeFollowsTheKind() {
        assertEquals(Opcodes.DSTORE, Slots.opcode(Opcodes.ISTORE, "D"));
        assertEquals(Opcodes.ARETURN, Slots.opcode(Opcodes.IRETURN, BOX));
        assertEquals(2, Slots.words("J"));
        assertEquals(1, Slots.words(BOX));
    }
}
