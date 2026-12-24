/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

// import java.util.HashMap;

/**
 * The second set's FException, for the one library: the first set's, compiled against the
 * second set's FValue, whose asString it calls; its report gives the text of the exception's
 * own asString, which can be a string of any of the library's kinds, not only a FlatString.
 * A throw runs no asString: the text is taken when the report is first asked for.  The report
 * is printed outside the task pool (MainWrapper), where the library's code cannot run, so
 * there the text is taken in a root task on a pool of one thread of its own, as
 * FortressExecutable.initializeInRootTask initializes a program's classes, before the report's
 * stream is locked (printStackTrace).
 */
public class FException extends java.lang.Error {

    // The team's table of the raised exceptions, each under its Fortress value: the way back from an exception's
    // value to the Java exception that carried it.  Nothing reads the table, and it would keep every exception for
    // ever, so it is not filled.
    // static HashMap exceptions = new HashMap();

    final FValue error;

    /** The text of error's asString, once the report has asked for it. */
    private String errorString;
    
    public FException(FValue v) { 
        super("Fortress Exception: " + v.getClass().getName());
        // System.out.println("Creating Fortress exception with error value " + v);
        error = v;
        // exceptions.put(v, this);
    }

    /** The text of error's asString, taken in a task of the program's run time. */
    private synchronized String errorString() {
        if (errorString == null) {
            final String[] text = new String[1];
            if (Thread.currentThread() instanceof com.sun.fortress.runtimeSystem.FortressTaskRunner) {
                text[0] = errorText();
            } else {
                com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup pool =
                    new com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup(1);
                try {
                    pool.invoke(new com.sun.fortress.runtimeSystem.BaseTask() {
                        public void compute() {
                            com.sun.fortress.runtimeSystem.BaseTask.setTask(this);
                            text[0] = errorText();
                        }
                    });
                } finally {
                    pool.shutdown();
                }
            }
            errorString = text[0];
        }
        return errorString;
    }

    /** The text of error's asString, or, where that asString completes abruptly, what it threw. */
    private String errorText() {
        try {
            return error.toString();
        } catch (Throwable t) {
            return "(its asString threw " + t + ")";
        }
    }

    public String toString() {
        String the_class = error.getClass().toString();
         return "FortressException: " + the_class + " with string " + errorString();
         }

    /**
     * The text is taken before the stream is locked: Throwable's printStackTrace holds the
     * stream's lock while it calls toString, and an asString that prints to the stream would
     * wait for it in the root task.
     */
    public void printStackTrace(java.io.PrintStream s) {
        errorString();
        super.printStackTrace(s);
    }

    public void printStackTrace(java.io.PrintWriter s) {
        errorString();
        super.printStackTrace(s);
    }

    // Codegen.java knows about the return type of this getValue method.
    public FValue getValue() { return error; }
    public FException make(FValue x) { return new FException(x); }

}
