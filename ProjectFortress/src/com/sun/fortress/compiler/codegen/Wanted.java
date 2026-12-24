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
final class Wanted {

    /** Nothing: the value is dropped, as a statement's is. */
    static final Wanted NOTHING = new Wanted(null, false);

    /** The value as the expression makes it: whoever asks reads the answer to know what it is. */
    static final Wanted ANY = new Wanted(null, false);

    /** The type of the variable, the parameter, the field or the result that takes the value;
     *  null for the two above. */
    final Type type;

    final boolean join;

    private Wanted(Type type, boolean join) {
        this.type = type;
        this.join = join;
    }

    /** The value as a variable, a parameter, a field or a result of the type t takes it. */
    static Wanted at(Type t) {
        return new Wanted(t, false);
    }

    /** The value of an arm, or of a method's body, whose type is t: the arms join there at one class. */
    static Wanted join(Type t) {
        return new Wanted(t, true);
    }

    public String toString() {
        return this == NOTHING ? "nothing" : this == ANY ? "any" : "at " + type;
    }
}
