/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.Label;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.MethodVisitor;

import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AbstractNode;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeFactory;
// import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.InstantiationMap;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.Useful;
import com.sun.fortress.compiler.NamingCzar;

import static com.sun.fortress.exceptions.ProgramError.errorMsg;

/**
 * VarCodeGen stores necessary information about a (local) variable
 * and generates code for references to that variable.
 */
public abstract class VarCodeGen {
    protected final String name;
    public final Type fortressType;
    public final int sizeOnStack;

    public VarCodeGen(String name, Type fortressType) {
        super();
        this.name = name;
        this.fortressType = fortressType;
        // TODO: compute sizeOnStack correctly for non-pointer types.
        this.sizeOnStack = 1;
    }

    public static String varCGName(IdOrOp nm, List<StaticArg> lsargs) {
        return NamingCzar.idOrOpToString(nm) +
            (lsargs != null && lsargs.size() > 0 ? lsargs.toString() : "");
    }
    
    public VarCodeGen(IdOrOp name, List<StaticArg> lsargs, Type fortressType) {
        this(varCGName(name, lsargs), fortressType);
    }

    public VarCodeGen(IdOrOp name, Type fortressType) {
        this(name.getText(), fortressType);
    }

    public String getName() {
        return name;
    }
    
    public String toString() {
        return "VarCodeGen[] " + name + ":" + fortressType;
    }

    public boolean isAMutableLocalVar() {
        if (this instanceof LocalMutableVar) return true; else return false;
    }

    public boolean isAMutableTaskVar() {
        if (this instanceof MutableTaskVarCodeGen) return true; else return false;
    }

    public boolean isAMutableStaticBinding() {
        if (this instanceof MutableStaticBinding) return true; else return false;
    }

    /** Generate code to push the value of this variable onto the Java stack.
     */
    public abstract void pushValue(CodeGenMethodVisitor mv);

    public void pushValue(CodeGenMethodVisitor mv, String static_args) {
        if (static_args.length() == 0)
            pushValue(mv);
        else
            throw new CompilerError(errorMsg("Unexpected static args supplied to " + name +", statics = " + static_args));
    }

    public void assignHandle(CodeGenMethodVisitor mv) {
        assignValue(mv);
    }

    public void pushHandle(CodeGenMethodVisitor mv) {
        pushValue(mv);
    }

    /** Generate code to assign the value of this variable from the
     *  top of the Java stack. */
    public abstract void assignValue(CodeGenMethodVisitor mv);

    /** Generate metadata after last reference to this variable. */
    public abstract void outOfScope(CodeGenMethodVisitor mv);

    /************************************************************
     * Specific kinds of Variables.
     ************************************************************/

    public static abstract class StackVar extends VarCodeGen {
        protected final int offset;

