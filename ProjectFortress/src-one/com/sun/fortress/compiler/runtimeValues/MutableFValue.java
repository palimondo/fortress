/*******************************************************************************
    Copyright 2013 Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

// This is just a level of indirection to allow us to pass mutable FValues to tasks.

/**
 * The second set's MutableFValue, for the one library: the first set's, with asString typed
 * at the one library's String, as the second set's FValue has it.
 */
public class MutableFValue {

    volatile fortress.AnyType.Any value;

    public static MutableFValue make(fortress.AnyType.Any v) {
        MutableFValue result = new MutableFValue();
        result.value = v;
        return result;
    }

    public fortress.AnyType.Any getValue() {
        return value;
    }

    public void setValue(fortress.AnyType.Any v) {
        value = v;
    }
    
    public fortress.FortressLibrary.String asString() {
        return (fortress.FortressLibrary.String) FJavaString.make("Bogus value from MutableFValue.asString()"); /* replaced in generated code; necessary for primitive hierarchy */
    }
    
    public String toString() {
        return "Mutable Value: " + String.valueOf(value);
    }

}
