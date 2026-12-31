/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/

package com.sun.fortress.compiler;

import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.Type;

import com.sun.fortress.compiler.runtimeValues.FStringVector;
import com.sun.fortress.compiler.runtimeValues.FZZ;
import com.sun.fortress.compiler.runtimeValues.FZZ32Vector;
import com.sun.fortress.compiler.runtimeValues.FortressArrayStore;
import com.sun.fortress.compiler.runtimeValues.FortressBufferedReader;
import com.sun.fortress.compiler.runtimeValues.FortressBufferedWriter;
import com.sun.fortress.compiler.runtimeValues.FortressRR64ArrayStore;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.NativeHelper;
import com.sun.fortress.nodes.TraitSelfType;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.runtimeSystem.Flatten;

/**
 * The one table of the types at which a value crosses between Fortress and Java.
 * Each row sets a Java type against a Fortress type and says how the compiled run
 * time takes the Java value out of the Fortress value and makes the Fortress value
 * of it.  There are two lists of rows, the compiler's prelude's and the one
 * library's, since the two libraries name some types otherwise and declare some in
 * another api; rows() is the list of the library that this command reads.
 *
 * Who reads the table:
 *   - the type checker (scala_src/typechecker/impls/Natives), which sets the types of
 *     a declaration bound by builtinPrimitive against the Java types of the helper
 *     that its string names, and picks the helper's overload (choose);
 *   - import java (repository/ForeignJava), which reads each Java type at the one row
 *     that imports it, since there Java's types come first and no Fortress type is given;
 *   - the writer of the wrapper classes (nativeInterface/FortressMethodAdapter), for the
 *     conversions;
 *   - the code generator and the publisher of facts, for the transfers of a row;
 *   - walk (interpreter/glue/StaticNativeApp), by the same rule at the types that the
 *     declaration names, since it has no static types.
 */
public final class NativeTypes {

    private NativeTypes() {}

    /** The package of the helper classes, the only one whose methods a builtinPrimitive string can name. */
    public static final String HELPERS = "com.sun.fortress.nativeHelpers.";

    /** The Java interface that every Fortress value has. */
    private static final Class<?> ANY_VALUE = fortress.AnyType.Any.class;

    private static final String RUNTIME_VALUES = "com/sun/fortress/compiler/runtimeValues/";

    private static final Span span = NodeFactory.makeSpan("Internally generated library name, in source code NativeTypes.");

    /** Where a row holds. */
    private enum Use {
        /** at an import java, and at a binding's parameters and result */
        ALWAYS(true, true, true),
        /** at a binding's parameters and result: another row of the Java type is the one that an import reads */
        BOUND(false, true, true),
        /** at an import, and at a binding's result alone */
        NO_PARAMETER(true, false, true),
        /** at an import java alone */
        IMPORTED(true, false, false);

        final boolean imported, parameter, result;
        Use(boolean imported, boolean parameter, boolean result) {
            this.imported = imported; this.parameter = parameter; this.result = result;
        }
    }

    /** One row: a Java type, the Fortress type of the values that it carries, and how a value crosses. */
    public static final class Row {
        /** The Java type. */
        public final Class<?> java;
        /** The Fortress type, a trait or object type, Any or (). */
        public final com.sun.fortress.nodes.Type fortress;
        private final Use use;
        /** The class of runtimeValues whose getValue gives the Java value and whose make takes it; null where the value is itself the Java value. */
        private final String box;
        /**
         * The class of nativeHelpers with the row's two transfer methods, and the two: a wrapper class has one
         * method for each Java method, at the types at which an import reads it, so that a value of a BOUND row
         * reaches it, and leaves it, through a method that import java reads at this row's type.
         */
        private final String transfers, toImported, fromImported;

        private Row(Class<?> java, com.sun.fortress.nodes.Type fortress, Use use, String box,
                    String transfers, String toImported, String fromImported) {
            this.java = java; this.fortress = fortress; this.use = use; this.box = box;
            this.transfers = transfers; this.toImported = toImported; this.fromImported = fromImported;
        }

