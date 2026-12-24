/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/
package com.sun.fortress.runtimeSystem;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import org.objectweb.asm.AnnotationVisitor;
import org.objectweb.asm.Attribute;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.FieldVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.tree.MethodNode;

import com.sun.fortress.useful.Useful;

public class Instantiater extends ClassVisitor {

    final InstantiationMap types;
    final InstantiationMap oprs;
    final String instanceName;
    final InstantiatingClassloader icl;
    int access_flags;

    public Instantiater(ClassVisitor cv, Map<String, String> xlation,
            Map<String, String> opr_xlation, String instanceName, InstantiatingClassloader icl) {
        super(Opcodes.ASM9, cv);
        this.types = new InstantiationMap(xlation);
        this.oprs = new InstantiationMap(opr_xlation);
        this.instanceName = instanceName;
        this.icl = icl;
    }

    public String getInstanceName() {
        return instanceName;
    }

    @Override
    public void visit(int version, int access, String name, String signature,
            String superName, String[] interfaces) {
        this.access_flags = access;  //save access for use in generating methods for flattened tuples
        String[] new_interfaces = new String[interfaces.length];
        for (int i = 0; i < interfaces.length; i++) {
            new_interfaces[i] = types.getTypeName(interfaces[i]);
        }
        String translated_type_name = types.getTypeName(name);
        // Compiled17ddd⚙$\=G☝reduce⟦Compiled17ddd\%G⟦com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32⟧,fortress\|CompilerBuiltin\%String,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32⟧✉$✚Arrow⟦Tuple⟦☝,Arrow⟦E,R⟧,Arrow⟦R,R,R⟧⟧,R⟧
        super.visit(version, access,
                translated_type_name,
                // instanceName, 
                signature,
                types.getTypeName(superName), new_interfaces);
    }

    @Override
    public AnnotationVisitor visitAnnotation(String desc, boolean visible) {
        // TODO Auto-generated method stub
        return super.visitAnnotation(desc, visible);
    }

    @Override
    public void visitAttribute(Attribute attr) {
        // TODO Auto-generated method stub
        super.visitAttribute(attr);
    }

    /**
     * What this loader does with a template's method at an instance that gives another method its
     * name and descriptor, by flags that the JVM does not read: it leaves out one with GIVES_WAY
     * where one without it has them, and one with PASSES_ON, whose code calls a slot of its own
     * name, where any other has them, since that may be the slot that it calls.
     */
    public static final int GIVES_WAY = Opcodes.ACC_SYNTHETIC;
    public static final int PASSES_ON = Opcodes.ACC_BRIDGE;

    /* The template's methods that give way, as the template has them. */
    private final List<MethodNode> givingWay = new ArrayList<MethodNode>();

    /*
     * Each method that gives way, where this instance
     * gives its name and descriptor to no method before it: first those whose code stands
     * without another method of their name, then those that pass a call on to one.
     */
    private void methodsThatGiveWay() {
        for (int passesOn = 0; passesOn < 2; passesOn++)
            for (MethodNode m : givingWay)
                if (((m.access & PASSES_ON) != 0) == (passesOn == 1) &&
                    written.add(oprs.getMethodName(m.name) + types.getMethodDesc(m.desc)))
                    m.accept(instantiated(m.access, m.name, m.desc, m.signature, null));
        givingWay.clear();
    }

    @Override
    public void visitEnd() {
        methodsThatGiveWay();
        /* An interface instantiated at a tuple declares, abstract, each method at the tuple's
           elements that the classes instantiated beside it write (visitMethod), so that a call
           at the elements through the interface resolves; one that the interface already
           declares at those types is not written again.  Beside a method with code in the
           interface, which such a class need not know, the one at the elements has code too. */
        for (ElementMethod m : interfaceElementMethods) {
            if (written.add(m.name + m.desc)) {
                MethodVisitor mv = cv.visitMethod(m.access, m.name, m.desc, null, m.exceptions);
                if ((m.access & Opcodes.ACC_ABSTRACT) == 0)
                    callAtTuple(mv, m.name, m.tuple, m.tupleDesc, Opcodes.INVOKEINTERFACE);
                else if (mv != null) mv.visitEnd();
            }
        }
        super.visitEnd();
    }

    /* A method at a tuple's elements that an interface declares at its end. */
    private static final class ElementMethod {
        final int access;
        final String name;
        final String desc;
        final String[] exceptions;
        /** The tuple, and the descriptor of the method that takes it. */
        final String tuple, tupleDesc;
        ElementMethod(int access, String name, String desc, String[] exceptions, String tuple, String tupleDesc) {
            this.access = access;
            this.name = name;
            this.desc = desc;
            this.exceptions = exceptions;
            this.tuple = tuple;
            this.tupleDesc = tupleDesc;
        }
    }

