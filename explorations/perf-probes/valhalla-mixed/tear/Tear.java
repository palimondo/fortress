// Tear: which of JDK 28 EA's flat layouts let a reader see a value object that no task wrote, when tasks
// write one element at once. The specification asks that every read of a location see the data of a single
// write, a large value object included (Specification/basic/memory-model.tex:252-256).
// One JVM runs one layout. Element 0 of the layout is written with two values A and B whose fields all differ
// (A has every field "positive", B every field "negative"); readers read element 0 whole and count each read
// that is neither A nor B (a torn read). Two modes:
//   1w  one writer alternates A and B; three readers   (a read racing a write)
//   2w  two writers, one always A, one always B; two readers   (writes racing writes, and reads)
// Layouts (label: what the element is held in):
//   naDDIZ  LDDIZ (double, double, int, boolean), null-restricted non-atomic flat array (32-byte elements)
//   naDD    LDD (double, double), CC64's shape, null-restricted non-atomic flat array (16-byte elements)
//   naDIZ   LDIZ (double, int, boolean), null-restricted non-atomic flat array (16-byte elements)
//   naISB   LISB (int, short, byte), null-restricted non-atomic flat array (8-byte elements)
//   naBB    LBB (byte, byte), null-restricted non-atomic flat array (2-byte elements)
//   aISB    VISB, null-restricted atomic flat array (8-byte elements)
//   pISB    VISB, plain array: nullable atomic flat (8-byte elements, null marker included)
//   pBB     VBB, plain array: nullable atomic flat (4-byte elements)
//   pDDIZ   VDDIZ, plain array: references to buffered instances
//   fISB    VISB in a mutable field of an identity class: nullable atomic flat
//   kDDIZ   the representation design's layout: double[2n], int[n], boolean[n], written slot by slot
//   kISB    the same for (int, short, byte): int[n], short[n], byte[n]
// Usage: java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED Tear <label> <1w|2w> <ms>
import jdk.internal.value.ValueClass;
import jdk.internal.vm.annotation.LooselyConsistentValue;
import java.util.concurrent.atomic.AtomicLong;

public class Tear {
    @LooselyConsistentValue value record LDDIZ(double re, double im, int n, boolean f) {}
    @LooselyConsistentValue value record LDD(double re, double im) {}
    @LooselyConsistentValue value record LDIZ(double d, int i, boolean z) {}
    @LooselyConsistentValue value record LISB(int i, short s, byte b) {}
    @LooselyConsistentValue value record LBB(byte a, byte b) {}
    value record VISB(int i, short s, byte b) {}
    value record VBB(byte a, byte b) {}
    value record VDDIZ(double re, double im, int n, boolean f) {}

    // 0: A, 1: B, 2: torn, 3: the initial value (before any write)
    static abstract class K {
        abstract void writeA();
        abstract void writeB();
        abstract int read();
        abstract String info();
    }
    static int cls(boolean pos, boolean neg, boolean zero) { return pos ? 0 : neg ? 1 : zero ? 3 : 2; }

