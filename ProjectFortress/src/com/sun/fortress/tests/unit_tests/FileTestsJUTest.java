package com.sun.fortress.tests.unit_tests;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.Collections;

import com.sun.fortress.useful.StringMap;
import junit.framework.Test;
import junit.framework.TestCase;
import junit.framework.TestFailure;
import junit.framework.TestResult;
import junit.framework.TestSuite;

/** A key of a .test file that the harness does not read, as a misspelt check, is a failing test that names it. */
public class FileTestsJUTest extends TestCase {
    private File dir;

    @Override
    protected void setUp() throws IOException {
        dir = Files.createTempDirectory("FileTestsJUTest").toFile();
    }

    @Override
    protected void tearDown() {
        for (File f : dir.listFiles()) f.delete();
        dir.delete();
    }

    private void write(String name, String... lines) throws IOException {
        Files.write(new File(dir, name).toPath(), String.join("\n", lines).getBytes("UTF-8"));
    }

    /** fss is a step that runs nothing, so what the suite holds is what the keys gave. */
    private TestSuite compiled(String... lines) throws IOException {
        write("P.test", lines);
        String d = dir.getCanonicalPath();
        return FileTests.suiteFromListOfFiles(Collections.singletonList("P.test"), d, d, d, true, false);
    }

    private static void assertFails(String message, Test test) {
        TestResult result = new TestResult();
        test.run(result);
        assertEquals(1, result.failureCount());
        String said = ((TestFailure) result.failures().nextElement()).exceptionMessage();
        assertTrue(said, said.endsWith(message));
    }

    public void testMisspeltKeyOfACompiledTest() throws IOException {
        assertFails("P.test: nothing reads run_out_contians", compiled("tests=P", "fss", "run_out_contians=goodbye"));
    }

    /** A value that is not continued, whose next line is a key therefore. */
    public void testLineOfAnEndedValue() throws IOException {
        assertFails("P.test: nothing reads Compiled2", compiled("tests=P", "Compiled2", "fss"));
    }

    public void testKeysThatAreRead() throws IOException {
        TestSuite suite = compiled("DIR=there", "tests=P", "run", "arg1=a", "run_exits_nonzero=true", "run_err_WImatches=${DIR}");
        assertTrue(suite.testCount() > 0);
        for (int i = 0; i < suite.testCount(); i++) assertFalse(((TestCase) suite.testAt(i)).getName().endsWith("P.test"));
    }

    /** What a file says of a step that it does not ask for is never looked at.  An empty value says nothing. */
    public void testCheckOfAStepThatTheFileDoesNotAskFor() throws IOException {
        TestSuite suite = compiled("tests=P", "fss", "fss_out_contains=a", "arg1=a", "run_exits_nonzero=true", "run_out_contains=goodbye", "run_err_contains=");
        assertFails("P.test: nothing reads arg1, fss_out_contains, run_exits_nonzero, run_out_contains", suite);
    }

    /** compile_out_equals= says that the compile prints nothing. */
    public void testEqualsNothing() throws IOException {
        StringMap keys = new StringMap.FromMap(Collections.singletonMap("compile_out_equals", ""));
        String d = dir.getCanonicalPath();
        FileTests.CommandTest compile = new FileTests.CommandTest("compile", keys, d, "P", "P", true, false, false);
        assertNull(compile.testFailed("", "", ""));
        assertEquals("compile_out_equals; expected nothing", compile.testFailed("goodbye", "", ""));
    }

    public void testKeyThatWalkDoesNotRead() throws IOException {
        write("P.fss", "");
        write("P.test", "load_exception_contains=a", "run_out_contains=b");
        TestSuite suite = FileTests.interpreterSuite(dir.getCanonicalPath(), true, false);
        assertEquals(2, suite.testCount());
        assertFails("P.test: nothing reads run_out_contains", suite.testAt(1));
        write("P.test", "load_exception_contains=a");
        assertEquals(1, FileTests.interpreterSuite(dir.getCanonicalPath(), true, false).testCount());
    }
}