        /** Whether the Java type carries any value: Object, and the interface that every Fortress value has. */
        public boolean carriesAny() { return java == Object.class || java == ANY_VALUE; }

        /**
         * Whether t is the row's type, a trait or object at any static arguments: a Java class says nothing of
         * the static arguments of the trait whose values it carries, as FortressArrayStore of its elements' type.
         * unit is the component that names t, whose own types have no api in their names; null where t has one.
         */
        public boolean names(com.sun.fortress.nodes.Type t, APIName unit) {
            if (t instanceof TraitSelfType) t = ((TraitSelfType) t).getNamed();
            if (!(fortress instanceof TraitType))
                return fortress instanceof AnyType ? t instanceof AnyType : NodeUtil.isVoidType(t);
            if (!(t instanceof TraitType)) return false;
            Id its = ((TraitType) t).getName();
            return names(its.getText(), its.getApiName().unwrap(unit).getText());
        }

        /** Whether the row's type is the trait or object of this name that this api, or the component of its name, declares. */
        public boolean names(String name, String api) {
            if (!(fortress instanceof TraitType)) return false;
            Id mine = ((TraitType) fortress).getName();
            return mine.getText().equals(name) && mine.getApiName().unwrap().getText().equals(api);
        }

        /** The Java method that takes a value of this row's type to the row that an import reads, or null where it needs none. */
        public NativeHelper toImported() { return transfer(toImported); }

        /** The Java method that takes a value of the row that an import reads to this row's type, or null where it needs none. */
        public NativeHelper fromImported() { return transfer(fromImported); }

        private NativeHelper transfer(String method) {
            if (method == null) return null;
            com.sun.fortress.nodes.Type imported = importRow(Type.getDescriptor(java), "", false).fortress;
            boolean out = method.equals(toImported);
            String desc = Type.getDescriptor(java);
            return NodeFactory.makeNativeHelper(span, HELPERS + transfers, method, "(" + desc + ")" + desc,
                Arrays.asList(out ? fortress : imported), out ? imported : fortress);
        }

        /** The descriptor at which a wrapper takes or gives a value of the row. */
        public String inWrapper() {
            String desc = NamingCzar.jvmTypeDesc(fortress, null, Flatten.Role.ELEMENT);
            if (desc == null) throw new Error("No Java impl type (yet) for Fortress type " + fortress);
            return desc;
        }

        /** What the box's getValue gives and its make takes: a box of java.lang is read as its primitive type. */
        private String payload() {
            return java == void.class ? "" : Type.getDescriptor(java.isPrimitive() ? java : primitive(java));
        }

