package com.sun.fortress.nativeHelpers;

/* A helper class whose public method has a parameter type, the class itself, that maps to no Fortress type. */
public class publicUnmappedHelperOps {

    public static int thrice(int x) {
        return 3 * x;
    }

    public static boolean isOps(publicUnmappedHelperOps o) {
        return o != null;
    }
}
