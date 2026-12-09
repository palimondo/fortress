/*******************************************************************************
 Copyright 2008,2009, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.env;

import com.sun.fortress.exceptions.FortressException;
import static com.sun.fortress.exceptions.InterpreterBug.bug;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.EvalType;
import com.sun.fortress.interpreter.evaluator.Evaluator;
import com.sun.fortress.interpreter.evaluator.LHSEvaluator;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.interpreter.evaluator.values.Coercions;
import com.sun.fortress.interpreter.evaluator.values.FValue;
import com.sun.fortress.interpreter.evaluator.values.IUOTuple;
import com.sun.fortress.interpreter.evaluator.values.Numerals;
import com.sun.fortress.nodes.Expr;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeUtil;

public class LazilyEvaluatedCell extends IndirectionCell {
    Expr exp;
    Environment e;
    Type declared;

    public LazilyEvaluatedCell(Expr exp, Environment e) {
        this.exp = exp;
        this.e = e;
    }

    /**
     * A cell for a variable declared with a type, whose value is converted by
     * a coercion to that type when it is not a member of it.
     */
    public LazilyEvaluatedCell(Expr exp, Environment e, Type declared) {
        this(exp, e);
        this.declared = declared;
    }

    public String toString() {
        if (theValue == null) {
            return "thunk " + NodeUtil.dump(exp);
        }
        if (theValue instanceof IndirectionCell) return "Uninitialized " + theValue.getClass().getSimpleName();
        return theValue.toString();
    }

    public void storeValue(FValue f2) {
        bug("Cannot store value " + f2 + " into lazy cell; possible duplicate definition?");
    }

    public FValue getValue() {
        return getValueNull();
    }

    public FValue getValueNull() {
        if (theValue == null) {
            synchronized (this) {
                if (theValue == null) {
                    Expr exp0 = exp;
                    Environment e0 = e;
                    exp = null;
                    e = null;
                    // a value at its declared type, a call's static arguments inferred with it
                    FType dt = null;
                    if (declared != null && !Evaluator.unwrittenAtTail(exp0)) {
                        try {
                            dt = EvalType.getFType(declared, e0);
                        }
                        catch (FortressException ex) {
                            dt = null; // the check below reports it
                        }
                    }
                    FValue v = dt != null ? new Evaluator(e0).evalAt(exp0, dt) : new Evaluator(e0).eval(exp0);
                    if (declared != null && v instanceof IUOTuple) {
                        // an array literal is the array of its declared type, as in a block
                        v = LHSEvaluator.topLevelArray((IUOTuple) v, EvalType.getFType(declared, e0), exp0);
                    }
                    if (declared != null) v = Coercions.coerceToDeclared(declared, e0, v);
                    theValue = Numerals.atDefault(v);
                }
            }
        }
        return theValue;
    }

    public void postInit(Expr init, Environment containing) {
        if (exp == null && e == null) {
            exp = init;
            e = containing;
        } else {
            bug("Second init of lazy cell");
        }

    }
}