    static final class NaDDIZ extends K {
        final LDDIZ[] a = (LDDIZ[]) ValueClass.newNullRestrictedNonAtomicArray(LDDIZ.class, 4, new LDDIZ(0, 0, 0, false));
        final LDDIZ A = new LDDIZ(1.0, 1.0, 1, true), B = new LDDIZ(-1.0, -1.0, -1, false);
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { LDDIZ v = a[0];
            return cls(v.re() == 1.0 && v.im() == 1.0 && v.n() == 1 && v.f(), v.re() == -1.0 && v.im() == -1.0 && v.n() == -1 && !v.f(),
                       v.re() == 0 && v.im() == 0 && v.n() == 0 && !v.f()); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class NaDD extends K {
        final LDD[] a = (LDD[]) ValueClass.newNullRestrictedNonAtomicArray(LDD.class, 4, new LDD(0, 0));
        final LDD A = new LDD(1.0, 1.0), B = new LDD(-1.0, -1.0);
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { LDD v = a[0];
            return cls(v.re() == 1.0 && v.im() == 1.0, v.re() == -1.0 && v.im() == -1.0, v.re() == 0 && v.im() == 0); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class NaDIZ extends K {
        final LDIZ[] a = (LDIZ[]) ValueClass.newNullRestrictedNonAtomicArray(LDIZ.class, 4, new LDIZ(0, 0, false));
        final LDIZ A = new LDIZ(1.0, 1, true), B = new LDIZ(-1.0, -1, false);
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { LDIZ v = a[0];
            return cls(v.d() == 1.0 && v.i() == 1 && v.z(), v.d() == -1.0 && v.i() == -1 && !v.z(), v.d() == 0 && v.i() == 0 && !v.z()); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class NaISB extends K {
        final LISB[] a = (LISB[]) ValueClass.newNullRestrictedNonAtomicArray(LISB.class, 4, new LISB(0, (short) 0, (byte) 0));
        final LISB A = new LISB(1, (short) 1, (byte) 1), B = new LISB(-1, (short) -1, (byte) -1);
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { LISB v = a[0];
            return cls(v.i() == 1 && v.s() == 1 && v.b() == 1, v.i() == -1 && v.s() == -1 && v.b() == -1, v.i() == 0 && v.s() == 0 && v.b() == 0); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class NaBB extends K {
        final LBB[] a = (LBB[]) ValueClass.newNullRestrictedNonAtomicArray(LBB.class, 4, new LBB((byte) 0, (byte) 0));
        final LBB A = new LBB((byte) 1, (byte) 1), B = new LBB((byte) -1, (byte) -1);
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { LBB v = a[0];
            return cls(v.a() == 1 && v.b() == 1, v.a() == -1 && v.b() == -1, v.a() == 0 && v.b() == 0); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class AISB extends K {
        final VISB[] a = (VISB[]) ValueClass.newNullRestrictedAtomicArray(VISB.class, 4, new VISB(0, (short) 0, (byte) 0));
        final VISB A = new VISB(1, (short) 1, (byte) 1), B = new VISB(-1, (short) -1, (byte) -1);
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { VISB v = a[0];
            return cls(v.i() == 1 && v.s() == 1 && v.b() == 1, v.i() == -1 && v.s() == -1 && v.b() == -1, v.i() == 0 && v.s() == 0 && v.b() == 0); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class PISB extends K {
        final VISB[] a = new VISB[4];
        final VISB A = new VISB(1, (short) 1, (byte) 1), B = new VISB(-1, (short) -1, (byte) -1);
        PISB() { a[0] = new VISB(0, (short) 0, (byte) 0); }
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { VISB v = a[0];
            return cls(v.i() == 1 && v.s() == 1 && v.b() == 1, v.i() == -1 && v.s() == -1 && v.b() == -1, v.i() == 0 && v.s() == 0 && v.b() == 0); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class PBB extends K {
        final VBB[] a = new VBB[4];
        final VBB A = new VBB((byte) 1, (byte) 1), B = new VBB((byte) -1, (byte) -1);
        PBB() { a[0] = new VBB((byte) 0, (byte) 0); }
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { VBB v = a[0];
            return cls(v.a() == 1 && v.b() == 1, v.a() == -1 && v.b() == -1, v.a() == 0 && v.b() == 0); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class PDDIZ extends K {
        final VDDIZ[] a = new VDDIZ[4];
        final VDDIZ A = new VDDIZ(1.0, 1.0, 1, true), B = new VDDIZ(-1.0, -1.0, -1, false);
        PDDIZ() { a[0] = new VDDIZ(0, 0, 0, false); }
        void writeA() { a[0] = A; } void writeB() { a[0] = B; }
        int read() { VDDIZ v = a[0];
            return cls(v.re() == 1.0 && v.im() == 1.0 && v.n() == 1 && v.f(), v.re() == -1.0 && v.im() == -1.0 && v.n() == -1 && !v.f(),
                       v.re() == 0 && v.im() == 0 && v.n() == 0 && !v.f()); }
        String info() { return "flat=" + ValueClass.isFlatArray(a) + " atomic=" + ValueClass.isAtomicArray(a); }
    }
    static final class Holder { VISB x = new VISB(0, (short) 0, (byte) 0); }
    static final class FISB extends K {
        final Holder h = new Holder();
        final VISB A = new VISB(1, (short) 1, (byte) 1), B = new VISB(-1, (short) -1, (byte) -1);
        void writeA() { h.x = A; } void writeB() { h.x = B; }
        int read() { VISB v = h.x;
            return cls(v.i() == 1 && v.s() == 1 && v.b() == 1, v.i() == -1 && v.s() == -1 && v.b() == -1, v.i() == 0 && v.s() == 0 && v.b() == 0); }
        String info() { return "a mutable field of an identity class"; }
    }
    static final class KDDIZ extends K {
        final double[] d = new double[8]; final int[] n = new int[4]; final boolean[] f = new boolean[4];
        void writeA() { d[0] = 1.0; d[1] = 1.0; n[0] = 1; f[0] = true; }
        void writeB() { d[0] = -1.0; d[1] = -1.0; n[0] = -1; f[0] = false; }
        int read() { double re = d[0], im = d[1]; int nn = n[0]; boolean ff = f[0];
            return cls(re == 1.0 && im == 1.0 && nn == 1 && ff, re == -1.0 && im == -1.0 && nn == -1 && !ff, re == 0 && im == 0 && nn == 0 && !ff); }
        String info() { return "double[2n], int[n], boolean[n]"; }
    }
    static final class KISB extends K {
        final int[] i = new int[4]; final short[] s = new short[4]; final byte[] b = new byte[4];
        void writeA() { i[0] = 1; s[0] = 1; b[0] = 1; }
        void writeB() { i[0] = -1; s[0] = -1; b[0] = -1; }
        int read() { int ii = i[0]; short ss = s[0]; byte bb = b[0];
            return cls(ii == 1 && ss == 1 && bb == 1, ii == -1 && ss == -1 && bb == -1, ii == 0 && ss == 0 && bb == 0); }
        String info() { return "int[n], short[n], byte[n]"; }
    }

    static volatile boolean stop;

    public static void main(String[] args) throws Exception {
        String label = args[0], mode = args[1];
        long ms = Long.parseLong(args[2]);
        K k = switch (label) {
            case "naDDIZ" -> new NaDDIZ(); case "naDD" -> new NaDD(); case "naDIZ" -> new NaDIZ();
            case "naISB" -> new NaISB(); case "naBB" -> new NaBB(); case "aISB" -> new AISB();
            case "pISB" -> new PISB(); case "pBB" -> new PBB(); case "pDDIZ" -> new PDDIZ();
            case "fISB" -> new FISB(); case "kDDIZ" -> new KDDIZ(); case "kISB" -> new KISB();
            default -> throw new IllegalArgumentException(label);
        };
        AtomicLong reads = new AtomicLong(), torn = new AtomicLong(), writes = new AtomicLong();
        Runnable reader = () -> {
            long r = 0, t = 0;
            while (!stop) { if (k.read() == 2) t++; r++; }
            reads.addAndGet(r); torn.addAndGet(t);
        };
        Runnable alternating = () -> { long w = 0; while (!stop) { k.writeA(); k.writeB(); w += 2; } writes.addAndGet(w); };
        Runnable onlyA = () -> { long w = 0; while (!stop) { k.writeA(); w++; } writes.addAndGet(w); };
        Runnable onlyB = () -> { long w = 0; while (!stop) { k.writeB(); w++; } writes.addAndGet(w); };
        Thread[] ts = mode.equals("1w")
            ? new Thread[]{ new Thread(alternating), new Thread(reader), new Thread(reader), new Thread(reader) }
            : new Thread[]{ new Thread(onlyA), new Thread(onlyB), new Thread(reader), new Thread(reader) };
        for (Thread t : ts) t.start();
        Thread.sleep(ms);
        stop = true;
        for (Thread t : ts) t.join();
        int last = k.read();
        System.out.printf("%s %s: %s; reads %d, torn %d (%.3g%%), writes %d, final element %s%n", label, mode, k.info(),
            reads.get(), torn.get(), 100.0 * torn.get() / Math.max(1, reads.get()), writes.get(),
            last == 0 ? "A" : last == 1 ? "B" : last == 3 ? "initial" : "torn");
        System.out.println("PASS " + label + " " + mode);
    }
}
