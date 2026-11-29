/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

import java.util.HashMap;

/**
 * The second set's FException, for the one library: the first set's, compiled against the
 * second set's FValue, whose asString it calls; its report gives the text of the exception's
 * own asString, which can be a string of any of the library's kinds, not only a FlatString.
 * The text is taken where the exception is made, in a task of the program: the report is
 * printed outside the task pool (MainWrapper), where the library's code cannot run.
 */
public class FException extends java.lang.Error {

    static HashMap exceptions = new HashMap();

    final FValue error;

    /** The text of error's asString. */
    final String errorString;
    
    public FException(FValue v) { 
        this(v, v.toString());
    }

    private FException(FValue v, String s) {
        super("Fortress Exception: " + s);
        // System.out.println("Creating Fortress exception with error value " + v);
        error = v;
        errorString = s;
        exceptions.put(v, this);
    }

    public String toString() {
        String the_class = error.getClass().toString();
         return "FortressException: " + the_class + " with string " + errorString;
         }

    // Codegen.java knows about the return type of this getValue method.
    public FValue getValue() { return error; }
    public FException make(FValue x) { return new FException(x); }

}
