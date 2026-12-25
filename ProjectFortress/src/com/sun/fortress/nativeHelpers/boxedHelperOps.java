package com.sun.fortress.nativeHelpers;

/* A helper class whose public methods take and give the classes of java.lang that box a primitive type. */
public class boxedHelperOps {

    public static Integer twiceInt(Integer x) {
        return 2 * x;
    }

    public static Long twiceLong(Long x) {
        return 2 * x;
    }

    public static Float twiceFloat(Float x) {
        return 2 * x;
    }

    public static Double twiceDouble(Double x) {
        return 2 * x;
    }

    public static Boolean isPositive(Integer x, Boolean orZero) {
        return x > 0 || orZero && x == 0;
    }
}
