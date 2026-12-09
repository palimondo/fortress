/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/
package com.sun.fortress.runtimeSystem;

import java.math.BigInteger;
import java.util.List;
import java.util.Map;

import org.objectweb.asm.AnnotationVisitor;
import org.objectweb.asm.Attribute;
import org.objectweb.asm.Label;
// import org.objectweb.asm.MethodHandle;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.Type;

import com.sun.fortress.useful.MagicNumbers;
import com.sun.fortress.useful.Pair;
import com.sun.fortress.useful.Useful;

public class MethodInstantiater extends MethodVisitor {

    InstantiationMap xlation;
    InstantiatingClassloader icl;

    public MethodInstantiater(MethodVisitor mv, InstantiationMap xlation, InstantiatingClassloader icl) {
        super(Opcodes.ASM9, mv);
        this.xlation = xlation;
        this.icl = icl;
    }

    public AnnotationVisitor visitAnnotation(String desc, boolean visible) {
        return mv.visitAnnotation(xlation.getTypeName(desc), visible);
    }

    public AnnotationVisitor visitAnnotationDefault() {
        return mv.visitAnnotationDefault();
    }

    public void visitAttribute(Attribute attr) {
        // Let's hope we don't need to translate these
        mv.visitAttribute(attr);
    }

    public void visitCode() {
        mv.visitCode();
    }

    public void visitEnd() {
        mv.visitEnd();
    }

    /* The magic method that a code generator writes for the descriptor of a static argument
       that names the static parameters of the code that holds it: CONST.RTTI followed by the
       argument between oxfords, whose instance this loader substitutes (visitMethodInsn). */
    public static final String RTTI_METHOD = "RTTI";

    public static final String FACTORY_SUFFIX =
        Naming.RIGHT_OXFORD + Naming.RTTI_CLASS_SUFFIX;

    public final static int FACTORY_SUFFIX_LENGTH = FACTORY_SUFFIX.length();

    public void visitFieldInsn(int opcode, String owner, String name, String orig_desc) {
        owner = xlation.getTypeName(owner);
        name = xlation.getTypeName(name);
        String desc = xlation.getFieldDesc(orig_desc);
        if (owner.endsWith(FACTORY_SUFFIX) && name.equals(Naming.RTTI_SINGLETON)) {
            rttiReference(owner);
        } else if (opcode ==  Opcodes.PUTSTATIC && name.equals(Naming.CLOSURE_FIELD_NAME)) {
            String unwrapped_desc = xlation.getFieldDesc(orig_desc, true);
            String wrapped_desc = xlation.getFieldDesc(orig_desc, false);
            if (! wrapped_desc.equals(unwrapped_desc)) {
                /* This is a hack; when a closure looks different depending on
                 * how its descriptor translates (wrapped vs not), that means that
                 * there will be a second closure field, and it needs to be initialized.
                 */
                mv.visitFieldInsn(Opcodes.PUTSTATIC, owner, name, unwrapped_desc);
                mv.visitFieldInsn(Opcodes.GETSTATIC, owner, name, unwrapped_desc);
                mv.visitFieldInsn(Opcodes.PUTSTATIC, owner, name, wrapped_desc);

            } else {
                mv.visitFieldInsn(opcode, owner, name, desc);
            }
        } else {
            mv.visitFieldInsn(opcode, owner, name, desc);
        }
    }

