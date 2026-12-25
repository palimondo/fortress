 /*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.nativeInterface;

import java.util.*;

import org.objectweb.asm.*;

import com.sun.fortress.runtimeSystem.SignatureParser;
import com.sun.fortress.compiler.codegen.CodeGen;
import com.sun.fortress.compiler.codegen.CodeGenClassWriter;
import com.sun.fortress.compiler.index.Function;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.NativeTypes;
import com.sun.fortress.compiler.OverloadSet;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.MultiMap;

public class FortressMethodAdapter extends ClassVisitor {

    String inputClassName;
    String outputClassName;

    private APIName apiName;
    private Map<IdOrOpOrAnonymousName,MultiMap<Integer, Functional>> sizePartitionedOverloads;
    private TypeAnalyzer ta;
    private CodeGenClassWriter cw;
    private NamingCzar.OverloadNames overloadedNamesAndSigs;

    // Drop nest attributes (JDK 11+ NestHost/NestMembers): copying them
    // into the rewritten wrapper class would leave them pointing at nest
    // members the wrapper doesn't have.  Under ASM 3.1 they arrived as raw
    // non-standard attributes via visitAttribute (where copying their bytes
    // also dangled constant-pool indices -> ClassFormatError); ASM 9 surfaces
    // them as first-class visitNestHost/visitNestMember events, so both
    // paths must stay no-ops.
    public void visitAttribute(Attribute attr) {
    }

    @Override
    public void visitNestHost(String nestHost) {
    }

    @Override
    public void visitNestMember(String nestMember) {
    }

    public FortressMethodAdapter(CodeGenClassWriter cv,
            String inputClassName,
            String outputClassName,
            APIName api_name,
            Map<IdOrOpOrAnonymousName,MultiMap<Integer, Functional>> size_partitioned_overloads,
            TypeAnalyzer ta) {
        super(Opcodes.ASM9, cv);
        this.cw = cv;
        this.inputClassName = inputClassName.replace('.','/');
        this.outputClassName = outputClassName.replace('.','/');
        this.apiName = api_name;
        this.sizePartitionedOverloads = size_partitioned_overloads;
        this.ta = ta;
    }

    public void visit(int version, int access, String name, String signature,
            String superName, String[] interfaces) {
        Debug.debug(Debug.Type.COMPILER, 1, "visit:" + name + " generate "
                + inputClassName);
        cv.visit(version, access, outputClassName, signature, superName,
                interfaces);

        /*
         * TODO there may be more work be done in the method called below.
         * cg=null allows a bunch of code reuse, but does not deal with the
         * possibility of unambiguous reference to one of these
         * adapter-generated overloaded (?) native methods.
         */

        overloadedNamesAndSigs = CodeGen.generateTopLevelOverloads(apiName,
                sizePartitionedOverloads, ta, cw, /* cg= */null,
                OverloadSet.localFactory);
    }

    private NamingCzar.OverloadNames getOverloadedNamesAndSigs() {
        return overloadedNamesAndSigs;
    }

    public MethodVisitor visitMethod(int access, String name, String desc,
            String signature, String[] exceptions) {
        // Don't know how to do these, or if we need them...
        if (name.equals("<init>") || name.equals("<clinit>"))
            Debug.debug(Debug.Type.COMPILER, 1, "Don't visit Method ", name);
        else if ((access & Opcodes.ACC_PRIVATE) != 0)
            // No wrapper can call another class's private method.
            Debug.debug(Debug.Type.COMPILER, 1, "Don't visit private Method ", name);
        else if (unsayable(name, desc))
            Debug.debug(Debug.Type.COMPILER, 1,
                    "Don't visit Method with unsayable desc", name);
        else {

            generateNewBody(access, desc, signature, exceptions, name, name);

        }

        return new MethodVisitor(Opcodes.ASM9) {};// super.visitMethod(access, name, desc, signature, exceptions);
    }

    /** Whether the method takes or gives a byte or a short, or an array for which the table has no row. */
    private static boolean unsayable(String name, String desc) {
        List<String> types = Naming.descriptorTypes(desc);
        for (int i = 0; i < types.size(); i++)
            if ("BS[".indexOf(types.get(i).charAt(0)) >= 0
                && NativeTypes.importRow(types.get(i), name, i == types.size() - 1) == null) return true;
        return false;
    }

    /** The type at which a wrapper takes or gives a value of a foreign Java type, and the row of the table that converts it. */
    private class Position {
        final NativeTypes.Row row;
        final String signature;

        Position(String foreign, String method, boolean isResult) {
            row = NativeTypes.importRow(foreign, method, isResult);
            if (row == null)
                throw new Error("No Fortress type (yet) for foreign Java type descriptor '" + foreign + "' of the method " +
                        method + " of the class " + inputClassName.replace('/', '.'));
            signature = row.inWrapper();
        }
    }

    private MethodVisitor generateNewBody(int access, String desc, String signature,
            String[] exceptions, String name, String newName) {

        Debug.debug(Debug.Type.COMPILER, 1, "generateNewBody: ", name,
                    " with desc ", desc);

        List<String> types = Naming.descriptorTypes(desc);
        List<Position> args = new ArrayList<Position>();
        StringBuilder buf = new StringBuilder("(");
        for (String s : types.subList(0, types.size() - 1)) {
            Position arg = new Position(s, name, false);
            buf.append(arg.signature);
            args.add(arg);
        }
        Position result = new Position(types.get(types.size() - 1), name, true);
        String fsig = buf.append(")").append(result.signature).toString();

        // FORWARDING METHOD, only with type conversions on the way in/out!
        MethodVisitor mv = cv.visitMethod(access, name, fsig, signature,
                exceptions);
        mv.visitCode();
        Label l0 = new Label();
        mv.visitLabel(l0);
        int count = 0;
        for (Position arg : args) {
            mv.visitVarInsn(Opcodes.ALOAD, count++);
            arg.row.toJava(mv, arg.signature);
        }

        Debug.debug(Debug.Type.COMPILER, 1, "className = ", inputClassName,
                    " name = ", name, " access = ", access);

        mv.visitMethodInsn(Opcodes.INVOKESTATIC, inputClassName, name, desc);
        
        result.row.toFortress(mv);

        mv.visitInsn(Opcodes.ARETURN);
        mv.visitMaxs(2, 1);
        mv.visitEnd();
        return mv;
    }

    public void visitEnd() {

        super.visitEnd();
    }


}
