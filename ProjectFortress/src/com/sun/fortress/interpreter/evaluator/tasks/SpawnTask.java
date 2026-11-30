/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.tasks;

import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.Evaluator;
import com.sun.fortress.interpreter.evaluator.values.FValue;
import com.sun.fortress.interpreter.evaluator.values.SingleFcn;
import com.sun.fortress.useful.HasAt;

import java.util.ArrayList;
import java.util.List;

public class SpawnTask extends BaseTask {

    SingleFcn fcn;
    Evaluator eval;
    private volatile FValue val;
    /* The exception with which the thread completed abruptly, or null. */
    private volatile Throwable deferred;
    private volatile Boolean resultIsReady;

    public void compute() {
        FortressTaskRunner.setCurrentTask(this);
        List<FValue> args = new ArrayList<FValue>();
        HasAt site = new HasAt.FromString("SpawnTask");
        Environment e = eval.e;
        try {
            val = fcn.functionInvocation(args, site);
        } catch (RuntimeException ex) {
            deferred = ex;
        } catch (Error ex) {
            deferred = ex;
        }
        resultIsReady = true;
        fcn = null;
        eval = null;
    }

    public SpawnTask(SingleFcn sf, Evaluator e) {
        super();
        fcn = sf;
        eval = e;
        resultIsReady = false;
    }

    public void print() {
        System.out.println("Spawn Task: Function = " + fcn + " eval = " + eval + " val = " + val);
    }

    private Boolean ready() {
        return resultIsReady;
    }

    public FValue result() {
        while (!resultIsReady) {
            ;
        }
        Throwable t = deferred;
        if (t instanceof RuntimeException) throw (RuntimeException) t;
        if (t instanceof Error) throw (Error) t;
        return val;
    }

    public void waitForResult() {
        int i = 0;
        while (!resultIsReady) {
            ;
        }
    }
}
