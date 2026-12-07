package com.sun.fortress.nativeHelpers;

/* A helper class whose public method has a parameter type of java.lang that maps to no Fortress type. */
public class javaLangUnmappedHelperOps {

    public static int thrice(int x) {
        return 3 * x;
    }

    public static boolean namesClass(Class<?> c) {
        return c.getName() != null;
    }
}
