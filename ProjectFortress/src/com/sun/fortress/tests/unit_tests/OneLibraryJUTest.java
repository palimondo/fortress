package com.sun.fortress.tests.unit_tests;

import com.sun.fortress.repository.ProgramPartsJUTest;
import junit.framework.Test;
import junit.framework.TestSuite;

import java.io.IOException;

/** The .test files of ProjectFortress/one_library_tests, and the program parts of the one library. */
public class OneLibraryJUTest {
    public static void main(String[] args) throws IOException {
        junit.textui.TestRunner.run(suite());
    }

    public static Test suite() throws IOException {
        TestSuite suite = CompiledSuite.oneLibrary("testOneLibrary", true, "one_library_tests");
        suite.addTest(new TestSuite(ProgramPartsJUTest.class));
        return suite;
    }
}
