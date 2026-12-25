package com.sun.fortress.nativeHelpers;

/* A helper class whose public methods take and give arrays of int and of String. */
public class arrayHelperOps {

    public static int[] squares(int n) {
        int[] all = new int[n];
        for (int i = 0; i < n; i++) all[i] = i * i;
        return all;
    }

    public static int sum(int[] xs) {
        int s = 0;
        for (int x : xs) s += x;
        return s;
    }

    public static String[] names(int n) {
        String[] all = new String[n];
        for (int i = 0; i < n; i++) all[i] = "n" + i;
        return all;
    }

    public static String last(String[] xs) {
        return xs[xs.length - 1];
    }
}
