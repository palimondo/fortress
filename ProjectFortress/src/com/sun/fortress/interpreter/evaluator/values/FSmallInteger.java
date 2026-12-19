package com.sun.fortress.interpreter.evaluator.values;

/**
 * A value of one of the 8- and 16-bit integer types ZZ8, ZZ16, NN8 and NN16, held as an int
 * within its type's range, sign-extended for ZZ8 and ZZ16 and zero-extended for NN8 and NN16,
 * as their helpers in nativeHelpers take and answer it.  Each type's class, FZZ8, FZZ16, FNN8
 * and FNN16, holds the constructor of its type, which its glue class sets.
 */
public abstract class FSmallInteger extends FNativeObject implements HasIntValue {
    private final int val;

    FSmallInteger(int x) {
        super(null);
        val = x;
    }

    /** The name of the value's type. */
    abstract String typeName();

    public int getInt() {
        return val;
    }

    public long getLong() {
        return val;
    }

    public double getFloat() {
        return val;
    }

    public String getString() {
        return Integer.toString(val);
    }

    public String toString() {
        return getString() + ": " + typeName();
    }

    /** Equivalent to a value of the same type and value alone. */
    public boolean seqv(FValue v) {
        return v.getClass() == getClass() && ((FSmallInteger) v).val == val;
    }
}
