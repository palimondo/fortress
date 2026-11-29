/*******************************************************************************
    Copyright 2009,2011 Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

/**
 * The second set's FValue, for the one library: the first set's, with asString typed at the
 * one library's String, so that the run time names no class of the compiler's prelude, and a
 * compiled call of asString on a payload class, from a generic body, finds it here.
 */
public abstract class FValue implements fortress.AnyType.Any {
    
    @Override
    public RTTI getRTTI() {
        return null;
    }
    
    public fortress.FortressLibrary.String asString() {
        return (fortress.FortressLibrary.String) FJavaString.make("Bogus value from FValue.asString()"); /* replaced in generated code; necessary for primitive hierarchy */
    }
    
    /**
     * The text of the value's asString.  A string's asString can be the string itself, as a
     * CatString's is: its text is then that of its flat form, a FlatString, whose toString
     * gives its characters.
     */
    public String toString() {
        fortress.FortressLibrary.String s = this.asString();
        if (s == this) {
            s = s.asFlatString();
            if (s == this) return super.toString();
        }
        return s.toString();
    }

}
