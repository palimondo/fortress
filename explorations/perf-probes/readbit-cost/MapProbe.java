// Section 5's second half: a loop that C2 can vectorise (an elementwise map,
// c[i] = a[i] * 0.5 + 1.0, no reduction), plain and behind the written-bit
// test, so that the report can say whether the test stops vectorisation.
// Output lines: PASS <variant> <round> <ns per element>.
public final class MapProbe {
    static final int N = 1 << Integer.getInteger("logN", 20); // -DlogN=12: 32 KB, cache-resident
    static double[] a = new double[N], c = new double[N];
    static long[] bits = new long[N >>> 6];
    static boolean[] written = new boolean[N];
    static final class Unwritten extends RuntimeException { Unwritten(int i) { super("unwritten " + i); } }

    static void mapPlain(int s) {
        double[] a = MapProbe.a, c = MapProbe.c;
        for (int r = 0; r < s; r++) for (int i = 0; i < N; i++) c[i] = a[i] * 0.5 + 1.0;
    }
    static void mapBitset(int s) {
        double[] a = MapProbe.a, c = MapProbe.c; long[] b = bits;
        for (int r = 0; r < s; r++) for (int i = 0; i < N; i++) {
            if ((b[i >>> 6] & (1L << i)) == 0) throw new Unwritten(i);
            c[i] = a[i] * 0.5 + 1.0;
        }
    }
    static void mapBool(int s) {
        double[] a = MapProbe.a, c = MapProbe.c; boolean[] w = written;
        for (int r = 0; r < s; r++) for (int i = 0; i < N; i++) {
            if (!w[i]) throw new Unwritten(i);
            c[i] = a[i] * 0.5 + 1.0;
        }
    }
    static void check(String v) {
        double s = 0; for (int i = 0; i < N; i++) s += c[i];
        double want = 0.5 * (N / 1024) * (1023.0 * 1024.0 / 2.0) + N;
        if (s != want) throw new AssertionError(v + " checksum " + s + " != " + want);
        java.util.Arrays.fill(c, 0.0);
    }
    public static void main(String[] args) {
        int rounds = Integer.parseInt(args[0]), sweeps = Integer.parseInt(args[1]);
        for (int i = 0; i < N; i++) a[i] = i & 1023;
        java.util.Arrays.fill(bits, -1L); java.util.Arrays.fill(written, true);
        for (int r = 0; r < rounds; r++) {
            long t = System.nanoTime(); mapPlain(sweeps); rep("map-plain", r, t, sweeps); check("map-plain");
            t = System.nanoTime(); mapBitset(sweeps); rep("map-bitset", r, t, sweeps); check("map-bitset");
            t = System.nanoTime(); mapBool(sweeps); rep("map-bool", r, t, sweeps); check("map-bool");
        }
        System.out.println("DONE all checksums asserted");
    }
    static void rep(String v, int r, long t0, int s) {
        System.out.printf("PASS %s %d %.4f%n", v, r, (double) (System.nanoTime() - t0) / ((double) s * N));
    }
}
