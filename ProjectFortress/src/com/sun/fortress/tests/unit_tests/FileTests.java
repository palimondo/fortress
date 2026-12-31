/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.tests.unit_tests;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.exceptions.FortressException;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.interpreter.Driver;
import com.sun.fortress.interpreter.evaluator.Init;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.repository.GraphRepository;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.StreamForwarder;
import com.sun.fortress.useful.StringMap;
import com.sun.fortress.useful.SysDescription;
import com.sun.fortress.useful.WireTappedPrintStream;
import edu.rice.cs.plt.iter.IterUtil;
import junit.framework.Test;
import junit.framework.TestCase;
import junit.framework.TestResult;
import junit.framework.TestSuite;

import java.io.*;
import java.util.*;
import java.util.function.BiPredicate;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class FileTests {

    /** What a compiled test asks for: commands that run in the suite's JVM, and the others. */
    private static final List<String> COMMANDS = Arrays.asList(
            "compile", "desugar", "link", "api", "parse", "disambiguate", "grammar", "typecheck", "unparse",
            "compare", "build");
    private static final List<String> SUPPORTED = Arrays.asList("run", "fss", "fsi");

    /**
     * The keys that are read of a compiled test's .test file, and of one beside a program that walk runs.  A compiled
     * test's name in capitals is a text that the file's other values use, as ${STATIC_TESTS_DIR}.  A check is read, and
     * an argument, where the file asks for its step.
     */
    private static final String CHECK =
            "_(out|err|exception)_(contains|WIcontains|does_not_contain|matches|WImatches|WCIequals|equals)";
    private static final Pattern COMPILED_KEY = Pattern.compile(
            "[A-Z_]+|tests|" + String.join("|", COMMANDS) + "|" + String.join("|", SUPPORTED) + "|" +
            "(?<step>" + String.join("|", COMMANDS) + "|run)" + CHECK + "|(?<run>arg[1-9][0-9]*|run_exits_nonzero)");
    private static final Pattern WALK_KEY = Pattern.compile("load" + CHECK);

    private static Properties readTestFile(File testFile) {
        Properties p = new Properties();
        try (InputStream in = new BufferedInputStream(new FileInputStream(testFile))) {
            p.load(in);
        }
        catch (IOException ex) {
            throw new RuntimeException("Cannot read " + testFile, ex);
        }
        return p;
    }

    private static boolean readOfCompiled(Properties p, String key) {
        Matcher m = COMPILED_KEY.matcher(key);
        if (!m.matches()) return false;
        String step = m.group("run") != null ? "run" : m.group("step");
        return step == null || p.getProperty(step) != null || p.getProperty(key).isEmpty();
    }

    /** A test that fails for the keys of a .test file that nothing reads, or null: the check of a misspelt one is never made. */
    private static Test unreadKeys(File testFile, BiPredicate<Properties, String> read) {
        Properties p = readTestFile(testFile);
        Set<String> unread = new TreeSet<String>(p.stringPropertyNames());
        unread.removeIf(key -> read.test(p, key));
        return unread.isEmpty() ? null : new TestCase(testFile.toString()) {
            @Override
            protected void runTest() {
                fail(testFile + ": nothing reads " + String.join(", ", unread));
            }
        };
    }

    private static String join(String dir, String file) {
        if (dir.length() == 0) return file;
        else return dir + "/" + file;
    }

    public static class BaseTest extends TestCase {
        /**
         * Directory-qualified file name
         */
        String f;
        /**
         * Just the directory.
         */
        String dir;
        /**
         * The name of the test.
         */
        String name;
        /**
         * The search path for analysis, compilation, etc.
         */
        String path;
        
        String whoami() {
            return getClass().getSimpleName() + " " + f;
        }

        /**
         * If true, only print test output for unexpected results.
         */
        final boolean unexpectedOnly;
        final boolean knownFailure;
        final boolean shouldFail;

        final boolean printSuccess;
        final boolean printFailure;

        public BaseTest(String _path,
                        String _dir,
                        String _name,
                        boolean unexpected_only,
                        boolean knownFailure,
                        boolean shouldFail) {
            super("testFile");
            this.f = join(_dir, _name);
            this.dir = _dir;
            this.path = _path;
            this.name = _name;
            this.unexpectedOnly = unexpected_only;

            this.printSuccess = !unexpected_only || knownFailure;
            this.printFailure = !unexpected_only || !knownFailure;
            this.knownFailure = knownFailure;
            this.shouldFail = shouldFail;
        }

        public String getName() {
            return f;
        }

        /**
         * Returns true if this test should be regarded as a "Failure",
         * regardless of the XXX test name or not.  This can be used to
         * test that a particular exception was thrown, for example; not only
         * should (say) XXXbadNumber thrown an exception, it should throw
         * a NumberFormatException.  Thus, the exc string could be tested
         * to see that it contains "NumberFormatException".
         *
         * @param out
         * @param err
         * @param exc
         * @return
         */
        public String testFailed(String out, String err, String exc) {
            return null;
        }

        /**
         * Looks for properties of the form
         * compile/link/run_
         * out/err/exceptions_
         * contains/matches/WImatches/equals/WCIequals,
         * returns true if an expected condition fails.
         *
         * @param pfx
         * @param props
         * @param out
         * @param err
         * @param exc
         * @return
         */
        protected String generalTestFailed(String pfx, StringMap props, String out, String err, String exc) {
            String s = null;

            if (s == null) s = generalTestFailed(pfx, props, "out", out);

            if (s == null) s = generalTestFailed(pfx, props, "err", err);

            if (s == null) s = generalTestFailed(pfx, props, "exception", exc);
            return s;

        }

        private String generalTestFailed(String pfx, StringMap props, String which, String contents) {
            String what;
            String test;

            boolean any_check = false;

            what = pfx + which + "_contains";
            test = props.get(what);
            test = ProjectProperties.get(test);
            if (test != null && test.length() > 0) {
                if (!contents.contains(test)) return what + "; expected\n" + test;
                any_check = true;
            }

            what = pfx + which + "_WIcontains";
            test = props.get(what);
            test = ProjectProperties.get(test);
            if (test != null && test.length() > 0) {
                String wi_contents = contents.replaceAll("\\s+", " ").trim();
                String wi_test = test.replaceAll("\\s+", " ").trim();
                if (!wi_contents.contains(wi_test)) return what + "; expected\n" + test;
                any_check = true;
            }

            what = pfx + which + "_does_not_contain";
            test = props.get(what);
            test = ProjectProperties.get(test);
            if (test != null && test.length() > 0) {
                if (contents.contains(test)) return what + "; expected\n" + test;
                any_check = true;
            }

            what = pfx + which + "_matches";
            test = props.get(what);
            test = ProjectProperties.get(test);
            if (test != null && test.length() > 0) {
                if (!contents.matches(test)) return what + "; expected\n" + test;
                any_check = true;
            }

            what = pfx + which + "_WImatches";
            test = props.get(what);
            test = ProjectProperties.get(test);
            if (test != null && test.length() > 0) {
                String wi_contents = contents.replaceAll("\\s+", " ").trim();
                if (!wi_contents.matches(test)) return what + "; expected\n" + test;
                any_check = true;
            }

            what = pfx + which + "_WCIequals";
            test = props.get(what);
            test = props.getCompletely(test);
            if (test != null && test.length() > 0) {
                String wci_contents = contents.replaceAll("\\s+", " ").trim();
                String wci_test = test.replaceAll("\\s+", " ").trim();
                if (!wci_contents.equalsIgnoreCase(wci_test)) return what + "; expected\n" + test;
                any_check = true;
            }

            what = pfx + which + "_equals";
            test = props.get(what);
            test = props.getCompletely(test);
            if (test != null && test.length() == 0) {
                if (contents.length() > 0) return what + "; expected nothing";
                any_check = true;
            }
            if (test != null && test.length() > 0) {

                String wi_contents = contents.replaceAll("[ \\\t]+", " ");
                String wi_test = test.replaceAll("[ \\\t]+", " ");
                // Convert Windows CRLF to UNIX LF
                wi_contents = wi_contents.replaceAll("\\\r\\\n", "\n");
                wi_test = wi_test.replaceAll("\\\r\\\n", "\n");
                // Convert Mac CR to UNIX LF
                wi_contents = wi_contents.replaceAll("\\\r", "\n");
                wi_test = wi_test.replaceAll("\\\r", "\n");

                if (!wi_contents.equals(wi_test)) {
                    if (wi_contents.trim().equals(wi_test.trim())) {
                        // It is a leading/trailing whitespace problem....
                        char c0 = wi_contents.charAt(0);
                        char t0 = wi_test.charAt(0);
                        char cN = wi_contents.charAt(wi_contents.length() - 1);
                        char tN = wi_test.charAt(wi_test.length() - 1);
                        String problem = "";
                        if (c0 == ' ' || c0 == '\n') {
                            if (t0 == ' ' || t0 == '\n') {

                            } else {
                                problem += "text began with unexpected whitespace";
                            }
                        } else {
                            if (t0 == ' ' || t0 == '\n') {
                                problem += "text began without expected whitespace";
                            } else {

                            }
                        }

                        String problemAnd = problem.length() > 0 ? problem + " and " : problem;

                        if (cN == ' ' || cN == '\n') {
                            if (tN == ' ' || tN == '\n') {

                            } else {
                                problem = problemAnd + "text ended with unexpected whitespace";
                            }
                        } else {
                            if (tN == ' ' || tN == '\n') {
                                problem = problemAnd + "text ended without expected whitespace";
                            } else {

                            }
                        }

                        return what + ": " + problem;
                    } else if (wi_contents.replaceAll("\\s+", " ").trim().equals(wi_test.replaceAll("\\s+",
                                                                                                    " ").trim())) {
                        String cL = wi_contents.replaceAll("\n[ \t]+", "\n").trim();
                        String cT = wi_contents.replaceAll("[ \t]+\n", "\n").trim();
                        String tL = wi_test.replaceAll("\n[ \t]+", "\n").trim();
                        String tT = wi_test.replaceAll("[ \t]+\n", "\n").trim();

                        if (cL.equals(tL)) return what + ": different LEADING whitespace on some line(s)";

                        else if (cT.equals(tT)) return what + ": different TRAILING whitespace on some line(s)";

                        else if (wi_contents.replaceAll("[ \\\t]*\\\n[ \\\t]*", "\n").trim().equals(wi_test.replaceAll(
                                "[ \\\t]*\\\n[ \\\t]*",
                                "\n").trim()))
                            return what + ": different LEADING AND TRAILING whitespace on some line(s)";

                        return what + ": some sort of an internal whitespace problem (linebreaks?)";
                    }
                    return what + "; expected\n" + test;
                }
                any_check = true;
            }

            if (!any_check && pfx.equals("run_") && which.equals("out")) {
                // If there is no check specified on run_out, demand that it
                // contain "pass" or "PASS".
                if (!(contents.contains("pass") || contents.contains("PASS"))) {
                    return "default check run_out_contains=PASS";
                }
            }

            return null;
        }

    }

    /**
     * For tests that are applied to a single source file (or are rooted at a
     * single source file), this takes care of checking for success/failure,
     * what is expected, printing, etc.
     */
    public abstract static class SourceFileTest extends BaseTest {
        public SourceFileTest(String path,
                              String d,
                              String s,
                              boolean unexpected_only,
                              boolean knownFailure,
                              boolean shouldFail) {
            super(path, d, s, unexpected_only, knownFailure, shouldFail);
        }

        public abstract String tag();

        public void testFile() throws Throwable {
            // Useful when a test is running forever
            //            System.out.println(this.name);
            //            System.out.flush();

            PrintStream oldOut = System.out;
            PrintStream oldErr = System.err;
            WireTappedPrintStream wt_err = WireTappedPrintStream.make(System.err, unexpectedOnly);
            WireTappedPrintStream wt_out = WireTappedPrintStream.make(System.out, unexpectedOnly);
            System.setErr(wt_err);
            System.setOut(wt_out);


            long start = System.nanoTime();
            //String fssFile = f + ".fss";
            int rc = 0;
            StringMap refusal = loadRefusalKeys();

            try {
                //BufferedReader in = null;
                try {
                    oldOut.print(" " + tag() + " ");
                    oldOut.print(f);
                    oldOut.print(" ");
                    oldOut.flush();
                    //in = Useful.utf8BufferedFileReader(fssFile);

                    rc = justTheTest();
                }
                finally {
                    System.setErr(oldErr);
                    System.setOut(oldOut);
                    //if (in != null)
                    //    in.close();
                }
            }
            catch (Throwable ex) {
                String outs = wt_out.getString();
                String errs = wt_err.getString();
                if (refusal != null) {
                    refusalVerdict(refusal, wt_err, wt_out, outs, errs, ex, true);
                    return;
                }
                String exFirstLine = ex.toString();
                String trueFailure = testFailed(outs, errs, exFirstLine);
                if (f.contains("XXX")) {
                    if (trueFailure != null) {
                        unexpectedExceptionBoilerplate(wt_err, wt_out, ex, " Did not satisfy " + trueFailure);
                        return;

                    } else {
                        // "Failed", but correctly
                        // !unexpectedOnly || expectFailure
                        wt_err.flush(printSuccess);
                        wt_out.flush(printSuccess);
                        int crLoc = exFirstLine.indexOf("\n");
                        if (crLoc == -1) crLoc = exFirstLine.length();
                        exFirstLine = exFirstLine.substring(0, crLoc);
                        if (printSuccess) System.out.println(exFirstLine);
                        System.out.println(" OK Saw expected exception");
                        return;
                    }
                } else {
                    unexpectedExceptionBoilerplate(wt_err, wt_out, ex, " UNEXPECTED exception ");
                    // return;
                }
            }
            finally {
                //fr.clear();
            }

            /* Come here IFF NO EXCEPTIONS, to analyze output */

            String outs = wt_out.getString();
            String errs = wt_err.getString();

            boolean anyFails = ! f.contains("QuickCheckTest") &&
                               (outs.contains("fail") || outs.contains("FAIL") ||
                                errs.contains("fail") || errs.contains("FAIL") ||
                                rc != 0);

            if (refusal != null) {
                refusalVerdict(refusal, wt_err, wt_out, outs, errs, null, anyFails);
                return;
            }

            String trueFailure = testFailed(outs, errs, "");

            if (shouldFail) {
                // NOTE expect to see this on STANDARD OUTPUT, not ERROR.
                if (anyFails && trueFailure == null) {
                    wt_err.flush(printSuccess);
                    wt_out.flush(printSuccess);
                    // Saw a failure, that is good.
                    System.out.println(" Saw expected failure");
                } else {
                    if (printFailure) System.out.println();
                    wt_err.flush(printFailure);
                    wt_out.flush(printFailure);
                    if (trueFailure != null) {
                        System.out.println(" Saw failure, but did not satisfy " + trueFailure);
                        // Expected exception, saw none.
                        fail("Saw wrong failure. " + whoami());
                    } else {
                        System.out.println(" Missing expected failure ");
                        // Expected exception, saw none.
                        fail("Expected failure or exception, saw none. " + whoami());
                    }
                }
            } else {
                // This logic is a little confusing.
                // Failure is failure.  TrueFailure contains the better message.
                if (anyFails && trueFailure == null) trueFailure = "FAIL or fail should not appear in output";

                long duration = (System.nanoTime() - start) / 1000000;
                System.out.println(trueFailure != null ? " FAIL" : " OK (time = " + duration + "ms)");
                wt_err.flush(trueFailure != null ? printFailure : printSuccess);
                wt_out.flush(trueFailure != null ? printFailure : printSuccess);

                assertTrue("Must satisfy " + trueFailure + " " + whoami(), trueFailure == null);

            }
        }

        /**
         * @param wt_err
         * @param wt_out
         * @param ex
         * @param s
         * @throws IOException
         */
        private void unexpectedExceptionBoilerplate(WireTappedPrintStream wt_err,
                                                    WireTappedPrintStream wt_out,
                                                    Throwable ex,
                                                    String s) throws IOException {
            if (printFailure) System.out.println();
            wt_err.flush(printFailure);
            wt_out.flush(printFailure);
            if (printFailure) {
                System.out.println(s);
                ex.printStackTrace();
                fail(whoami());
            } else {
                System.out.println(s);
                fail(ex.getMessage() + " " + whoami());
            }
        }

        abstract protected int justTheTest() throws FileNotFoundException, IOException, Throwable;

        /**
         * The keys by which this test names a refusal at load that it
         * expects, or null when it names none.
         */
        protected StringMap loadRefusalKeys() {
            return null;
        }

        /**
         * Whether ex was thrown while the program was loaded, before it ran.
         */
        protected boolean thrownAtLoad(Throwable ex) {
            return false;
        }

        /**
         * The verdict of a test that names a refusal at load (the load_
         * keys, read as generalTestFailed reads the compiled tests' keys).
         * A test succeeds when the program is refused at load and the
         * refusal satisfies its keys.  A plain test passes when it
         * succeeds.  An XXX test is the expected failure of that: it
         * passes when the program loads and runs without an exception
         * and without "fail" or "FAIL" in its output, and fails when the
         * program is refused as the keys name, or fails in any other way.
         * ex is the exception the program threw, or null.
         */
        private void refusalVerdict(StringMap keys,
                                    WireTappedPrintStream wt_err,
                                    WireTappedPrintStream wt_out,
                                    String outs,
                                    String errs,
                                    Throwable ex,
                                    boolean anyFails) throws IOException {
            String exc = ex == null ? "" : ex.toString();
            boolean atLoad = ex != null && thrownAtLoad(ex);
            String unmet = atLoad ? generalTestFailed("load_", keys, outs, errs, exc) : null;
            boolean refused = atLoad && unmet == null;
            boolean ranClean = ex == null && !anyFails;
            boolean passed = shouldFail ? ranClean : refused;
            if (passed) {
                wt_err.flush(printSuccess);
                wt_out.flush(printSuccess);
                System.out.println(shouldFail ?
                                   " Saw expected failure: loaded and ran, not refused at load" :
                                   " OK Saw expected refusal at load");
                return;
            }
            if (printFailure) System.out.println();
            wt_err.flush(printFailure);
            wt_out.flush(printFailure);
            String what;
            if (refused) what = "Refused at load as its keys name";
            else if (atLoad) what = "Refused at load, but did not satisfy " + unmet;
            else if (ex != null) what = "Failed after load";
            else if (anyFails) what = "Loaded and ran, and FAIL or fail appears in output";
            else what = "Missing expected refusal at load";
            System.out.println(" " + what);
            if (ex != null && printFailure) System.out.println(exc);
            fail(what + (shouldFail ? ", in an XXX test. " : ". ") + whoami());
        }

    }

    public static class TestTest extends BaseTest {

        private final StringMap props;

        public TestTest(StringMap _props,
                        String _path,
                        String _dir,
                        String _name,
                        boolean unexpected_only,
                        boolean knownFailure,
                        boolean shouldFail) {
            super(_path, _dir, _name, unexpected_only, knownFailure, shouldFail);
            this.props = _props;
        }

        public TestTest(StringMap props, TestTest existing) {
            super(existing.path, existing.dir, existing.name, existing.unexpectedOnly, existing.knownFailure, existing.shouldFail);
            this.props= new StringMap.ComposedMaps(props, existing.props);
        }
        
        static boolean whinedAboutTimingIssues = false;

        public void testFile() throws Throwable {
            String scriptName = ProjectProperties.FORTRESS_AUTOHOME + "/bin/fortress";
            //Runtime runtime = Runtime.getRuntime();
            String runner = props.get("run.script", "run");
            System.out.print(" " + runner + " ");
            System.out.print(f);
            System.out.print(" ");
            System.out.flush();

            ArrayList<String> commandAndArgs = new ArrayList<String>();
            commandAndArgs.add(scriptName);
            commandAndArgs.add("run");
            // A program that the .test file names by a path is run by its name, as fortress link P leaves it.
            commandAndArgs.add(name.substring(name.lastIndexOf('/') + 1));
            for (int i = 1; i < Integer.MAX_VALUE; i++) {
                String s = props.get("arg" + String.valueOf(i));
                if (s == null) {
                    break;
                }
                commandAndArgs.add(s);
            }


            ProcessBuilder pb = new ProcessBuilder(commandAndArgs);
            Map<String, String> env = pb.environment();
            if (!env.containsKey("FORTRESS_HOME")) {
                env.put("FORTRESS_HOME", ProjectProperties.FORTRESS_AUTOHOME);
            }

            long start_time = System.currentTimeMillis();

            Process p = pb.start();
            InputStream err = p.getErrorStream();
            InputStream out = p.getInputStream();
            OutputStream in = p.getOutputStream();
            in.close();

            ByteArrayOutputStream cached_err = new ByteArrayOutputStream();
            ByteArrayOutputStream cached_out = new ByteArrayOutputStream();

            StreamForwarder f_out = new StreamForwarder(out, cached_out, true);
            StreamForwarder f_err = new StreamForwarder(err, cached_err, true);

            f_out.join();
            f_err.join();
            int exitValue = p.waitFor();

            long stop_time = System.currentTimeMillis();


            System.out.print("(" + (stop_time - start_time) + "ms) ");

            String s_out = cached_out.toString();
            String s_err = cached_err.toString();

            // run_exits_nonzero=true: the run is to stop with a non-zero exit code,
            // as a program whose class fails to load does.
            boolean exitsNonzero = "true".equals(props.get("run_exits_nonzero"));
            boolean fail_exit = exitsNonzero ? exitValue == 0 : exitValue != 0;
            // We've decided that exit codes are definitive.
            boolean fail_out = false && s_out.contains("FAIL");
            boolean fail_err = false && s_err.contains("FAIL");
            boolean failed = fail_exit || fail_out || fail_err;
            String fail_cause = !failed ?
                                "" :
                                ((fail_exit ? (exitsNonzero ? "Exit code == 0" : "Exit code != 0") : "") + (fail_out ? " Stdout contained FAIL" : "") +
                                 (fail_err ? " Stderr contained FAIL" : "")).trim();

            String trueFailure = testFailed(s_out, s_err, "");

            if (trueFailure != null) {
                fail_cause = "Failed to satisfy " + trueFailure;
                failed = true;
            }

            if (!failed) {

                // check for timing constraint.
                String timingfile_name = join(dir, name) + ".timing";
                File timingfile = new File(timingfile_name);
                if (timingfile.exists()) {
                    // Only check timing constraint if file exists.
                    StringMap tprops = new StringMap.FromFileProps(timingfile_name);
                    tprops = ProjectProperties.composedWith(tprops);
                    String runTimings = tprops.get("timed", "false");

                    if (runTimings.equals("true")) {
                        String whoami = SysDescription.getSysDescription();
                        int timeLimit = tprops.getInt(whoami, -1);
                        if (timeLimit == -1) {
                            // Complain if machine type not listed
                            System.err.println(
                                    "machine type " + whoami + " not listed in timing file " + timingfile_name);
                        } else {
                            long elapsed = (stop_time - start_time);
                            if (timeLimit < elapsed) {
                                // Late answers are wrong.
                                fail_cause = "Failed timing deadline " + timeLimit + " for machine.type " + whoami +
                                             " from timing file " + timingfile_name + "; elapsed was " + elapsed;
                                failed = true;

                            } else {
                                // Time ok.
                            }
                        }
                    }

                }
            }

            // OY, pass/fail dsylexia here.

            if (failed && printFailure || !failed && printSuccess) {
                System.out.print(s_out);
                System.out.print(s_err);
            }

            if (trueFailure != null) {
                System.out.println("Failed to satisfy " + trueFailure);
                fail(whoami());

            } else if (shouldFail != failed) {
                System.out.println(failed ? "UNEXPECTED failure (" + fail_cause + ")" : "Did not see expected failure");
                fail(whoami());
            } else {
                System.out.println(failed ? "Saw expected failure (" + fail_cause + ")" : "Passed");
            }
        }

        public String testFailed(String out, String err, String exc) {
            return generalTestFailed("run_", props, out, err, exc);

        }
    }


    public static class ShellTest extends BaseTest {

        public ShellTest(String path, String d, String s, boolean unexpected_only, boolean knownFailure) {
            super(path, d, s, unexpected_only, knownFailure, s.startsWith("XXX"));
        }

        public void testFile() throws Throwable {
            String scriptName = f + ".sh";
            //Runtime runtime = Runtime.getRuntime();
            System.out.print("  ");
            System.out.print(f);
            System.out.print(" ");
            System.out.flush();

            ProcessBuilder pb = new ProcessBuilder(scriptName);
            Map<String, String> env = pb.environment();
            if (!env.containsKey("FORTRESS_HOME")) {
                env.put("FORTRESS_HOME", ProjectProperties.FORTRESS_AUTOHOME);
            }
            Process p = pb.start();
            InputStream err = p.getErrorStream();
            InputStream out = p.getInputStream();
            OutputStream in = p.getOutputStream();
            in.close();

            ByteArrayOutputStream cached_err = new ByteArrayOutputStream();
            ByteArrayOutputStream cached_out = new ByteArrayOutputStream();

            StreamForwarder f_out = new StreamForwarder(out, cached_out, true);
            StreamForwarder f_err = new StreamForwarder(err, cached_err, true);

            f_out.join();
            f_err.join();
            int exitValue = p.waitFor();
            String s_out = cached_out.toString();
            String s_err = cached_err.toString();

            boolean fail_exit = exitValue != 0;
            // We've decided that exit codes are definitive.
            boolean fail_out = false && s_out.contains("FAIL");
            boolean fail_err = false && s_err.contains("FAIL");
            boolean failed = fail_exit || fail_out || fail_err;
            String fail_cause = !failed ?
                                "" :
                                ((fail_exit ? "Exit code != 0" : "") + (fail_out ? " Stdout contained FAIL" : "") +
                                 (fail_err ? " Stderr contained FAIL" : "")).trim();

            if (failed && printFailure || !failed && printSuccess) {
                System.out.print(s_out);
                System.out.print(s_err);
            }

            if (shouldFail != failed) {
                System.out.println(failed ? "UNEXPECTED failure (" + fail_cause + ")" : "Did not see expected failure");
                fail();
            } else {
                System.out.println(failed ? "Saw expected failure (" + fail_cause + ")" : "Passed");
            }
        }
    }

    private static String makeTestFileName(String name) {
        if (name.endsWith(".fss") || name.endsWith(".fsi")) {
            return name;
        } else return name + ".fss";
    }

    public static class CommandTest extends SourceFileTest {
        private final String command;
        private final StringMap props;
        
        String whoami() { return command; }

        public CommandTest(String command,
                           StringMap props,
                           String path,
                           String d,
                           String s,
                           boolean unexpected_only,
                           boolean knownFailure,
                           boolean shouldFail) {
            super(path, d, s, unexpected_only, knownFailure, shouldFail);
            this.command = command;
            this.props = props;
        }

        @Override
        protected int justTheTest() throws FileNotFoundException, IOException, Throwable {
            String[] tokens = new String[]{command, join(dir, makeTestFileName(name))};
            int rc = com.sun.fortress.Shell.subMain(tokens);
            return rc;

        }

        @Override
        public String tag() {
            // TODO Auto-generated method stub
            return command;
        }

        public String testFailed(String out, String err, String exc) {
            return generalTestFailed(command + "_", props, out, err, exc);
        }

    }

    public static class InterpreterTest extends SourceFileTest {

        public InterpreterTest(String path, String d, String s, boolean unexpected_only, boolean knownFailure) {
            super(path, d, s, unexpected_only, knownFailure, s.startsWith("XXX"));
        }


        /**
         * @param repository
         * @param apiname
         * @throws FileNotFoundException
         * @throws IOException
         * @throws Throwable
         */
        protected int justTheTest() throws FileNotFoundException, IOException, Throwable {
            Shell.setScala(false);
            String s = f.replaceFirst(".*/", "");
            APIName apiname = NodeFactory.makeAPIName(NodeFactory.testSpan, s);
            GraphRepository repository =
                    Shell.specificInterpreterRepository(ProjectProperties.SOURCE_PATH.prepend(path));

            ComponentIndex ci = repository.getLinkedComponent(apiname);

            //Option<CompilationUnit> _p = ASTIO.parseToJavaAst(fssFile, in, false);

            {
                //Component p = (Component) ci.ast();

                // oldOut.print(" RUNNING"); oldOut.flush();
                if (!unexpectedOnly) System.out.println();
                // A demo file requiring arguments
                if (name.equals("tennisRanking")) {
                    ArrayList<String> args = new ArrayList<String>();
                    args.add(dir + "/tennis050307");
                    args.add(dir + "/tennis051707");
                    args.add(dir + "/tennisGames");
                    Driver.runProgram(repository, ci, args);
                }
                // Test files requiring "test" command
                else if (name.equals("XXXTestTest") || name.equals("natInference0") || name.equals("testTest1") ||
                         name.equals("testTest2")) {
                    Driver.runTests(repository, ci, false);
                } else {
                    Driver.runProgram(repository, ci, new ArrayList<String>());
                }
            }
            return 0;
        }


        @Override
        public String tag() {
            // TODO Auto-generated method stub
            return "interpret";
        }

        /**
         * The load_ keys of the file name.test beside name.fss, in the
         * format of the compiled tests' .test files, or null when there is
         * no such file or it has no load_ key.
         */
        @Override
        protected StringMap loadRefusalKeys() {
            File keyFile = new File(path, name + ".test");
            if (!keyFile.isFile()) return null;
            Properties p = readTestFile(keyFile);
            Map<String, String> keys = new HashMap<String, String>();
            for (String k : p.stringPropertyNames()) {
                if (k.startsWith("load_")) keys.put(k, p.getProperty(k));
            }
            if (keys.isEmpty()) return null;
            return ProjectProperties.composedWith(new StringMap.FromMap(keys));
        }

        /**
         * Thrown while the interpreter built the program's environments
         * (Driver.evalComponent), where it checks the program at load, or a
         * static error of the phases, which refuse the program before that.
         * The parse, its syntax check among it, reports its static errors in
         * one exception that holds them (GraphRepository.syntaxExpand).
         */
        @Override
        protected boolean thrownAtLoad(Throwable ex) {
            Set<Throwable> seen = new HashSet<Throwable>();
            for (Throwable t = ex; t != null && seen.add(t); t = t.getCause()) {
                if (t instanceof StaticError) return true;
                if (t instanceof FortressException) {
                    Iterable<? extends StaticError> errors = ((FortressException) t).getStaticErrors();
                    if (errors != null && errors.iterator().hasNext()) return true;
                }
                for (StackTraceElement e : t.getStackTrace()) {
                    if (e.getClassName().equals(Driver.class.getName()) && e.getMethodName().equals("evalComponent"))
                        return true;
                }
            }
            return false;
        }

    }

    public static void main(String[] args) throws IOException {
        junit.textui.TestRunner.run(FileTests.interpreterSuite("shelltests", true, false));
        junit.textui.TestRunner.run(FileTests.interpreterSuite("tests", true, false));
        junit.textui.TestRunner.run(FileTests.interpreterSuite("not_passing_yet", false, true));
    }

    public static TestSuite interpreterSuite(String dir_name, boolean failsOnly, boolean expect_failure) throws
                                                                                                         IOException {

        TestSuite suite = new TestSuite("Runs all tests in " + dir_name) {
            public void run(TestResult result) {
                super.run(result);
                Init.allowForLeakChecks();
            }
        };

        String dirname = ProjectProperties.backslashToSlash(dir_name);
        File dir = directoryAsFile(dirname);
        System.err.println(dir);

        /* Many lines of random number generator seed nonsense. */

        Iterable<String> shuffled = shuffledFileList(dir, true);

        /* Optional sharding: -Dfortress.suite.shard=i/n keeps only every n-th
           test (by sorted index, offset i), so n JVMs can split the suite. */
        String shard = ProjectProperties.get("fortress.suite.shard", "");
        if (shard.length() > 0) {
            int slash = shard.indexOf('/');
            int shardIndex = Integer.parseInt(shard.substring(0, slash));
            int shardCount = Integer.parseInt(shard.substring(slash + 1));
            List<String> names = new ArrayList<String>();
            for (String s : shuffled) names.add(s);
            Collections.sort(names);
            List<String> kept = new ArrayList<String>();
            for (int j = 0; j < names.size(); j++) {
                if (j % shardCount == shardIndex) kept.add(names.get(j));
            }
            System.err.println("Shard " + shardIndex + "/" + shardCount + ": " + kept.size() + " of " + names.size() + " files");
            shuffled = kept;
        }

        int testCount = testCount();
        int i = testCount;

        for (String s : shuffled) {
            if (i <= 0) {
                System.out.println("Early testing exit after " + testCount + " tests");
                break;
            }
            boolean decrement = true;
            if (s.endsWith("Syntax.fss") || s.endsWith("DynamicSemantics.fss") ||
                s.endsWith("Satisfiability.fss") || s.contains("GenomeUtil")) {
                System.out.println("Not compiling file " + s);
                decrement = false;
            } else if (!s.startsWith(".")) {
                if (s.endsWith(".fss")) {
                    int l = s.lastIndexOf(".fss");
                    String testname = s.substring(0, l);
                    suite.addTest(new InterpreterTest(dir.getCanonicalPath(),
                                                      dirname,
                                                      testname,
                                                      failsOnly,
                                                      expect_failure));
                    File keyFile = new File(dir, testname + ".test");
                    Test unread = keyFile.isFile() ? unreadKeys(keyFile, (p, key) -> WALK_KEY.matcher(key).matches()) : null;
                    if (unread != null) suite.addTest(unread);
                } else if (s.endsWith(".sh")) {
                    int l = s.lastIndexOf(".sh");
                    String testname = s.substring(0, l);
                    suite.addTest(new ShellTest(dir.getCanonicalPath(), dirname, testname, failsOnly, expect_failure));
                } else {
                    System.out.println("Not compiling file " + s);
                    decrement = false;
                }
            }

            if (decrement) {
                i--;
            }

        }
        return suite;
    }

    /**
     * Generates a suite of tests from directory dir_name, using "foo.test" files
     * to determine the content of the test.  failsOnly means to only print failing
     * tests (either normal tests that fail, or XXX tests that succeed).
     * <p/>
     * WARNING: expect_failure  is not treated consistently.
     * <p/>
     * It either means, "the test fails, and that is a good thing",
     * or it means, "the test fails, it is a bad thing, but we are working on it
     * and do not want to be bothered by something we already know is a problem".
     *
     * @param dir_name_from_user
     * @param failsOnly
     * @param expect_failure
     * @return
     * @throws IOException
     */
    public static TestSuite compilerSuite(String dir_name_from_user,
                                          boolean shuffle,
                                          boolean failsOnly,
                                          boolean expect_failure) throws IOException {

        String dir_name_slashes_normalized = ProjectProperties.backslashToSlash(dir_name_from_user);
        File dir = directoryAsFile(dir_name_slashes_normalized);
        System.err.println(dir);
        String dir_name_canonical = dir.getCanonicalPath();

        /* Many lines of random number generator seed nonsense. */

        Iterable<String> shuffled = shuffledFileList(dir, shuffle);

        return suiteFromListOfFiles(shuffled,
                                    dir_name_from_user,
                                    dir_name_slashes_normalized,
                                    dir_name_canonical,
                                    failsOnly,
                                    expect_failure);
    }

    /**
     * @param shuffled
     * @param dir_name_from_user
     * @param dir_name_slashes_normalized
     * @param dir_name_canonical
     * @param failsOnly
     * @param expect_failure
     * @return
     * @throws IOException
     */
    public static TestSuite suiteFromListOfFiles(Iterable<String> shuffled,
                                                 String dir_name_from_user,
                                                 String dir_name_slashes_normalized,
                                                 String dir_name_canonical,
                                                 boolean failsOnly,
                                                 boolean expect_failure) throws IOException {
        int testCount = testCount();
        int i = testCount;

        TestSuite suite = new TestSuite("Runs all tests in " + dir_name_from_user) {
            public void run(TestResult result) {
                super.run(result);
                Init.allowForLeakChecks();
            }
        };

        List<Test> commandTests = new ArrayList<Test>();
        List<Test> runTests = new ArrayList<Test>();

        for (String s : shuffled) {
            int slashi = s.lastIndexOf('/');
            if (slashi != -1) {
                String candidatedir = s.substring(0, slashi);
                s = s.substring(slashi + 1);
                //dir_name_from_user = candidatedir;
                dir_name_slashes_normalized = candidatedir;
                dir_name_canonical = directoryAsFile(dir_name_slashes_normalized).getCanonicalPath();
            }


            if (i <= 0) {
                System.out.println("Early testing exit after " + testCount + " tests");
                break;
            }
            boolean decrement = true;
            boolean shouldFail = s.startsWith("XXX");

            if (s.endsWith(".fss") || s.endsWith(".fsi")) {
                // do nothing
                decrement = false;
            } else if (!s.startsWith(".")) {
                if (s.endsWith(".sh")) {
                    int l = s.lastIndexOf(".sh");
                    String testname = s.substring(0, l);
                    suite.addTest(new ShellTest(dir_name_canonical,
                                                dir_name_slashes_normalized,
                                                testname,
                                                failsOnly,
                                                expect_failure));
                } else if (s.endsWith(".test")) { // need to define the test of tests.
                    String propFileName = join(dir_name_canonical, s);
                    StringMap props = new StringMap.FromFileProps(propFileName);
                    if (props.isEmpty()) {
                        throw new java.io.FileNotFoundException("File not found or empty: "+propFileName);
                    }
                    props = ProjectProperties.composedWith(props);

                    int l = s.lastIndexOf(".test");
                    String testname = s.substring(0, l);
                    Test unread = unreadKeys(new File(propFileName), FileTests::readOfCompiled);
                    if (unread != null) commandTests.add(unread);

                    String testNames = props.get("tests");
                    if (testNames == null) testNames = "";
                    else testNames = testNames.trim();

                    if (testNames.length() > 0) {
                        StringTokenizer st = new StringTokenizer(testNames);
                        while (st.hasMoreTokens()) {
                            String token = st.nextToken();
                            standardCompilerTests(props,
                                                  dir_name_canonical,
                                                  dir_name_slashes_normalized,
                                                  token,
                                                  expect_failure,
                                                  shouldFail,
                                                  failsOnly,
                                                  commandTests,
                                                  runTests);
                        }
                    } else {
                        standardCompilerTests(props,
                                              dir_name_canonical,
                                              dir_name_slashes_normalized,
                                              testname,
                                              expect_failure,
                                              shouldFail,
                                              failsOnly,
                                              commandTests,
                                              runTests);
                    }
                } else {
                    System.out.println("Not compiling file " + s);
                    decrement = false;
                }
            }

            if (decrement) {
                i--;
            }

        }
        // Do all the larger tests
        if (i > 0) {
            for (Test test : commandTests) {
                suite.addTest(test);
            }

            for (Test test : runTests) {
                suite.addTest(test);
            }
            
            if (! ProjectProperties.getBoolean("fortress.unittests.noopt", false)) {

                if (runTests.size() > 0) {
                    // Run the bytecode optimizer as a test.
                    suite.addTest(new ShellTest(ProjectProperties.FORTRESS_AUTOHOME+"/bin", ProjectProperties.FORTRESS_AUTOHOME+"/bin", "BytecodeOptimizeEverything", failsOnly, expect_failure));
                    for (Test test : runTests) {
                        if (test instanceof TestTest) {
                            suite.addTest(new TestTest(new StringMap.FromPair("run.script", "runOpt"), (TestTest) test));
                        }
                    }
                }
            }
        }
        return suite;
    }

    /**
     * @param props
     * @param dir
     * @param dirname
     * @param testname
     * @param expect_not_passing Test does not pass yet
     * @param shouldFail         Test passes, if and only if it fails (e.g., is an error printed?)
     * @param failsOnly
     * @param commandTests
     * @param runTests
     * @throws IOException
     */
    private static void standardCompilerTests(StringMap props,
                                              String canonicalDirName,
                                              String dirname,
                                              String testname,
                                              boolean expect_not_passing,
                                              boolean shouldFail,
                                              boolean failsOnly,
                                              List<Test> commandTests,
                                              List<Test> runTests) throws IOException {
        boolean found = false;
        for (String c : COMMANDS) {
            if (props.get(c) != null) {
                commandTests.add(new CommandTest(c,
                                                 props,
                                                 canonicalDirName,
                                                 dirname,
                                                 testname,
                                                 failsOnly,
                                                 expect_not_passing,
                                                 shouldFail));
                found = true;
            }
        }
        if (props.get("run") != null) runTests.add(new TestTest(props,
                                                                canonicalDirName,
                                                                dirname,
                                                                testname,
                                                                failsOnly,
                                                                expect_not_passing,
                                                                shouldFail));
        for (String c : SUPPORTED) {
            if (props.get(c) != null) found = true;
        }
        if (!found) {
            throw new IllegalArgumentException("No supported tests found in " +
                                               dirname + "/" + testname);
        }
    }

    /**
     * @param dirname
     * @return
     * @throws FileNotFoundException
     */
    private static File directoryAsFile(String dirname) throws FileNotFoundException {
        File dir = new File(dirname);
        if (!dir.exists()) {
            System.err.println(dirname + " does not exist");
            throw new FileNotFoundException(dirname);
        }
        if (!dir.isDirectory()) {
            System.err.println(dirname + " exists but is not a directory");
            throw new IllegalArgumentException(dirname);
        }
        return dir;
    }

    /**
     * @return
     */
    private static int testCount() {
        int testCount = Integer.MAX_VALUE;
        try {
            testCount = ProjectProperties.getInt("fortress.unittests.count", Integer.MAX_VALUE);
        }
        catch (NumberFormatException ex) {
            System.err.println("Failed to translate property fortress.unittests.count as an int, string = " +
                               ProjectProperties.get("fortress.unittests.count"));
            System.err.println("Expected a number in the form DIGITS (base 10) or DIGITS_BASE");
        }

        /* Limited testing count, such as it is. */
        if (testCount != Integer.MAX_VALUE) System.err.println("Test count = " + testCount);
        return testCount;
    }

    private static long default_seed = System.currentTimeMillis();

    /**
     * @param files
     * @return
     */
    private static Iterable<String> shuffledFileList(File dir, boolean shuffle) {
        String[] files = dir.list();

        long seed = default_seed;
        try {
            seed = ProjectProperties.getLong("fortress.unittests.seed", default_seed);
        }
        catch (NumberFormatException ex) {
            System.err.println(
                    "Failed to translate property fortress.unittests.seed as a long, string = " + ProjectProperties.get(
                            "fortress.unittests.seed"));
            System.err.println("Expected a number in the form DIGITS (base 10) or DIGITS_BASE");
        }
        Random random = new java.util.Random(seed);

        Iterable<String> shuffled = shuffle ? IterUtil.shuffle(Arrays.asList(files), random) : Arrays.asList(files);

        System.err.println("Test shuffling seed env var = FORTRESS_UNITTESTS_SEED=" + Long.toHexString(seed) + "_16");
        return shuffled;
    }
}
