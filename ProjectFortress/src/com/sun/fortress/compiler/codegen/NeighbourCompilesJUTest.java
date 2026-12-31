package com.sun.fortress.compiler.codegen;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileWriter;
import java.io.PrintStream;
import java.util.Enumeration;
import java.util.Map;
import java.util.TreeMap;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.TestCaseWrapper;

/** A compile gives what it gives in a JVM of its own, whatever the JVM compiled before it: the same exit code, messages and class files. */
public class NeighbourCompilesJUTest extends TestCaseWrapper {

    private File dir;

    protected void setUp() throws Exception {
        com.sun.fortress.Shell.useCompilerLibraries();
        dir = new File(System.getProperty("java.io.tmpdir"), "NeighbourCompilesJUTest-" + System.nanoTime()).getCanonicalFile();
        assertTrue("a scratch folder for the programs", dir.mkdirs());
    }

    private File write(String name, String source) throws Exception {
        File f = new File(dir, name);
        f.getParentFile().mkdirs();
        FileWriter w = new FileWriter(f);
        w.write(source);
        w.close();
        return f;
    }

    private static String program(String name, String rest) {
        return "component " + name + "\nexport Executable\n" + rest + "end\n";
    }

    private static final String RUN = "run(): () = println(\"PASS\")\n";

    /** What the command prints, after its exit code. */
    private static String command(String... tokens) throws Throwable {
        PrintStream out = System.out, err = System.err;
        ByteArrayOutputStream said = new ByteArrayOutputStream();
        PrintStream to = new PrintStream(said, true, "UTF-8");
        int rc;
        System.setOut(to);
        System.setErr(to);
        try {
            rc = com.sun.fortress.Shell.subMain(tokens);
        } finally {
            System.setOut(out);
            System.setErr(err);
        }
        return rc + ":" + said.toString("UTF-8");
    }

    private static String compile(File src) throws Throwable {
        return command("compile", src.getPath());
    }

    /** The same with the checker's notes, which it prints where it is debugged. */
    private static String compileWithNotes(File src) throws Throwable {
        Debug.matchOption("checker", 1);
        try {
            return compile(src);
        } finally {
            Debug.matchOption("checker", 0);
        }
    }

    private static File jar(String component) {
        return new File(ProjectProperties.BYTECODE_CACHE_DIR, component + ".jar");
    }

    /** The component's entries in the analyzed cache, whatever the rule for the rest of their names. */
    private static File[] entries(final String component, final String kind) {
        return new File(ProjectProperties.ANALYZED_CACHE_DIR).listFiles((dir, name) -> name.startsWith(component + "-") && name.endsWith(kind));
    }

    /** The component compiled anew: its exit code, its messages and its jar's files. */
    private static Map<String, String> made(File src) throws Throwable {
        String component = src.getName().replace(".fss", "");
        for (File entry : entries(component, "")) entry.delete();
        jar(component).delete();
        Map<String, String> files = new TreeMap<String, String>();
        files.put("", compile(src));
        if (jar(component).length() == 0) return files;
        JarFile jar = new JarFile(jar(component));
        try {
            for (Enumeration<JarEntry> es = jar.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                files.put(e.getName(), new String(jar.getInputStream(e).readAllBytes(), "ISO-8859-1"));
            }
        } finally {
            jar.close();
        }
        return files;
    }

    private static void assertSame(Map<String, String> before, Map<String, String> after) {
        assertEquals("the compile's exit code and messages", before.get(""), after.get(""));
        assertEquals("the files of the jar", before.keySet().toString(), after.keySet().toString());
        for (String name : before.keySet())
            assertTrue("the bytes of " + name, before.get(name).equals(after.get(name)));
    }

    public void testARefusedVarianceAnnotation() throws Throwable {
        File good = write("NbInvariant.fss", program("NbInvariant", RUN));
        Map<String, String> before = made(good);
        String refused = compile(write("NbSink.fss", program("NbSink",
            "trait Sink[\\covariant T\\]\n  put(x: T): ZZ32 = 3\nend\n" + RUN)));
        assertTrue("the refusal of the neighbour: " + refused, refused.contains("appears in a contravariant position"));
        assertSame(before, made(good));
    }

