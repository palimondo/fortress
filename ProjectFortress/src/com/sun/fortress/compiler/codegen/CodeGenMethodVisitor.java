/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import com.sun.fortress.compiler.nativeInterface.SignatureParser;

// This class allows us to wrap MethodVisitor.visitMaxs Methods to
// dump bytecodes.  It is generally used with CodeGenClassWriter.

import java.util.*;

import org.objectweb.asm.*;
import org.objectweb.asm.util.*;

import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.runtimeSystem.Slots;
import com.sun.fortress.exceptions.CompilerError;

// ASM 3's TraceMethodVisitor was subclassable and kept the trace text
// itself; in ASM 9 it is final and the text lives on a Printer.  So this
// class now extends MethodVisitor, delegating through a TraceMethodVisitor
// it builds around the given visitor, and keeps the Printer (Textifier)
// for getText().
public class CodeGenMethodVisitor extends MethodVisitor {
    // All these fields are passed to the constructor, but never
    // used except possibly for debugging after the constructor has run.
    private int access;
    private String name;
    private String desc;
    private String signature;
    private String[] exceptions;
    private List<String> argumentTypes;
    private String resultType;

    private Textifier textifier;

    // Only these fields are actually required to generate code.
    int localVariableCount;
    boolean hasThis;

    /** The number of atomic blocks of this method that enclose the code being written. */
    int atomicDepth;

    /** What the operand stack holds, the lowest first, where the code of an expression starts:
        the values of this method that wait for that expression's. */
    List<Left> waiting = new ArrayList<Left>();

    // This stuff is kept around to emit debugging information.
    // All these lists are managed stack-fashion and indexed by handle.
    private List<String> varNames;
    private List<String> varTypes;
    private List<Label> varFirstUse;

    public CodeGenMethodVisitor(int access, String name, String desc,
                                String signature, String[] exceptions,
                                MethodVisitor mvisitor) {
        this(access, name, desc, signature, exceptions, mvisitor, new Textifier());
    }

    private CodeGenMethodVisitor(int access, String name, String desc,
                                 String signature, String[] exceptions,
                                 MethodVisitor mvisitor, Textifier textifier) {
        super(Opcodes.ASM9, new TraceMethodVisitor(mvisitor, textifier));
        this.textifier = textifier;
        this.access = access;
        this.name = name;
        this.desc = desc;
        this.signature = signature;
        this.exceptions = exceptions;
        this.argumentTypes = NamingCzar.parseArgs(desc);
        this.resultType = NamingCzar.parseResult(desc);
        this.localVariableCount = 0;

        int sz = 5 + this.localVariableCount + this.argumentTypes.size();
        this.varNames = new ArrayList(sz);
        this.varTypes = new ArrayList(sz);
        this.varFirstUse = new ArrayList(sz);

        this.hasThis = (access & Opcodes.ACC_STATIC) != Opcodes.ACC_STATIC;

        Debug.debug(Debug.Type.CODEGEN, 2,
                    "MethodVisitor: name = " , name , " desc = " , desc ,
                    " argumentTypes = " , argumentTypes , " resultType " , resultType);

    }

    public void dump() {
        Debug.debug(Debug.Type.CODEGEN, 2,
                    "MethodVisitor: name = " , name , " desc = " , desc ,
                    " access = " , access , " signature = " , signature ,
                    " exceptions " , exceptions ,
                    " argumentTypes = " , argumentTypes , " resultType " , resultType);
    }

    public void visitMaxs(int maxStack, int maxLocals) {
        dumpBytecodes();
        super.visitMaxs(maxStack, maxLocals);
    }

    public void dumpBytecodes() {
        Debug.debug(Debug.Type.CODEGEN, 2, textifier.getText());
    }

    // ASM 3's TraceMethodVisitor provided getText(); keep it for callers.
    public List<Object> getText() {
        return textifier.getText();
    }

    /** The Java call stack, for the debug lines of the instructions; empty where these are not printed. */
    private String getStackTrace() {
        if (!Debug.isOnFor(2, Debug.Type.CODEGEN)) return "";
        String result = "\n";
        StackTraceElement[] ste = Thread.currentThread().getStackTrace();

        for (StackTraceElement s : ste) result = result + s + "\n";
        return result;
    }

    private String opc(int opcode) {
        return com.sun.fortress.compiler.asmbytecodeoptimizer.Opcodes.opcNames[opcode];
    }

    public void visitFieldInsn(int opcode, String owner, String name, String desc) 
    {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitFieldInsn: ", opc(opcode), " owner = ", owner, " name = ", name, " desc = ", desc, getStackTrace());
        super.visitFieldInsn(opcode, owner,name,desc);
    }

