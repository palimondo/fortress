// ML: what JDK 28 EA lays out flat for value classes whose fields are narrower than an int, or mix kinds.
// Each value record is named by its fields' JVM descriptor letters (B byte, S short, C char, Z boolean,
// I int, F float, J long, D double); a V class is an ordinary value class (atomic by default), an L class
// the same fields marked @LooselyConsistentValue (it consents to non-atomic flat storage). For each class
// the program makes four arrays of N elements (plain `new V[N]`, and the three factories of
// jdk.internal.value.ValueClass) and prints what the JVM reports of each (isFlatArray, isAtomicArray,
// isNullRestrictedArray) and the bytes the creation allocated, by ThreadMXBean, less the header, per element.
// The JVM's own layout reports come from running it with -XX:+PrintValueLayout -XX:+PrintFlatArrayLayout
// -XX:+PrintFieldLayout (run-layouts.sh). The holder classes put the same value types in fields of an
// identity class and of a value class, for PrintFieldLayout.
// Usage: java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED ML
import jdk.internal.value.ValueClass;
import jdk.internal.vm.annotation.LooselyConsistentValue;
import jdk.internal.vm.annotation.NullRestricted;
import java.lang.reflect.RecordComponent;
import java.lang.management.ManagementFactory;

public class ML {
    // one field
    value record VB(byte b) {}
    value record VS(short s) {}
    value record VC(char c) {}
    value record VZ(boolean z) {}
    value record VI(int i) {}
    value record VF(float f) {}
    value record VJ(long j) {}
    value record VD(double d) {}
    // sub-word fields together
    value record VBB(byte a, byte b) {}
    value record VSS(short a, short b) {}
    value record VBZ(byte b, boolean z) {}
    value record VBS(byte b, short s) {}
    value record VSSSS(short a, short b, short c, short d) {}           // 8 bytes
    value record VB7(byte a, byte b, byte c, byte d, byte e, byte f, byte g) {}   // 7 bytes
    // an int beside narrower fields
    value record VBI(byte b, int i) {}
    value record VSI(short s, int i) {}
    value record VIZ(int i, boolean z) {}
    value record VFZ(float f, boolean z) {}
    value record VISB(int i, short s, byte b) {}                         // 7 bytes
    value record VIIZ(int a, int b, boolean z) {}                        // 9 bytes
    // a 64-bit field beside narrower ones
    value record VDZ(double d, boolean z) {}
    value record VDB(double d, byte b) {}
    value record VDS(double d, short s) {}
    value record VDI(double d, int i) {}
    value record VJZ(long j, boolean z) {}
    value record VDIZ(double d, int i, boolean z) {}
    value record VDD(double re, double im) {}                            // CC64's shape, for the nested case
    value record VDDIZ(double re, double im, int n, boolean f) {}        // (RR64, RR64, ZZ32, Boolean)
    // declared out of size order
    value record VZDBIS(boolean z, double d, byte b, int i, short s) {}
    // value fields inside a value class
    value record VNBS(VB a, VS b) {}
    value record VNDD(VDD c, VI n, VZ f) {}                              // (CC64, ZZ32, Boolean), nested
    value record VNDDnr(@NullRestricted VDD c, @NullRestricted VI n, @NullRestricted VZ f) {}
    value record VBOX(VDDIZ x) {}
    value record VBOXnr(@NullRestricted VDDIZ x) {}
    value record VBOXB(@NullRestricted VB x) {}
    // the same, consenting to non-atomic flat storage
    @LooselyConsistentValue value record LBB(byte a, byte b) {}
    @LooselyConsistentValue value record LSS(short a, short b) {}
    @LooselyConsistentValue value record LSSSS(short a, short b, short c, short d) {}
    @LooselyConsistentValue value record LISB(int i, short s, byte b) {}
    @LooselyConsistentValue value record LIIZ(int a, int b, boolean z) {}
    @LooselyConsistentValue value record LDZ(double d, boolean z) {}
    @LooselyConsistentValue value record LDB(double d, byte b) {}
    @LooselyConsistentValue value record LDI(double d, int i) {}
    @LooselyConsistentValue value record LDIZ(double d, int i, boolean z) {}
    @LooselyConsistentValue value record LDDIZ(double re, double im, int n, boolean f) {}
    @LooselyConsistentValue value record LZDBIS(boolean z, double d, byte b, int i, short s) {}
    @LooselyConsistentValue value record LNDD(VDD c, VI n, VZ f) {}
    @LooselyConsistentValue value record LNDDnr(@NullRestricted VDD c, @NullRestricted VI n, @NullRestricted VZ f) {}
    @LooselyConsistentValue value record LDD(double re, double im) {}
    @LooselyConsistentValue value record LNDDL(@NullRestricted LDD c, @NullRestricted VI n, @NullRestricted VZ f) {}

