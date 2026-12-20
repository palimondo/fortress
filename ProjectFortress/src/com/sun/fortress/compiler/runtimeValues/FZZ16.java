package com.sun.fortress.compiler.runtimeValues;

import java.lang.invoke.MethodHandle;

/**
 * The payload of the value object ZZ16, a JVM int from -32768 to 32767, sign-extended, as its helpers in
 * nativeHelpers take and answer it.  The code generator writes the object's class, which
 * extends this one; LibraryNames gives the name of the object's class.  Compiled descriptors
 * name the type ZZ16 by this class.
 */
public abstract class FZZ16 extends FValue {
    final int val;

    protected FZZ16(int x) { val = x; }
    public String toString() { return Integer.toString(val); }
    public FJavaString asString() { return FJavaString.make(Integer.toString(val)); }
    public int getValue() { return val; }

    /** A ZZ16 of the value x: an instance of the object's class, made by its make. */
    public static FZZ16 make(int x) {
        try {
            return (FZZ16) Make.MAKE.invokeExact(x);
        } catch (RuntimeException | Error e) {
            throw e;
        } catch (Throwable t) {
            throw new Error(t);
        }
    }

    /** The object's class's make, found when the first value is made. */
    private static final class Make {
        static final MethodHandle MAKE = LibraryNames.factory("ZZ16", FZZ16.class, int.class);
    }

    /**
     * The RTTI of ZZ16.  Compiled code names a static argument ZZ16 by this class, and the
     * run time reads its RTTI here: the RTTI of the object's class.
     */
    public static final class RTTIc {
        public static final RTTI ONLY = LibraryNames.rtti("ZZ16", FZZ16.class);
    }
}
