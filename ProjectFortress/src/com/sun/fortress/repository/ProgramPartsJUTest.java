package com.sun.fortress.repository;

import static com.sun.fortress.repository.ComponentStoreJUTest.bin;
import static com.sun.fortress.repository.ComponentStoreJUTest.compiles;
import static com.sun.fortress.repository.ComponentStoreJUTest.folder;
import static com.sun.fortress.repository.ComponentStoreJUTest.forget;
import static com.sun.fortress.repository.ComponentStoreJUTest.fortress;
import static com.sun.fortress.repository.ComponentStoreJUTest.jar;
import static com.sun.fortress.repository.ComponentStoreJUTest.write;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.Arrays;

import com.sun.fortress.useful.TestCaseWrapper;

/**
 * fortress run starts a program whose parts were compiled for each other, and refuses any other before its first statement,
 * with the names of the parts that do not fit.  Runs against the library that this JVM selects (OneLibraryJUTest too).
 */
public class ProgramPartsJUTest extends TestCaseWrapper {

    private static final String LIBRARY = ProjectProperties.compiledPathUsesOneLibrary ? "FORTRESS_LIBRARY=one" : "FORTRESS_LIBRARY";

    private static boolean libraryStands = false;

    /** A compile makes no code of the library, so that a program linked first leaves it. */
    protected void setUp() throws Exception {
        super.setUp();
        if (libraryStands) return;
        File any = write(folder("library"), "FitLibrary.fss", "component FitLibrary", "export Executable", "run(): () = ()", "end");
        try {
            assertEquals("the exit code of a program's link", 0, fortress("link", any));
        } catch (Throwable t) {
            throw new RuntimeException(t);
        }
        libraryStands = true;
    }

    /** The program's exit code and all that it prints. */
    private static String[] runs(File dir, String program, String... environment) throws Exception {
        String[] env = Arrays.copyOf(new String[] { LIBRARY }, 1 + environment.length);
        System.arraycopy(environment, 0, env, 1, environment.length);
        return ComponentStoreJUTest.run(dir, Arrays.asList(bin("fortress"), "run", program), env);
    }

    private static void prints(String when, String expected, File dir, String program) throws Exception {
        String[] out = runs(dir, program);
        assertEquals("the exit code of " + program + " " + when + ": " + out[1], "0", out[0]);
        assertEquals(program + " " + when, expected, out[1].replaceAll("\\s+", " "));
    }

    /** Refused before the program's first statement, with a message that holds all of this. */
    private static void refused(String when, File dir, String program, String[] says, String... environment) throws Exception {
        String[] out = runs(dir, program, environment);
        assertFalse(program + " " + when + " exits 0: " + out[1], out[0].equals("0"));
        assertFalse(program + " " + when + " starts: " + out[1], out[1].contains("started"));
        for (String s : says) assertTrue("\"" + s + "\" in what a run says " + when + ": " + out[1], out[1].contains(s));
        assertFalse("a stack trace in what a run says " + when + ": " + out[1], out[1].contains("\tat "));
    }

    private static final String LINK = "fortress link ";

    /** The program says that it started and prints what the part answers to this call. */
    private static File user(File dir, String program, String part, String call) throws Exception {
        return write(dir, program + ".fss", "component " + program, "import " + part + ".{...}", "export Executable",
                     "run(): () = do", "  println(\"started\")", "  println(" + call + ")", "end", "end");
    }

    private static File part(File dir, String part, String header, String body) throws Exception {
        write(dir, part + ".fsi", "api " + part, header, "end");
        return write(dir, part + ".fss", "component " + part, "export " + part, header + " = " + body, "end");
    }

    public void testAnotherInterface() throws Throwable {
        File dir = folder("interface");
        File part = part(dir, "FitPart", "answer(n: ZZ32): ZZ32", "n + 1"), use = user(dir, "FitUse", "FitPart", "answer(41)");
        compiles("of the part", part);
        compiles("of the program", use);
        prints("compiled", "started 42", dir, "FitUse");
        part(dir, "FitPart", "answer(n: ZZ32, m: ZZ32): ZZ32", "n + m");
        compiles("of the part with another interface", part);
        refused("compiled for the interface before", dir, "FitUse",
                new String[] { "do not fit", "FitUse was compiled for another FitPart.fsi than FitPart", LINK + "FitUse.fss" });
        user(dir, "FitUse", "FitPart", "answer(20, 22)");
        assertEquals("the exit code of the link", 0, fortress("link", use));
        prints("linked", "started 42", dir, "FitUse");

        // Linked, it keeps its parts, whatever its parts' names mean later.
        part(dir, "FitPart", "answer(n: ZZ32): ZZ32", "n + 1");
        compiles("of the part with its first interface", part);
        prints("with the parts that it was linked to", "started 42", dir, "FitUse");
        user(dir, "FitUse", "FitPart", "answer(1)");
        compiles("of the program, for the first interface", use);
        prints("compiled for the part's interface as it is", "started 2", dir, "FitUse");
    }

