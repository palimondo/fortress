package com.sun.fortress.interpreter.evaluator.values;

/** A value of NN16, an int from 0 to 65535 (FSmallInteger). */
public final class FNN16 extends FSmallInteger {
    private static volatile NativeConstructor con;

    private FNN16(int x) {
        super(x);
    }

    String typeName() {
        return "NN16";
    }

    public static final FNN16 ZERO = new FNN16(0);

    public static FNN16 make(int x) {
        return x == 0 ? ZERO : new FNN16(x);
    }

    public static void setConstructor(NativeConstructor con) {
        if (con == null) return;
        FNN16.con = con;
    }

    public NativeConstructor getConstructor() {
        return FNN16.con;
    }

    public static void resetConstructor() {
        FNN16.con = null;
    }
}
