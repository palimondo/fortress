package com.sun.fortress.tests.unit_tests;

import junit.framework.Test;

import java.io.IOException;

/**
 * The .test files of ProjectFortress/prelude_tests, which test the compiler's prelude itself or stand on what only it
 * declares.  They go with it.
 */
public class PreludeJUTest {
    public static void main(String[] args) throws IOException {
        junit.textui.TestRunner.run(suite());
    }

    public static Test suite() throws IOException {
        return CompiledSuite.prelude("testPrelude", true, "prelude_tests");
    }
}
