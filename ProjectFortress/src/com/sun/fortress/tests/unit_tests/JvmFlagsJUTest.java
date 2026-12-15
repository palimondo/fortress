package com.sun.fortress.tests.unit_tests;

import java.io.File;
import java.lang.management.ManagementFactory;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.regex.Pattern;

import com.sun.management.HotSpotDiagnosticMXBean;
import junit.framework.TestCase;

import com.sun.fortress.repository.ProjectProperties;

/* Compact object headers are on in the suite's own JVM and in the JVMs of bin/fortress (walk, compile) and of
   bin/fortress run, also where the caller sets JAVA_FLAGS. */
public class JvmFlagsJUTest extends TestCase {

    private static final Pattern ON =
        Pattern.compile("(?m)^\\s*bool UseCompactObjectHeaders\\s*= true\\b");

    public void testSuiteJvm() {
        HotSpotDiagnosticMXBean hs = ManagementFactory.getPlatformMXBean(HotSpotDiagnosticMXBean.class);
        assertEquals("UseCompactObjectHeaders in this JVM", "true",
                     hs.getVMOption("UseCompactObjectHeaders").getValue());
    }

    private static String flagsOf(String javaFlags, String... args) throws Exception {
        List<String> cmd = new ArrayList<String>();
        cmd.add(ProjectProperties.FORTRESS_AUTOHOME + File.separator + "bin" + File.separator + "fortress");
        for (String a : args) cmd.add(a);
        ProcessBuilder pb = new ProcessBuilder(cmd);
        Map<String, String> env = pb.environment();
        env.put("FORTRESS_HOME", ProjectProperties.FORTRESS_AUTOHOME);
        if (javaFlags == null) env.remove("JAVA_FLAGS"); else env.put("JAVA_FLAGS", javaFlags);
        String opts = env.get("_JAVA_OPTIONS");
        env.put("_JAVA_OPTIONS", (opts == null ? "" : opts + " ") + "-XX:+PrintFlagsFinal");
        pb.redirectErrorStream(true);
        Process p = pb.start();
        String out = new String(p.getInputStream().readAllBytes(), StandardCharsets.UTF_8);
        p.waitFor();
        return out;
    }

    private static void assertOn(String what, String out) {
        assertTrue(what + ": UseCompactObjectHeaders is not true", ON.matcher(out).find());
    }

    public void testFortressScriptDefaultFlags() throws Exception {
        assertOn("bin/fortress help, JAVA_FLAGS unset", flagsOf(null, "help"));
    }

    public void testFortressScriptCallerFlags() throws Exception {
        assertOn("bin/fortress help, JAVA_FLAGS set", flagsOf("-Xmx256m -Xss32m", "help"));
    }

    public void testRunScriptDefaultFlags() throws Exception {
        assertOn("bin/fortress run, JAVA_FLAGS unset", flagsOf(null, "run", "NoSuchProgram"));
    }

    public void testRunScriptCallerFlags() throws Exception {
        assertOn("bin/fortress run, JAVA_FLAGS set", flagsOf("-Xmx256m -Xss32m", "run", "NoSuchProgram"));
    }
}
