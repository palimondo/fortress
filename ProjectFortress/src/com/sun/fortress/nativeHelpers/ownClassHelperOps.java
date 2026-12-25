package com.sun.fortress.nativeHelpers;

/* A helper class with a public method over the class itself, a type that maps to no Fortress type. */
public class ownClassHelperOps {

    public static int twice(int x) {
        return 2 * x;
    }

    public static ownClassHelperOps same(ownClassHelperOps x) {
        return x;
    }
}
