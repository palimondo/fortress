package com.sun.fortress.nativeHelpers;

import java.math.BigInteger;

/**
 * The helpers of ZZ16, which the library binds by builtinPrimitive.  A ZZ16 is an int within
 * its range, -32768 to 32767, sign-extended; SmallIntegers computes each operation, and simpleIntArith REM and MOD.
 */
public final class simpleShortArith {
    private simpleShortArith() {}

    private static final int MIN = -32768, MAX = 32767, BITS = 16;

    /* The transfer helpers, which the compiler reads at ZZ16 (NativeTypes); each returns its argument. */
    public static int makeZZ16FromZZ32WithSpecialCompilerHackForZZ16ResultType(int x) { return x; }
    public static int makeZZ32FromZZ16WithSpecialCompilerHackForZZ16ArgumentType(int x) { return x; }

    /* The checked conversions into ZZ16: of a ZZ32, ZZ8, ZZ16, NN8 or NN16, an NN32, a ZZ64, an NN64 and a ZZ; and the bits of the NN16 of its width. */
    public static int shortFromInt(int x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int shortFromUnsignedInt(int x) { return SmallIntegers.fromUnsignedInt(x, MIN, MAX); }
    public static int shortFromLong(long x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int shortFromUnsignedLong(long x) { return SmallIntegers.fromUnsignedLong(x, MIN, MAX); }
    public static int shortFromBigInteger(BigInteger x) { return SmallIntegers.fromBigInteger(x, MIN, MAX); }
    public static int shortFromBits(int x) { return SmallIntegers.wrap(x, MIN, MAX); }

    /* The conversions out of ZZ16: into ZZ32, NN32, ZZ64, NN64, ZZ and RR64, and its text. */
    public static int shortToInt(int x) { return x; }
    public static int shortToNaturalInt(int x) { return SmallIntegers.natural(x); }
    public static long shortToLong(int x) { return x; }
    public static long shortToNaturalLong(int x) { return SmallIntegers.natural(x); }
    public static BigInteger shortToBigInteger(int x) { return BigInteger.valueOf(x); }
    public static double shortToDouble(int x) { return x; }
    public static String shortToString(int x) { return Integer.toString(x); }

    /* Arithmetic that raises IntegerOverflow past the range. */
    public static int shortOverflowingAdd(int a, int b) { return SmallIntegers.fit((long) a + b, MIN, MAX); }
    public static int shortOverflowingSub(int a, int b) { return SmallIntegers.fit((long) a - b, MIN, MAX); }
    public static int shortOverflowingMul(int a, int b) { return SmallIntegers.fit((long) a * b, MIN, MAX); }
    public static int shortOverflowingNeg(int a) { return SmallIntegers.fit(-(long) a, MIN, MAX); }
    public static int shortOverflowingAbs(int a) { return SmallIntegers.fit(Math.abs((long) a), MIN, MAX); }
    public static int shortOverflowingDiv(int a, int b) { return SmallIntegers.div(a, b, MIN, MAX); }
    public static int shortRem(int a, int b) { return simpleIntArith.intRem(a, b); }
    public static int shortMod(int a, int b) { return simpleIntArith.intMod(a, b); }
    public static int shortGcd(int a, int b) { return SmallIntegers.gcd(a, b, MIN, MAX); }
    public static int shortLcm(int a, int b) { return SmallIntegers.lcm(a, b, MIN, MAX); }
    public static int shortOverflowingChoose(int n, int k) { return SmallIntegers.choose(n, k, MIN, MAX); }
    public static int shortPower(int a, int b) { return SmallIntegers.power(a, b, MIN, MAX); }
    public static int shortShift(int a, int b) { return SmallIntegers.shift(a, b, MIN, MAX); }

    /* Arithmetic that keeps the low bits. */
    public static int shortWrappingAdd(int a, int b) { return SmallIntegers.wrap((long) a + b, MIN, MAX); }
    public static int shortWrappingSub(int a, int b) { return SmallIntegers.wrap((long) a - b, MIN, MAX); }
    public static int shortWrappingMul(int a, int b) { return SmallIntegers.wrap((long) a * b, MIN, MAX); }
    public static int shortWrappingNeg(int a) { return SmallIntegers.wrap(-(long) a, MIN, MAX); }

    /* Arithmetic that stops at a bound. */
    public static int shortSaturatingAdd(int a, int b) { return SmallIntegers.saturate((long) a + b, MIN, MAX); }
    public static int shortSaturatingSub(int a, int b) { return SmallIntegers.saturate((long) a - b, MIN, MAX); }
    public static int shortSaturatingMul(int a, int b) { return SmallIntegers.saturate((long) a * b, MIN, MAX); }
    public static int shortSaturatingNeg(int a) { return SmallIntegers.saturate(-(long) a, MIN, MAX); }

    /* The bits: BITNOT within the width, and the shifts by a ZZ32 count. */
    public static int shortBitNot(int a) { return SmallIntegers.wrap(~a, MIN, MAX); }
    public static int shortBitLeftShift(int a, int b) { return SmallIntegers.leftShift(a, b, MIN, MAX, BITS); }
    public static int shortBitRightShift(int a, int b) { return SmallIntegers.rightShift(a, b, MIN, MAX, BITS); }
}