    // value types as fields of an identity class: mutable, and final
    static final class HMut {
        VB b; VS s; VZ z; VBB bb; VSSSS ssss; VISB isb; VIIZ iiz; VDZ dz; VDDIZ ddiz; LDDIZ lddiz; VD d;
    }
    static final class HVol {  // volatile fields of the same types
        volatile VB b; volatile VISB isb;
    }
    static final class HFin {
        final VB b; final VISB isb; final VDDIZ ddiz; final LDDIZ lddiz;
        HFin(VB b, VISB isb, VDDIZ ddiz, LDDIZ lddiz) { this.b = b; this.isb = isb; this.ddiz = ddiz; this.lddiz = lddiz; }
    }
    static final class HNR0 {  // @NullRestricted on final fields of an identity class, written after super() as usual
        @NullRestricted final VB b; @NullRestricted final VDDIZ ddiz; @NullRestricted final LDDIZ lddiz;
        HNR0(VB b, VDDIZ ddiz, LDDIZ lddiz) { this.b = b; this.ddiz = ddiz; this.lddiz = lddiz; }
    }
    static final class HNR {   // the same, written before super() (a flexible constructor body)
        @NullRestricted final VB b; @NullRestricted final VDDIZ ddiz; @NullRestricted final LDDIZ lddiz;
        @NullRestricted final VISB isb; @NullRestricted final LDD ldd;
        HNR(VB b, VDDIZ ddiz, LDDIZ lddiz, VISB isb, LDD ldd) {
            this.b = b; this.ddiz = ddiz; this.lddiz = lddiz; this.isb = isb; this.ldd = ldd; super();
        }
    }

    static final Class<?>[] ALL = {
        VB.class, VS.class, VC.class, VZ.class, VI.class, VF.class, VJ.class, VD.class,
        VBB.class, VSS.class, VBZ.class, VBS.class, VSSSS.class, VB7.class,
        VBI.class, VSI.class, VIZ.class, VFZ.class, VISB.class, VIIZ.class,
        VDZ.class, VDB.class, VDS.class, VDI.class, VJZ.class, VDIZ.class, VDD.class, VDDIZ.class,
        VZDBIS.class, VNBS.class, VNDD.class, VNDDnr.class, VBOX.class, VBOXnr.class, VBOXB.class,
        LBB.class, LSS.class, LSSSS.class, LISB.class, LIIZ.class, LDZ.class, LDB.class, LDI.class, LDIZ.class,
        LDDIZ.class, LZDBIS.class, LNDD.class, LNDDnr.class, LDD.class, LNDDL.class };