    /* The code of a join of two of the part's objects is made with the headers of their classes. */
    public void testWhatTheCodeOfAPartWasKnownFor() throws Throwable {
        File dir = folder("facts");
        write(dir, "FitShapes.fsi", "api FitShapes", "trait Shape", "  abstract area(): ZZ32", "end",
              "object Square(side: ZZ32) extends Shape", "  area(): ZZ32", "end",
              "object Strip(length: ZZ32) extends Shape", "  area(): ZZ32", "end", "end");
        String[] component = { "component FitShapes", "export FitShapes", "trait Shape", "  area(): ZZ32", "end",
                               "object Square(side: ZZ32) extends Shape", "  area(): ZZ32 = side side", "end",
                               "object Strip(length: ZZ32) extends Shape", "  area(): ZZ32 = length", "end", "end" };
        File shapes = write(dir, "FitShapes.fss", component);
        File use = write(dir, "FitPicks.fss", "component FitPicks", "import FitShapes.{...}", "export Executable",
                         "pick(b: Boolean): Shape = if b then Square(3) else Strip(4) end",
                         "run(): () = do", "  println(\"started\")", "  println(pick(true).area())", "end", "end");
        compiles("of the part", shapes);
        compiles("of the program", use);
        prints("compiled", "started 9", dir, "FitPicks");
        component[6] = "  area(): ZZ32 = side side + 1";
        write(dir, "FitShapes.fss", component);
        compiles("of the part with another body", shapes);
        prints("after another body in the part", "started 10", dir, "FitPicks");
        // As if the part's code said another thing of its class.
        edited(beside("FitShapes", ".published"), "(?m)^class Square .*$", "class Square another", () ->
            refused("after another class in the part", dir, "FitPicks",
                    new String[] { "do not fit", "FitPicks was compiled for another Square than FitShapes has", LINK + "FitPicks.fss" }));
    }

    private interface Step {
        void take() throws Exception;
    }

    /** What lies beside the component's code. */
    private static File beside(String component, String suffix) throws Exception {
        return new File(jar(component).toPath().toRealPath() + suffix);
    }

    /** Takes the step while the file has the other text. */
    private static void edited(File beside, String old, String other, Step step) throws Exception {
        String text = new String(Files.readAllBytes(beside.toPath()), StandardCharsets.UTF_8), changed = text.replaceFirst(old, other);
        assertFalse(old + " in " + beside + ": " + text, changed.equals(text));
        Files.write(beside.toPath(), changed.getBytes(StandardCharsets.UTF_8));
        try {
            step.take();
        } finally {
            Files.write(beside.toPath(), text.getBytes(StandardCharsets.UTF_8));
        }
    }

    public void testAMissingPart() throws Throwable {
        forget("FitAbsent");
        File dir = folder("missing");
        part(dir, "FitAbsent", "answer(): ZZ32", "42");
        File use = user(dir, "FitNeeds", "FitAbsent", "answer()");
        compiles("of the program alone", use);
        refused("without its part", dir, "FitNeeds",
                new String[] { "do not fit", "FitNeeds needs FitAbsent, which is not compiled", LINK + "FitNeeds.fss" });
        assertEquals("the exit code of the link", 0, fortress("link", use));
        prints("linked", "started 42", dir, "FitNeeds");
    }

    public void testAnotherBuildAndAnotherLibrary() throws Throwable {
        File dir = folder("build");
        File part = part(dir, "FitBuilt", "answer(): ZZ32", "42"), use = user(dir, "FitBuilds", "FitBuilt", "answer()");
        assertEquals("the exit code of the link", 0, fortress("link", use));
        refused("with the other library", dir, "FitBuilds",
                new String[] { "do not fit", "FitBuilds was compiled for " + (ProjectProperties.compiledPathUsesOneLibrary ? "the one library" : "the compiler's library") },
                ProjectProperties.compiledPathUsesOneLibrary ? "FORTRESS_LIBRARY" : "FORTRESS_LIBRARY=one");
        // As if another build of the compiler had made the part.
        edited(beside("FitBuilt", ".fingerprint"), "(?m)^compiler .*$", "compiler another", () ->
            refused("with a part of another build", dir, "FitBuilds",
                    new String[] { "do not fit", "FitBuilt was compiled by another build of Fortress", LINK + "FitBuilds.fss" }));
        prints("with its own parts", "started 42", dir, "FitBuilds");
    }

    /* A caches folder has one wrapper for an imported Java class, which each compile of an importer writes. */
    public void testAWrapperOfAnotherVersionOfTheClass() throws Throwable {
        File dir = folder("wrapper");
        String java = "com.sun.fortress.nativeHelpers.simplePrintResult";
        File use = write(dir, "FitWrapped.fss", "component FitWrapped", "import java com.sun.fortress.nativeHelpers.{simplePrintResult.nativePrintZZ32 => jPrint}",
                         "export Executable", "run(): () = do", "  println(\"started\")", "  jPrint(42)", "end", "end");
        compiles("of the program", use);
        String printed = runs(dir, "FitWrapped")[1];
        assertTrue("42 after started: " + printed, printed.replaceAll("\\s+", " ").matches("started .*42.*"));
        // As if another version of the class had been wrapped since.
        File note = new File(ProjectProperties.NATIVE_WRAPPER_CACHE_DIR, "native/" + java.replace('.', '/') + ".class.fingerprint");
        String made = new String(Files.readAllBytes(note.toPath()), StandardCharsets.UTF_8);
        Files.write(note.toPath(), made.replaceFirst("(?m)^(java .*) .*$", "$1 0").getBytes(StandardCharsets.UTF_8));
        refused("with the wrapper of another version", dir, "FitWrapped",
                new String[] { "do not fit", "FitWrapped was compiled for another Java class " + java, LINK + "FitWrapped.fss" });
        compiles("of the program again", use);
        assertEquals("the wrapper's note", made, new String(Files.readAllBytes(note.toPath()), StandardCharsets.UTF_8));
        assertEquals("what the program prints", printed, runs(dir, "FitWrapped")[1]);
    }
}