    private static String imports(String name, String method) {
        return "component " + name + "\nimport java com.sun.fortress.compiler.codegen.{" + method + " => jUsed}\n" +
               "export Executable\n" + RUN + "end\n";
    }

    public void testARefusedJavaImport() throws Throwable {
        String refused;
        try {
            refused = compile(write("NbJavaBad.fss", imports("NbJavaBad", "NbRefusedHelper.over")));
        } catch (Throwable t) {
            refused = t.toString();
        }
        assertFalse("the neighbour is refused: " + refused, refused.startsWith("0:"));
        assertEquals("a program that imports another class of the package", "0:", compile(write("NbJavaGood.fss", imports("NbJavaGood", "NbTakenHelper.twice"))));
    }

    public void testTheWrappersOfAJavaImport() throws Throwable {
        File src = write("NbWrapped.fss", imports("NbWrapped", "NbTakenHelper.twice"));
        File wrapper = new File(ProjectProperties.NATIVE_WRAPPER_CACHE_DIR, "native/com/sun/fortress/compiler/codegen/NbTakenHelper.class");
        assertEquals("the compile", "0:", made(src).get(""));
        assertTrue("the wrapper that the compile writes: " + wrapper, wrapper.delete());
        made(src);
        assertTrue("the wrapper that the same compile writes later in the JVM: " + wrapper, wrapper.isFile());
    }

    public void testTheSwitchesOfAnotherCommand() throws Throwable {
        File src = write("NbCovariant.fss", program("NbCovariant",
            "trait Sink[\\covariant T\\]\n  put(x: T): ZZ32 = 3\nend\n" + RUN));
        Map<String, String> before = made(src);
        assertTrue("the refusal alone: " + before.get(""), before.get("").contains("appears in a contravariant position"));
        command("walk");
        assertSame(before, made(src));
    }

    public void testTheNotesOfARefusedObject() throws Throwable {
        String source = program("NAME", "trait Named\n  named(): String\nend\nobject NbNameless extends Named end\n" + RUN);
        compileWithNotes(write("NbNotedFirst.fss", source.replace("NAME", "NbNotedFirst")));
        String said = compileWithNotes(write("NbNoted.fss", source.replace("NAME", "NbNoted")));
        assertTrue("the refusal: " + said, said.contains("has no concrete implementation in the object NbNameless"));
        assertTrue("the notes before it: " + said, said.contains("This domain: ()"));
    }

    /** The notes name fresh static parameters, and the methods in the order of their declarations. */
    public void testTheNotesOfARefusedGenericMethod() throws Throwable {
        File src = write("NbPairs.fss", program("NbPairs",
            "trait Side end\nobject Ping extends Side end\nobject Pong extends Side end\n" +
            "trait Joins\n  g(self, x: Side, y: Side): ZZ32\nend\n" +
            "object Joiner extends Joins\n  g[\\T extends Side\\](self, x: Ping, y: T): ZZ32 = 1\n  g(self, x: Pong, y: Ping): ZZ32 = 2\n" +
            "  h(self, x: Ping): ZZ32 = 3\nend\n" + RUN));
        compileWithNotes(src);
        String said = compileWithNotes(src);
        assertTrue("the refusal: " + said, said.contains("has no concrete implementation in the object Joiner"));
        assertTrue("the notes before it: " + said, said.contains("This domain: "));
        for (int k = 0; k < 6; k++) assertEquals("the same compile again", said, compileWithNotes(src));
    }

