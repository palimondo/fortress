// What a written-bit per array element costs at every read and every
// initialising write, in a Java model of the unboxed store: a double[] read
// plain, read behind a long[] bitset test, and read behind a boolean[] test,
// in three access patterns; and the initialising writes with and without the
// bit. One thread. Each variant asserts its checksum. Output lines:
//   PASS <variant> <round> <ns per element>
// so that a run's passes can be pooled by analyze.py.
public final class ReadBit {
    static final int LOG_N = Integer.getInteger("logN", 20); // -DlogN=12: 32 KB, cache-resident
    static final int N = 1 << LOG_N;
    static final int MASK = N - 1;
    static final int STRIDE = 17; // odd, so i*STRIDE mod N is a permutation; 136 bytes, a new cache line each read

    static double[] a = new double[N];
    static long[] bits = new long[N >>> 6];
    static boolean[] written = new boolean[N];
    static int[] idxStride = new int[N];
    static int[] idxRandom = new int[N];

    static final class Unwritten extends RuntimeException {
        Unwritten(int i) { super("read of unwritten element " + i); }
    }

    // ---- reads, sequential ----
    static double seqPlain(int sweeps) {
        double[] a = ReadBit.a; double s = 0;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) s += a[i];
        return s;
    }
    static double seqBitset(int sweeps) {
        double[] a = ReadBit.a; long[] b = ReadBit.bits; double s = 0;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) {
                if ((b[i >>> 6] & (1L << i)) == 0) throw new Unwritten(i);
                s += a[i];
            }
        return s;
    }
    static double seqBool(int sweeps) {
        double[] a = ReadBit.a; boolean[] w = ReadBit.written; double s = 0;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) {
                if (!w[i]) throw new Unwritten(i);
                s += a[i];
            }
        return s;
    }

    // ---- reads, gathered through an index array (strided or random) ----
    static double gatherPlain(int[] idx, int sweeps) {
        double[] a = ReadBit.a; double s = 0;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) s += a[idx[i]];
        return s;
    }
    static double gatherBitset(int[] idx, int sweeps) {
        double[] a = ReadBit.a; long[] b = ReadBit.bits; double s = 0;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) {
                int j = idx[i];
                if ((b[j >>> 6] & (1L << j)) == 0) throw new Unwritten(j);
                s += a[j];
            }
        return s;
    }
    static double gatherBool(int[] idx, int sweeps) {
        double[] a = ReadBit.a; boolean[] w = ReadBit.written; double s = 0;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) {
                int j = idx[i];
                if (!w[j]) throw new Unwritten(j);
                s += a[j];
            }
        return s;
    }

    // ---- initialising writes, sequential ----
    static void writePlain(int sweeps) {
        double[] a = ReadBit.a;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) a[i] = (double) ((i + r) & 1023);
    }
    static void writeBitset(int sweeps) {   // set one bit per element
        double[] a = ReadBit.a; long[] b = ReadBit.bits;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) {
                a[i] = (double) ((i + r) & 1023);
                b[i >>> 6] |= 1L << i;
            }
    }
    static void writeBitsetWord(int sweeps) { // a bulk fill sets whole words
        double[] a = ReadBit.a; long[] b = ReadBit.bits;
        for (int r = 0; r < sweeps; r++) {
            for (int i = 0; i < N; i++) a[i] = (double) ((i + r) & 1023);
            for (int w = 0; w < (N >>> 6); w++) b[w] = -1L;
        }
    }
    static void writeBool(int sweeps) {
        double[] a = ReadBit.a; boolean[] w = ReadBit.written;
        for (int r = 0; r < sweeps; r++)
            for (int i = 0; i < N; i++) {
                a[i] = (double) ((i + r) & 1023);
                w[i] = true;
            }
    }

    // The writes leave a[i] = (i + sweeps-1) & 1023; restore the canonical
    // contents (i & 1023) and check the written-bits outside the timing.
    static void checkAfterWrite(String v, int sweeps, boolean bitsCleared) {
        int last = sweeps - 1;
        if (v.startsWith("write")) for (int i = 0; i < N; i += 4097)
            if (a[i] != (double) ((i + last) & 1023)) throw new AssertionError(v + " value at " + i);
        if (bitsCleared) {
            if (v.startsWith("write-bitset")) for (long w : bits) if (w != -1L) throw new AssertionError(v + " bits");
            if (v.equals("write-bool")) for (boolean w : written) if (!w) throw new AssertionError(v + " bools");
        }
        for (int i = 0; i < N; i++) a[i] = (double) (i & 1023);
        java.util.Arrays.fill(bits, -1L);
        java.util.Arrays.fill(written, true);
    }

    static final double SWEEP_SUM = (N / 1024) * (1023.0 * 1024.0 / 2.0); // sum of (i & 1023)

    static void check(String v, double got, int sweeps) {
        double want = SWEEP_SUM * sweeps;
        if (got != want) throw new AssertionError(v + ": checksum " + got + " != " + want);
    }

    public static void main(String[] args) {
        int rounds = args.length > 0 ? Integer.parseInt(args[0]) : 40;
        long targetNs = (args.length > 1 ? Long.parseLong(args[1]) : 100) * 1_000_000L;

        for (int i = 0; i < N; i++) { idxStride[i] = (int) (((long) i * STRIDE) & MASK); idxRandom[i] = i; }
        java.util.Random rnd = new java.util.Random(12345);
        for (int i = N - 1; i > 0; i--) { int k = rnd.nextInt(i + 1); int t = idxRandom[i]; idxRandom[i] = idxRandom[k]; idxRandom[k] = t; }
        checkAfterWrite("init", 1, false); // fills a, bits, written

        // Sweeps per pass: calibrate each pattern on its plain variant, then
        // give every variant of the pattern the same count.
        int sSeq = calib(() -> seqPlain(1), targetNs);
        int sStr = calib(() -> gatherPlain(idxStride, 1), targetNs);
        int sRnd = calib(() -> gatherPlain(idxRandom, 1), targetNs);
        int sWr = calib(() -> { writePlain(1); return 0; }, targetNs);
        checkAfterWrite("calib", 1, false);
        System.out.println("SWEEPS seq " + sSeq + " stride " + sStr + " random " + sRnd + " write " + sWr);

        for (int r = 0; r < rounds; r++) {
            int s;
            s = sSeq; long t;
            t = System.nanoTime(); double x = seqPlain(s); rep("seq-plain", r, t, s); check("seq-plain", x, s);
            t = System.nanoTime(); x = seqBitset(s); rep("seq-bitset", r, t, s); check("seq-bitset", x, s);
            t = System.nanoTime(); x = seqBool(s); rep("seq-bool", r, t, s); check("seq-bool", x, s);
            s = sStr;
            t = System.nanoTime(); x = gatherPlain(idxStride, s); rep("stride-plain", r, t, s); check("stride-plain", x, s);
            t = System.nanoTime(); x = gatherBitset(idxStride, s); rep("stride-bitset", r, t, s); check("stride-bitset", x, s);
            t = System.nanoTime(); x = gatherBool(idxStride, s); rep("stride-bool", r, t, s); check("stride-bool", x, s);
            s = sRnd;
            t = System.nanoTime(); x = gatherPlain(idxRandom, s); rep("random-plain", r, t, s); check("random-plain", x, s);
            t = System.nanoTime(); x = gatherBitset(idxRandom, s); rep("random-bitset", r, t, s); check("random-bitset", x, s);
            t = System.nanoTime(); x = gatherBool(idxRandom, s); rep("random-bool", r, t, s); check("random-bool", x, s);
            s = sWr;
            t = System.nanoTime(); writePlain(s); rep("write-plain", r, t, s); checkAfterWrite("write-plain", s, false);
            java.util.Arrays.fill(bits, 0L);
            t = System.nanoTime(); writeBitset(s); rep("write-bitset", r, t, s); checkAfterWrite("write-bitset", s, true);
            java.util.Arrays.fill(bits, 0L);
            t = System.nanoTime(); writeBitsetWord(s); rep("write-bitset-word", r, t, s); checkAfterWrite("write-bitset-word", s, true);
            java.util.Arrays.fill(written, false);
            t = System.nanoTime(); writeBool(s); rep("write-bool", r, t, s); checkAfterWrite("write-bool", s, true);
        }
        System.out.println("DONE all checksums asserted");
    }

    interface Body { double run(); }
    static int calib(Body b, long targetNs) {
        double sink = 0;
        for (int i = 0; i < 30; i++) sink += b.run(); // warm the plain body first
        long t = System.nanoTime(); sink += b.run(); long dt = System.nanoTime() - t;
        if (sink == -1) System.out.println(sink);
        return (int) Math.max(1, Math.min(1_000_000, targetNs / Math.max(1, dt)));
    }
    static void rep(String v, int r, long t0, int sweeps) {
        long dt = System.nanoTime() - t0;
        System.out.printf("PASS %s %d %.4f%n", v, r, (double) dt / ((double) sweeps * N));
    }
}
