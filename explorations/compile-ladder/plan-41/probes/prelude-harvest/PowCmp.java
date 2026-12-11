public class PowCmp {
    // The prelude's RR64 ^ ZZ32 body (CompilerBuiltin.fss), transcribed: repeated squaring.
    static double sq(double x, int n) {
        if (n > 2) { int mid = n / 2; if (mid + mid == n) return sq(x * x, mid); else return x * sq(x * x, mid); }
        else if (n == 2) return x * x;
        else if (n == 1) return x;
        else if (n == 0) return 1.0;
        else return 1.0 / sq(x, -n);
    }
    public static void main(String[] a) {
        double[] bases = {0.85, 0.99};
        int diff = 0, total = 0;
        for (double b : bases) for (int t = 1; t <= 1000; t++) {
            double p = Math.pow(b, t), s = sq(b, t);
            total++;
            if (p != s) diff++;
            if (t <= 6) System.out.println(b + "^" + t + "  pow=" + p + "  squaring=" + s + (p == s ? "" : "  DIFFER"));
        }
        System.out.println("t=1..1000, bases 0.85 and 0.99: " + diff + " of " + total + " differ");
    }
}
