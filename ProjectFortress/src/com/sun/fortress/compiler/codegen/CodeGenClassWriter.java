/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

// This class allows us to wrap ClassWriters.
// It gives us the ability to turn bytecode debugging on and off.
// It also handles output to a jar.

import java.io.IOException;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.jar.JarOutputStream;

import org.objectweb.asm.*;
import org.objectweb.asm.tree.MethodNode;
import org.objectweb.asm.util.*;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.ByteCodeWriter;
import com.sun.fortress.runtimeSystem.Instantiater;
import com.sun.fortress.runtimeSystem.ManglingClassWriter;
import com.sun.fortress.runtimeSystem.ManglingMethodVisitor;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.Pair;

public class CodeGenClassWriter extends ManglingClassWriter {

    private final JarOutputStream jos;
    private final boolean isRoot;

    /* The flags of the class's methods at an instance, by name and descriptor (ClassPlan.atInstance): Instantiater.GIVES_WAY and PASSES_ON. */
    private Map<String, Integer> atInstance = Collections.<String, Integer>emptyMap();

    /*
     * The class's methods that give way at an instance, by name and descriptor, each null until
     * it is written.  Of two that an instance makes alike the class loader keeps the first of
     * the class file, so each is held until the class ends, and they are written there in the
     * order of the flags, the more specific one first.
     */
    private final Map<String, MethodNode> givingWay = new LinkedHashMap<String, MethodNode>();

    public void atInstance(Map<String, Integer> flags) {
        atInstance = flags;
        for (Map.Entry<String, Integer> e : flags.entrySet())
            if (e.getValue() == Instantiater.GIVES_WAY) givingWay.put(e.getKey(), null);
    }

    /*
     * A class holds one method of each name and descriptor (the JVM's rule; a second one stops
     * the class as it loads, with ClassFormatError).  The methods that the code generator
     * writes between startBridges and endBridges are bridges: methods at the signature of a
     * declaration that the class inherits, which forward to the body that takes the call, and
     * the dispatch methods among inherited declarations.  Each is held until the class ends
     * and written there only where no other method of the class has its name and descriptor
     * and no bridge before it had them.  So the class's own method is written over a bridge at
     * its own signature, as a declaration of a type below replaces one of a type above at the
     * same parameter types (Specification/basic/traits.tex, section "Method Declarations"),
     * and two parents that give one bridge give it once.
     */
    private final Set<String> written = new HashSet<String>();
    private final List<MethodNode> bridges = new ArrayList<MethodNode>();
    private int bridging = 0;

    /*
     * The files of the jar, held from each class's end until the root writer closes the jar, and
     * written then in their order, each class with its frames computed again
     * (ManglingClassWriter.recomputeFrames): a class's frames are first computed before the
     * component's later classes are begun, which the frames registry then does not know yet.
     * Shared by the root writer and its nested ones.
     */
    private static final class Held {
        final String file;
        final String suffix;
        final byte[] bytes;
        Held(String file, String suffix, byte[] bytes) {
            this.file = file;
            this.suffix = suffix;
            this.bytes = bytes;
            notePending(file + "." + suffix, bytes);
        }
    }

    private final List<Held> pending;

    public CodeGenClassWriter(int flags, JarOutputStream jos) {
        super(flags);
        this.jos = jos;
        this.isRoot = true;
        this.pending = new ArrayList<Held>();
        startJar();
        if (jos==null) throw new Error("CodeGenClassWriter: null JarOutputStream to constructor");
    }

    public CodeGenClassWriter(int flags, CodeGenClassWriter parent) {
        super(flags);
        this.jos = parent==null ? null : parent.jos;
        this.isRoot = false;
        this.pending = parent==null ? null : parent.pending;
    }

    /* The class's name as its own code names it, static parameters and all; null before visit. */
    private String className;
    private int classAccess;

    public String className() {
        return className;
    }

    public boolean isInterface() {
        return (classAccess & Opcodes.ACC_INTERFACE) != 0;
    }

    public void visit(int version, int access, String name, String signature,
                      String superName, String[] interfaces) {
        className = name;
        classAccess = access;
        super.visit(version, access, name, signature, superName, interfaces);
    }

    /* A template keeps the type, which can name a static parameter: stamping erases it, with the static arguments in it. */
    @Override
    protected boolean erases() {
        return className == null || !className.contains(Naming.LEFT_OXFORD);
    }

