package com.sun.fortress.nativeHelpers;

import java.math.BigInteger;

/**
 * The helpers of NN8, which the library binds by builtinPrimitive.  A NN8 is an int within
 * its range, 0 to 255, zero-extended; SmallIntegers computes each operation, and simpleIntArith REM and MOD.
 */
public final class simpleUnsignedByteArith {
    private simpleUnsignedByteArith() {}

    private static final int MIN = 0, MAX = 255, BITS = 8;

    /* The transfer helpers, which the compiler reads at NN8 (NativeTypes); each returns its argument. */
    public static int makeNN8FromZZ32WithSpecialCompilerHackForNN8ResultType(int x) { return x; }
    public static int makeZZ32FromNN8WithSpecialCompilerHackForNN8ArgumentType(int x) { return x; }

    /* The checked conversions into NN8: of a ZZ32, ZZ8, ZZ16, NN8 or NN16, an NN32, a ZZ64, an NN64 and a ZZ; and the bits of the ZZ8 of its width. */
    public static int unsignedByteFromInt(int x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int unsignedByteFromUnsignedInt(int x) { return SmallIntegers.fromUnsignedInt(x, MIN, MAX); }
    public static int unsignedByteFromLong(long x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int unsignedByteFromUnsignedLong(long x) { return SmallIntegers.fromUnsignedLong(x, MIN, MAX); }
    public static int unsignedByteFromBigInteger(BigInteger x) { return SmallIntegers.fromBigInteger(x, MIN, MAX); }
    public static int unsignedByteFromBits(int x) { return SmallIntegers.wrap(x, MIN, MAX); }

    /* The conversions out of NN8: into ZZ32, NN32, ZZ64, NN64, ZZ and RR64, and its text. */
    public static int unsignedByteToInt(int x) { return x; }
    public static int unsignedByteToNaturalInt(int x) { return x; }
    public static long unsignedByteToLong(int x) { return x; }
    public static long unsignedByteToNaturalLong(int x) { return x; }
    public static BigInteger unsignedByteToBigInteger(int x) { return BigInteger.valueOf(x); }
    public static double unsignedByteToDouble(int x) { return x; }
    public static String unsignedByteToString(int x) { return Integer.toString(x); }

    /* Arithmetic that raises IntegerOverflow past the range. */
    public static int unsignedByteOverflowingAdd(int a, int b) { return SmallIntegers.fit((long) a + b, MIN, MAX); }
    public static int unsignedByteOverflowingSub(int a, int b) { return SmallIntegers.fit((long) a - b, MIN, MAX); }
    public static int unsignedByteOverflowingMul(int a, int b) { return SmallIntegers.fit((long) a * b, MIN, MAX); }
    public static int unsignedByteOverflowingNeg(int a) { return SmallIntegers.fit(-(long) a, MIN, MAX); }
    public static int unsignedByteOverflowingDiv(int a, int b) { return SmallIntegers.div(a, b, MIN, MAX); }
    public static int unsignedByteRem(int a, int b) { return simpleIntArith.intRem(a, b); }
    public static int unsignedByteMod(int a, int b) { return simpleIntArith.intMod(a, b); }
    public static int unsignedByteGcd(int a, int b) { return SmallIntegers.gcd(a, b, MIN, MAX); }
    public static int unsignedByteLcm(int a, int b) { return SmallIntegers.lcm(a, b, MIN, MAX); }
    public static int unsignedByteOverflowingChoose(int n, int k) { return SmallIntegers.choose(n, k, MIN, MAX); }
    public static int unsignedBytePower(int a, int b) { return SmallIntegers.power(a, b, MIN, MAX); }
    public static int unsignedByteShift(int a, int b) { return SmallIntegers.shift(a, b, MIN, MAX); }

    /* Arithmetic that keeps the low bits. */
    public static int unsignedByteWrappingAdd(int a, int b) { return SmallIntegers.wrap((long) a + b, MIN, MAX); }
    public static int unsignedByteWrappingSub(int a, int b) { return SmallIntegers.wrap((long) a - b, MIN, MAX); }
    public static int unsignedByteWrappingMul(int a, int b) { return SmallIntegers.wrap((long) a * b, MIN, MAX); }
    public static int unsignedByteWrappingNeg(int a) { return SmallIntegers.wrap(-(long) a, MIN, MAX); }

    /* Arithmetic that stops at a bound. */
    public static int unsignedByteSaturatingAdd(int a, int b) { return SmallIntegers.saturate((long) a + b, MIN, MAX); }
    public static int unsignedByteSaturatingSub(int a, int b) { return SmallIntegers.saturate((long) a - b, MIN, MAX); }
    public static int unsignedByteSaturatingMul(int a, int b) { return SmallIntegers.saturate((long) a * b, MIN, MAX); }
    public static int unsignedByteSaturatingNeg(int a) { return SmallIntegers.saturate(-(long) a, MIN, MAX); }

    /* The bits: BITNOT within the width, and the shifts by a ZZ32 count. */
    public static int unsignedByteBitNot(int a) { return SmallIntegers.wrap(~a, MIN, MAX); }
    public static int unsignedByteBitLeftShift(int a, int b) { return SmallIntegers.leftShift(a, b, MIN, MAX, BITS); }
    public static int unsignedByteBitRightShift(int a, int b) { return SmallIntegers.rightShift(a, b, MIN, MAX, BITS); }
}
