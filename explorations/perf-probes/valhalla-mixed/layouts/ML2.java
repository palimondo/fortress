// ML2: the element size of JDK 28 EA's flat arrays against the payload, and the size at which a non-atomic
// flat array stops being flat. Each class is a @LooselyConsistentValue value record of n fields of one kind
// (generated: L<letters> names its field kinds, LD<n> has n doubles; LX<bytes> nests two or three null-restricted LD64s). The program makes each class's
// null-restricted non-atomic and atomic arrays and prints what ML prints (layouts/ML.java), with the payload
// in bytes. Run it with -XX:+PrintValueLayout -XX:+PrintFlatArrayLayout (run-layouts.sh) for the JVM's own lines.
// Usage: java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED ML2
import jdk.internal.value.ValueClass;
import jdk.internal.vm.annotation.LooselyConsistentValue;
import jdk.internal.vm.annotation.NullRestricted;
import java.lang.reflect.RecordComponent;
import java.lang.management.ManagementFactory;

public class ML2 {
    @LooselyConsistentValue value record LB3(byte f0, byte f1, byte f2) {}
    @LooselyConsistentValue value record LS3(short f0, short f1, short f2) {}
    @LooselyConsistentValue value record LB5(byte f0, byte f1, byte f2, byte f3, byte f4) {}
    @LooselyConsistentValue value record LSB(short f0, byte f1) {}
    @LooselyConsistentValue value record LIB(int f0, byte f1) {}
    @LooselyConsistentValue value record LDDD(double f0, double f1, double f2) {}
    @LooselyConsistentValue value record LDDDZ(double f0, double f1, double f2, boolean f3) {}
    @LooselyConsistentValue value record LD4(double f0, double f1, double f2, double f3) {}
    @LooselyConsistentValue value record LD5(double f0, double f1, double f2, double f3, double f4) {}
    @LooselyConsistentValue value record LD8(double f0, double f1, double f2, double f3, double f4, double f5, double f6, double f7) {}
    @LooselyConsistentValue value record LD9(double f0, double f1, double f2, double f3, double f4, double f5, double f6, double f7, double f8) {}
    @LooselyConsistentValue value record LD16(double f0, double f1, double f2, double f3, double f4, double f5, double f6, double f7, double f8, double f9, double f10, double f11, double f12, double f13, double f14, double f15) {}
    @LooselyConsistentValue value record LD17(double f0, double f1, double f2, double f3, double f4, double f5, double f6, double f7, double f8, double f9, double f10, double f11, double f12, double f13, double f14, double f15, double f16) {}
    @LooselyConsistentValue value record LD64(double f0, double f1, double f2, double f3, double f4, double f5, double f6, double f7, double f8, double f9, double f10, double f11, double f12, double f13, double f14, double f15, double f16, double f17, double f18, double f19, double f20, double f21, double f22, double f23, double f24, double f25, double f26, double f27, double f28, double f29, double f30, double f31, double f32, double f33, double f34, double f35, double f36, double f37, double f38, double f39, double f40, double f41, double f42, double f43, double f44, double f45, double f46, double f47, double f48, double f49, double f50, double f51, double f52, double f53, double f54, double f55, double f56, double f57, double f58, double f59, double f60, double f61, double f62, double f63) {}

    @LooselyConsistentValue value record LX1024(@NullRestricted LD64 a, @NullRestricted LD64 b) {}
    @LooselyConsistentValue value record LX1032(@NullRestricted LD64 a, @NullRestricted LD64 b, double c) {}
    @LooselyConsistentValue value record LX1536(@NullRestricted LD64 a, @NullRestricted LD64 b, @NullRestricted LD64 c) {}

    static final Class<?>[] ALL = { LB3.class, LS3.class, LB5.class, LSB.class, LIB.class, LDDD.class, LDDDZ.class, LD4.class, LD5.class, LD8.class, LD9.class, LD16.class, LD17.class, LD64.class, LX1024.class, LX1032.class, LX1536.class };

    static Object zero(Class<?> c) throws Exception {
        RecordComponent[] rc = c.getRecordComponents();
        Class<?>[] types = new Class<?>[rc.length];
        Object[] args = new Object[rc.length];
        for (int k = 0; k < rc.length; k++) {
            Class<?> t = rc[k].getType(); types[k] = t;
            args[k] = t == byte.class ? (Object) (byte) 0 : t == short.class ? (Object) (short) 0
                    : t == boolean.class ? (Object) false : t == int.class ? (Object) 0 : t == double.class ? (Object) 0.0 : zero(t);
        }
        return c.getDeclaredConstructor(types).newInstance(args);
    }
    static int payload(Class<?> c) {
        int n = 0;
        for (RecordComponent r : c.getRecordComponents()) {
            Class<?> t = r.getType();
            n += t == byte.class || t == boolean.class ? 1 : t == short.class ? 2 : t == int.class ? 4 : t == double.class ? 8 : payload(t);
        }
        return n;
    }
    static final com.sun.management.ThreadMXBean TMX =
        (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
    static final int N = 1 << 16;
    interface Make { Object[] make() throws Exception; }
    static String probe(Make m) throws Exception {
        m.make();
        long t0 = TMX.getCurrentThreadAllocatedBytes();
        Object[] a = m.make();
        long t1 = TMX.getCurrentThreadAllocatedBytes();
        return String.format("flat=%s atomic=%s %.2f B/elem", ValueClass.isFlatArray(a), ValueClass.isAtomicArray(a),
                             (double) (t1 - t0 - 16) / N);
    }
    public static void main(String[] args) throws Exception {
        for (Class<?> c : ALL) {
            Object z = zero(c);
            System.out.println("== " + c.getSimpleName() + " payload " + payload(c) + " bytes");
            System.out.println("   nrNonAtomic " + probe(() -> ValueClass.newNullRestrictedNonAtomicArray(c, N, z)));
            System.out.println("   nrAtomic    " + probe(() -> ValueClass.newNullRestrictedAtomicArray(c, N, z)));
        }
        System.out.println("PASS ML2");
    }
}
