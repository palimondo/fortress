package com.sun.fortress.tests.unit_tests;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.WellKnownNames;
import com.sun.fortress.repository.ProjectProperties;
import junit.framework.TestCase;
import junit.framework.TestSuite;

import java.io.File;
import java.io.IOException;
import java.util.Collections;

/**
 * The .test files of some folders of ProjectFortress, compiled and run against the library for which they are
 * written.  FORTRESS_LIBRARY selects the library of the whole JVM, so under the other one the suite is one failing
 * test that says so.
 */
class CompiledSuite {
    /** Against the one library, as ant's target runs them. */
    static TestSuite oneLibrary(String target, boolean shuffle, String... folders) throws IOException {
        if (!WellKnownNames.compiledPathUsesOneLibrary) return unselected("FORTRESS_LIBRARY=one selects the one library", target, folders);
        TestSuite suite = suite(folders);
        // The one library's components compile first, before any other test's compile in this JVM.
        String components = ProjectProperties.BASEDIR + "one_library_tests";
        suite.addTest(FileTests.suiteFromListOfFiles(Collections.singletonList("OneLibraryComponents.test"), components, components,
                                                     new File(components).getCanonicalPath(), failsOnly(), false));
        return add(suite, shuffle, folders);
    }

    /** Against the compiler's prelude, as ant's target runs them. */
    static TestSuite prelude(String target, boolean shuffle, String... folders) throws IOException {
        if (WellKnownNames.compiledPathUsesOneLibrary) return unselected("FORTRESS_LIBRARY is not one, so that the prelude is read", target, folders);
        return add(suite(folders), shuffle, folders);
    }

    private static TestSuite suite(String... folders) throws IOException {
        // Make sure there are no compiled files from earlier tests lurking in the
        // repository, unless the harness has already emptied the caches for the run.
        if (ProjectProperties.getBoolean("fortress.junit.reset", true)) Shell.resetRepository();
        return new TestSuite("Test all .test files in ProjectFortress: " + String.join(", ", folders));
    }

    private static TestSuite add(TestSuite suite, boolean shuffle, String... folders) throws IOException {
        for (String folder : folders)
            suite.addTest(FileTests.compilerSuite(ProjectProperties.BASEDIR + folder, shuffle, failsOnly(), false));
        return suite;
    }

    private static boolean failsOnly() {
        return !ProjectProperties.getBoolean("fortress.junit.verbose", false);
    }

    private static TestSuite unselected(final String where, final String target, String... folders) {
        final String names = String.join(", ", folders);
        TestSuite unselected = new TestSuite(names + " without the selection of its library");
        unselected.addTest(new TestCase("librarySelected") {
            @Override
            protected void runTest() {
                fail(names + ": runs only where " + where + ", as ant " + target + " does");
            }
        });
        return unselected;
    }
}