    /**
     * @param owner
     */
    public void rttiReference(String owner) {
        int lox_index = owner.indexOf(Naming.LEFT_OXFORD);
        if (lox_index != -1) {
            int rox_index = owner.lastIndexOf(Naming.RIGHT_OXFORD);
            String stem = owner.substring(0,lox_index);
            List<String> parameters = RTHelpers.extractStringParameters(
                    owner, lox_index, rox_index);


            // special case hack for tuples, and arrows
            if (stem.equals(Naming.TUPLE_TAG) || stem.equals("ConcreteTuple")) {
                stem = Naming.tupleRTTIclass(parameters.size());
            } else if (stem.equals(Naming.ARROW_TAG) || stem.equals(InstantiatingClassloader.ABSTRACT_ +Naming.ARROW_TAG )) {
            	stem = Naming.arrowRTTIclass(parameters.size());
            } else if (stem.contains(Naming.ENVELOPE)  && stem.endsWith(Naming.ARROW_TAG)) {
            	stem = Naming.arrowRTTIclass(parameters.size());
            } else if (stem.equals(Naming.UNION)) {

            } else {
                // a real class that might have opr parameters.
                // Obtain the xldata for the original type
                Naming.XlationData xldata =
                    icl.xlationForGeneric(owner.substring(0,rox_index+1));
                List<Boolean> filter = xldata.isOprKind();
                List<String> opr_params = Useful.retain(parameters, filter);
                parameters = Useful.exclude(parameters, filter);
                stem = Naming.oprArgAnnotatedRTTI(stem, opr_params);
            }

            //recursive call
            for (String parameter : parameters) {
                rttiReference(parameter);
            }

            //call the factory
            String stem_rtti = Naming.stemClassToRTTIclass(stem);
            if (parameters.size() == 0) {
                // every static argument was an opr, annotated onto the stem:
                // its RTTI class has no factory, only the singleton, as below
                mv.visitFieldInsn(Opcodes.GETSTATIC, stem_rtti, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
                return;
            }
            String fact_sig = Naming.rttiFactorySig(parameters.size());
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, stem_rtti, Naming.RTTI_FACTORY, fact_sig);
        } else if (isSizeLiteral(owner)) {
            sizeReference(mv, owner);
        } else {
            //just get the field
            String ownerRTTIc = Naming.stemClassToRTTIclass(owner);
        	if (ownerRTTIc.startsWith(Naming.SNOWMAN)) {
        	    ownerRTTIc = ownerRTTIc.replaceFirst(Naming.SNOWMAN, Naming.RT_VALUES_PKG + "FVoid");
            }
        	mv.visitFieldInsn(Opcodes.GETSTATIC, ownerRTTIc, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
        }
    }

    /**
     * A size static argument is written as its number, and no Fortress name
     * begins with a digit or a minus sign.
     */
    public static boolean isSizeLiteral(String s) {
        char c = s.charAt(0);
        return c == '-' || Character.isDigit(c);
    }

    /**
     * Push the descriptor of the size whose text is given.
     */
    public static void sizeReference(MethodVisitor mv, String size) {
        mv.visitLdcInsn(size);
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.SIZE_RTTI_CONTAINER_TYPE, Naming.SIZE_RTTI_FACTORY,
                "(Ljava/lang/String;)" + Naming.RTTI_CONTAINER_DESC, false);
    }

    public void visitFrame(int type, int nLocal, Object[] local, int nStack,
            Object[] stack) {
        mv.visitFrame(type, nLocal, local, nStack, stack);
    }

    public void visitIincInsn(int var, int increment) {
        mv.visitIincInsn(var, increment);
    }

    public void visitInsn(int opcode) {
        mv.visitInsn(opcode);
    }

    public void visitIntInsn(int opcode, int operand) {
        mv.visitIntInsn(opcode, operand);
    }

    public void visitJumpInsn(int opcode, Label label) {
        mv.visitJumpInsn(opcode, label);
    }

    public void visitLabel(Label label) {
        mv.visitLabel(label);
    }

    public void visitLdcInsn(Object cst) {
        mv.visitLdcInsn(cst);
    }

    public void visitLineNumber(int line, Label start) {
        mv.visitLineNumber(line, start);
    }

    public void visitLocalVariable(String name, String desc, String signature,
            Label start, Label end, int index) {
        desc = xlation.getFieldDesc(desc);
        signature = xlation.getTypeName(signature);

        mv.visitLocalVariable(name, desc, signature, start, end, index);
    }

    public void visitLookupSwitchInsn(Label dflt, int[] keys, Label[] labels) {
        mv.visitLookupSwitchInsn(dflt, keys, labels);
    }

    public void visitMaxs(int maxStack, int maxLocals) {
        mv.visitMaxs(maxStack, maxLocals);
    }

