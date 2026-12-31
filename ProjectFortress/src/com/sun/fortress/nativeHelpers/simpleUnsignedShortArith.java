package com.sun.fortress.nativeHelpers;

import java.math.BigInteger;

/**
 * The helpers of NN16, which the library binds by builtinPrimitive.  A NN16 is an int within
 * its range, 0 to 65535, zero-extended; SmallIntegers computes each operation, and simpleIntArith REM and MOD.
 */
public final class simpleUnsignedShortArith {
    private simpleUnsignedShortArith() {}

    private static final int MIN = 0, MAX = 65535, BITS = 16;

    /* The transfer helpers, which the compiler reads at NN16 (NativeTypes); each returns its argument. */
    public static int makeNN16FromZZ32WithSpecialCompilerHackForNN16ResultType(int x) { return x; }
    public static int makeZZ32FromNN16WithSpecialCompilerHackForNN16ArgumentType(int x) { return x; }

    /* The checked conversions into NN16: of a ZZ32, ZZ8, ZZ16, NN8 or NN16, an NN32, a ZZ64, an NN64 and a ZZ; and the bits of the ZZ16 of its width. */
    public static int unsignedShortFromInt(int x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int unsignedShortFromUnsignedInt(int x) { return SmallIntegers.fromUnsignedInt(x, MIN, MAX); }
    public static int unsignedShortFromLong(long x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int unsignedShortFromUnsignedLong(long x) { return SmallIntegers.fromUnsignedLong(x, MIN, MAX); }
    public static int unsignedShortFromBigInteger(BigInteger x) { return SmallIntegers.fromBigInteger(x, MIN, MAX); }
    public static int unsignedShortFromBits(int x) { return SmallIntegers.wrap(x, MIN, MAX); }

    /* The conversions out of NN16: into ZZ32, NN32, ZZ64, NN64, ZZ and RR64, and its text. */
    public static int unsignedShortToInt(int x) { return x; }
    public static int unsignedShortToNaturalInt(int x) { return x; }
    public static long unsignedShortToLong(int x) { return x; }
    public static long unsignedShortToNaturalLong(int x) { return x; }
    public static BigInteger unsignedShortToBigInteger(int x) { return BigInteger.valueOf(x); }
    public static double unsignedShortToDouble(int x) { return x; }
    public static String unsignedShortToString(int x) { return Integer.toString(x); }

    /* Arithmetic that raises IntegerOverflow past the range. */
    public static int unsignedShortOverflowingAdd(int a, int b) { return SmallIntegers.fit((long) a + b, MIN, MAX); }
    public static int unsignedShortOverflowingSub(int a, int b) { return SmallIntegers.fit((long) a - b, MIN, MAX); }
    public static int unsignedShortOverflowingMul(int a, int b) { return SmallIntegers.fit((long) a * b, MIN, MAX); }
    public static int unsignedShortOverflowingNeg(int a) { return SmallIntegers.fit(-(long) a, MIN, MAX); }
    public static int unsignedShortOverflowingDiv(int a, int b) { return SmallIntegers.div(a, b, MIN, MAX); }
    public static int unsignedShortRem(int a, int b) { return simpleIntArith.intRem(a, b); }
    public static int unsignedShortMod(int a, int b) { return simpleIntArith.intMod(a, b); }
    public static int unsignedShortGcd(int a, int b) { return SmallIntegers.gcd(a, b, MIN, MAX); }
    public static int unsignedShortLcm(int a, int b) { return SmallIntegers.lcm(a, b, MIN, MAX); }
    public static int unsignedShortOverflowingChoose(int n, int k) { return SmallIntegers.choose(n, k, MIN, MAX); }
    public static int unsignedShortPower(int a, int b) { return SmallIntegers.power(a, b, MIN, MAX); }
    public static int unsignedShortShift(int a, int b) { return SmallIntegers.shift(a, b, MIN, MAX); }

    /* Arithmetic that keeps the low bits. */
    public static int unsignedShortWrappingAdd(int a, int b) { return SmallIntegers.wrap((long) a + b, MIN, MAX); }
    public static int unsignedShortWrappingSub(int a, int b) { return SmallIntegers.wrap((long) a - b, MIN, MAX); }
    public static int unsignedShortWrappingMul(int a, int b) { return SmallIntegers.wrap((long) a * b, MIN, MAX); }
    public static int unsignedShortWrappingNeg(int a) { return SmallIntegers.wrap(-(long) a, MIN, MAX); }

    /* Arithmetic that stops at a bound. */
    public static int unsignedShortSaturatingAdd(int a, int b) { return SmallIntegers.saturate((long) a + b, MIN, MAX); }
    public static int unsignedShortSaturatingSub(int a, int b) { return SmallIntegers.saturate((long) a - b, MIN, MAX); }
    public static int unsignedShortSaturatingMul(int a, int b) { return SmallIntegers.saturate((long) a * b, MIN, MAX); }
    public static int unsignedShortSaturatingNeg(int a) { return SmallIntegers.saturate(-(long) a, MIN, MAX); }

    /* The bits: BITNOT within the width, and the shifts by a ZZ32 count. */
    public static int unsignedShortBitNot(int a) { return SmallIntegers.wrap(~a, MIN, MAX); }
    public static int unsignedShortBitLeftShift(int a, int b) { return SmallIntegers.leftShift(a, b, MIN, MAX, BITS); }
    public static int unsignedShortBitRightShift(int a, int b) { return SmallIntegers.rightShift(a, b, MIN, MAX, BITS); }
}
