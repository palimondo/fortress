package com.sun.fortress.nativeHelpers;

/* A helper class with a public method over a class of another Java package that maps to no Fortress type. */
public class otherPackageHelperOps {

    public static int twice(int x) {
        return 2 * x;
    }

    public static boolean isNamed(Class<?> c) {
        return c.getName() != null;
    }
}
