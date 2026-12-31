package com.sun.fortress.repository;

import static com.sun.fortress.repository.ComponentStoreJUTest.bin;
import static com.sun.fortress.repository.ComponentStoreJUTest.compiles;
import static com.sun.fortress.repository.ComponentStoreJUTest.folder;
import static com.sun.fortress.repository.ComponentStoreJUTest.forget;
import static com.sun.fortress.repository.ComponentStoreJUTest.fortress;
import static com.sun.fortress.repository.ComponentStoreJUTest.jar;
import static com.sun.fortress.repository.ComponentStoreJUTest.write;

import java.io.File;
import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.nio.file.attribute.FileTime;
import java.util.Arrays;
import java.util.jar.Attributes;
import java.util.jar.JarOutputStream;
import java.util.jar.Manifest;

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

    /* The code of a numeral at the part's type is made for the body of its coercion. */
    public void testWhatTheCodeOfAPartWasKnownFor() throws Throwable {
        File dir = folder("facts");
        write(dir, "FitCells.fsi", "api FitCells", "object Cell(v: ZZ32)", "  coerce[\\nat n, nat r, nat v\\](x: NaturalNumeral[\\n, r, v\\])", "  get(): ZZ32", "end", "end");
        String[] component = { "component FitCells", "export FitCells", "object Cell(v: ZZ32)",
                               "  coerce[\\nat n, nat r, nat v\\](x: NaturalNumeral[\\n, r, v\\]) = Cell(v)", "  get(): ZZ32 = v", "end", "end" };
        File cells = write(dir, "FitCells.fss", component);
        File use = write(dir, "FitNumeral.fss", "component FitNumeral", "import FitCells.{...}", "export Executable", "three: Cell = 3",
                         "run(): () = do", "  println(\"started\")", "  println(three.get())", "end", "end");
        compiles("of the part", cells);
        compiles("of the program", use);
        prints("compiled", "started 3", dir, "FitNumeral");
        component[4] = "  get(): ZZ32 = v + 1";
        write(dir, "FitCells.fss", component);
        compiles("of the part with another body of a method that the program calls", cells);
        prints("after another body of a method", "started 4", dir, "FitNumeral");
        component[3] = component[3].replace("Cell(v)", "Cell(r)");
        write(dir, "FitCells.fss", component);
        compiles("of the part with another coercion", cells);
        refused("compiled for the coercion before", dir, "FitNumeral",
                new String[] { "do not fit", "FitNumeral was compiled for another coercion to Cell than FitCells has", LINK + "FitNumeral.fss" });
        assertEquals("the exit code of the link", 0, fortress("link", use));
        prints("linked", "started 11", dir, "FitNumeral");
    }

    /** The coercion of one part calls a function of another part, which is that one's only declaration and comes to publish nothing. */
    public void testAPartThatPublishesNothingNow() throws Throwable {
        File dir = folder("nothing");
        File adds = part(dir, "FitAdds", "one(n: ZZ32): ZZ32", "n + 1");
        String sum = "  coerce[\\nat n, nat r, nat v\\](x: NaturalNumeral[\\n, r, v\\])";
        write(dir, "FitSums.fsi", "api FitSums", "object Sum(v: ZZ32)", sum, "end", "end");
        File sums = write(dir, "FitSums.fss", "component FitSums", "import FitAdds.{...}", "export FitSums", "object Sum(v: ZZ32)", sum + " = Sum(one(v))", "end", "end");
        File use = write(dir, "FitTotal.fss", "component FitTotal", "import FitSums.{...}", "export Executable", "four: Sum = 3",
                         "run(): () = do", "  println(\"started\")", "  println(four.v)", "end", "end");
        compiles("of the function", adds);
        compiles("of the coercion", sums);
        compiles("of the program", use);
        prints("compiled", "started 4", dir, "FitTotal");
        part(dir, "FitAdds", "one(n: ZZ32): ZZ32", "do println(\"adds\") ; n + 1 end");
        compiles("of the function with a body that is no fact", adds);
        refused("compiled for the function's body before", dir, "FitTotal", new String[] { "FitTotal was compiled for another one than FitAdds has", LINK + "FitTotal.fss" });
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

    /** A program is compiled against an api, which is there before its component; its code knows nothing of the component and fits it. */
    public void testAPartThatCameLater() throws Throwable {
        forget("FitLater");
        File dir = folder("later");
        String cell = "  coerce[\\nat n, nat r, nat v\\](x: NaturalNumeral[\\n, r, v\\])", area = "  area(): ZZ32";
        write(dir, "FitLater.fsi", "api FitLater", "trait Shape", "  abstract area(): ZZ32", "end", "object Square(side: ZZ32) extends Shape", area, "end",
              "object Cell(v: ZZ32) extends Shape", cell, area, "end", "end");
        // The join of the two arms asks for the classes of the part's types, and the numeral for its coercion.
        File use = write(dir, "FitEarly.fss", "component FitEarly", "import FitLater.{...}", "export Executable", "three: Cell = 3",
                         "pick(b: Boolean): Shape = if b then Square(3) else three end",
                         "run(): () = do", "  println(\"started\")", "  println(pick(true).area())", "  println(pick(false).area())", "end", "end");
        compiles("of the program before its part is written", use);
        assertTrue("what the program's code asked of its part", Files.readAllLines(beside("FitEarly", ".fingerprint").toPath()).contains("fact FitLater class Square -"));
        File part = write(dir, "FitLater.fss", "component FitLater", "export FitLater", "trait Shape", area, "end",
                          "object Square(side: ZZ32) extends Shape", area + " = side side", "end",
                          "object Cell(v: ZZ32) extends Shape", cell + " = Cell(v)", area + " = v", "end", "end");
        compiles("of the part", part);
        prints("compiled before its part", "started 9 3", dir, "FitEarly");
    }

    /** In the JVM of a run, after it has followed the names of the class path's jars and before the program is judged: moves the first of two files to the other's place. */
    public static final class Meanwhile {
        public static void premain(String files) throws Exception {
            String[] f = files.split("=");
            Files.move(Path.of(f[0]), Path.of(f[1]), StandardCopyOption.ATOMIC_MOVE);
        }
    }

    /** A compile of the part ends while the program starts: what is judged is the code that the JVM has, not what the part's name means by now. */
    public void testAPartThatIsCompiledWhileTheProgramStarts() throws Throwable {
        File dir = folder("meanwhile");
        File part = part(dir, "FitMoves", "answer(n: ZZ32): ZZ32", "n + 1"), use = user(dir, "FitWaits", "FitMoves", "answer(41)");
        compiles("of the part", part);
        compiles("of the program", use);
        Path name = jar("FitMoves").toPath(), fits = name.resolveSibling("FitMoves.fits");
        Files.deleteIfExists(fits);
        Files.createSymbolicLink(fits, Files.readSymbolicLink(name));
        part(dir, "FitMoves", "answer(n: ZZ32, m: ZZ32): ZZ32", "n + m");
        compiles("of the part with another interface", part);
        File agent = new File(dir, "meanwhile.jar");
        Manifest m = new Manifest();
        m.getMainAttributes().put(Attributes.Name.MANIFEST_VERSION, "1.0");
        m.getMainAttributes().putValue("Premain-Class", Meanwhile.class.getName());
        new JarOutputStream(new FileOutputStream(agent), m).close();
        refused("whose part fits only since it started", dir, "FitWaits", new String[] { "FitWaits was compiled for another FitMoves.fsi than FitMoves" },
                "JAVA_FLAGS=-Xmx2g -Xss64m -javaagent:" + agent + "=" + fits + "=" + name);
        prints("with the part that fits", "started 42", dir, "FitWaits");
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
    /** A compile finds the program made while its Java class's wrapper is as its compile made it, and a run refuses it with another or none. */
    private static void wrapped(String program, String... text) throws Throwable {
        File dir = folder(program), use = write(dir, program + ".fss", text);
        String java = "com.sun.fortress.nativeHelpers.simplePrintResult";
        compiles("of " + program, use);
        FileTime made = Files.getLastModifiedTime(jar(program).toPath());
        String printed = runs(dir, program)[1];
        assertTrue("42 after started: " + printed, printed.replaceAll("\\s+", " ").matches("started .*42.*"));
        compiles("of the same " + program, use);
        assertEquals("the date of its code after a compile of the same", made, Files.getLastModifiedTime(jar(program).toPath()));
        // As if another version of the class had been wrapped since.
        File note = new File(ProjectProperties.NATIVE_WRAPPER_CACHE_DIR, "native/" + java.replace('.', '/') + ".class.fingerprint");
        String noted = new String(Files.readAllBytes(note.toPath()), StandardCharsets.UTF_8);
        Files.write(note.toPath(), noted.replaceFirst("(?m)^(java .*) .*$", "$1 0").getBytes(StandardCharsets.UTF_8));
        refused("with the wrapper of another version", dir, program,
                new String[] { "do not fit", program + " was compiled with a wrapper of the Java class " + java, LINK + program + ".fss" });
        compiles("of " + program + " again", use);
        assertEquals("the wrapper's note", noted, new String(Files.readAllBytes(note.toPath()), StandardCharsets.UTF_8));
        assertEquals("what the program prints", printed, runs(dir, program)[1]);
        // As if the wrapper had gone and its note had stayed.
        assertTrue("the wrapper of " + java, new File(note.getPath().replace(".fingerprint", "")).delete());
        refused("without the wrapper", dir, program,
                new String[] { "do not fit", program + " was compiled with a wrapper of the Java class " + java, LINK + program + ".fss" });
        compiles("of " + program + " without the wrapper", use);
        assertEquals("what the program prints with its wrapper made again", printed, runs(dir, program)[1]);
    }

    public void testAWrapperOfAnotherVersionOfTheClass() throws Throwable {
        wrapped("FitWrapped", "component FitWrapped", "import java com.sun.fortress.nativeHelpers.{simplePrintResult.nativePrintZZ32 => jPrint}",
                "export Executable", "run(): () = do", "  println(\"started\")", "  jPrint(42)", "end", "end");
    }

    /** The comment names a helper that nothing calls. */
    public void testAHelperThatAStringNames() throws Throwable {
        wrapped("FitHelper", "(* com.sun.fortress.nativeHelpers.simplePrintArgs.nativePrint *)", "component FitHelper", "export Executable",
                "show(n: ZZ32): () = builtinPrimitive(\"com.sun.fortress.nativeHelpers.simplePrintResult.nativePrintZZ32\")",
                "run(): () = do", "  println(\"started\")", "  show(42)", "end", "end");
    }
}