    /** The code generator refuses two declarations of one operator at the same parameter types, and names both. */
    public void testTheNamesOfARefusedOverloading() throws Throwable {
        write("NbExcept.fsi", "api NbExcept\ntrait Pm comprises { Pm1 } end\nobject Pm1 extends Pm end\nopr -(x: Pm, y: Pm): ZZ32\nend\n");
        File src = write("NbExceptUse.fss", "component NbExceptUse\nimport NbExcept.{...} except { opr - }\nexport Executable\n" +
            "opr -(x: Pm, y: Pm): ZZ32 = 2\nrun(): () = println(Pm1 - Pm1)\nend\n");
        String said = compile(src);
        assertTrue("the refusal: " + said, said.contains("malformed overload set"));
        for (int k = 0; k < 12; k++) assertEquals("the same compile again", said, compile(src));
    }

    /** Of three declarations that are alike, and of two functional methods below which a function stands, the refusals name pairs. */
    public void testThePairsOfARefusedOverloading() throws Throwable {
        File src = write("NbAlike.fss", program("NbAlike",
            "f(x: ZZ32): ZZ32 = 1\nf(y: ZZ32): ZZ32 = 2\nf(z: ZZ32): ZZ32 = 3\n" +
            "trait Dotted\n  k(x: ZZ32): ZZ32 = 1\n  k(y: ZZ32): ZZ32 = 2\n  k(z: ZZ32): ZZ32 = 3\nend\n" +
            "trait Side\n  m(self, x: ZZ32): ZZ32 = 1\nend\ntrait Other\n  m(self, x: ZZ32): ZZ32 = 2\nend\n" +
            "object Both extends { Side, Other }\n  p(self, x: ZZ32): ZZ32 = 1\n  p(self, y: ZZ32): ZZ32 = 2\n  p(self, z: ZZ32): ZZ32 = 3\nend\n" +
            "m(x: Both, y: ZZ32): ZZ32 = 3\n" + RUN));
        String said = compile(src);
        for (String name : new String[] { "f", "k", "p" })
            assertTrue("the refusal of " + name + ": " + said, said.contains("multiple declarations of " + name + " "));
        assertTrue("the refusal of m: " + said, said.contains("is more specific than the declaration of the functional method m"));
        for (int k = 0; k < 12; k++) assertEquals("the same compile again", said, compile(src));
    }

    /** The checker takes the first solution of a set of constraints, and at a function of seven declarations a set has seven. */
    public void testTheVerdictOnACallOfManyInstances() throws Throwable {
        String many = "many(x: ZZ32): ZZ32 = 1\nmany(x: String): ZZ32 = 2\nmany(x: Boolean): String = \"a\"\nmany(x: ZZ64): Boolean = true\n" +
            "many(x: RR64): ZZ64 = 1\nmany(x: Character): RR64 = 1.5\nmany(x: ()): Character = 'c'\n";
        File one = write("NbInstances.fss", program("NbInstances", many +
            "give[\\T, U\\](f: T -> U, y: U): U = y\ncall(): Any = give(many, true)\n" + RUN));
        File two = write("NbTwice.fss", program("NbTwice", many +
            "twice[\\T, U, V\\](f: T -> U, g: U -> V, x: T): V = g(f(x))\ncall(): Any = twice(many, many, 1)\n" + RUN));
        Map<String, String> first = made(one), second = made(two);
        assertFalse("the parse: " + first.get(""), first.get("").contains("Syntax Error"));
        assertTrue("the refusal: " + second.get(""), second.get("").contains("Could not check call to function twice"));
        for (int k = 0; k < 25; k++) {
            assertSame(first, made(one));
            assertSame(second, made(two));
        }
    }

    /** Each makes this many inference variables, the phase and the one that runs inside it. */
    private static com.sun.fortress.compiler.phases.Phase phase(final int variables, final Runnable inside) {
        return new com.sun.fortress.compiler.phases.Phase(null) {
            public com.sun.fortress.compiler.AnalyzeResult execute() {
                for (int k = 0; k < variables; k++) NodeFactory.make_InferenceVarType(NodeFactory.typeSpan);
                if (inside != null) inside.run();
                return null;
            }
        };
    }

