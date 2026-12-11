/*******************************************************************************
 Copyright 2008,2009, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.types;

import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.values.FBool;
import com.sun.fortress.nodes.BoolArg;
import com.sun.fortress.nodes.BoolBase;
import com.sun.fortress.nodes.BoolExpr;
import com.sun.fortress.nodes.BoolRef;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.useful.BoundingMap;

import java.util.Set;

/**
 * The type for "true" and "false", that can appear as
 * "bool" parameters to generics.  Do not confuse this with
 * the type of boolean-valued variables (FBool), or the two
 * boolean constant values.
 */
public class Bool extends BoolType {

    static final Bool TRUE = new Bool("true", FBool.TRUE);
    static final Bool FALSE = new Bool("false", FBool.FALSE);

    final FBool value;

    private Bool(String s, FBool value) {
        super(s);
        this.value = value;
        cannotBeExtended = true;
    }

    public static Bool make(boolean b) {
        return b ? Bool.TRUE : Bool.FALSE;
    }

    public FBool getValue() {
        return value;
    }

    public boolean getBooleanValue() {
        return value.getBool();
    }

    /**
     * A boolean argument unifies with a bool static parameter, which it then
     * stands for, and with the same boolean; with any other static argument
     * it fails, as a size does (IntNat.unifyStaticArg).
     */
    @Override
    public void unifyStaticArg(Environment env,
                               Set<String> tp_set,
                               BoundingMap<String, FType, TypeLatticeOps> abm,
                               StaticArg val) {
        if (val instanceof BoolArg) {
            BoolExpr b = ((BoolArg) val).getBoolArg();
            if (b instanceof BoolRef) {
                abm.joinPut(((BoolRef) b).getName().getText(), this);
                return;
            }
            if (b instanceof BoolBase && ((BoolBase) b).isBoolVal() == getBooleanValue()) return;
        }
        super.unifyStaticArg(env, tp_set, abm, val);
    }

}
