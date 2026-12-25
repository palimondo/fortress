/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import com.sun.fortress.nodes.Type;

/**
 * What the code of an expression has left on the JVM's operand stack (CodeGen.compile).
 */
public final class Left {

    /** The code never comes to its end, as a throw's, an exit's, or a call's whose range is the
     *  empty type: no path reaches what is written after it, which finds no value. */
    public static final Left NEVER = new Left(null);

    /** Nothing: whoever asked did not want the value. */
    public static final Left NOTHING = new Left(null);

    /** The type at which the value is held: the JVM's verifier knows it by the class of that
     *  type, and by java/lang/Object where that is an interface, and a function or a tuple
     *  implements the interface of that type alone.  Null where nothing is known of the value,
     *  and for the two above. */
    final Type type;

    private Left(Type type) {
        this.type = type;
    }

    /** One value, a pointer to an object, held at the type t. */
    public static Left at(Type t) {
        return new Left(t);
    }

    /** Whether a value is on the stack. */
    boolean isValue() {
        return this != NEVER && this != NOTHING;
    }

    public String toString() {
        return this == NEVER ? "never" : this == NOTHING ? "nothing" : "at " + type;
    }
}
