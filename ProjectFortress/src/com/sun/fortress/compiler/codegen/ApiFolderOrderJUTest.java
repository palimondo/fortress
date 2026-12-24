package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.nio.file.Files;
import java.util.Map;

import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A program that imports two apis compiles to the same class files, or gets the same refusal, whichever of the two folders in which they lie comes first by name: a folder has no part in the order of declarations. */
public class ApiFolderOrderJUTest extends TestCaseWrapper {

    private static File file(File dir, String name, String... lines) throws Exception {
        File f = new File(dir, name);
        Files.writeString(f.toPath(), String.join("\n", lines) + "\n");
        return f;
    }

    /** The errors of the program's compile where the first api lies in the folder firstIn and the second in secondIn, all in a new folder. */
    private static String compile(String component, String[] program, String[] first, String firstIn,
                                  String[] second, String secondIn) throws Throwable {
        File dir = new File(System.getProperty("java.io.tmpdir"), component + "-" + System.nanoTime());
        File a = new File(dir, firstIn), b = new File(dir, secondIn);
        assertTrue("the folders", a.mkdirs() && b.mkdirs());
        File api = file(a, component + "A.fsi", first);
        file(b, component + "B.fsi", second);
        file(dir, component + ".fss", program);
        // The command compile, which sets the switches of a compile.  It searches the folder of its file alone, so
        // that the program, whose apis lie in two others, is compiled over a path of its own.
        assertEquals("the compile of the first api", 0, com.sun.fortress.Shell.subMain(new String[] { "compile", api.getPath() }));
        StringBuilder errors = new StringBuilder();
        for (StaticError e : com.sun.fortress.Shell.compilerPhases(
                 ProjectProperties.SOURCE_PATH.prepend(b).prepend(a).prepend(dir), component + ".fss"))
            errors.append(e).append("\n");
        return errors.toString();
    }

    private static Map<String, String> compiled(String component, String[] program, String[] first, String firstIn,
                                                String[] second, String secondIn) throws Throwable {
        assertEquals("the compile's errors", "", compile(component, program, first, firstIn, second, secondIn));
        return SiblingFolderJUTest.filesOf(component);
    }

    private static void assertNoPartOfTheFolders(String component, String[] program, String[] first, String[] second) throws Throwable {
        SiblingFolderJUTest.assertSame(compiled(component, program, first, "one", second, "two"),
                                       compiled(component, program, first, "two", second, "one"));
    }

    /** The bridges of an object's method, one for each trait that it narrows. */
    public void testBridgesOfTwoApis() throws Throwable {
        String c = "ApiFolderBridges";
        assertNoPartOfTheFolders(c,
            new String[] { "component " + c, "import " + c + "A.{ Ka }", "import " + c + "B.{ Kb }", "export Executable",
                           "object O extends { Ka, Kb }", "  m(): O = O", "end",
                           "run(): () = println(\"PASS\")", "end" },
            new String[] { "api " + c + "A", "trait Ka", "  m(): Ka", "end", "end" },
            new String[] { "api " + c + "B", "trait Kb", "  m(): Kb", "end", "end" });
    }

    /** A call of two declarations of which none is the more specific, and whose overlap a third declaration covers. */
    public void testTiedCallOfTwoApis() throws Throwable {
        String c = "ApiFolderTie";
        assertNoPartOfTheFolders(c,
            new String[] { "component " + c, "import " + c + "A.{...}", "import " + c + "B.{...}", "export Executable",
                           "call(m: Both): String = choose(m)",
                           "run(): () = println(\"PASS\")", "end" },
            new String[] { "api " + c + "A", "trait Left comprises { OnlyLeft, Low } end", "trait Right comprises { Low, OnlyRight } end",
                           "trait OnlyLeft extends Left excludes OnlyRight end", "trait OnlyRight extends Right end",
                           "trait Both extends { Left, Right } comprises { Low } end", "trait Low extends Both end",
                           "choose(x: Left): String", "end" },
            new String[] { "api " + c + "B", "import " + c + "A.{...} except { choose }",
                           "choose(x: Right): String", "choose(x: Low): String", "end" });
    }

    /** The refusal of two declarations of one domain, which prints it as the first of them writes it. */
    public void testDuplicatesOfTwoApis() throws Throwable {
        String c = "ApiFolderDuplicates";
        String[] program = { "component " + c, "import " + c + "A.{...}", "import " + c + "B.{...}", "export Executable",
                             "run(): () = println(\"PASS\")", "end" };
        String[] first = { "api " + c + "A", "pick[\\Ta extends Object\\](x: Ta): String", "end" };
        String[] second = { "api " + c + "B", "pick[\\Tb extends Object\\](x: Tb): String", "end" };
        String refusal = "There are multiple declarations of pick with the same parameter type: Ta";
        for (String[] in : new String[][] { { "one", "two" }, { "two", "one" } }) {
            String errors = compile(c, program, first, in[0], second, in[1]);
            assertTrue("the refusal with the first api in the folder " + in[0] + ": " + errors, errors.contains(refusal));
        }
    }
}
