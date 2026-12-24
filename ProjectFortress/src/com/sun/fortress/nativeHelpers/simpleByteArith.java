package com.sun.fortress.nativeHelpers;

import java.math.BigInteger;

/**
 * The helpers of ZZ8, which the library binds by builtinPrimitive.  A ZZ8 is an int within
 * its range, -128 to 127, sign-extended; SmallIntegers computes each operation, and simpleIntArith REM and MOD.
 */
public final class simpleByteArith {
    private simpleByteArith() {}

    private static final int MIN = -128, MAX = 127, BITS = 8;

    /* The transfer helpers, which the compiler reads at ZZ8 (NativeTypes); each returns its argument. */
    public static int makeZZ8FromZZ32WithSpecialCompilerHackForZZ8ResultType(int x) { return x; }
    public static int makeZZ32FromZZ8WithSpecialCompilerHackForZZ8ArgumentType(int x) { return x; }

    /* The checked conversions into ZZ8: of a ZZ32, ZZ8, ZZ16, NN8 or NN16, an NN32, a ZZ64, an NN64 and a ZZ; and the bits of the NN8 of its width. */
    public static int byteFromInt(int x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int byteFromUnsignedInt(int x) { return SmallIntegers.fromUnsignedInt(x, MIN, MAX); }
    public static int byteFromLong(long x) { return SmallIntegers.fit(x, MIN, MAX); }
    public static int byteFromUnsignedLong(long x) { return SmallIntegers.fromUnsignedLong(x, MIN, MAX); }
    public static int byteFromBigInteger(BigInteger x) { return SmallIntegers.fromBigInteger(x, MIN, MAX); }
    public static int byteFromBits(int x) { return SmallIntegers.wrap(x, MIN, MAX); }

    /* The conversions out of ZZ8: into ZZ32, NN32, ZZ64, NN64, ZZ and RR64, and its text. */
    public static int byteToInt(int x) { return x; }
    public static int byteToNaturalInt(int x) { return SmallIntegers.natural(x); }
    public static long byteToLong(int x) { return x; }
    public static long byteToNaturalLong(int x) { return SmallIntegers.natural(x); }
    public static BigInteger byteToBigInteger(int x) { return BigInteger.valueOf(x); }
    public static double byteToDouble(int x) { return x; }
    public static String byteToString(int x) { return Integer.toString(x); }

    /* Arithmetic that raises IntegerOverflow past the range. */
    public static int byteOverflowingAdd(int a, int b) { return SmallIntegers.fit((long) a + b, MIN, MAX); }
    public static int byteOverflowingSub(int a, int b) { return SmallIntegers.fit((long) a - b, MIN, MAX); }
    public static int byteOverflowingMul(int a, int b) { return SmallIntegers.fit((long) a * b, MIN, MAX); }
    public static int byteOverflowingNeg(int a) { return SmallIntegers.fit(-(long) a, MIN, MAX); }
    public static int byteOverflowingAbs(int a) { return SmallIntegers.fit(Math.abs((long) a), MIN, MAX); }
    public static int byteOverflowingDiv(int a, int b) { return SmallIntegers.div(a, b, MIN, MAX); }
    public static int byteRem(int a, int b) { return simpleIntArith.intRem(a, b); }
    public static int byteMod(int a, int b) { return simpleIntArith.intMod(a, b); }
    public static int byteGcd(int a, int b) { return SmallIntegers.gcd(a, b, MIN, MAX); }
    public static int byteLcm(int a, int b) { return SmallIntegers.lcm(a, b, MIN, MAX); }
    public static int byteOverflowingChoose(int n, int k) { return SmallIntegers.choose(n, k, MIN, MAX); }
    public static int bytePower(int a, int b) { return SmallIntegers.power(a, b, MIN, MAX); }
    public static int byteShift(int a, int b) { return SmallIntegers.shift(a, b, MIN, MAX); }

    /* Arithmetic that keeps the low bits. */
    public static int byteWrappingAdd(int a, int b) { return SmallIntegers.wrap((long) a + b, MIN, MAX); }
    public static int byteWrappingSub(int a, int b) { return SmallIntegers.wrap((long) a - b, MIN, MAX); }
    public static int byteWrappingMul(int a, int b) { return SmallIntegers.wrap((long) a * b, MIN, MAX); }
    public static int byteWrappingNeg(int a) { return SmallIntegers.wrap(-(long) a, MIN, MAX); }

    /* Arithmetic that stops at a bound. */
    public static int byteSaturatingAdd(int a, int b) { return SmallIntegers.saturate((long) a + b, MIN, MAX); }
    public static int byteSaturatingSub(int a, int b) { return SmallIntegers.saturate((long) a - b, MIN, MAX); }
    public static int byteSaturatingMul(int a, int b) { return SmallIntegers.saturate((long) a * b, MIN, MAX); }
    public static int byteSaturatingNeg(int a) { return SmallIntegers.saturate(-(long) a, MIN, MAX); }

    /* The bits: BITNOT within the width, and the shifts by a ZZ32 count. */
    public static int byteBitNot(int a) { return SmallIntegers.wrap(~a, MIN, MAX); }
    public static int byteBitLeftShift(int a, int b) { return SmallIntegers.leftShift(a, b, MIN, MAX, BITS); }
    public static int byteBitRightShift(int a, int b) { return SmallIntegers.rightShift(a, b, MIN, MAX, BITS); }
}
