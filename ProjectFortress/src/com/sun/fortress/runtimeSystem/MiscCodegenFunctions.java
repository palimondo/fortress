/********************************************************************************
 Copyright 2010, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ********************************************************************************/

package com.sun.fortress.runtimeSystem;

public abstract class MiscCodegenFunctions {
    /** Backstop function that is called when overload matching fails.
     * Returns the exception to be thrown!
     * cf OverloadSet
     */
    public static Error overloadMatchFailure() {
        return new Error("Overloading instanceof match failure: Should not happen!");
    }

    /** The error of a call that gets to a declaration, at the place given, whose static parameter
     * neither the arguments nor the type of the call give, and which has no bound to be its argument.
     */
    public static Error missingStaticArgument(String declaration, String place, String parameter) {
        return new Error("A call runs " + declaration + " (" + place + "), and neither its arguments nor its type give the static argument " + parameter);
    }
}