    /* The code of a method at a tuple's elements: makes the tuple and calls this instance's method name at it. */
    private void callAtTuple(MethodVisitor mv, String name, String tuple, String tupleDesc, int opcode) {
        List<String> paramList = Flatten.tupleElements(tuple);
        String tuple_params = InstantiatingClassloader.stringListToTuple(paramList);
        String make_sig = InstantiatingClassloader.toJvmSig(paramList, Naming.javaDescForTaggedFortressType(tuple_params));
        mv.visitVarInsn(Opcodes.ALOAD, 0); //load this
        for (int i = 1; i <= paramList.size(); i++)     //load the parameters
            mv.visitVarInsn(Opcodes.ALOAD, i);
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, InstantiatingClassloader.CONCRETE_ + tuple_params, "make", make_sig);  //create a tuple from the parameters
        boolean init = name.equals("<init>");
        mv.visitMethodInsn(init ? Opcodes.INVOKESPECIAL : opcode, this.instanceName, name, tupleDesc);     //call original method
        mv.visitInsn(init ? Opcodes.RETURN : Opcodes.ARETURN); //return
        mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter);
        mv.visitEnd();
    }

    /* The name and descriptor of each method written, and the interface's methods at a
       tuple's elements, written at its end. */
    private final java.util.Set<String> written = new java.util.HashSet<String>();
    private final List<ElementMethod> interfaceElementMethods = new ArrayList<ElementMethod>();

    /* A field holds a tuple boxed (Flatten.Role.FIELD), the closure field among them: one
       field, at the stamped descriptor. */
    @Override
    public FieldVisitor visitField(int access, String orig_name, String orig_desc,
            String signature, Object value) {
        String desc = types.getFieldDesc(orig_desc);
        String name = types.getName(orig_name);  // ? do we rewrite the name of a field?
        return super.visitField(access, name, desc, signature, value);
    }

    @Override
    public void visitInnerClass(String name, String outerName,
            String innerName, int access) {
        // TODO Auto-generated method stub
        super.visitInnerClass(name, outerName, innerName, access);
    }

    @Override
    public MethodVisitor visitMethod(int access, String name, String desc,
            String signature, String[] exceptions) {
        if ((access & (GIVES_WAY | PASSES_ON)) != 0) {
            MethodNode m = new MethodNode(Opcodes.ASM9, access, name, desc, signature, exceptions);
            givingWay.add(m);
            return m;
        }
        return instantiated(access, name, desc, signature, exceptions);
    }

    private MethodVisitor instantiated(int access, String name, String desc,
            String signature, String[] exceptions) {
    	// necessary?
        name = oprs.getMethodName(name);
        //System.out.println("old desc=" + desc);
        //desc = types.getMethodDesc(desc);
        //System.out.println("new desc=" + desc);
        String newDesc = types.getMethodDesc(desc);
        MethodVisitor mv = cv.visitMethod(access, name, newDesc, signature, exceptions);
        written.add(name + newDesc);
        
        /* Where stamping makes the template's one parameter a tuple, and not a parameter
           already a tuple, whose elements a method beside it takes, the method at the tuple's
           elements (Flatten): declared at the end of an interface, a bridge that makes the
           tuple and calls this method in a class. */
        String tuple = Flatten.tupleParameter(newDesc);
        if (!desc.equals(newDesc) && tuple != null &&
            Flatten.tupleParameter(Naming.demangleFortressDescriptor(desc)) == null) {
        		final String altDesc = Flatten.spreadParameter(newDesc);
        		if ( (this.access_flags & Opcodes.ACC_INTERFACE) != 0 &&  //in an interface
        			 (access & Opcodes.ACC_STATIC) == 0) {  //and not a static method: declared at the end
        		    interfaceElementMethods.add(new ElementMethod(access, name, altDesc, exceptions, tuple, newDesc));
        		} else if ( (this.access_flags & Opcodes.ACC_INTERFACE) == 0 &&  //not in an interface
        			 (access & Opcodes.ACC_STATIC) == 0) {  //and not a static method, so generate a body  
        			callAtTuple(cv.visitMethod(access, name, altDesc, signature, exceptions), name, tuple, newDesc, Opcodes.INVOKEVIRTUAL);
        		}
        }
        return new MethodInstantiater(mv, types, oprs, icl);
    }

    @Override
    public void visitOuterClass(String owner, String name, String desc) {
        // TODO Auto-generated method stub
        super.visitOuterClass(owner, name, desc);
    }

    @Override
    public void visitSource(String source, String debug) {
        // TODO Auto-generated method stub
        super.visitSource(source, debug);
    }


}