        protected StackVar(IdOrOp name, Type fortressType, CodeGen cg) {
            super(name, fortressType);
            String tyDesc = null;
            if (fortressType != null) {
                tyDesc = NamingCzar.jvmTypeDesc(fortressType, cg.thisApi(), Flatten.Role.LOCAL);
            }
            this.offset = cg.mv.createCompilerLocal(name.getText(), tyDesc);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, offset);
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ASTORE, offset);
        }


        public void outOfScope(CodeGenMethodVisitor mv) {
            mv.disposeCompilerLocal(offset);
        }

        public String toString() {
            return "VarCodeGen[StackVar] " + name + ":" + fortressType;
        }
    }

    protected abstract static class NeedsType extends VarCodeGen {

        protected final String packageAndClassName;
        protected final String objectFieldName;
        protected final String classDesc;

        public NeedsType(IdOrOp id, Type fortressType, String owner, String name, String desc) {
            super(id, fortressType);
            this.packageAndClassName = owner;
            this.objectFieldName = name;
            this.classDesc = desc;
        }
        
        public NeedsType(IdOrOp id, List<StaticArg> lsargs, Type fortressType, String owner, String name, String desc) {
            super(id, lsargs, fortressType);
            this.packageAndClassName = owner;
            this.objectFieldName = name;
            this.classDesc = desc;
        }
    }


    public static class FieldVar extends NeedsType {
        public FieldVar(IdOrOp id, Type fortressType, String owner, String name, String desc) {
            super(id, fortressType, owner, name, desc);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, 0);
            mv.visitFieldInsn(Opcodes.GETFIELD, packageAndClassName, objectFieldName, classDesc);
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, 0);
            mv.visitInsn(Opcodes.SWAP);
            mv.visitFieldInsn(Opcodes.PUTFIELD, packageAndClassName, objectFieldName, classDesc);
        }

        public String toString() {
            return "VarCodeGen[FieldVar] " + name + ":" + fortressType;
        }

        @Override
        public void outOfScope(CodeGenMethodVisitor mv) {
            // TODO Auto-generated method stub

        }

    }

    /** A var field of an object, a var value parameter among them.  The object's field holds a
     *  MutableFValue cell and the value lives in the cell, as for a top-level var, so that reads
     *  and writes go through the current transaction and a nested code-generation context
     *  captures the cell: it is a MutableStaticBinding whose cell is reached through the object.
     */
    public static class MutableFieldVar extends MutableStaticBinding {
        private final IdOrOp id;

        public MutableFieldVar(IdOrOp id, Type fortressType, String owner, String name,
                               String typeInternalName) {
            super(id, fortressType, owner, name, typeInternalName);
            this.id = id;
        }

        protected void pushCell(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, 0);
            mv.visitFieldInsn(Opcodes.GETFIELD, packageAndClassName, objectFieldName, classDesc);
        }

        /** The field's write in the object's constructor: a new cell around the value on the
         *  stack, stored in the object's field. */
        public VarCodeGen firstWrite() {
            return new FieldVar(id, fortressType, packageAndClassName, objectFieldName, classDesc) {
                public void assignValue(CodeGenMethodVisitor mv) {
                    mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                                       "com/sun/fortress/compiler/runtimeValues/MutableFValue",
                                       "make",
                                       "(" + NamingCzar.descFortressAny + ")" + classDesc);
                    super.assignValue(mv);
                }
            };
        }

        public String toString() {
            return "VarCodeGen[MutableFieldVar] " + name + ":" + fortressType;
        }

    }

    public static class StaticBinding extends NeedsType {

        List<String> sparams;

        private StaticBinding(IdOrOp id, Type fortressType, String owner, String name, String desc, List<String> sparams) {
            super(id, fortressType, owner, name, desc);
            this.sparams = sparams;
        }

        public StaticBinding(IdOrOp id, Type fortressType, String owner, String name, String desc) {
            super(id, fortressType, owner, name, desc);
            this.sparams = Collections.emptyList();
        }

        public StaticBinding(IdOrOp id, List<StaticArg> lsargs, Type fortressType, String owner, String name, String desc) {
            super(id, lsargs, fortressType, owner, name, desc);
            this.sparams = Collections.emptyList();
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            mv.visitFieldInsn(Opcodes.GETSTATIC, packageAndClassName, objectFieldName, classDesc);
        }

        public void pushValue(CodeGenMethodVisitor mv, String static_args) {
            String cd = classDesc;

            if (static_args.length() > 0) {
                // need to rewrite the classDesc given static args.
                ArrayList<String> sargs = new ArrayList<String>();
                InstantiationMap.canonicalizeStaticParameters(static_args,
                                                              static_args.indexOf(Naming.LEFT_OXFORD),
                                                              static_args.lastIndexOf(Naming.RIGHT_OXFORD),
                                                              sargs);

                Map<String, String> xlation  = Useful.map(sparams, sargs);

                InstantiationMap im = new InstantiationMap(xlation);

                cd = im.getUnmangledTypeDesc(cd);

            }

            // TODO work in progress.
            mv.visitFieldInsn(Opcodes.GETSTATIC, packageAndClassName+static_args, objectFieldName, cd);
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            throw new CompilerError(errorMsg("Invalid assignment to static binding ",name,
                    ": ", fortressType));
        }

        public String toString() {
            return "VarCodeGen[StaticBinding] " + name + ":" + fortressType;
        }


        @Override
        public void outOfScope(CodeGenMethodVisitor mv) {
            // never happens
        }

    }

    /** A mutable variable declared at the top level of a component.  Like
     * StaticBinding it lives in the singleton field of its own inner class,
     * but that field holds a MutableFValue cell rather than the value, so that
     * reads and writes can go through the current transaction exactly as
     * LocalMutableVar and MutableTaskVarCodeGen do, and so that a nested
     * code-generation context captures the cell rather than a copy of the
     * value.  A separate class rather than a flag on StaticBinding, so that
     * assignment to an immutable top-level variable keeps failing.
     */
    public static class MutableStaticBinding extends NeedsType {

        /** Internal name of the variable's declared type, for the cast after
         *  reading the cell. */
        private final String typeInternalName;

        public MutableStaticBinding(IdOrOp id, Type fortressType, String owner, String name,
                                    String typeInternalName) {
            super(id, fortressType, owner, name, NamingCzar.descFortressMutableFValueInternal);
            this.typeInternalName = typeInternalName;
        }

        protected void pushCell(CodeGenMethodVisitor mv) {
            mv.visitFieldInsn(Opcodes.GETSTATIC, packageAndClassName, objectFieldName, classDesc);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            Label atomicEnd = new Label();
            Label end = new Label();
            mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "inATransaction",
                               "()Z");
            mv.visitJumpInsn(Opcodes.IFEQ, atomicEnd);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "getCurrentTransaction",
                               "()Lcom/sun/fortress/runtimeSystem/Transaction;");
            pushCell(mv);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                               "com/sun/fortress/runtimeSystem/Transaction",
                               "TXRead",
                               "(" + NamingCzar.descFortressMutableFValueInternal + ")" + NamingCzar.descFortressAny);
            mv.visitJumpInsn(Opcodes.GOTO, end);
            mv.visitLabel(atomicEnd);

            pushCell(mv);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                               "com/sun/fortress/compiler/runtimeValues/MutableFValue",
                               "getValue",
                               "()" + NamingCzar.descFortressAny);
            mv.visitLabel(end);
            InstantiatingClassloader.generalizedCastTo(mv, typeInternalName);
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            // The value to assign is already on the stack.
            Label atomicEnd = new Label();
            Label end = new Label();

            mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "inATransaction",
                               "()Z");
            mv.visitJumpInsn(Opcodes.IFEQ, atomicEnd);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "getCurrentTransaction",
                               "()Lcom/sun/fortress/runtimeSystem/Transaction;");
            mv.visitInsn(Opcodes.SWAP);
            pushCell(mv);
            mv.visitInsn(Opcodes.SWAP);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                               "com/sun/fortress/runtimeSystem/Transaction",
                               "TXWrite",
                               "(" + NamingCzar.descFortressMutableFValueInternal + NamingCzar.descFortressAny + ")V");
            mv.visitJumpInsn(Opcodes.GOTO, end);
            mv.visitLabel(atomicEnd);

            pushCell(mv);
            mv.visitInsn(Opcodes.SWAP);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                               "com/sun/fortress/compiler/runtimeValues/MutableFValue",
                               "setValue",
                               "(" + NamingCzar.descFortressAny + ")V");
            mv.visitLabel(end);
        }

        public void pushHandle(CodeGenMethodVisitor mv) {
            pushCell(mv);
        }

        public void assignHandle(CodeGenMethodVisitor mv) {
            throw new CompilerError(errorMsg("Invalid assignment to the cell of top-level variable ",
                                             name, ": ", fortressType));
        }

        public String toString() {
            return "VarCodeGen[MutableStaticBinding] " + name + ":" + fortressType;
        }

        @Override
        public void outOfScope(CodeGenMethodVisitor mv) {
            // never happens
        }

    }

    /** Function parameter.  Since function parameters are immutable
     * in Fortress, we assume that we won't need other special
     * provisions for them (we'll simply copy references where
     * necessary).
     */
    public static class ParamVar extends StackVar {

        public ParamVar(IdOrOp name, Type fortressType, CodeGen cg) {
            super(name, fortressType, cg);
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            throw new CompilerError(errorMsg("Invalid assignment to ",name,
                                             ": ", fortressType,
                                             " param ",offset,
                                             " size ", sizeOnStack));
        }

        public String toString() {
            return "VarCodeGen[ParamVar] " + name + ":" + fortressType;
        }

    }

    /** Local variable not visible outside current activation.  We
     *  don't presently distinguish mutable and immutable locals;
     *  perhaps we should.  A LocalVar doesn't include any variable
     *  that might scope over a local lambda, local object
     *  declaration, across work items, etc.  Those will require
     *  separate subclasses, which is one of the reasons VarCodeGen is
     *  structured this way in the first place.
     */
    public static class LocalVar extends StackVar {
        public LocalVar(IdOrOp name, Type fortressType, CodeGen cg) {
            super(name, fortressType, cg);
        }

        public String toString() {
            return "VarCodeGen[localVar] " + name + ":" + fortressType;
        }

    }

    /* A cell holds its value as Any: cast it to the variable's type, a tuple to its boxed class,
       as CodeGen casts a tuple. */
    static void castCellValue(MethodVisitor mv, Type fortressType, APIName ifNone) {
        if (fortressType instanceof TupleType)
            InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(fortressType, ifNone, Flatten.Role.CAST_TARGET));
        else
            mv.visitTypeInsn(Opcodes.CHECKCAST, NamingCzar.jvmTypeDesc(fortressType, ifNone, Flatten.Role.CAST_TARGET));
    }

    public static class LocalMutableVar extends VarCodeGen {
        // LocalMutableVar's must be MutableFValues
        int offset;
        public final String name;
        public final Type fortressType;
        private final APIName ifNone;

        /* Whether a closure, a local function or a task of the scope names the local: then every
           access asks whether it runs in a transaction, as another thread or a later call may. */
        private final boolean captured;
        /* Whether an atomic block of the scope names the local: then an access outside such a
           block asks too, since a nested block's writes reach the enclosing transaction and not
           the cell (atomic.tex, "Atomic Expressions"). */
        private final boolean namedInABlock;
        /* The atomic blocks of the method that enclose the declaration. */
        private final int declarationDepth;

        public LocalMutableVar(IdOrOp id, Type fortressType, CodeGen cg, APIName ifNone,
                               boolean captured, boolean namedInABlock) {
            super(id.getText(), fortressType);
            this.name = id.getText();
            this.fortressType = fortressType;
            this.offset = cg.mv.createCompilerLocal(name, NamingCzar.descFortressMutableFValueInternal);
            this.ifNone = ifNone;
            this.captured = captured;
            this.namedInABlock = namedInABlock;
            this.declarationDepth = cg.mv.atomicDepth;
            cg.mv.visitTypeInsn(Opcodes.NEW, "com/sun/fortress/compiler/runtimeValues/MutableFValue");
            cg.mv.visitInsn(Opcodes.DUP);
            cg.mv.visitMethodInsn(Opcodes.INVOKESPECIAL,
                                  "com/sun/fortress/compiler/runtimeValues/MutableFValue",
                                  "<init>",
                                  "()V");
            cg.mv.visitVarInsn(Opcodes.ASTORE, offset);
        }

        /* How an access at the method's current depth of atomic blocks reaches the cell. Only
           this thread reaches a local that nothing captures, and a block undoes only what
           existed before it began (atomic.tex, "Atomic Expressions"): so an access inside a
           block that does not enclose the declaration goes to the transaction, an access of a
           local that no block names goes to the cell, and only the rest asks. */
        private static final int ASK = 0, TRANSACTION = 1, CELL = 2;

        private int access(CodeGenMethodVisitor mv) {
            if (captured) return ASK;
            if (mv.atomicDepth > declarationDepth) return TRANSACTION;
            if (namedInABlock) return ASK;
            return CELL;
        }

        // For Debugging
        public void printString(CodeGenMethodVisitor mv, String s) {
            mv.visitFieldInsn(Opcodes.GETSTATIC, "java/lang/System", "out", "Ljava/io/PrintStream;");
            mv.visitLdcInsn(s);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, "java/io/PrintStream", "println", "(Ljava/lang/String;)V");
        }
    
        public void assignValue(CodeGenMethodVisitor mv) {
            Label atomicEnd = new Label();
            Label end = new Label();
            int how = access(mv);

            if (how == ASK) {
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, 
                                   "com/sun/fortress/runtimeSystem/BaseTask",
                                   "inATransaction",
                                   "()Z");
                mv.visitJumpInsn(Opcodes.IFEQ, atomicEnd);
            }
            if (how != CELL) {
                mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                                   "com/sun/fortress/runtimeSystem/BaseTask",
                                   "getCurrentTransaction",
                                   "()Lcom/sun/fortress/runtimeSystem/Transaction;");
                mv.visitInsn(Opcodes.SWAP);            
                mv.visitVarInsn(Opcodes.ALOAD, offset);
                mv.visitInsn(Opcodes.SWAP);    
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                                   "com/sun/fortress/runtimeSystem/Transaction",
                                   "TXWrite",
                                   "(" + NamingCzar.descFortressMutableFValueInternal + NamingCzar.descFortressAny + ")V");
            }
            if (how == ASK) {
                mv.visitJumpInsn(Opcodes.GOTO, end);
                mv.visitLabel(atomicEnd);
            }
            if (how != TRANSACTION) {
                mv.visitVarInsn(Opcodes.ALOAD, offset);
                mv.visitInsn(Opcodes.SWAP);
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, 
                                   "com/sun/fortress/compiler/runtimeValues/MutableFValue", 
                                   "setValue",
                                   "(" + NamingCzar.descFortressAny + ")V");
            }
            if (how == ASK) mv.visitLabel(end);
        }

        public void assignHandle(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ASTORE, offset);
        }

        public void pushHandle(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, offset);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            Label atomicEnd = new Label();
            Label end = new Label();
            int how = access(mv);

            if (how == ASK) {
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, 
                                   "com/sun/fortress/runtimeSystem/BaseTask",
                                   "inATransaction",
                                   "()Z");
                mv.visitJumpInsn(Opcodes.IFEQ, atomicEnd);
            }
            if (how != CELL) {
                mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                                   "com/sun/fortress/runtimeSystem/BaseTask",
                                   "getCurrentTransaction",
                                   "()Lcom/sun/fortress/runtimeSystem/Transaction;");
                mv.visitVarInsn(Opcodes.ALOAD, offset);
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                                   "com/sun/fortress/runtimeSystem/Transaction",
                                   "TXRead",
                                   "(" + NamingCzar.descFortressMutableFValueInternal + ")" + NamingCzar.descFortressAny);
            }
            if (how == ASK) {
                mv.visitJumpInsn(Opcodes.GOTO, end);
                mv.visitLabel(atomicEnd);
            }
            if (how != TRANSACTION) {
                mv.visitVarInsn(Opcodes.ALOAD, offset);
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/MutableFValue", 
                                   "getValue",
                                   "()" + NamingCzar.descFortressAny);
            }
            if (how == ASK) mv.visitLabel(end);
            castCellValue(mv, fortressType, ifNone);
        }

        public String toString() {
            return "VarCodeGen[localMutableVar] " + name + ":" + fortressType;
        }

        public void outOfScope(CodeGenMethodVisitor mv) {
            mv.disposeCompilerLocal(offset);
        }
    }

    public static class TaskVarCodeGen extends VarCodeGen {
        final String taskClass;
        private final APIName ifNone;

        public TaskVarCodeGen(VarCodeGen v, String taskClass, APIName ifNone, ClassVisitor cw) {
            super(v.name, v.fortressType);
            this.taskClass = taskClass;
            this.ifNone = ifNone;
            Debug.debug(Debug.Type.CODEGEN, 1,
                        "Creating a new TaskVarCodeGen from VarCodeGen " + v);

            cw.visitField(Opcodes.ACC_PUBLIC + Opcodes.ACC_FINAL, v.name,
                          NamingCzar.jvmTypeDesc(v.fortressType, ifNone, Flatten.Role.FIELD),
                          null, null);
        }

        public TaskVarCodeGen(IdOrOp name, Type fortressType, String taskClass, APIName ifNone, ClassVisitor cw) {
            super(name, fortressType);
            this.ifNone = ifNone;
            this.taskClass = taskClass;
            cw.visitField(Opcodes.ACC_PUBLIC + Opcodes.ACC_FINAL, name.getText(),
                          NamingCzar.jvmTypeDesc(fortressType, ifNone, Flatten.Role.FIELD),
                          null, null);
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitFieldInsn(Opcodes.GETFIELD, taskClass,
                              getName(),
                              NamingCzar.jvmTypeDesc(fortressType, ifNone, Flatten.Role.FIELD)) ;

        }

        public void assignValue(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitInsn(Opcodes.SWAP);
            mv.visitFieldInsn(Opcodes.PUTFIELD, taskClass,
                              getName(),
                              NamingCzar.jvmTypeDesc(fortressType, ifNone, Flatten.Role.FIELD)
                              );
//            mv.visitMethodInsn(Opcodes.INVOKESTATIC, NamingCzar.internalFortressVoid, NamingCzar.make,
//                           Naming.makeMethodDesc("", NamingCzar.descFortressVoid));
        }

        public void outOfScope(CodeGenMethodVisitor mv) {
            // We've already told asm about our type and such.
        }

    }

    public static class MutableTaskVarCodeGen extends VarCodeGen {
        final String taskClass;
        private final APIName ifNone;

        public MutableTaskVarCodeGen(LocalMutableVar lmv, String taskClass, APIName ifNone, 
                                     ClassVisitor cw, CodeGenMethodVisitor mv) {
            super(lmv.name, lmv.fortressType);
            this.taskClass = taskClass;
            this.ifNone = ifNone;

            cw.visitField(Opcodes.ACC_PUBLIC + Opcodes.ACC_FINAL, lmv.name,
                          "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;",
                          null, null);
        }

        public MutableTaskVarCodeGen(MutableStaticBinding msb, String taskClass, APIName ifNone,
                                     ClassVisitor cw, CodeGenMethodVisitor mv) {
            super(msb.getName(), msb.fortressType);
            this.taskClass = taskClass;
            this.ifNone = ifNone;
            cw.visitField(Opcodes.ACC_PUBLIC + Opcodes.ACC_FINAL, msb.getName(),
                          "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;",
                          null, null);
        }

        public MutableTaskVarCodeGen(MutableTaskVarCodeGen mtvcg, String taskClass, APIName ifNone,
                                     ClassVisitor cw, CodeGenMethodVisitor mv) {
            super(mtvcg.name, mtvcg.fortressType);
            this.taskClass = taskClass;
            this.ifNone = ifNone;
            cw.visitField(Opcodes.ACC_PUBLIC + Opcodes.ACC_FINAL, mtvcg.name,
                          "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;",
                          null, null);
        }

        public void assignHandle(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitInsn(Opcodes.SWAP);
            mv.visitFieldInsn(Opcodes.PUTFIELD, taskClass, getName(), 
                               "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;");
        }

        public void assignValue(CodeGenMethodVisitor mv) {
            Label atomicEnd = new Label();
            Label end = new Label();
            
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, 
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "inATransaction",
                               "()Z");
            mv.visitJumpInsn(Opcodes.IFEQ, atomicEnd);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "getCurrentTransaction",
                               "()Lcom/sun/fortress/runtimeSystem/Transaction;");
            mv.visitInsn(Opcodes.SWAP);            
            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitFieldInsn(Opcodes.GETFIELD, taskClass,
                              getName(),
                              "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;");       
            mv.visitInsn(Opcodes.SWAP);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                               "com/sun/fortress/runtimeSystem/Transaction",
                               "TXWrite",
                               "(" + NamingCzar.descFortressMutableFValueInternal + NamingCzar.descFortressAny + ")V");
            mv.visitJumpInsn(Opcodes.GOTO, end);
            mv.visitLabel(atomicEnd);

            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitFieldInsn(Opcodes.GETFIELD, taskClass,
                              getName(),
                              "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;");       
            mv.visitInsn(Opcodes.SWAP);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, 
                               "com/sun/fortress/compiler/runtimeValues/MutableFValue", 
                               "setValue",
                               "(" + NamingCzar.descFortressAny + ")V");
            mv.visitLabel(end);

        }

        public void pushHandle(CodeGenMethodVisitor mv) {
            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitFieldInsn(Opcodes.GETFIELD, taskClass,
                              getName(),
                              "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;");
        }

        public void pushValue(CodeGenMethodVisitor mv) {
            Label atomicEnd = new Label();
            Label end = new Label();
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, 
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "inATransaction",
                               "()Z");
            mv.visitJumpInsn(Opcodes.IFEQ, atomicEnd);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                               "com/sun/fortress/runtimeSystem/BaseTask",
                               "getCurrentTransaction",
                               "()Lcom/sun/fortress/runtimeSystem/Transaction;");
            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitFieldInsn(Opcodes.GETFIELD, taskClass,
                              getName(),
                              "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;");

            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL,
                               "com/sun/fortress/runtimeSystem/Transaction",
                               "TXRead",
                               "(" + NamingCzar.descFortressMutableFValueInternal + ")" + NamingCzar.descFortressAny);

            mv.visitJumpInsn(Opcodes.GOTO, end);
            mv.visitLabel(atomicEnd);

            mv.visitVarInsn(Opcodes.ALOAD, mv.getThis());
            mv.visitFieldInsn(Opcodes.GETFIELD, taskClass,
                              getName(),
                              "Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;");
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, "com/sun/fortress/compiler/runtimeValues/MutableFValue", 
                               "getValue",
                               "()" + NamingCzar.descFortressAny);
            mv.visitLabel(end);
            castCellValue(mv, fortressType, ifNone);

        }

        public String toString() {
            return "VarCodeGen[MutableTaskVarCodeGen] " + name + ":" + fortressType;
        }

        public void outOfScope(CodeGenMethodVisitor mv) {
            // We've already told asm about our type and such.
        }
 
    }

    public static class BaseTaskVar extends ParamVar {
        public BaseTaskVar(CodeGen cg) {
            super(NodeFactory.makeId(NodeFactory.internalSpan, "ParentTask"),
                  NodeFactory.makeVarType(NodeFactory.internalSpan, NodeFactory.makeId(NodeFactory.internalSpan, "com/sun/fortress/runtimeSystem/BaseTask")),
                  cg);
        }

         public void pushValue(CodeGenMethodVisitor mv) {
             mv.visitMethodInsn(Opcodes.INVOKESTATIC, "com/sun/fortress/runtimeSystem/BaseTask", 
                          "getCurrentTask",
                          "()Lcom/sun/fortress/runtimeSystem/BaseTask;");
         }
    }


}