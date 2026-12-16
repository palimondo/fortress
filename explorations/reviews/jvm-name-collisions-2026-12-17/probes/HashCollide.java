/* Finds two type names whose static-argument texts hash alike under MagicNumbers.hashStringLong,
   the key of a generic method's instance cache (LoaderMethodHash.fss).  The texts share a prefix
   and a suffix and differ in the name.  Many random names are hashed up to their last character;
   two whose states agree in the high 32 bits after the multiplication take last characters that
   make the low 32 bits agree too.  Usage, with ProjectFortress/build on the class path and a UTF-8
   locale:  java HashCollide '⟦LoaderMethodHash$Holder,LoaderMethodHash$' '⟧' 11 1048576 7
   (prefix, suffix, name length, number of names, seed); "check S..." prints the hash of each S. */
import com.sun.fortress.useful.MagicNumbers;
import java.util.*;
public class HashCollide {
    static boolean allowedRest(char c) {
        return (c >= 0x4e00 && c <= 0x9fbb) || (c >= 0xac00 && c <= 0xd7a3);
    }
    public static void main(String[] args) {
        if (args.length > 0 && args[0].equals("check")) {
            for (int i = 1; i < args.length; i++) System.out.println(args[i] + " -> " + MagicNumbers.hashStringLong(args[i]));
            return;
        }
        String P = args[0];            // fixed prefix, up to the name
        String S = args[1];            // fixed suffix after the name
        int m = Integer.parseInt(args[2]); // name length
        int N = Integer.parseInt(args[3]);
        long seed = Long.parseLong(args[4]);
        int ls = P.length() + m + S.length();
        long x0 = MagicNumbers.a(ls * ls & 1023); x0 = x0 ^ (x0 << 29);
        int ff = MagicNumbers.a(ls & 1023);
        int j = P.length() + m - 1;    // index of the name's last char
        int A = MagicNumbers.a(j);
        if ((A & 1) == 0) { System.out.println("A even at " + j); return; }
        int Ainv = A; for (int k = 0; k < 5; k++) Ainv *= 2 - A * Ainv;   // inverse mod 2^32
        long xp = x0;
        for (int i = 0; i < P.length(); i++) xp = MagicNumbers.hashStepLong(xp, ff, P.charAt(i) * MagicNumbers.a(i));
        Random r = new Random(seed);
        String alpha = "abcdefghijkmnopqrstuvwxyz";
        String[] pre = new String[N]; long[] xs = new long[N]; long[] keyIdx = new long[N];
        for (int n = 0; n < N; n++) {
            StringBuilder b = new StringBuilder("T");
            for (int k = 1; k < m - 1; k++) b.append(alpha.charAt(r.nextInt(alpha.length())));
            String s = b.toString(); pre[n] = s;
            long x = xp;
            for (int k = 0; k < s.length(); k++) x = MagicNumbers.hashStepLong(x, ff, s.charAt(k) * MagicNumbers.a(P.length() + k));
            xs[n] = x;
            long hi = ((x * ff) >>> 32);
            keyIdx[n] = (hi << 32) | n;
        }
        Arrays.sort(keyIdx);
        int found = 0;
        for (int n = 1; n < N && found < 3; n++) {
            if ((keyIdx[n] >>> 32) != (keyIdx[n-1] >>> 32)) continue;
            int i1 = (int) keyIdx[n-1], i2 = (int) keyIdx[n];
            long x = xs[i1], y = xs[i2];
            if (pre[i1].equals(pre[i2])) continue;
            for (int c = 0x4e00; c <= 0xd7a3; c++) {
                if (!allowedRest((char) c)) continue;
                int h = c * A;
                long lhs = (x * ff) ^ ((long) h + (x >>> 53));
                int T = (int) (lhs ^ (y * ff));        // low 32 bits wanted of (h2 + a2)
                int h2 = T - (int) (y >>> 53);
                int c2 = h2 * Ainv;
                if (c2 < 0 || c2 > 0xffff || !allowedRest((char) c2)) continue;
                String n1 = pre[i1] + (char) c, n2 = pre[i2] + (char) c2;
                long H1 = MagicNumbers.hashStringLong(P + n1 + S), H2 = MagicNumbers.hashStringLong(P + n2 + S);
                if (H1 == H2) {
                    System.out.println("FOUND " + n1 + " " + n2 + " " + H1 + " U+" + Integer.toHexString(c) + " U+" + Integer.toHexString(c2));
                    found++;
                    break;
                }
            }
        }
        System.out.println("done, found " + found);
    }
}
