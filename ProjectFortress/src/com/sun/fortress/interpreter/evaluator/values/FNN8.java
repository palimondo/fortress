package com.sun.fortress.interpreter.evaluator.values;

/** A value of NN8, an int from 0 to 255 (FSmallInteger). */
public final class FNN8 extends FSmallInteger {
    private static volatile NativeConstructor con;

    private FNN8(int x) {
        super(x);
    }

    String typeName() {
        return "NN8";
    }

    public static final FNN8 ZERO = new FNN8(0);

    public static FNN8 make(int x) {
        return x == 0 ? ZERO : new FNN8(x);
    }

    public static void setConstructor(NativeConstructor con) {
        if (con == null) return;
        FNN8.con = con;
    }

    public NativeConstructor getConstructor() {
        return FNN8.con;
    }

    public static void resetConstructor() {
        FNN8.con = null;
    }
}
