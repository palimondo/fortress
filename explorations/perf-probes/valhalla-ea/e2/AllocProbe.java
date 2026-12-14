// E2's allocation meter for a compiled Fortress benchmark: runs com.sun.fortress.runtimeSystem.MainWrapper with
// the given arguments, and after each output line that starts with "<label> sweep " (the sample lines of
// explorations/cc64-stress/*Bench.fss) prints "<label> alloc <i>: <bytes> bytes", the bytes allocated by all Java
// threads since the previous sample line (com.sun.management.ThreadMXBean.getTotalThreadAllocatedBytes, read in
// the printing thread right after the sweep line's newline). The program's own output passes through unchanged.
// With -Dallocprobe.stop=N it ends the JVM (System.exit) after the N-th sample line: the benchmark asserts each sweep's total
// before it prints the sweep's line, so a printed line is an asserted sweep.
// Compiled at release 25, so that it runs on JDK 25 and on JDK 28 alike.
import java.io.*;
import java.lang.management.ManagementFactory;

public class AllocProbe {
    // -Dallocprobe.stop=N ends the JVM after the N-th sample line (the probe sweep's line counts as one)
    static final long STOP = Long.getLong("allocprobe.stop", -1L);

    public static void main(String[] args) throws Exception {
        com.sun.management.ThreadMXBean tb = (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        PrintStream real = System.out;
        long[] last = { tb.getTotalThreadAllocatedBytes() };
        long[] seen = { 0 };
        OutputStream meter = new OutputStream() {
            final ByteArrayOutputStream line = new ByteArrayOutputStream();
            @Override public synchronized void write(int b) {
                real.write(b);
                if (b != '\n') { line.write(b); return; }
                String s = line.toString(java.nio.charset.StandardCharsets.UTF_8);
                line.reset();
                int sw = s.indexOf(" sweep ");
                if (sw > 0 && s.indexOf(':', sw) > 0 && s.contains(" us")) {
                    long now = tb.getTotalThreadAllocatedBytes();
                    String label = s.substring(0, sw), idx = s.substring(sw + 7, s.indexOf(':', sw));
                    real.println(label + " alloc " + idx + ": " + (now - last[0]) + " bytes");
                    last[0] = tb.getTotalThreadAllocatedBytes();
                    if (++seen[0] == STOP) {      // each sweep asserts its total before its line is printed
                        real.println("STOP after " + STOP + " sample lines, each sweep's asserts passed");
                        real.flush();
                        System.exit(0);    // runs the shutdown hooks, so that a flight recording is written
                    }
                }
            }
            @Override public void flush() { real.flush(); }
        };
        System.setOut(new PrintStream(meter, true, "UTF-8"));
        Class.forName("com.sun.fortress.runtimeSystem.MainWrapper").getMethod("main", String[].class).invoke(null, (Object) args);
    }
}
