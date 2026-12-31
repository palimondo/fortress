/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.BottomType;
import com.sun.fortress.nodes.IntersectionType;
import com.sun.fortress.nodes.TraitDecl;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.UnionType;
import com.sun.fortress.nodes_util.NodeComparator;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.scala_src.types.TypeAnalyzer;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

/**
 * Makes of a value on the JVM's stack, held in one form at one type, what whoever takes it wants:
 * the one place that knows how a value goes from one form, or from one class of the JVM's, to
 * another.
 */
public final class Conversion {

    private Conversion() {}

    /**
     * Makes of left what is wanted, and answers what stands on the stack then.  A value that never
     * comes needs nothing.  The type analyzer types knows the types of both, and api is where a
     * type without an api's name is declared.
     */
    public static Left convert(MethodVisitor mv, TypeAnalyzer types, APIName api, Left left, Wanted wanted) {
        if (wanted == Wanted.ANY || left == Left.NEVER) return left;
        if (wanted == Wanted.NOTHING) {
            if (left != Left.NOTHING) mv.visitInsn(Opcodes.POP);
        } else if (!holds(types, api, left.type, wanted.type))
            InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(wanted.type, api, Flatten.Role.CAST_TARGET));
        return wanted.met();
    }

    /*
     * Whether a value held at the type held stands as it is where the JVM wants one of the type at.
     * A function and a tuple implement the interface of their own type alone, and a type variable
     * can be instantiated at such a type, so these three take a value of the same type only.  The
     * JVM's verifier takes any object where it knows the type as an interface or as Object, as Any,
     * a union and an intersection, and a type that names an opened size has no class to name.
     * At any other type, a class, the value must be known by a class below it: self in a trait
     * whose comprises clause lists types (traits.tex, section "Trait Declarations"), a typecase
     * clause's name at one of the types whose intersection it has (typecase.tex, section "Typecase
     * Expressions") and the value of a union are held at a type above.
     */
    private static boolean holds(TypeAnalyzer types, APIName api, Type held, Type at) {
        held = CodeGen.withoutSelfType(held);
        at = CodeGen.withoutSelfType(at);
        if (held != null && 0 == NodeComparator.compare(held, at)) return true;
        if (at instanceof AnyType || at instanceof BottomType || at instanceof UnionType ||
            at instanceof IntersectionType || CodeGen.namesOpenedSize(at) || isInterface(types, api, at))
            return true;
        return at instanceof TraitType && held instanceof TraitType && !isInterface(types, api, held) &&
            lteqOrFalse(types, held, at);
    }

    /** Whether t is a trait that the JVM knows as an interface, not as a class written by hand. */
    static boolean isInterface(TypeAnalyzer types, APIName api, Type t) {
        return t instanceof TraitType &&
            types.typeCons(((TraitType) t).getName()).ast() instanceof TraitDecl &&
            !NamingCzar.typeIsFortressSpecialType(NamingCzar.jvmTypeDesc(t, api, Flatten.Role.CAST_TARGET));
    }

    static boolean lteqOrFalse(TypeAnalyzer types, Type s, Type t) {
        try {
            return types.lteq(s, t);
        } catch (RuntimeException e) {
            return false;
        }
    }
}
