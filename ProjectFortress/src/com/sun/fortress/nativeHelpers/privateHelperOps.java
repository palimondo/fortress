package com.sun.fortress.nativeHelpers;

/* A helper class whose private method has a type that maps to no Fortress type. */
public class privateHelperOps {

    public static int twice(int x) {
        return isNamed(Integer.class) ? 2 * x : x;
    }

    private static boolean isNamed(Class<?> c) {
        return c.getName() != null;
    }
}