    public void visitMethodInsn(int opcode, String owner, String name,
            String desc, boolean itf) {
        String oname = name;
        String descSplice = ""; // used to transform calls to union/intersection
        if (owner.equals(Naming.magicInterpClass)) {
            name = xlation.getTypeName(name);
            String op = Naming.encodedOp(name);
            String s = Naming.encodedConst(name);
            if (op.equals(Naming.hashMethod)) {
                long hash_sargs = MagicNumbers.hashStringLong(s);
                mv.visitLdcInsn(Long.valueOf(hash_sargs));
            } else if (op.equals(Naming.stringMethod)) {
                mv.visitLdcInsn(s);
            } else if (op.equals(Naming.natMethod)) {
                // s is the instantiated size between oxfords; a size read as a
                // value is a ZZ32 (P-173), and one beyond it raises IntegerOverflow there
                BigInteger bi = new BigInteger(s.substring(1, s.length() - 1));
                String zz32 = Naming.RT_VALUES_PKG + "FZZ32";
                if (bi.bitLength() <= 31) {
                    mv.visitLdcInsn(Integer.valueOf(bi.intValue()));
                    mv.visitMethodInsn(Opcodes.INVOKESTATIC, zz32, "make", "(I)L" + zz32 + ";", false);
                } else {
                    mv.visitLdcInsn(bi.toString());
                    mv.visitMethodInsn(Opcodes.INVOKESTATIC, zz32, "makeSize", "(Ljava/lang/String;)L" + zz32 + ";", false);
                }
            } else if (op.equals(RTTI_METHOD)) {
                // s is a static argument of the instance between oxfords: its descriptor,
                // as for a static argument of a class that this loader instantiates
                rttiReference(s.substring(1, s.length() - 1));
            } else {
                throw new Error("Invocation of magic class Method '"+oname+
                          "' ('"+name+"') seen, but op is not recognized.");
            }
        } else {
            String new_owner = xlation.getTypeName(owner);  // demangled.
            if (opcode == Opcodes.INVOKEINTERFACE && !new_owner.equals(owner) ) {
                if (new_owner.contains(Naming.LEFT_OXFORD)) {
                    if (new_owner.startsWith(Naming.UNION_OX)) {
                        // replace invokeinterface with invokestatic, modify desc
                        opcode = Opcodes.INVOKESTATIC;
                        descSplice = Naming.ERASED_UNION_DESC;
                    } else if (! new_owner.startsWith(Naming.ARROW_OX) &&
                        ! new_owner.startsWith(Naming.TUPLE_OX)   ) {
                        Naming.XlationData xldata =
                            icl.xlationForGeneric(new_owner);
                        String stem_sort = xldata.first();
                        if (stem_sort.equals(Naming.OBJECT_GENERIC_TAG)
                            // || stem_sort.equals(Naming.FUNCTION_GENERIC_TAG)
                            )
                            opcode = Opcodes.INVOKEVIRTUAL;
                        else {
                          // do nothing
                        }
                    } else {
                    	// do nothing
                    }

                } else {
                    String new_owner_class_name = Naming.mangleFortressIdentifier(new_owner);
                    new_owner_class_name = new_owner_class_name.replaceAll("[/]", ".");
                    Boolean is_interface = interfaceByClassFile(new_owner_class_name);
                    if (is_interface != null) {
                        if (!is_interface) opcode = Opcodes.INVOKEVIRTUAL;
                    } else try {
                        Class cl = Class.forName(new_owner_class_name, true, icl);
                        if (cl.isInterface()) {
                            // Do nothing
                        } else {
                            opcode = Opcodes.INVOKEVIRTUAL;
                        }
                    } catch (ClassNotFoundException e) {
                        // Do nothing, not our problem
                    }
                }
            }
            name = xlation.getMethodName(name);
            desc = xlation.getMethodDesc(desc);
            if (descSplice != null)
                desc = "(" + descSplice + desc.substring(1);
            // itf must track the (possibly rewritten) opcode: the
            // INVOKEINTERFACE -> INVOKESTATIC/INVOKEVIRTUAL rewrites above
            // retarget the call at a class, not an interface.
            mv.visitMethodInsn(opcode, new_owner, name, desc,
                               opcode == Opcodes.INVOKEINTERFACE);
        }
    }

    /**
     * Whether the named class is an interface, read from the access flags of
     * the class file that the loader would define for it, so that no class
     * is loaded.  The class named can be the one whose superclass this
     * expansion makes: an object that lists a trait with a self-type
     * parameter first extends the trait's default methods at itself, and a
     * load of the object here is circular.  Null where the loader finds no
     * class file of that name, as for a class that it generates.
     */
    private Boolean interfaceByClassFile(String dotted_name) {
        java.io.InputStream in = icl.getResourceAsStream(Naming.dotToSep(dotted_name) + ".class");
        if (in == null) return null;
        try {
            try {
                int access = new org.objectweb.asm.ClassReader(in).getAccess();
                return (access & Opcodes.ACC_INTERFACE) != 0;
            } finally {
                in.close();
            }
        } catch (java.io.IOException e) {
            return null;
        }
    }

    public void visitMultiANewArrayInsn(String desc, int dims) {
        mv.visitMultiANewArrayInsn(desc, dims);
    }

    public AnnotationVisitor visitParameterAnnotation(int parameter,
            String desc, boolean visible) {
        desc = xlation.getTypeName(desc);
        return mv.visitParameterAnnotation(parameter, desc, visible);
    }

    public void visitTableSwitchInsn(int min, int max, Label dflt,
            Label[] labels) {
        mv.visitTableSwitchInsn(min, max, dflt, labels);
    }

    public void visitTryCatchBlock(Label start, Label end, Label handler,
            String type) {
        type = xlation.getTypeName(type);
        mv.visitTryCatchBlock(start, end, handler, type);
    }

    public void visitTypeInsn(int opcode, String type) {
        type = xlation.getTypeName(type);
       type = Naming.internalToType(type);
       mv.visitTypeInsn(opcode, type);
    }

    public void visitVarInsn(int opcode, int var) {
        mv.visitVarInsn(opcode, var);
    }

    // removed for backwards compatibility @Override
//    public void visitInvokeDynamicInsn(String name, String desc,
//            MethodHandle bsm, Object... bsmArgs) {
//        throw new Error("InvokeDynamic not yet handled");
//
//    }

}