    public void testAPhaseInsideAnotherGivesBackItsCount() {
        final int[] count = new int[2];
        phase(3, () -> {
            count[0] = NodeFactory.inferenceVarsSoFar();
            phase(5, null).run();
            count[1] = NodeFactory.inferenceVarsSoFar();
        }).run();
        assertEquals("the inference variables of the phase, counted from 1", 3, count[0]);
        assertEquals("the same after the phase inside it", 3, count[1]);
    }

    /** One of the arrows of an overloaded name has no place of its own, that of no parameters. */
    public void testTheOrderOfAnOverloadedNamesTypes() throws Throwable {
        write("NbArityOne.fsi", "api NbArityOne\nh(x: Any): String\nend\n");
        File src = write("NbArities.fss", "component NbArities\nimport NbArityOne.{ h }\nexport Executable\n" +
            "h(x: ZZ32, y: ZZ32): String = \"two\"\nh(): String = \"none\"\n" +
            "run(): () = do\n  a: Any = 3\n  println(h(a))\n  println(h())\nend\nend\n");
        String first = tree(src);
        for (int k = 0; k < 12; k++) assertEquals("the analyzed tree of the same compile again", first, tree(src));
    }

    private static String tree(File src) throws Throwable {
        assertEquals("the compile", "0:", made(src).get(""));
        File[] trees = entries(src.getName().replace(".fss", ""), ".tfs");
        assertEquals("the trees of the component", 1, trees.length);
        return new String(java.nio.file.Files.readAllBytes(trees[0].toPath()), "UTF-8");
    }

    public void testTheParseAfterACompile() throws Throwable {
        File src = write("NbMisspelt.fss", program("NbMisspelt",
            "f(x: ZZ32): ZZ32 = builtinPrimitive(\"com.sun.fortress.nativeHelpers.simpleIntArith.intNegg\")\n" + RUN));
        String before = command("parse", src.getPath());
        compile(write("NbAny.fss", program("NbAny", RUN)));
        assertEquals("what the parse says", before, command("parse", src.getPath()));
    }

    /** The precedence resolver reads the elements of an array literal by a rule of their own, which ends with them. */
    public void testTheParseAfterAnArrayLiteral() throws Throwable {
        File src = write("NbMinuses.fss", program("NbMinuses", "opr (x: ZZ32)!: ZZ32 = x\nf(a: ZZ32, b: ZZ32): ZZ32 = -a! -b\n" + RUN));
        String before = compile(src);
        assertTrue("the refusal: " + before, before.contains("Prefix operator - near loose juxtaposition."));
        compile(write("NbLiteral.fss", program("NbLiteral", "g(): Any = [1 2 3]\n" + RUN)));
        assertEquals("the same compile again", before, compile(src));
    }

    /** The headers of another component's classes are those that its jar holds now, not those that the JVM wrote. */
    public void testTheClassesOfAComponentWhoseJarIsGone() throws Throwable {
        write("NbHeads.fsi", "api NbHeads\n  object NbLeft end\n  object NbRight end\nend\n");
        File heads = write("NbHeads.fss", "component NbHeads\nexport NbHeads\nobject NbLeft end\nobject NbRight end\nend\n");
        File src = write("NbJoin.fss", "component NbJoin\nimport NbHeads.{...}\nexport Executable\n" +
            "use(x: Any): () = ()\npick(b: Boolean): () = do\n  if b then\n    l: NbLeft = NbLeft\n    use(l)\n    use(l)\n  else\n" +
            "    r: NbRight = NbRight\n    use(r)\n    use(r)\n  end\n  println(\"PASS\")\nend\nrun(): () = pick(true)\nend\n");
        Map<String, String> before = made(src);
        assertEquals("the compile of the other component", "0:", compile(heads));
        assertTrue(jar("NbHeads").delete());
        assertSame(before, made(src));
    }
}

/** A class that no Fortress program can import: no Fortress type stands for it. */
class NbRefusedHelper {
    public static NbRefusedHelper over(NbRefusedHelper x) { return x; }
}

class NbTakenHelper {
    public static int twice(int x) { return 2 * x; }
}