        /** Emits the step from the Fortress value on the stack, held at the type of this descriptor, to the Java value. */
        public void toJava(MethodVisitor mv, String heldAt) {
            if (box == null) return;
            String cls = RUNTIME_VALUES + box;
            // A trait that no one class of the run time carries, as the one library's String.
            if (!heldAt.equals("L" + cls + ";")) mv.visitTypeInsn(Opcodes.CHECKCAST, cls);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, cls, "getValue", "()" + payload());
            if (primitive(java) != java)
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, Type.getInternalName(java), "valueOf", "(" + payload() + ")" + Type.getDescriptor(java));
        }

        /** Emits the step from the Java value on the stack to the Fortress value. */
        public void toFortress(MethodVisitor mv) {
            if (java == Object.class) mv.visitTypeInsn(Opcodes.CHECKCAST, "fortress/AnyType$Any");
            if (box == null) return;
            if (primitive(java) != java)
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Type.getInternalName(java), primitive(java).getName() + "Value", "()" + payload());
            String cls = RUNTIME_VALUES + box;
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, cls, "make", "(" + payload() + ")L" + cls + ";");
        }

        public String toString() { return java.getSimpleName() + " as " + fortress; }
    }

    /** The primitive type of a box of java.lang; any other class as it is. */
    private static Class<?> primitive(Class<?> c) {
        return c == Boolean.class ? boolean.class : c == Integer.class ? int.class : c == Long.class ? long.class
             : c == Float.class ? float.class : c == Double.class ? double.class : c;
    }

    private static com.sun.fortress.nodes.Type type(String api, String name) {
        return NodeFactory.makeTraitType(span, false, NodeFactory.makeId(span, NodeFactory.makeAPIName(span, api), name));
    }

    private static Row row(Class<?> java, String api, String name, Use use, String box) {
        return new Row(java, type(api, name), use, box, null, null, null);
    }

    private static Row any(Class<?> java) {
        return new Row(java, Types.ANY, Use.ALWAYS, null, null, null, null);
    }

    /** A row of a type whose values a wrapper of another method takes and gives through two transfer methods. */
    private static Row transferred(Class<?> java, String api, String name, String box, String transfers) {
        String from = java == int.class ? "ZZ32" : "ZZ64";
        return new Row(java, type(api, name), Use.BOUND, box, transfers,
                       "make" + from + "From" + name + "WithSpecialCompilerHackFor" + name + "ArgumentType",
                       "make" + name + "From" + from + "WithSpecialCompilerHackFor" + name + "ResultType");
    }

    /** The character's row: a code point is a Java int, never a char, which holds no code point above U+FFFF. */
    private static Row character(String api, String name) {
        return new Row(int.class, type(api, name), Use.BOUND, "FCharacter", "simpleChar",
                       "charCodePointWithSpecialCompilerHackForCharacterArgumentType",
                       "charMakeCharacterWithSpecialCompilerHackForCharacterResultType");
    }

    private static final Row VOID = new Row(void.class, NodeFactory.makeVoidType(span), Use.ALWAYS, "FVoid", null, null, null);

    /** The rows of the compiler's prelude, whose api is CompilerBuiltin. */
    private static final Row[] PRELUDE = prelude(WellKnownNames.compilerBuiltin());

    private static Row[] prelude(String api) {
        return new Row[] {
            row(boolean.class,                  api, "Boolean",            Use.ALWAYS,   "FBoolean"),
            row(int.class,                      api, "ZZ32",               Use.ALWAYS,   "FZZ32"),
            transferred(int.class,              api, "NN32",                             "FNN32", "simpleUnsignedIntArith"),
            character(api, "Character"),
            row(long.class,                     api, "ZZ64",               Use.ALWAYS,   "FZZ64"),
            transferred(long.class,             api, "NN64",                             "FNN64", "simpleUnsignedLongArith"),
            row(float.class,                    api, "RR32",               Use.ALWAYS,   "FRR32"),
            row(double.class,                   api, "RR64",               Use.ALWAYS,   "FRR64"),
            row(BigInteger.class,               api, "ZZ",                 Use.ALWAYS,   "FZZ"),
            row(String.class,                   api, "JavaString",         Use.ALWAYS,   "FJavaString"),
            row(FortressBufferedReader.class,   api, "JavaBufferedReader", Use.ALWAYS,   "FJavaBufferedReader"),
            row(FortressBufferedWriter.class,   api, "JavaBufferedWriter", Use.ALWAYS,   "FJavaBufferedWriter"),
            row(FZZ32Vector.class,              api, "ZZ32Vector",         Use.ALWAYS,   null),
            row(FStringVector.class,            api, "StringVector",       Use.ALWAYS,   null),
            row(FZZ.class,                      api, "ZZ",                 Use.ALWAYS,   null),
            row(int[].class,                    api, "ZZ32Vector",         Use.IMPORTED, "FZZ32Vector"),
            row(String[].class,                 api, "StringVector",       Use.IMPORTED, "FStringVector"),
            any(Object.class),
            any(ANY_VALUE),
            VOID,
            row(Boolean.class,                  api, "Boolean",            Use.IMPORTED, "FBoolean"),
            row(Integer.class,                  api, "ZZ32",               Use.IMPORTED, "FZZ32"),
            row(Long.class,                     api, "ZZ64",               Use.IMPORTED, "FZZ64"),
            row(Float.class,                    api, "RR32",               Use.IMPORTED, "FRR32"),
            row(Double.class,                   api, "RR64",               Use.IMPORTED, "FRR64"),
        };
    }

    private static final String LIBRARY = "FortressLibrary", BUILTIN = "FortressBuiltin";

    /** The rows of the one library, walk's. */
    private static final Row[] ONE_LIBRARY = {
            row(boolean.class,                  BUILTIN, "Boolean",            Use.ALWAYS,       "FBoolean"),
            row(int.class,                      LIBRARY, "ZZ32",               Use.ALWAYS,       "FZZ32"),
            transferred(int.class,              BUILTIN, "NN32",                                 "FNN32", "simpleUnsignedIntArith"),
            character(BUILTIN, "Char"),
            transferred(int.class,              BUILTIN, "ZZ8",                                  "FZZ8",  "simpleByteArith"),
            transferred(int.class,              BUILTIN, "ZZ16",                                 "FZZ16", "simpleShortArith"),
            transferred(int.class,              BUILTIN, "NN8",                                  "FNN8",  "simpleUnsignedByteArith"),
            transferred(int.class,              BUILTIN, "NN16",                                 "FNN16", "simpleUnsignedShortArith"),
            row(long.class,                     LIBRARY, "ZZ64",               Use.ALWAYS,       "FZZ64"),
            transferred(long.class,             LIBRARY, "NN64",                                 "FNN64", "simpleUnsignedLongArith"),
            row(float.class,                    BUILTIN, "RR32",               Use.ALWAYS,       "FRR32"),
            row(double.class,                   LIBRARY, "RR64",               Use.ALWAYS,       "FRR64"),
            row(BigInteger.class,               LIBRARY, "ZZ",                 Use.ALWAYS,       "FZZ"),
            // A String that is not flat holds no Java String, so that a parameter is a FlatString.
            row(String.class,                   LIBRARY, "String",             Use.NO_PARAMETER, "FJavaString"),
            row(String.class,                   "FlatString", "FlatString",    Use.BOUND,        "FJavaString"),
            row(FortressBufferedReader.class,   LIBRARY, "JavaBufferedReader", Use.ALWAYS,       "FJavaBufferedReader"),
            row(FortressBufferedWriter.class,   LIBRARY, "JavaBufferedWriter", Use.ALWAYS,       "FJavaBufferedWriter"),
            row(FortressArrayStore.class,       LIBRARY, "JavaArrayStore",     Use.ALWAYS,       "FJavaArrayStore"),
            row(FortressRR64ArrayStore.class,   LIBRARY, "JavaRR64ArrayStore", Use.ALWAYS,       "FJavaRR64ArrayStore"),
            any(Object.class),
            any(ANY_VALUE),
            VOID,
            row(Boolean.class,                  BUILTIN, "Boolean",            Use.IMPORTED,     "FBoolean"),
            row(Integer.class,                  LIBRARY, "ZZ32",               Use.IMPORTED,     "FZZ32"),
            row(Long.class,                     LIBRARY, "ZZ64",               Use.IMPORTED,     "FZZ64"),
            row(Float.class,                    BUILTIN, "RR32",               Use.IMPORTED,     "FRR32"),
            row(Double.class,                   LIBRARY, "RR64",               Use.IMPORTED,     "FRR64"),
    };

    /** The rows of the library that this command reads. */
    public static List<Row> rows() {
        return Arrays.asList(WellKnownNames.areCompilerLibraries() ? PRELUDE : ONE_LIBRARY);
    }

    /** The rows of a Java type, the one that an import reads first. */
    public static List<Row> rows(Class<?> java) {
        List<Row> found = new ArrayList<Row>();
        for (Row r : rows()) if (r.java == java) found.add(r);
        return found;
    }

    /**
     * The row at which import java reads the Java type of this descriptor, at a parameter or at the result of
     * the method of this name, or null.  A transfer method's one parameter or its result is read at the type
     * that it carries.
     */
    public static Row importRow(String descriptor, String method, boolean result) {
        for (Row r : rows())
            if (r.transfers != null && method.equals(result ? r.fromImported : r.toImported)
                && descriptor.equals(Type.getDescriptor(r.java))) return r;
        for (Row r : rows())
            if (r.use.imported && descriptor.equals(Type.getDescriptor(r.java))) return r;
        return null;
    }

    /** The row that sets the Java type of this descriptor against this Fortress type, as a NativeHelper holds the two. */
    private static Row row(Type java, com.sun.fortress.nodes.Type fortress) {
        for (Row r : rows())
            if (java.getDescriptor().equals(Type.getDescriptor(r.java)) && r.names(fortress, null)) return r;
        throw new Error("No row sets " + java + " against " + fortress);
    }

    /** The row at which the wrapper of h takes the argument i. */
    private static Row wrapperArgument(NativeHelper h, int i) {
        return importRow(Type.getArgumentTypes(h.getDescriptor())[i].getDescriptor(), h.getMethod(), false);
    }

    /** The row at which the wrapper of h gives its result. */
    private static Row wrapperResult(NativeHelper h) {
        return importRow(Type.getReturnType(h.getDescriptor()).getDescriptor(), h.getMethod(), true);
    }

    /** The method through which the argument i of h reaches the wrapper of h, or null where the wrapper takes it as it is. */
    public static NativeHelper argumentTransfer(NativeHelper h, int i) {
        Row given = row(Type.getArgumentTypes(h.getDescriptor())[i], h.getDomain().get(i));
        return given == wrapperArgument(h, i) ? null : given.toImported();
    }

    /** The method through which the result of the wrapper of h reaches the declaration, or null where it is as declared. */
    public static NativeHelper resultTransfer(NativeHelper h) {
        Row given = row(Type.getReturnType(h.getDescriptor()), h.getRange());
        return given == wrapperResult(h) ? null : given.fromImported();
    }

    /** The type at which the wrapper of h takes the argument i. */
    public static com.sun.fortress.nodes.Type wrapperDomain(NativeHelper h, int i) {
        return wrapperArgument(h, i).fortress;
    }

    /** The type at which the wrapper of h gives its result. */
    public static com.sun.fortress.nodes.Type wrapperRange(NativeHelper h) {
        return wrapperResult(h).fortress;
    }

    /** The signature of the wrapper of h. */
    public static String wrapperSignature(NativeHelper h) {
        StringBuilder b = new StringBuilder("(");
        for (int i = 0; i < h.getDomain().size(); i++) b.append(wrapperArgument(h, i).inWrapper());
        return b.append(")").append(wrapperResult(h).inWrapper()).toString();
    }

    /**
     * The public static methods that a builtinPrimitive string names, "com.sun.fortress.nativeHelpers.Class.method";
     * none where there is no such class or it has none of that name.
     */
    private static List<Method> helpers(String text) {
        List<Method> found = new ArrayList<Method>();
        int dot = text.lastIndexOf('.');
        try {
            for (Method m : Class.forName(text.substring(0, dot), false, NativeTypes.class.getClassLoader()).getMethods())
                if (m.getName().equals(text.substring(dot + 1)) && Modifier.isStatic(m.getModifiers())) found.add(m);
        } catch (ClassNotFoundException e) { } catch (LinkageError e) { }
        return found;
    }

    /**
     * What a path knows of the types of a declaration whose body is a native operation: the checker has the
     * static types of its parameters, walk the types that it names.
     */
    public interface Declaration {
        /** The names of the operation's arguments, self first in a method. */
        List<String> arguments();

        /** Whether the path has values of its own for the row's Java type. */
        boolean carries(Row r);

        /** Whether the argument i has the row's type. */
        boolean takes(int i, Row r);

        /** Whether the declared result admits a value of the row's type. */
        boolean gives(Row r);

        /** The declared types, for a message: (ZZ32, ZZ32)->Boolean. */
        String types();

        /** The type of self, for a message. */
        String self();
    }

    /** The helper's overload that fits a declaration, with the rows of its parameters and its result, or why there is none. */
    public static final class Choice {
        public final Method method;
        public final List<Row> domain;
        public final Row range;
        public final String refusal;

        private Choice(Method method, List<Row> domain, Row range, String refusal) {
            this.method = method; this.domain = domain; this.range = range; this.refusal = refusal;
        }

        /** Whether this overload takes less than the other: at each parameter the same Java type, or one where the other takes any value. */
        private boolean under(Choice other) {
            Class<?>[] mine = method.getParameterTypes(), its = other.method.getParameterTypes();
            for (int i = 0; i < mine.length; i++)
                if (mine[i] != its[i] && its[i] != Object.class && (its[i] != ANY_VALUE || mine[i] == Object.class)) return false;
            return !Arrays.equals(mine, its);
        }
    }

    /**
     * The one rule: a helper fits a declaration where a row sets each argument's type against the helper's Java
     * parameter type, and the declared result against its Java result type.  A Java type that carries any value
     * takes an argument of every type.  Of the overloads that fit, the one that takes the least is the
     * declaration's.  No coercion takes part, and no other type of the same Java type.
     */
    public static Choice choose(String text, Declaration d) {
        List<Method> named = helpers(text);
        if (named.isEmpty()) return refused("builtinPrimitive names no static helper: " + text);
        int arity = d.arguments().size();
        List<Choice> fits = new ArrayList<Choice>();
        for (Method m : named) {
            if (m.getParameterTypes().length != arity) continue;
            List<Row> domain = new ArrayList<Row>();
            for (int i = 0; i < arity; i++) {
                Row r = taking(d, i, rows(m.getParameterTypes()[i]));
                if (r != null) domain.add(r);
            }
            Row range = giving(d, rows(m.getReturnType()));
            if (domain.size() == arity && range != null) fits.add(new Choice(m, domain, range, null));
        }
        List<Choice> least = new ArrayList<Choice>();
        for (Choice c : fits) {
            boolean covered = false;
            for (Choice o : fits) covered |= o.under(c);
            if (!covered) least.add(c);
        }
        if (least.size() == 1) return least.get(0);
        String helper = "Native helper " + text;
        if (!least.isEmpty())
            return refused(helper + " has " + least.size() + " overloads that fit the declaration's types, " + d.types() + ": it has " + inJava(named) + ".");
        // Where a helper takes any value, no parameter's type is at fault.
        boolean any = false;
        for (Method m : named)
            for (Class<?> p : m.getParameterTypes())
                for (Row r : rows(p)) any |= r.carriesAny() && d.carries(r);
        for (int i = 0; i < arity && !any; i++)
            if (!carried(d, i)) {
                String name = d.arguments().get(i);
                return refused(helper + ": no Java type carries "
                               + (name.equals("self") ? d.self() + ", the type of self." : "the declared type of parameter " + name + "."));
            }
        if (giving(d, rows()) == null) return refused(helper + ": no Java type carries the declared result type.");
        return refused(helper + " has no overload that fits the declaration's types, " + d.types() + ": it has " + inJava(named) + ".");
    }

    private static Choice refused(String why) { return new Choice(null, null, null, why); }

    private static Row taking(Declaration d, int i, List<Row> rows) {
        for (Row r : rows) if (r.use.parameter && d.carries(r) && (r.carriesAny() || d.takes(i, r))) return r;
        return null;
    }

    private static boolean carried(Declaration d, int i) {
        for (Row r : rows()) if (r.use.parameter && d.carries(r) && d.takes(i, r)) return true;
        return false;
    }

    private static Row giving(Declaration d, List<Row> rows) {
        for (Row r : rows) if (r.use.result && d.carries(r) && d.gives(r)) return r;
        return null;
    }

    /** The helper's overloads as Java writes them, without their class: intNeg(int): int. */
    private static String inJava(List<Method> named) {
        List<String> all = new ArrayList<String>();
        for (Method m : named) {
            List<String> ps = new ArrayList<String>();
            for (Class<?> p : m.getParameterTypes()) ps.add(p.getSimpleName());
            all.add(m.getName() + "(" + String.join(", ", ps) + "): " + m.getReturnType().getSimpleName());
        }
        Collections.sort(all);
        return String.join(", ", all);
    }
}
