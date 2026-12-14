// E0: does the JDK 28 EA build run value classes here, and do its layout printers work?
public class E0 {
    value record P(int x, int y) {}          // 8 bytes of payload: with its null marker 9, over the 8-byte atomic limit
    value record C(double re, double im) {}  // 16 bytes: not flat in a plain array
    value record I(int v) {}                 // 4 bytes: nullable atomic flat (5 bytes, rounded to 8)
    public static void main(String[] a) {
        P[] ps = new P[4]; ps[0] = new P(1, 2);
        C[] cs = new C[4]; cs[0] = new C(1.0, 2.0);
        I[] is = new I[4]; is[0] = new I(7);
        System.out.println(ps[0] + " " + cs[0] + " " + (new C(1.0, 2.0) == cs[0]) + " hasIdentity(P)? " + java.util.Objects.hasIdentity(ps[0]) + " " + is[0]);
    }
}
