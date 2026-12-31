/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import com.sun.fortress.nodes.Type;

/**
 * What whoever has an expression compiled wants of its value (CodeGen.compile).
 */
public final class Wanted {

    /** Nothing: the value is dropped, as a statement's is. */
    public static final Wanted NOTHING = new Wanted(null);

    /** The value as the expression makes it: whoever asks reads the answer to know what it is. */
    public static final Wanted ANY = new Wanted(null);

    /** The type of the variable, the parameter, the field or the result that takes the value;
     *  null for the two above. */
    final Type type;

    private Wanted(Type type) {
        this.type = type;
    }

    /** The value as a variable, a parameter, a field or a result of the type t takes it; any
     *  value where t is null. */
    public static Wanted at(Type t) {
        return t == null ? ANY : new Wanted(t);
    }

    /** What an expression leaves that does what is wanted of it. */
    Left met() {
        return this == NOTHING ? Left.NOTHING : Left.at(type);
    }

    public String toString() {
        return this == NOTHING ? "nothing" : this == ANY ? "any" : "at " + type;
    }
}
