/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.tests.unit_tests;

import junit.framework.Test;

import java.io.IOException;

public class CompilerJUTest {
    public static void main(String[] args) throws IOException {
        junit.textui.TestRunner.run(suite());
    }

    public static Test suite() throws IOException {
        return CompiledSuite.oneLibrary("testCompiler", true, "compiler_tests", "parser_tests");
    }
}
