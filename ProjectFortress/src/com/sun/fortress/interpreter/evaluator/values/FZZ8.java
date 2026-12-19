package com.sun.fortress.interpreter.evaluator.values;

/** A value of ZZ8, an int from -128 to 127 (FSmallInteger). */
public final class FZZ8 extends FSmallInteger {
    private static volatile NativeConstructor con;

    private FZZ8(int x) {
        super(x);
    }

    String typeName() {
        return "ZZ8";
    }

    public static final FZZ8 ZERO = new FZZ8(0);

    public static FZZ8 make(int x) {
        return x == 0 ? ZERO : new FZZ8(x);
    }

    public static void setConstructor(NativeConstructor con) {
        if (con == null) return;
        FZZ8.con = con;
    }

    public NativeConstructor getConstructor() {
        return FZZ8.con;
    }

    public static void resetConstructor() {
        FZZ8.con = null;
    }
}
