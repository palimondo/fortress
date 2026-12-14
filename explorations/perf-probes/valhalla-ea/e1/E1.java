// E1 of explorations/reviews/valhalla-state-2026-12-14.md, section 8: the stored Mandelbrot kernel of
// explorations/cc64-stress/CC64MandelbrotStoredBench.fss (512 x 256 grid, cap 256, 3,610,246 orbit steps a
// sweep) over five layouts of CC64(re, im), on JDK 28 EA with --enable-preview:
//   a  an ordinary final (identity) class, in an array of references
//   b  a value class, in a plain array (nullable, atomic: expected references)
//   c  a value class marked @LooselyConsistentValue, in ValueClass.newNullRestrictedNonAtomicArray (expected flat)
//   d  one interleaved double[2n] (rung L4b's layout)
//   e  two planar double[n]
// and the scalarization check: the orbit, or one orbit step, kept out of line by -XX:CompileCommand=dontinline,
// with identity and value CC64 (labels xa, xb: orbit out of line; sa, sb: step out of line), storing into
// double[] so that only the calls can allocate.
// Each sweep builds the grid of c into a new store, runs the orbits into a new count array and a new store of
// final z's, asserts the spot cells of the benchmark form and the pinned total, and prints
//   <label> sweep <i>: <us> us at <nanoTime>      (the sample format of explorations/perf-probes/bench-stats.py)
//   <label> alloc <i>: <bytes> bytes              (ThreadMXBean.getCurrentThreadAllocatedBytes around the sweep)
// Usage: java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED E1 <label> <sweeps>
//        java ... E1 layouts      (prints which arrays the JVM made flat)
import jdk.internal.value.ValueClass;
import jdk.internal.vm.annotation.LooselyConsistentValue;
import java.lang.management.ManagementFactory;

public class E1 {
    static final int W = 512, H = 256, N = W * H, MAX = 256, PINNED = 3610246;
    static final double DX = 4.0 / 512.0, DY = 4.0 / 256.0;

    // (a) identity
    static final class CI {
        final double re, im;
        CI(double re, double im) { this.re = re; this.im = im; }
        CI plus(CI o) { return new CI(re + o.re, im + o.im); }
        CI times(CI o) { return new CI((re * o.re) - (im * o.im), (im * o.re) + (re * o.im)); }
        double norm2() { return (re * re) + (im * im); }
    }
    // (b) value class, plain array
    static value class CV {
        final double re, im;
        CV(double re, double im) { this.re = re; this.im = im; }
        CV plus(CV o) { return new CV(re + o.re, im + o.im); }
        CV times(CV o) { return new CV((re * o.re) - (im * o.im), (im * o.re) + (re * o.im)); }
        double norm2() { return (re * re) + (im * im); }
    }
    // (c) value class that consents to non-atomic flat storage
    @LooselyConsistentValue
    static value class CF {
        final double re, im;
        CF(double re, double im) { this.re = re; this.im = im; }
        CF plus(CF o) { return new CF(re + o.re, im + o.im); }
        CF times(CF o) { return new CF((re * o.re) - (im * o.im), (im * o.re) + (re * o.im)); }
        double norm2() { return (re * re) + (im * im); }
    }
    // the RR64 shape, for the layout check only (P-84's double[] store)
    static value record R(double v) {}
    // the tuple (ZZ32, CC64) that the Fortress orbit returns
    static record RI(int n, CI z) {}
    static value record RV(int n, CV z) {}

    static double cre(int k) { return -2.0 + k * DX; }
    static double cim(int r) { return -2.0 + r * DY; }

    static void check(boolean ok, String what) { if (!ok) throw new AssertionError(what); }
    static void checkCells(double c90_300re, double c90_300im, int[] ns, double[] z) {
        // z: re, im of the final z at (160,320), (100,200), (200,100)
        check(c90_300re == 0.34375 && c90_300im == -0.59375, "stored c at (90,300)");
        check(ns[128 * W + 256] == 256, "stored count at (128,256)");
        check(ns[150 * W + 150] == 8, "stored count at (150,150)");
        check(z[0] == 3.28515625 && z[1] == 1.34375, "stored z at (160,320)");
        check(z[2] == -0.3667180339217571 && z[3] == -0.252388887087326, "stored z at (100,200)");
        check(z[4] == -2.8359975814819336 && z[5] == 4.3562164306640625, "stored z at (200,100)");
    }
    static int sum(int[] ns) { int t = 0; for (int x : ns) t += x; return t; }
    static final int I1 = 160 * W + 320, I2 = 100 * W + 200, I3 = 200 * W + 100, IC = 90 * W + 300;

