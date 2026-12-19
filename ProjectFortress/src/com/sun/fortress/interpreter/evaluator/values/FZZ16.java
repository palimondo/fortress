package com.sun.fortress.interpreter.evaluator.values;

/** A value of ZZ16, an int from -32768 to 32767 (FSmallInteger). */
public final class FZZ16 extends FSmallInteger {
    private static volatile NativeConstructor con;

    private FZZ16(int x) {
        super(x);
    }

    String typeName() {
        return "ZZ16";
    }

    public static final FZZ16 ZERO = new FZZ16(0);

    public static FZZ16 make(int x) {
        return x == 0 ? ZERO : new FZZ16(x);
    }

    public static void setConstructor(NativeConstructor con) {
        if (con == null) return;
        FZZ16.con = con;
    }

    public NativeConstructor getConstructor() {
        return FZZ16.con;
    }

    public static void resetConstructor() {
        FZZ16.con = null;
    }
}
