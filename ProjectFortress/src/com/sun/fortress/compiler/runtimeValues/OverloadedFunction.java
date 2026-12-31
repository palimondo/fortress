/*******************************************************************************
    Use is subject to license terms.

    This distribution may include materials developed by third parties.
 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

import fortress.AnyType.Any;

/**
 * An overloaded function as a value, whose declarations take different numbers of arguments:
 * one closure for each number.  The code generator writes a class below this one for each such
 * reference (CodeGen.overloadedFunction), which is at each of these numbers a function of
 * Objects that calls the closure of the number.
 */
public abstract class OverloadedFunction implements Any {
    protected final Any[] closures;
    private final RTTI rtti;

    protected OverloadedFunction(Any[] closures) {
        this.closures = closures;
        RTTI[] arrows = new RTTI[closures.length];
        for (int i = 0; i < closures.length; i++) arrows[i] = closures[i].getRTTI();
        this.rtti = new ArrowRTTI.Intersection(getClass(), arrows);
    }

    @Override
    public final RTTI getRTTI() {
        return rtti;
    }
}
