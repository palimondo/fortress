// Calls: does JDK 28 EA's C2 pass and return value classes with fields narrower than an int, or of mixed
// kinds, as their fields across a call that it does not inline (the scalarized calling convention), as the
// earlier probe showed for CC64's two doubles (explorations/perf-probes/valhalla-ea/REPORT.md, section 3.5)?
// Each kernel calls one static step method, kept out of line by -XX:CompileCommand=dontinline,Calls::step*,
// a million times a round, with the value carried round the loop through the call's argument and result, and
// prints the bytes the round allocated (ThreadMXBean) per call. The identity twin of VDDIZ is the control
// that allocates. run-calls.sh runs each with the convention on and off.
// Usage: java --enable-preview -XX:CompileCommand=dontinline,Calls::step* Calls <kernel> <rounds>
import java.lang.management.ManagementFactory;

public class Calls {
    value record VB(byte b) {}
    value record VBB(byte a, byte b) {}
    value record VSZ(short s, boolean z) {}
    value record VISB(int i, short s, byte b) {}
    value record VDDIZ(double re, double im, int n, boolean f) {}
    value record VZDBIS(boolean z, double d, byte b, int i, short s) {}
    value record VDD(double re, double im) {}
    value record VI(int i) {}
    value record VZ(boolean z) {}
    value record VNDD(VDD c, VI n, VZ f) {}                 // (CC64, ZZ32, Boolean) with value fields
    static final class IDDIZ {                               // identity control
        final double re, im; final int n; final boolean f;
        IDDIZ(double re, double im, int n, boolean f) { this.re = re; this.im = im; this.n = n; this.f = f; }
    }

    static VB stepB(VB a, int k) { return new VB((byte) (a.b() + k)); }
    static VBB stepBB(VBB a, int k) { return new VBB((byte) (a.b() + k), (byte) (a.a() ^ k)); }
    static VSZ stepSZ(VSZ a, int k) { return new VSZ((short) (a.s() + k), a.z() ^ ((k & 1) == 0)); }
    static VISB stepISB(VISB a, int k) { return new VISB(a.i() + k, (short) (a.s() ^ k), (byte) (a.b() + 1)); }
    static VDDIZ stepDDIZ(VDDIZ a, int k) { return new VDDIZ(a.re() * 0.5 + k, a.im() - 1.0, a.n() + k, !a.f()); }
    static VZDBIS stepZDBIS(VZDBIS a, int k) {
        return new VZDBIS(!a.z(), a.d() * 0.5 + k, (byte) (a.b() + 1), a.i() + k, (short) (a.s() ^ k));
    }
    static VNDD stepNDD(VNDD a, int k) {
        return new VNDD(new VDD(a.c().re() * 0.5 + k, a.c().im() - 1.0), new VI(a.n().i() + k), new VZ(!a.f().z()));
    }
    static IDDIZ stepIDDIZ(IDDIZ a, int k) { return new IDDIZ(a.re * 0.5 + k, a.im - 1.0, a.n + k, !a.f); }

    static final int CALLS = 1_000_000;
    static long sink;

    static long round(String kernel) {
        long s = 0;
        switch (kernel) {
            case "B": { VB v = new VB((byte) 0); for (int k = 0; k < CALLS; k++) v = stepB(v, k); s = v.b(); break; }
            case "BB": { VBB v = new VBB((byte) 0, (byte) 0); for (int k = 0; k < CALLS; k++) v = stepBB(v, k); s = v.a() + v.b(); break; }
            case "SZ": { VSZ v = new VSZ((short) 0, false); for (int k = 0; k < CALLS; k++) v = stepSZ(v, k); s = v.s() + (v.z() ? 1 : 0); break; }
            case "ISB": { VISB v = new VISB(0, (short) 0, (byte) 0); for (int k = 0; k < CALLS; k++) v = stepISB(v, k); s = v.i() + v.s() + v.b(); break; }
            case "DDIZ": { VDDIZ v = new VDDIZ(0, 0, 0, false); for (int k = 0; k < CALLS; k++) v = stepDDIZ(v, k); s = (long) v.re() + v.n() + (v.f() ? 1 : 0); break; }
            case "ZDBIS": { VZDBIS v = new VZDBIS(false, 0, (byte) 0, 0, (short) 0); for (int k = 0; k < CALLS; k++) v = stepZDBIS(v, k); s = (long) v.d() + v.i() + v.b() + v.s(); break; }
            case "NDD": { VNDD v = new VNDD(new VDD(0, 0), new VI(0), new VZ(false)); for (int k = 0; k < CALLS; k++) v = stepNDD(v, k); s = (long) v.c().re() + v.n().i(); break; }
            case "IDDIZ": { IDDIZ v = new IDDIZ(0, 0, 0, false); for (int k = 0; k < CALLS; k++) v = stepIDDIZ(v, k); s = (long) v.re + v.n; break; }
            default: throw new IllegalArgumentException(kernel);
        }
        return s;
    }

    public static void main(String[] args) {
        String kernel = args[0];
        int rounds = Integer.parseInt(args[1]);
        com.sun.management.ThreadMXBean tmx = (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        long last = -1;
        for (int r = 0; r < rounds; r++) {
            long t0 = tmx.getCurrentThreadAllocatedBytes();
            long n0 = System.nanoTime();
            sink += round(kernel);
            long n1 = System.nanoTime();
            long t1 = tmx.getCurrentThreadAllocatedBytes();
            last = t1 - t0;
            System.out.printf("%s round %d: %d bytes, %.2f bytes/call, %.2f ns/call%n", kernel, r, last,
                              (double) last / CALLS, (double) (n1 - n0) / CALLS);
        }
        System.out.println("PASS " + kernel + " sink " + sink);
    }
}
