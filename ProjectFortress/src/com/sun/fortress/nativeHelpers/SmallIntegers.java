package com.sun.fortress.nativeHelpers;

import java.math.BigInteger;

import com.sun.fortress.compiler.runtimeValues.FException;
import com.sun.fortress.compiler.runtimeValues.Utility;

/**
 * The arithmetic of the 8- and 16-bit integer types ZZ8, ZZ16, NN8 and NN16, which their
 * helper classes simpleByteArith, simpleShortArith, simpleUnsignedByteArith and
 * simpleUnsignedShortArith bind with their own ranges.  A value of each type is a JVM int
 * within the type's range lo to hi, sign-extended for ZZ8 and ZZ16 and zero-extended for NN8
 * and NN16, so that the int's own order and equality are the type's.  Each operation takes
 * such ints and answers one: it raises IntegerOverflow where its exact result leaves the
 * range, or keeps the result's low bits in the range (wrap), or stops at a bound (saturate).
 * No binding names this class, so the native-wrapper generator wraps none of its methods.
 */
final class SmallIntegers {
    private SmallIntegers() {}

    static FException overflow() {
        return Utility.makeFortressException("IntegerOverflow");
    }

    static FException divisionByZero() {
        return Utility.makeFortressException("DivisionByZero");
    }

    /** r, where it lies in lo to hi; else IntegerOverflow. */
    static int fit(long r, int lo, int hi) {
        if (r < lo || r > hi) throw overflow();
        return (int) r;
    }

    /** The low bits of r in a type of range lo to hi, whose width is a power of two. */
    static int wrap(long r, int lo, int hi) {
        return (int) (Math.floorMod(r - lo, (long) hi - lo + 1) + lo);
    }

    /** r, or the bound of lo to hi past which it lies. */
    static int saturate(long r, int lo, int hi) {
        return (int) Math.max(lo, Math.min(hi, r));
    }

    /** The truncating division, as DIV. */
    static int div(int a, int b, int lo, int hi) {
        if (b == 0) throw divisionByZero();
        return fit((long) a / b, lo, hi);
    }

    /** REM, the remainder of the truncating division. */
    static int rem(int a, int b) {
        if (b == 0) throw divisionByZero();
        return a % b;
    }

    /** MOD, the remainder of the floor division, which has the sign of the divisor. */
    static int mod(int a, int b) {
        if (b == 0) throw divisionByZero();
        return Math.floorMod(a, b);
    }

    private static long gcd(long u, long v) {
        while (v != 0) {
            long t = u % v;
            u = v;
            v = t;
        }
        return u;
    }

    static int gcd(int a, int b, int lo, int hi) {
        return fit(gcd(Math.abs((long) a), Math.abs((long) b)), lo, hi);
    }

    static int lcm(int a, int b, int lo, int hi) {
        if (a == 0 || b == 0) return 0;
        long u = Math.abs((long) a), v = Math.abs((long) b);
        return fit(u / gcd(u, v) * v, lo, hi);
    }

    static int choose(int n, int k, int lo, int hi) {
        return fit(simpleIntArith.intOverflowingChoose(n, k), lo, hi);
    }

    /** a shifted left by b bits, the bits beyond the type's width dropped; a negative count shifts right. */
    static int leftShift(int a, int b, int lo, int hi, int bits) {
        if (b < 0) return b <= -bits ? (a < 0 ? -1 : 0) : a >> -b;
        return b >= bits ? 0 : wrap((long) a << b, lo, hi);
    }

    /** a shifted right by b bits, keeping the sign of a signed type; a negative count shifts left. */
    static int rightShift(int a, int b, int lo, int hi, int bits) {
        if (b < 0) return b <= -bits ? 0 : wrap((long) a << -b, lo, hi);
        return b >= bits ? (a < 0 ? -1 : 0) : a >> b;
    }

    /** a^b: at a negative exponent the bases 1 and -1 give their power, 0 raises DivisionByZero and any other base IntegerOverflow. */
    static int power(int a, int b, int lo, int hi) {
        if (b < 0) {
            if (a == 1) return 1;
            if (a == -1) return ((b & 1) == 0) ? 1 : -1;
            if (a == 0) throw divisionByZero();
            throw overflow();
        }
        return fit(simpleLongArith.longPower(a, b), lo, hi);
    }

    /** The value of the NN32 x, carried in an int, where it lies in lo to hi. */
    static int fromUnsignedInt(int x, int lo, int hi) {
        return fit(Integer.toUnsignedLong(x), lo, hi);
    }

    /** The value of the NN64 x, carried in a long, where it lies in lo to hi. */
    static int fromUnsignedLong(long x, int lo, int hi) {
        if (x < 0) throw overflow();
        return fit(x, lo, hi);
    }

    static int fromBigInteger(BigInteger x, int lo, int hi) {
        if (x.bitLength() > 63) throw overflow();
        return fit(x.longValue(), lo, hi);
    }

    /** x, where it is not negative; else IntegerOverflow: a signed value read as a natural one. */
    static int natural(int x) {
        if (x < 0) throw overflow();
        return x;
    }
}