    public void visitIincInsn(int var, int increment) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitIincInsn: var = ", var , " increment = ", increment, getStackTrace());
        super.visitIincInsn(var, increment);
    }

    public void visitInsn(int opcode) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitInsn:", opc(opcode), getStackTrace());
        super.visitInsn(opcode);
    }
    
    public void visitIntInsn(int opcode, int operand) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitIntInsn:", opc(opcode), " ", operand, " " , getStackTrace());
        super.visitIntInsn(opcode, operand);
    }

    public void visitJumpInsn(int opcode, Label label) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitJumpInsn:", opc(opcode), " ", label, " " , getStackTrace());
        super.visitJumpInsn(opcode, label);
    }

    public void visitLabel(Label label) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitLabel:", label);
        super.visitLabel(label);
    }

    public void visitLdcInsn(Object cst) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitLdcInsn:", cst);
        super.visitLdcInsn(cst);
    }

    public void visitMethodInsn(int opcode, String owner, String name, String desc, boolean itf) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitMethodInsn:", opc(opcode), " owner = ", owner, " name = ", name, " desc = ", desc, getStackTrace());
        super.visitMethodInsn(opcode, owner, name, desc, itf);
    }

    public void visitTypeInsn(int opcode, String type) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitTypeInsn:", opc(opcode), " type = ",  type, getStackTrace());
        super.visitTypeInsn(opcode, type);
    }

    public void visitVarInsn(int opcode, int var) {
        Debug.debug(Debug.Type.CODEGEN, 2, "visitVarInsn:", opc(opcode), " var = " , var, getStackTrace());
        super.visitVarInsn(opcode, var);
    }

    /**
     * the correct way to get a local is to call createCompilerLocal,
     * which will give you a stack offset that acts as a handle on the
     * local variable you requested, and then to hand that local
     * variable back again when you're done by calling
     * disposeCompilerLocal so that debug information can be generated
     * where possible, and so that stack slots can be reused in a
     * sensible way.  If you are representing a variable in Fortress
     * source code, you should do this in the constructor for a
     * VarCodeGen; CodeGen maintains a lexEnv that maps a Fortress
     * variable to the corresponding VarCodeGen. */

    // Non-user-accessible local variable, of the descriptor type; null for a pointer that the
    // debug information leaves out.
    public int createCompilerLocal(String _name, String type) {
        if (localVariableCount != varNames.size()) {
            throw new CompilerError("Trying to create local " + _name +
                                       " but current metadata is off\nlocalVariableCount = " +
                                       localVariableCount +
                                       "\nvarNames = " + varNames);
        }
        Debug.debug(Debug.Type.CODEGEN, 2,
                    "LOCAL create ", localVariableCount, " ", _name);
        varNames.add(_name);
        varTypes.add(type);
        Label start = new Label();
        visitLabel(start);
        varFirstUse.add(start);

        int local = localVariableCount++;
        // The second word of a long or a double.
        for (int w = 1; w < words(type); w++, localVariableCount++) {
            varNames.add(null);
            varTypes.add(null);
            varFirstUse.add(null);
        }
        return local;
    }

    private static int words(String type) {
        return type == null ? 1 : Slots.words(type);
    }

    // I need to reserve slot 0.  
    public int reserveSlot0() {
        return createCompilerLocal("this", null);
    }

    public void disposeCompilerLocal(int localId) {
        if (localId >= localVariableCount) {
            throw new CompilerError("Trying to dispose of local " + localId +
                                       " but current metadata is off\nlocalVariableCount = " +
                                       localVariableCount +
                                       "\nvarNames = " + varNames);
        }
        String ty = varTypes.get(localId);
        if (ty != null) {
            Label finish = new Label();
            visitLabel(finish);
            visitLocalVariable(varNames.get(localId), ty, null, varFirstUse.get(localId), finish, localId);
        }
        Debug.debug(Debug.Type.CODEGEN, 2,
                    "LOCAL destroy ", localId, " ", varNames.get(localId));
        if (localId + words(ty) == localVariableCount) {
            while (localVariableCount > localId) {
                localVariableCount--;
                varNames.remove(localVariableCount);
                varTypes.remove(localVariableCount);
                varFirstUse.remove(localVariableCount);
            }
        } else {
            varNames.set(localId, null);
            varTypes.set(localId, null);
            varFirstUse.set(localId, null);
        }
    }

    public int getThis() {
        if (hasThis) {
            return 0;
        } else {
            throw new CompilerError("Trying to get this/self in static method.");
        }
    }

}