    // the all-zero instance of a record, made through its canonical constructor
    static Object zero(Class<?> c) throws Exception {
        RecordComponent[] rc = c.getRecordComponents();
        Class<?>[] types = new Class<?>[rc.length];
        Object[] args = new Object[rc.length];
        for (int k = 0; k < rc.length; k++) {
            Class<?> t = rc[k].getType(); types[k] = t;
            args[k] = t == byte.class ? (Object) (byte) 0 : t == short.class ? (Object) (short) 0
                    : t == char.class ? (Object) (char) 0 : t == boolean.class ? (Object) false
                    : t == int.class ? (Object) 0 : t == float.class ? (Object) 0f
                    : t == long.class ? (Object) 0L : t == double.class ? (Object) 0.0 : zero(t);
        }
        return c.getDeclaredConstructor(types).newInstance(args);
    }

    static final com.sun.management.ThreadMXBean TMX =
        (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
    static final int N = 1 << 20;
    static final long HEADER = 16;   // array header with compact object headers: 8-byte mark word, 4-byte length, padding

    interface Make { Object[] make() throws Exception; }
    static String probe(String what, Make m) throws Exception {
        m.make();                                    // first creation loads and links the array class
        long t0 = TMX.getCurrentThreadAllocatedBytes();
        Object[] a = m.make();
        long t1 = TMX.getCurrentThreadAllocatedBytes();
        double per = (double) (t1 - t0 - HEADER) / N;
        return String.format("%s flat=%s atomic=%s nullRestricted=%s %.2f B/elem",
            what, ValueClass.isFlatArray(a), ValueClass.isAtomicArray(a), ValueClass.isNullRestrictedArray(a), per);
    }

    public static void main(String[] args) throws Exception {
        for (Class<?> c : ALL) {
            Object z = zero(c);
            String name = c.getSimpleName();
            System.out.println("== " + name + " " + java.util.Arrays.toString(
                java.util.Arrays.stream(c.getRecordComponents()).map(r -> r.getType().getSimpleName()).toArray()));
            System.out.println("   plain           " + probe("", () -> (Object[]) java.lang.reflect.Array.newInstance(c, N)));
            System.out.println("   nullableAtomic  " + probe("", () -> ValueClass.newNullableAtomicArray(c, N)));
            System.out.println("   nrAtomic        " + probe("", () -> ValueClass.newNullRestrictedAtomicArray(c, N, z)));
            System.out.println("   nrNonAtomic     " + probe("", () -> ValueClass.newNullRestrictedNonAtomicArray(c, N, z)));
        }
        // the holders, so that their field layouts print
        HMut h = new HMut(); h.b = new VB((byte) 1); h.ddiz = new VDDIZ(1, 2, 3, true);
        HFin hf = new HFin(new VB((byte) 1), new VISB(1, (short) 2, (byte) 3), new VDDIZ(1, 2, 3, true), new LDDIZ(1, 2, 3, true));
        HVol hv = new HVol(); hv.b = new VB((byte) 2); hv.isb = new VISB(1, (short) 2, (byte) 3);
        System.out.println("HMut " + h.b + " " + h.ddiz + "; HFin " + hf.isb + " " + hf.lddiz + "; HVol " + hv.b + " " + hv.isb);
        try {
            HNR0 hn = new HNR0(new VB((byte) 1), new VDDIZ(1, 2, 3, true), new LDDIZ(1, 2, 3, true));
            System.out.println("HNR0 " + hn.b + " " + hn.ddiz);
        } catch (Throwable t) { System.out.println("HNR0: " + t.toString().split("\n")[0]); }
        HNR hn = new HNR(new VB((byte) 1), new VDDIZ(1, 2, 3, true), new LDDIZ(1, 2, 3, true),
                         new VISB(1, (short) 2, (byte) 3), new LDD(1, 2));
        System.out.println("HNR " + hn.b + " " + hn.ddiz + " " + hn.lddiz + " " + hn.isb + " " + hn.ldd);
        for (Class<?> c : new Class<?>[]{ VB.class, VDDIZ.class, LDDIZ.class }) {
            System.out.println("hasBinaryPayload(" + c.getSimpleName() + ") = " + ValueClass.hasBinaryPayload(c));
        }
        System.out.println("PASS ML");
    }
}
