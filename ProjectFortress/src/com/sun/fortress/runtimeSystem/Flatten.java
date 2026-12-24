package com.sun.fortress.runtimeSystem;

import java.util.ArrayList;
import java.util.List;

/**
 * Tuple spreading, decided in one place.  A compiled method passes its one parameter of a tuple
 * type as the tuple's elements, one JVM parameter each; every other position holds a tuple boxed,
 * one object of its class Tuple⟦E1,...,En⟧.  The code generator and the class loader both ask this
 * class, so both layers give one declaration one descriptor.  It reads only internal names and
 * descriptors, and depends on no class of the checker or of the syntax tree, so the loader runs it
 * in every program's JVM.
 */
public final class Flatten {
    private Flatten() {}

    /**
     * The position that a type takes in a descriptor, which decides the type's form there: a
     * descriptor (L...;) or a class's internal name, a tuple spread into its elements or boxed,
     * and a special type named by its own class or by its trait's interface.
     */
    public enum Role {
        /** A declaration's parameters: one parameter of a tuple type is its elements, one JVM
            parameter each; the parameters of a domain of several are each one JVM parameter. */
        PARAMETERS(true, true, false),
        /** One parameter among several, an argument passed as one value, or a tuple's element. */
        ELEMENT(true, false, false),
        /** A method's result. */
        RESULT(true, false, false),
        /** A local variable. */
        LOCAL(true, false, false),
        /** A field. */
        FIELD(true, false, false),
        /** A class that a cast or an instance test names. */
        CAST_TARGET(false, false, false),
        /** A class that an instruction or a generated name names otherwise: an owner, a type's
            class, a type in a key. */
        CLASS(false, false, false),
        /** An interface position: a trait's interface, a special type named by its trait's
            interface, not its own class. */
        INTERFACE(false, false, true),
        /** An arrow type as the descriptor of a method that takes its domain as PARAMETERS and
            answers its range as RESULT. */
        METHOD(true, true, false);

        /** The descriptor form, L...;, where false gives a class's internal name. */
        public final boolean descriptor;
        /** A tuple at this position is its elements, one descriptor each. */
        public final boolean spreadsTuple;
        /** A special type is named by its trait's interface. */
        public final boolean asInterface;

        Role(boolean descriptor, boolean spreadsTuple, boolean asInterface) {
            this.descriptor = descriptor;
            this.spreadsTuple = spreadsTuple;
            this.asInterface = asInterface;
        }
    }

    /** Whether the internal name is a boxed tuple's class, Tuple⟦E1,...,En⟧. */
    public static boolean isTupleName(String internalName) {
        return internalName.startsWith(Naming.TUPLE_OX) && internalName.endsWith(Naming.RIGHT_OXFORD);
    }

    /** The internal names of the elements of the boxed tuple whose class is tupleName, in order. */
    public static List<String> tupleElements(String tupleName) {
        return InstantiationMap.extractStringParameters(tupleName,
                                                         Naming.TUPLE_OX.length() - 1,
                                                         tupleName.length() - 1,
                                                         new ArrayList<String>());
    }

    /** The spread form of the boxed tuple whose class is tupleName: its elements' descriptors. */
    public static String spread(String tupleName) {
        StringBuilder b = new StringBuilder();
        for (String e : tupleElements(tupleName))
            b.append(Naming.internalToDesc(e));
        return b.toString();
    }

    /** The class of the boxed tuple that is the method descriptor desc's one parameter, or null. */
    public static String tupleParameter(String desc) {
        String params = desc.substring(desc.indexOf('(') + 1, desc.indexOf(')'));
        if (params.length() < 2 || params.charAt(0) != 'L' || !params.endsWith(";"))
            return null;
        String name = params.substring(1, params.length() - 1);
        return name.indexOf(';') < 0 && isTupleName(name) ? name : null;
    }

    /**
     * The method descriptor desc with its one parameter, where that is a boxed tuple, spread
     * into the tuple's elements: the descriptor of the method that takes a declaration's one
     * tuple parameter as PARAMETERS do.  Any other descriptor as it is.
     */
    public static String spreadParameter(String desc) {
        String name = tupleParameter(desc);
        if (name == null)
            return desc;
        return desc.substring(0, desc.indexOf('(') + 1) + spread(name) + desc.substring(desc.indexOf(')'));
    }

    /**
     * The descriptors of the JVM parameters of the method descriptor desc, mangled or not, in
     * order: a class's name between L and ; may hold a static argument's descriptor within
     * oxford brackets.
     */
    public static List<String> parameters(String desc) {
        List<String> result = new ArrayList<String>();
        int i = desc.indexOf('(') + 1;
        while (desc.charAt(i) != ')') {
            int start = i;
            char ch = desc.charAt(i);
            while (ch == '[') ch = desc.charAt(++i);
            if (ch == 'L') {
                int depth = 0;
                for (i++; depth > 0 || desc.charAt(i) != ';'; i++) {
                    char c = desc.charAt(i);
                    if (c == Naming.LEFT_OXFORD_CHAR || c == Naming.LEFT_HEAVY_ANGLE_CHAR) depth++;
                    else if (c == Naming.RIGHT_OXFORD_CHAR || c == Naming.RIGHT_HEAVY_ANGLE_CHAR) depth--;
                }
            }
            i++;
            result.add(desc.substring(start, i));
        }
        return result;
    }

    /** The number of JVM parameters of the method descriptor desc, mangled or not. */
    public static int parameterCount(String desc) {
        return parameters(desc).size();
    }
}
