import java.nio.file.*;
import java.util.*;
import jdk.jfr.consumer.*;

/* JfrAgg <file.jfr> <from-epoch-ms> <to-epoch-ms> <mode> [<regex> [<n>]]
 * The checker's execution samples in a window. Modes: self (the top frame), incl (each method once
 * a sample), lines (each method:line once a sample), callees RX (of the outermost frame matching
 * RX, the frame that it calls), callers RX (of the outermost frame matching RX, its caller and
 * line), under RX (incl among the samples that hold a frame matching RX), inner RX (of the innermost frame
 * matching RX, the method: a nested check is counted at its own frame, once). */
public class JfrAgg {
    static String name(RecordedFrame f, boolean line) {
        RecordedMethod m = f.getMethod();
        String c = m.getType().getName(); c = c.substring(c.lastIndexOf('.') + 1);
        return c + "." + m.getName() + (line ? ":" + f.getLineNumber() : "");
    }
    public static void main(String[] a) throws Exception {
        long from = Long.parseLong(a[1]), to = Long.parseLong(a[2]);
        String mode = a[3], rx = a.length > 4 ? a[4] : ".*"; int n = a.length > 5 ? Integer.parseInt(a[5]) : 40;
        java.util.regex.Pattern p = java.util.regex.Pattern.compile(rx);
        Map<String, Integer> c = new HashMap<>(); int total = 0, kept = 0, truncated = 0;
        try (RecordingFile r = new RecordingFile(Path.of(a[0]))) {
            while (r.hasMoreEvents()) {
                RecordedEvent e = r.readEvent();
                if (!e.getEventType().getName().equals("jdk.ExecutionSample")) continue;
                long t = e.getStartTime().toEpochMilli();
                if (t < from || t > to || e.getStackTrace() == null) continue;
                List<RecordedFrame> fs = e.getStackTrace().getFrames();
                total++; if (e.getStackTrace().isTruncated()) truncated++;
                Set<String> seen = new HashSet<>();
                switch (mode) {
                    case "self": seen.add(name(fs.get(0), false)); kept++; break;
                    case "selflines": seen.add(name(fs.get(0), true)); kept++; break;
                    case "incl": for (RecordedFrame f : fs) seen.add(name(f, false)); kept++; break;
                    case "lines": for (RecordedFrame f : fs) seen.add(name(f, true)); kept++; break;
                    case "under": case "underlines": {
                        int at = -1; for (int i = fs.size() - 1; i >= 0; i--) if (p.matcher(name(fs.get(i), false)).find()) { at = i; break; }
                        if (at >= 0) { kept++; for (int i = 0; i <= at; i++) seen.add(name(fs.get(i), mode.equals("underlines"))); } break; }
                    case "inner": case "innerlines":
                        for (RecordedFrame f : fs) if (p.matcher(name(f, false)).find()) { seen.add(name(f, mode.equals("innerlines"))); break; }
                        kept++; break;
                    case "callees": case "callers": {
                        int at = -1; for (int i = fs.size() - 1; i >= 0; i--) if (p.matcher(name(fs.get(i), true)).find()) { at = i; break; }
                        if (at >= 0) { kept++; int j = mode.equals("callees") ? at - 1 : at + 1;
                            seen.add(j >= 0 && j < fs.size() ? name(fs.get(at), true) + " / " + name(fs.get(j), true) : "-"); } break; }
                }
                for (String s : seen) c.merge(s, 1, Integer::sum);
            }
        }
        System.out.println("samples " + total + ", kept " + kept + ", truncated " + truncated);
        final int tt = total;
        c.entrySet().stream().sorted((x, y) -> y.getValue() - x.getValue()).limit(n)
            .forEach(e -> System.out.printf("%6d %5.1f%%  %s%n", e.getValue(), 100.0 * e.getValue() / tt, e.getKey()));
    }
}