    // ---- the five stored sweeps ----
    static int sweepA() {
        CI[] cs = new CI[N];
        for (int r = 0; r < H; r++) for (int k = 0; k < W; k++) cs[r * W + k] = new CI(cre(k), cim(r));
        int[] ns = new int[N];
        CI[] zs = new CI[N];
        for (int i = 0; i < N; i++) {
            CI c = cs[i];
            CI z = new CI(0.0, 0.0);
            int it = 0; boolean go = true;
            while (go) { z = z.times(z).plus(c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
            ns[i] = it; zs[i] = z;
        }
        checkCells(cs[IC].re, cs[IC].im, ns, new double[] { zs[I1].re, zs[I1].im, zs[I2].re, zs[I2].im, zs[I3].re, zs[I3].im });
        return sum(ns);
    }
    static int sweepB() {
        CV[] cs = new CV[N];
        for (int r = 0; r < H; r++) for (int k = 0; k < W; k++) cs[r * W + k] = new CV(cre(k), cim(r));
        int[] ns = new int[N];
        CV[] zs = new CV[N];
        for (int i = 0; i < N; i++) {
            CV c = cs[i];
            CV z = new CV(0.0, 0.0);
            int it = 0; boolean go = true;
            while (go) { z = z.times(z).plus(c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
            ns[i] = it; zs[i] = z;
        }
        checkCells(cs[IC].re, cs[IC].im, ns, new double[] { zs[I1].re, zs[I1].im, zs[I2].re, zs[I2].im, zs[I3].re, zs[I3].im });
        return sum(ns);
    }
    static final CF ZERO_F = new CF(0.0, 0.0);
    static CF[] newFlat() { return (CF[]) ValueClass.newNullRestrictedNonAtomicArray(CF.class, N, ZERO_F); }
    static int sweepC() {
        CF[] cs = newFlat();
        for (int r = 0; r < H; r++) for (int k = 0; k < W; k++) cs[r * W + k] = new CF(cre(k), cim(r));
        int[] ns = new int[N];
        CF[] zs = newFlat();
        for (int i = 0; i < N; i++) {
            CF c = cs[i];
            CF z = new CF(0.0, 0.0);
            int it = 0; boolean go = true;
            while (go) { z = z.times(z).plus(c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
            ns[i] = it; zs[i] = z;
        }
        checkCells(cs[IC].re, cs[IC].im, ns, new double[] { zs[I1].re, zs[I1].im, zs[I2].re, zs[I2].im, zs[I3].re, zs[I3].im });
        return sum(ns);
    }
    static int sweepD() {
        double[] cs = new double[2 * N];
        for (int r = 0; r < H; r++) for (int k = 0; k < W; k++) { int j = 2 * (r * W + k); cs[j] = cre(k); cs[j + 1] = cim(r); }
        int[] ns = new int[N];
        double[] zs = new double[2 * N];
        for (int i = 0; i < N; i++) {
            double cr = cs[2 * i], ci = cs[2 * i + 1];
            double zr = 0.0, zi = 0.0;
            int it = 0; boolean go = true;
            while (go) {
                double tr = (zr * zr) - (zi * zi), ti = (zi * zr) + (zr * zi);
                zr = tr + cr; zi = ti + ci; it++;
                go = (((zr * zr) + (zi * zi)) <= 4.0) & (it < MAX);
            }
            ns[i] = it; zs[2 * i] = zr; zs[2 * i + 1] = zi;
        }
        checkCells(cs[2 * IC], cs[2 * IC + 1], ns, new double[] { zs[2 * I1], zs[2 * I1 + 1], zs[2 * I2], zs[2 * I2 + 1], zs[2 * I3], zs[2 * I3 + 1] });
        return sum(ns);
    }
    static int sweepE() {
        double[] csr = new double[N], csi = new double[N];
        for (int r = 0; r < H; r++) for (int k = 0; k < W; k++) { csr[r * W + k] = cre(k); csi[r * W + k] = cim(r); }
        int[] ns = new int[N];
        double[] zsr = new double[N], zsi = new double[N];
        for (int i = 0; i < N; i++) {
            double cr = csr[i], ci = csi[i];
            double zr = 0.0, zi = 0.0;
            int it = 0; boolean go = true;
            while (go) {
                double tr = (zr * zr) - (zi * zi), ti = (zi * zr) + (zr * zi);
                zr = tr + cr; zi = ti + ci; it++;
                go = (((zr * zr) + (zi * zi)) <= 4.0) & (it < MAX);
            }
            ns[i] = it; zsr[i] = zr; zsi[i] = zi;
        }
        checkCells(csr[IC], csi[IC], ns, new double[] { zsr[I1], zsi[I1], zsr[I2], zsi[I2], zsr[I3], zsi[I3] });
        return sum(ns);
    }

    // ---- the scalarization check: calls kept out of line, storage in double[] ----
    static RI orbitOutI(CI c) {
        CI z = new CI(0.0, 0.0);
        int it = 0; boolean go = true;
        while (go) { z = z.times(z).plus(c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
        return new RI(it, z);
    }
    static RV orbitOutV(CV c) {
        CV z = new CV(0.0, 0.0);
        int it = 0; boolean go = true;
        while (go) { z = z.times(z).plus(c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
        return new RV(it, z);
    }
    static CI stepI(CI z, CI c) { return z.times(z).plus(c); }
    static CV stepV(CV z, CV c) { return z.times(z).plus(c); }

    // kind: 0 orbit out of line, 1 step out of line; ident: identity or value CC64
    static int sweepX(boolean ident, int kind) {
        double[] cs = new double[2 * N];
        for (int r = 0; r < H; r++) for (int k = 0; k < W; k++) { int j = 2 * (r * W + k); cs[j] = cre(k); cs[j + 1] = cim(r); }
        int[] ns = new int[N];
        double[] zs = new double[2 * N];
        for (int i = 0; i < N; i++) {
            int n; double zr, zi;
            if (ident) {
                CI c = new CI(cs[2 * i], cs[2 * i + 1]);
                if (kind == 0) { RI res = orbitOutI(c); n = res.n(); zr = res.z().re; zi = res.z().im; }
                else {
                    CI z = new CI(0.0, 0.0); int it = 0; boolean go = true;
                    while (go) { z = stepI(z, c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
                    n = it; zr = z.re; zi = z.im;
                }
            } else {
                CV c = new CV(cs[2 * i], cs[2 * i + 1]);
                if (kind == 0) { RV res = orbitOutV(c); n = res.n(); zr = res.z().re; zi = res.z().im; }
                else {
                    CV z = new CV(0.0, 0.0); int it = 0; boolean go = true;
                    while (go) { z = stepV(z, c); it++; go = (z.norm2() <= 4.0) & (it < MAX); }
                    n = it; zr = z.re; zi = z.im;
                }
            }
            ns[i] = n; zs[2 * i] = zr; zs[2 * i + 1] = zi;
        }
        checkCells(cs[2 * IC], cs[2 * IC + 1], ns, new double[] { zs[2 * I1], zs[2 * I1 + 1], zs[2 * I2], zs[2 * I2 + 1], zs[2 * I3], zs[2 * I3 + 1] });
        return sum(ns);
    }

    static int sweep(String label) {
        switch (label) {
            case "a": return sweepA();
            case "b": return sweepB();
            case "c": return sweepC();
            case "d": return sweepD();
            case "e": return sweepE();
            case "xa": return sweepX(true, 0);
            case "xb": return sweepX(false, 0);
            case "sa": return sweepX(true, 1);
            case "sb": return sweepX(false, 1);
            default: throw new IllegalArgumentException(label);
        }
    }

    static void layouts() {
        Object[][] arrays = {
            new CI[4], new CV[4], newFlatOf(4), new R[4],
            ValueClass.newNullRestrictedAtomicArray(R.class, 4, new R(0.0)),
            ValueClass.newNullRestrictedAtomicArray(CV.class, 4, new CV(0.0, 0.0)),
            ValueClass.newNullRestrictedNonAtomicArray(CF.class, 4, ZERO_F) };
        String[] names = { "(a) CI[] identity", "(b) CV[] value, plain", "(c) CF[] value, null-restricted non-atomic",
                           "R[] value RR64-shape, plain", "R[] value RR64-shape, null-restricted atomic",
                           "CV[] value, null-restricted atomic", "CF[] again" };
        for (int i = 0; i < arrays.length; i++)
            System.out.println("layout " + names[i] + ": isFlatArray " + ValueClass.isFlatArray(arrays[i])
                + ", isNullRestrictedArray " + ValueClass.isNullRestrictedArray(arrays[i])
                + ", isAtomicArray " + ValueClass.isAtomicArray(arrays[i]) + ", class " + arrays[i].getClass().getName());
        System.out.println("hasIdentity: CI " + java.util.Objects.hasIdentity(new CI(0, 0)) + ", CV " + java.util.Objects.hasIdentity(new CV(0, 0))
            + ", CF " + java.util.Objects.hasIdentity(ZERO_F));
    }
    static Object[] newFlatOf(int n) { return ValueClass.newNullRestrictedNonAtomicArray(CF.class, n, ZERO_F); }

    public static void main(String[] args) {
        if (args[0].equals("layouts")) { layouts(); return; }
        String label = args[0];
        int sweeps = Integer.parseInt(args[1]);
        com.sun.management.ThreadMXBean tb = (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        StringBuilder out = new StringBuilder();
        long s0 = System.nanoTime();
        for (int i = 0; i < sweeps; i++) {
            long b0 = tb.getCurrentThreadAllocatedBytes();
            int t = sweep(label);
            long b1 = tb.getCurrentThreadAllocatedBytes();
            check(t == PINNED, label + " sweep total is " + t);
            long s1 = System.nanoTime();
            System.out.println(label + " sweep " + i + ": " + ((s1 - s0) / 1000) + " us at " + s1);
            System.out.println(label + " alloc " + i + ": " + (b1 - b0) + " bytes");
            s0 = System.nanoTime();
        }
        System.out.println("PASS " + label);
    }
}
