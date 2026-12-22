package clg;

import java.util.*;
import java.util.function.Supplier;

/* The counters of the checker-library-growth probe. A cause is a named stretch of the checker's
 * work: in(cause, body) charges to it the tree nodes that the generated Walker walks, the bytes
 * allocated and the CPU time of body, less those of a cause entered inside it. add(name, n) counts
 * an event. phase(name) prints everything since the last phase and starts again. One thread. */
public class Probe {
    static final class C { long calls, nodes, bytes, cpu; }
    static final com.sun.management.ThreadMXBean MX =
        (com.sun.management.ThreadMXBean) java.lang.management.ManagementFactory.getThreadMXBean();
    static final TreeMap<String, C> causes = new TreeMap<>();
    static final TreeMap<String, long[]> events = new TreeMap<>();
    static final HashMap<String, HashSet<Object>> distinct = new HashMap<>();
    static C cur = cause("(rest)");
    public static long nodes;
    static long n0, b0, t0;
    static C cause(String s) { return causes.computeIfAbsent(s, k -> new C()); }
    static void charge() {
        long b = MX.getCurrentThreadAllocatedBytes(), t = MX.getCurrentThreadCpuTime();
        cur.nodes += nodes - n0; cur.bytes += b - b0; cur.cpu += t - t0;
        n0 = nodes; b0 = b; t0 = t;
    }
    public static <T> T in(String s, Supplier<T> body) {
        charge();
        C from = cur; cur = cause(s); cur.calls++;
        try { return body.get(); } finally { charge(); cur = from; }
    }
    public static void add(String s, long n) {
        long[] e = events.computeIfAbsent(s, k -> new long[1]); e[0] += n;
    }
    /* one more question under s; the number of different ones is printed beside the number asked */
    public static void ask(String s, Object question) {
        add(s, 1); distinct.computeIfAbsent(s, k -> new HashSet<>()).add(question);
    }
    /* one check of the source expression of this class at this place, typed already or not */
    static final HashMap<String, int[]> checks = new HashMap<>();
    public static void checked(String cls, String place, boolean typed) {
        int[] c = checks.computeIfAbsent(cls + " " + place, k -> new int[2]); c[0]++; if (typed) c[1]++;
    }
    static void printChecks(String phase) {
        if (checks.isEmpty()) return;
        TreeMap<Integer, Integer> hist = new TreeMap<>(); long all = 0, typed = 0;
        TreeMap<String, long[]> byClass = new TreeMap<>();
        for (Map.Entry<String, int[]> e : checks.entrySet()) {
            int n = e.getValue()[0]; all += n; typed += e.getValue()[1];
            hist.merge(n < 5 ? n : Integer.highestOneBit(n - 1) * 2, 1, Integer::sum);
            long[] b = byClass.computeIfAbsent(e.getKey().substring(0, e.getKey().indexOf(' ')), k -> new long[3]);
            b[0]++; b[1] += n; b[2] = Math.max(b[2], n);
        }
        System.err.printf("@@CHECKS\t%s\texpressions %d\tchecks %d\tof one typed already %d%n", phase, checks.size(), all, typed);
        hist.forEach((k, v) -> System.err.printf("@@CHECKS\t%s\tchecked %s times\t%d expressions%n", phase, k < 5 ? "" + k : "at most " + k, v));
        byClass.forEach((k, v) -> System.err.printf("@@CHECKS\t%s\t%s\texpressions %d\tchecks %d\tmost %d%n", phase, k, v[0], v[1], v[2]));
        checks.entrySet().stream().sorted((a, b) -> b.getValue()[0] - a.getValue()[0]).limit(Integer.getInteger("clg.top", 12)).forEach(e ->
            System.err.printf("@@CHECKS\t%s\tmost: %d\t%s%n", phase, e.getValue()[0], e.getKey()));
        checks.clear();
    }
    /* the audit: an answer that a patch gives by a shorter way against the old way's */
    public static boolean raw = false;
    static final TreeMap<String, long[]> audits = new TreeMap<>();
    public static boolean again(Supplier<Boolean> old) {
        boolean was = raw; raw = true; try { return old.get(); } finally { raw = was; }
    }
    public static void audit(String kind, boolean same) {
        if (audits.isEmpty()) Runtime.getRuntime().addShutdownHook(new Thread(() ->
            audits.forEach((k, v) -> System.err.println("@@AUDIT\t" + k + "\tcompared " + v[0] + "\tdifferent " + v[1]))));
        long[] a = audits.computeIfAbsent(kind, k -> new long[2]); a[0]++;
        if (!same) { a[1]++; if (a[1] <= 5) new Error("@@AUDIT different: " + kind).printStackTrace(); }
    }
    public static void phase(String name) {
        charge();
        for (Map.Entry<String, C> e : causes.entrySet()) { C c = e.getValue();
            if (c.calls + c.nodes + c.bytes > 0)
                System.err.printf("@@CAUSE\t%s\t%s\tcalls %d\tnodes %d\tMB %d\tcpu-ms %d%n", name, e.getKey(), c.calls, c.nodes, c.bytes >> 20, c.cpu / 1000000);
            c.calls = c.nodes = c.bytes = c.cpu = 0; }
        for (Map.Entry<String, long[]> e : events.entrySet())
            System.err.printf("@@EVENT\t%s\t%s\t%d%s%n", name, e.getKey(), e.getValue()[0],
                              distinct.containsKey(e.getKey()) ? "\tdistinct " + distinct.get(e.getKey()).size() : "");
        printChecks(name);
        events.clear(); distinct.clear();
        n0 = nodes; b0 = MX.getCurrentThreadAllocatedBytes(); t0 = MX.getCurrentThreadCpuTime();
    }
}