    public MethodVisitor visitMethod(int access, String name, String desc, String signature, String[] exceptions) {
        return visitCGMethod(access, name, desc, signature, exceptions);
    }

    public CodeGenMethodVisitor visitCGMethod(int access, String name, String desc, String signature, String[] exceptions) {
        String key = name + desc;
        if (atInstance.containsKey(key)) access |= atInstance.get(key);
        StringBuilder erased = new StringBuilder();
        signature = Naming.mangleFortressIdentifier(signature);
        desc = Naming.mangleMethodSignature(desc, erased, erases());
        name = Naming.mangleMemberName(Naming.pointyDelimitedInitMethod(name) ? name : name + erased);

        return new CodeGenMethodVisitor(access, name, desc, signature, exceptions,
                                        givingWay.containsKey(key) ? visitGivingWay(key, access, name, desc, signature, exceptions)
                                                                   : visitNoMangleMethod(access, name, desc, signature, exceptions));
    }

    /* The methods written from here to endBridges are bridges (above). */
    public void startBridges() {
        bridging++;
    }

    public void endBridges() {
        bridging--;
    }

    public ManglingMethodVisitor visitNoMangleMethod(int access, String name, String desc, String signature, String[] exceptions) {
        if (bridging > 0) {
            MethodNode bridge = new MethodNode(Opcodes.ASM9, access, name, desc, signature, exceptions);
            bridges.add(bridge);
            return held(bridge);
        }
        written.add(name + desc);
        return super.visitNoMangleMethod(access, name, desc, signature, exceptions);
    }

    private ManglingMethodVisitor held(MethodNode m) {
        return new ManglingMethodVisitor(TRACE_METHODS ? new TraceMethodVisitor(m, new Textifier()) : m,
                                         m.access, m.name, m.desc, erases());
    }

    /* A method that gives way, held as a bridge is: the class's own stands over a bridge, and the first bridge over a later one. */
    private ManglingMethodVisitor visitGivingWay(String key, int access, String name, String desc, String signature, String[] exceptions) {
        MethodNode m = new MethodNode(Opcodes.ASM9, access, name, desc, signature, exceptions);
        if (bridging > 0 ? givingWay.get(key) == null : written.add(name + desc)) givingWay.put(key, m);
        return held(m);
    }

    /* The bridges, each where the class has no method of its name and descriptor yet, and the methods that give way. */
    public void visitEnd() {
        for (MethodNode bridge : bridges)
            if (written.add(bridge.name + bridge.desc))
                bridge.accept(cv);
        bridges.clear();
        for (MethodNode m : givingWay.values())
            if (m != null) m.accept(cv);
        givingWay.clear();
        super.visitEnd();
    }

    private String dumpClass0( String unmangledFileName ) {
        visitEnd();

        String file = Naming.mangleFortressIdentifier(unmangledFileName);
        byte [] bytes = toByteArray();
        if (ProjectProperties.getBoolean("fortress.bytecode.verify", false)) {
            PrintWriter pw = new PrintWriter(System.out);
            CheckClassAdapter.verify(new ClassReader(bytes), true, pw);
        }

        pending.add(new Held(file, "class", bytes));
        return file;
    }

    private void dumpClass1() {
        if (!isRoot) return;
        for (Held h : pending)
            ByteCodeWriter.writeJarredFile(jos, h.file, h.suffix,
                                           h.suffix.equals("class") ? recomputeFrames(h.bytes) : h.bytes);
        for (Held h : pending)
            forgetPending(h.file + "." + h.suffix);
        pending.clear();
        try {
            jos.close();
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    public void dumpClass( String unmangledFileName ) {
        String file = dumpClass0(unmangledFileName);
        Debug.debug(Debug.Type.CODEGEN,1,"Wrote class ", file);
        dumpClass1();
    }

    public void dumpClass( String unmangledFileName, Naming.XlationData splist) {
        if (splist == null) {
            dumpClass(unmangledFileName);
        } else {
            String file = dumpClass0( unmangledFileName );
            pending.add(new Held(file, "xlation", splist.toBytes()));
            Debug.debug(Debug.Type.CODEGEN,1,"Wrote generic class ", file);
            dumpClass1();
        }
    }

}
