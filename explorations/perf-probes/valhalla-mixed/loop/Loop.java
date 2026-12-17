// Loop: what a loop over one field of a JDK 28 EA flat value-class array costs, against the same loop over a
// plain Java array of that field (the representation design's one array per kind, documents 2 and 3 of
// explorations/representation-design/). N = 2^20 elements; each sample is 10 passes of the sum, printed as
//   <label> sweep <i>: <us> us        (the sample format of explorations/perf-probes/bench-stats.py)
// and every pass's sum is checked against the expected value.
// Element (re: double, im: double, n: int, f: boolean), the overview's mixed example:
//   naN    LDDIZ null-restricted non-atomic flat array (32-byte elements): sum of .n
//   kN     int[N] (the design's int array of the element's one int slot): sum
//   refN   VDDIZ plain array (references to 32-byte buffers): sum of .n
//   naRe   LDDIZ flat array: sum of .re
//   kRe    double[2N] (the design's double array, width 2): sum of d[2i]
//   pRe    double[N] (planar): sum
// Sub-word elements:
//   pB     VB(byte) plain array (nullable atomic flat, 2-byte elements): sum of .b
//   nrB    VB null-restricted flat array (1-byte elements): sum of .b
//   kB     byte[N]: sum
//   pS     VISB(int, short, byte) plain array (nullable atomic flat, 8-byte elements): sum of .s
//   kS     short[N] (the design's short array, one slot of VISB): sum
// Usage: java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED Loop <label> <samples>
import jdk.internal.value.ValueClass;
import jdk.internal.vm.annotation.LooselyConsistentValue;

public class Loop {
    @LooselyConsistentValue value record LDDIZ(double re, double im, int n, boolean f) {}
    value record VDDIZ(double re, double im, int n, boolean f) {}
    value record VB(byte b) {}
    value record VISB(int i, short s, byte b) {}

    static final int N = 1 << 20, PASSES = 10;
    static double re(int i) { return i * 0.5; }
    static int n(int i) { return i & 1023; }
    static byte b(int i) { return (byte) i; }
    static short s(int i) { return (short) (i * 7); }

    static long sumN(LDDIZ[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i].n(); return t; }
    static long sumN(int[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i]; return t; }
    static long sumN(VDDIZ[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i].n(); return t; }
    static double sumRe(LDDIZ[] a) { double t = 0; for (int i = 0; i < a.length; i++) t += a[i].re(); return t; }
    static double sumRe2(double[] d) { double t = 0; for (int i = 0; i < d.length; i += 2) t += d[i]; return t; }
    static double sumRe1(double[] d) { double t = 0; for (int i = 0; i < d.length; i++) t += d[i]; return t; }
    static long sumB(VB[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i].b(); return t; }
    static long sumB(byte[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i]; return t; }
    static long sumS(VISB[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i].s(); return t; }
    static long sumS(short[] a) { long t = 0; for (int i = 0; i < a.length; i++) t += a[i]; return t; }

    public static void main(String[] args) {
        String label = args[0];
        int samples = Integer.parseInt(args[1]);
        long expN = 0, expB = 0, expS = 0; double expRe = 0;
        for (int i = 0; i < N; i++) { expN += n(i); expB += b(i); expS += s(i); expRe += re(i); }
        Object store; String info;
        switch (label) {
            case "naN", "naRe" -> {
                LDDIZ[] a = (LDDIZ[]) ValueClass.newNullRestrictedNonAtomicArray(LDDIZ.class, N, new LDDIZ(0, 0, 0, false));
                for (int i = 0; i < N; i++) a[i] = new LDDIZ(re(i), -i, n(i), (i & 1) == 0);
                store = a; info = "flat=" + ValueClass.isFlatArray(a);
            }
            case "refN" -> {
                VDDIZ[] a = new VDDIZ[N];
                for (int i = 0; i < N; i++) a[i] = new VDDIZ(re(i), -i, n(i), (i & 1) == 0);
                store = a; info = "flat=" + ValueClass.isFlatArray(a);
            }
            case "kN" -> { int[] a = new int[N]; for (int i = 0; i < N; i++) a[i] = n(i); store = a; info = "int[]"; }
            case "kRe" -> { double[] d = new double[2 * N]; for (int i = 0; i < N; i++) { d[2 * i] = re(i); d[2 * i + 1] = -i; } store = d; info = "double[2N]"; }
            case "pRe" -> { double[] d = new double[N]; for (int i = 0; i < N; i++) d[i] = re(i); store = d; info = "double[N]"; }
            case "pB" -> { VB[] a = new VB[N]; for (int i = 0; i < N; i++) a[i] = new VB(b(i)); store = a; info = "flat=" + ValueClass.isFlatArray(a); }
            case "nrB" -> {
                VB[] a = (VB[]) ValueClass.newNullRestrictedAtomicArray(VB.class, N, new VB((byte) 0));
                for (int i = 0; i < N; i++) a[i] = new VB(b(i));
                store = a; info = "flat=" + ValueClass.isFlatArray(a);
            }
            case "kB" -> { byte[] a = new byte[N]; for (int i = 0; i < N; i++) a[i] = b(i); store = a; info = "byte[]"; }
            case "pS" -> { VISB[] a = new VISB[N]; for (int i = 0; i < N; i++) a[i] = new VISB(i, s(i), b(i)); store = a; info = "flat=" + ValueClass.isFlatArray(a); }
            case "kS" -> { short[] a = new short[N]; for (int i = 0; i < N; i++) a[i] = s(i); store = a; info = "short[]"; }
            default -> throw new IllegalArgumentException(label);
        }
        System.out.println(label + ": " + info);
        for (int k = 0; k < samples; k++) {
            long t0 = System.nanoTime();
            for (int p = 0; p < PASSES; p++) {
                boolean ok = switch (label) {
                    case "naN" -> sumN((LDDIZ[]) store) == expN;
                    case "kN" -> sumN((int[]) store) == expN;
                    case "refN" -> sumN((VDDIZ[]) store) == expN;
                    case "naRe" -> sumRe((LDDIZ[]) store) == expRe;
                    case "kRe" -> sumRe2((double[]) store) == expRe;
                    case "pRe" -> sumRe1((double[]) store) == expRe;
                    case "pB", "nrB" -> sumB((VB[]) store) == expB;
                    case "kB" -> sumB((byte[]) store) == expB;
                    case "pS" -> sumS((VISB[]) store) == expS;
                    case "kS" -> sumS((short[]) store) == expS;
                    default -> false;
                };
                if (!ok) throw new AssertionError(label + " sum");
            }
            long t1 = System.nanoTime();
            System.out.println(label + " sweep " + k + ": " + (t1 - t0) / 1000 + " us at " + t1);
        }
        System.out.println("PASS " + label);
    }
}
