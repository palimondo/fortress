package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Enumeration;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.repository.ComponentFacts;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.ManglingClassWriter;
import com.sun.fortress.scala_src.typechecker.Formula;
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv;
import com.sun.fortress.scala_src.useful.SNodeUtil;
import com.sun.fortress.useful.TestCaseWrapper;

/** A numeral at a built-in number type is a constant whatever the caches hold of the component that declares the type's coercion, and a program is compiled again once a fact that its code was made from has another answer, and only then. */
public class ComponentFactsJUTest extends TestCaseWrapper {

    private static final String PROGRAM = "FactsSeven";

    private static final String SOURCE =
        "component " + PROGRAM + "\n" +
        "export Executable\n" +
        "run(): () = do\n" +
        "  x: RR64 = 7\n" +
        "  println(x)\n" +
        "end\n" +
        "end\n";

    /** The declaring component of the prelude's number types, and the body of RR64's coercion of a natural numeral in it. */
    private static final String LIBRARY = "CompilerBuiltin.fss";
    private static final String BODY = "(x: NaturalNumeral[\\n, r, v\\]) = jNumeralToDouble(v, r, 0)";

    private static void write(File f, String text) throws Exception {
        Files.write(f.toPath(), text.getBytes(StandardCharsets.UTF_8));
    }

    /** The double constants of the program's classes, with the date of its jar. */
    private static List<Double> compiled(File src) throws Throwable {
        assertEquals("the exit code of the compile", 0, com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() }));
        final List<Double> found = new ArrayList<Double>();
        JarFile jar = new JarFile(jar());
        try {
            for (Enumeration<JarEntry> es = jar.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                if (!e.getName().endsWith(".class")) continue;
                InputStream in = jar.getInputStream(e);
                new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                    public MethodVisitor visitMethod(int access, String name, String desc, String signature, String[] exceptions) {
                        return new MethodVisitor(Opcodes.ASM9) {
                            public void visitLdcInsn(Object k) {
                                if (k instanceof Double) found.add((Double) k);
                            }
                        };
                    }
                }, 0);
                in.close();
            }
        } finally {
            jar.close();
        }
        return found;
    }

    private static File jar() {
        return new File(ProjectProperties.BYTECODE_CACHE_DIR, PROGRAM + ".jar");
    }

    public void testANumeralIsTheConstantOfTheSourcesAsTheyStand() throws Throwable {
        com.sun.fortress.Shell.useCompilerLibraries();
        // Only a file under a folder of this name may write the numeral types.
        File dir = new File(new File(System.getProperty("java.io.tmpdir"), "ComponentFactsJUTest-" + System.nanoTime()), "LibraryBuiltin");
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, PROGRAM + ".fss");
        write(src, SOURCE);
        // The library's component beside the program hides the library's own, so the caches hold nothing of it.
        File lib = new File(dir, LIBRARY);
        String text = new String(Files.readAllBytes(new File(ProjectProperties.BASEDIR + "LibraryBuiltin", LIBRARY).toPath()), StandardCharsets.UTF_8);
        assertTrue("RR64's coercion of a natural numeral in " + LIBRARY, text.contains(BODY));
        write(lib, text);
        assertEquals("7 at RR64, a constant with nothing of its coercion's component in the caches (R-1576)",
                     Collections.singletonList(7.0), compiled(src));

        long made = jar().lastModified();
        write(lib, text.replace("end\n\nvalue object RR32", "end\n\n(* A fact that no program reads. *)\nvalue object RR32") + "\n");
        assertEquals("the same after an edit that changes no fact", Collections.singletonList(7.0), compiled(src));
        assertEquals("the program's jar after an edit that changes no fact", made, jar().lastModified());

        write(lib, text.replace(BODY, BODY.replace("r, 0)", "r, 1)")));
        assertEquals("7 at RR64, once its coercion divides by the radix, the program's source as it was (R-1611)",
                     Collections.singletonList(0.7), compiled(src));
    }

    /** The files of the component's jar, compiled with this exit code. */
    private static Map<String, List<Byte>> compiledTo(File src, String component) throws Throwable {
        assertEquals("the exit code of the compile of " + component, 0, com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() }));
        Map<String, List<Byte>> files = new HashMap<String, List<Byte>>();
        JarFile jar = new JarFile(new File(ProjectProperties.BYTECODE_CACHE_DIR, component + ".jar"));
        try {
            for (Enumeration<JarEntry> es = jar.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                List<Byte> bytes = new ArrayList<Byte>();
                for (byte b : jar.getInputStream(e).readAllBytes()) bytes.add(b);
                files.put(e.getName(), bytes);
            }
        } finally {
            jar.close();
        }
        return files;
    }

    /** The component taken out of the store, so that its next compile makes all of it. */
    private static void forget(String component) {
        File[] entries = new File(ProjectProperties.ANALYZED_CACHE_DIR).listFiles(
            (dir, name) -> name.startsWith(component + "-") && !name.contains(".tfi"));
        assertTrue("the entries of " + component, entries.length > 0);
        for (File f : entries) assertTrue(f.delete());
    }

    private static APIName api(String name) {
        return NodeFactory.makeAPIName(NodeFactory.testSpan, name);
    }

    /** A type of one numeral, declared in a component of this name. */
    private static String coerces(String component, String type, String rest) {
        return component + "\nobject " + type + "(v: ZZ32)\n  coerce[\\nat n, nat r, nat v\\](x: NaturalNumeral[\\n, r, v\\])" +
               (rest == null ? "\nend\nend\n" : " = " + type + "(v)\nend\n" + rest + "end\n");
    }

    /* Types opened from values (OpenTypeWhereConstraintChecker) in the user and in FactsCell, which it asks; none in FactsPlain. */
    public void testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther() throws Throwable {
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(new File(System.getProperty("java.io.tmpdir"), "ComponentFactsJUTest-" + System.nanoTime()), "own");
        assertTrue("a scratch folder for the programs", dir.mkdirs());
        String opens = "trait BOUND\n  mark(): ZZ32\nend\nobject BOUNDOne extends BOUND\n  mark(): ZZ32 = 7\nend\n" +
            "trait AnyBOX comprises { BOX[\\E\\] } where [\\E\\] { E extends BOUND }\nend\n" +
            "object BOX[\\E extends BOUND\\](item: E) extends AnyBOX\n  get(): E = item\nend\n" +
            "mkBOX(): AnyBOX = BOX[\\BOUNDOne\\](BOUNDOne)\n" +
            "ofBOX[\\E extends BOUND\\](b: BOX[\\E\\]): ZZ32 = b.get().mark()\n" +
            "inBOX[\\E extends BOUND\\](b: BOX[\\E\\]): E = b.get()\n" +
            "rankBOUND(x: BOUND): ZZ32 = x.mark()\nrankBOUND(x: BOUNDOne): ZZ32 = 2\n";
        File cell = new File(dir, "FactsCell.fss"), plain = new File(dir, "FactsPlain.fss"), user = new File(dir, "FactsUser.fss");
        write(new File(dir, "FactsCell.fsi"), coerces("api FactsCell", "Cell", null));
        write(cell, coerces("component FactsCell\nexport FactsCell", "Cell", opens.replace("BOUND", "Bar").replace("BOX", "Crate") +
                            "two(): ZZ32 = ofCrate(mkCrate()) + rankBar(inCrate(mkCrate()))\n"));
        write(new File(dir, "FactsPlain.fsi"), coerces("api FactsPlain", "Plain", null));
        write(plain, coerces("component FactsPlain\nexport FactsPlain", "Plain", ""));
        write(user, "component FactsUser\nimport FactsCell.{...}\nimport FactsPlain.{...}\nexport Executable\n" +
              opens.replace("BOUND", "Foo").replace("BOX", "Box") + "run(): () = do\n  c: Cell = 3\n  p: Plain = 5\n  println(c.v + p.v)\n" +
              "  println(ofBox(mkBox()))\n  println(rankFoo(inBox(mkBox())))\nend\nend\n");

        Map<String, List<Byte>> midst = compiledTo(user, "FactsUser");
        forget("FactsUser");
        assertEquals("the user's code with the others' facts there, and with their checks in its midst", compiledTo(user, "FactsUser"), midst);

        // Each check starts the count of the opened names.
        Formula.openedSizeName("E");
        int opened = Formula.openedSizeCount();
        Map<String, List<Byte>> kept = compiledTo(plain, "FactsPlain");
        assertEquals("the opened names, after a compile that finds the component checked", opened, Formula.openedSizeCount());
        forget("FactsPlain");
        assertEquals("a component's code from its source, and from the tree of the check for its facts", compiledTo(plain, "FactsPlain"), kept);
        kept = compiledTo(cell, "FactsCell");
        forget("FactsCell");
        assertEquals("the same where the tree names an opened type", compiledTo(cell, "FactsCell"), kept);

        // A name that FactsCell's check opens too, opened by the compile that asks for its facts.
        Id name = NodeFactory.makeId(NodeFactory.testSpan, "E#1");
        KindEnv.registerOpened(name, NodeFactory.makeTypeParam(NodeFactory.testSpan, "E#1", "Foo"));
        Object bound = KindEnv.lookupOpened(name);
        int fresh = 50;
        SNodeUtil.countFreshNamesFrom(fresh);
        forget("FactsCell");
        com.sun.fortress.Shell.specificRepository(ProjectProperties.SOURCE_PATH.prepend(dir.getPath())).facts(api("FactsUser"), api("FactsCell"), "fn coerce");
        assertEquals("the bound of an opened name after a check of another component", bound, KindEnv.lookupOpened(name));
        assertEquals("the count of the fresh names after a check of another component", fresh, SNodeUtil.freshNamesSoFar());
    }

    /* A program is checked against apis alone, so what its component's check does is no matter of the program's compile: the
     * checker itself fails on an object whose parameter has no type (compiler_tests/XXXObjectParameterWithoutType). */
    public void testAFailureOfTheCheckerOnAnotherComponentIsNotTheReaders() throws Throwable {
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(new File(System.getProperty("java.io.tmpdir"), "ComponentFactsJUTest-" + System.nanoTime()), "fails");
        assertTrue("a scratch folder for the programs", dir.mkdirs());
        write(new File(dir, "FactsBroken.fsi"), coerces("api FactsBroken", "Broken", null));
        write(new File(dir, "FactsReader.fss"), "component FactsReader\nimport FactsBroken.{...}\nexport Executable\n" +
              "run(): () = do\n  b: Broken = 3\n  println(b.v)\nend\nend\n");
        for (String rest : new String[] { "object Bare(x) end\n", "g(): ZZ32 = nobody\n", "" }) {
            write(new File(dir, "FactsBroken.fss"), coerces("component FactsBroken\nexport FactsBroken", "Broken", rest));
            compiledTo(new File(dir, "FactsReader.fss"), "FactsReader");
        }
    }

    private static final String SHAPES =
        "trait Shape\n  area(): ZZ32\n  twice(): ZZ32 = area() + area()\nend\n" +
        "trait Holder[\\T extends Shape, nat n\\] extends { Shape }\n  held(): T\n  area(): ZZ32 = n\nend\n" +
        "object Square(side: ZZ32) extends Shape\n  area(): ZZ32 = side side\nend\n" +
        "object Strip(length: ZZ32) extends Shape\n  area(): ZZ32 = length\nend\n" +
        "value object Span(low: ZZ32, high: ZZ32) extends Shape\n  middle: ZZ32 = low + high\n  area(): ZZ32 = high - low\nend\n" +
        "value object Both[\\T extends Shape, nat n\\](one: T, two: Span) extends Holder[\\T, n\\]\n  held(): T = one\nend\n";

    private static File shapes(File dir) throws Exception {
        write(new File(dir, "FactsShapes.fsi"), "api FactsShapes\ntrait Shape\n  abstract area(): ZZ32\nend\n" +
              "object Square(side: ZZ32) extends Shape\n  area(): ZZ32\nend\nobject Strip(length: ZZ32) extends Shape\n  area(): ZZ32\nend\nend\n");
        File shapes = new File(dir, "FactsShapes.fss");
        write(shapes, "component FactsShapes\nexport FactsShapes\n" + SHAPES + "end\n");
        return shapes;
    }

    private static File scratch(String name) {
        File dir = new File(new File(System.getProperty("java.io.tmpdir"), "ComponentFactsJUTest-" + System.nanoTime()), name);
        assertTrue("a scratch folder for the programs", dir.mkdirs());
        return dir;
    }

    /* The join of the two arms is the class that Square and Strip have in common. */
    public void testAClassFileIsTheSameWhateverJarsAreThere() throws Throwable {
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = scratch("order"), shapes = shapes(dir), use = new File(dir, "FactsPicks.fss");
        write(use, "component FactsPicks\nimport FactsShapes.{...}\nexport Executable\n" +
              "pick(b: Boolean): Shape = if b then Square(3) else Strip(4) end\nrun(): () = println(pick(true).area())\nend\n");
        for (String c : new String[] { "FactsShapes", "FactsPicks" })
            if (new File(ProjectProperties.BYTECODE_CACHE_DIR, c + ".jar").exists()) forget(c);
        Map<String, List<Byte>> before = compiledTo(use, "FactsPicks");
        assertFalse("a jar of the other component", new File(ProjectProperties.BYTECODE_CACHE_DIR, "FactsShapes.jar").exists());
        compiledTo(shapes, "FactsShapes");
        forget("FactsPicks");
        assertEquals("the program's code with the other component's jar there and without", compiledTo(use, "FactsPicks"), before);
    }

    public void testWhatIsPublishedOfATypeIsWhatItsClassesAre() throws Throwable {
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = scratch("types");
        Map<String, List<Byte>> files = compiledTo(shapes(dir), "FactsShapes");
        com.sun.fortress.repository.FortressRepository repository =
            com.sun.fortress.Shell.specificRepository(ProjectProperties.SOURCE_PATH.prepend(dir.getPath()));
        repository.getApi(api("FactsShapes"));
        assertEquals("the fields of a value object", Arrays.asList("(value () (($low LIB.ZZ32) ($high LIB.ZZ32) ($middle LIB.ZZ32)))"),
                     library(repository.facts(api("FactsReader"), api("FactsShapes"), "fields Span")));
        assertEquals("the fields of a generic one", Arrays.asList("(value ((type FactsShapes.Shape) nat) (($one #0) ($two FactsShapes.Span)))"),
                     repository.facts(api("FactsReader"), api("FactsShapes"), "fields Both"));
        assertEquals("the headers of a generic one",
                     Arrays.asList("(value $Holder\u27e6T,n\u27e7$DefaultTraitMethods ($Holder\u27e6T,n\u27e7) ((type T) (nat n)))"),
                     repository.facts(api("FactsReader"), api("FactsShapes"), "class Both"));
        assertEquals("the fields of a reference object", Collections.emptyList(), repository.facts(api("FactsReader"), api("FactsShapes"), "fields Square"));
        ManglingClassWriter.Others others = TypeClasses.published(api("FactsReader"),
            (api, key) -> repository.facts(api("FactsReader"), api(api), key), new com.sun.fortress.compiler.GlobalEnvironment.FromMap(repository.apis()));
        int compared = 0;
        for (Map.Entry<String, List<Byte>> e : files.entrySet()) {
            String file = e.getKey().replace(".class", "");
            if (!e.getKey().endsWith(".class") || !file.replace("$DefaultTraitMethods", "").matches("FactsShapes\\$[^$\u27e6]*")) continue;
            byte[] bytes = new byte[e.getValue().size()];
            for (int i = 0; i < bytes.length; i++) bytes[i] = e.getValue().get(i);
            ClassReader made = new ClassReader(bytes);
            ManglingClassWriter.Header published = others.header(file).mangled();
            assertEquals("the access of " + file, made.getAccess(), published.access);
            assertEquals("the superclass of " + file, made.getSuperName(), published.superName);
            List<String> interfaces = new ArrayList<String>(Arrays.asList(made.getInterfaces()));
            // The api does not say that Shape has the method twice, and no other component's code names the interface that has it.
            assertEquals("an interface of its own above " + file, file.equals("FactsShapes$Shape"), interfaces.remove("FactsShapes$Shape$UnexportedMethods"));
            assertEquals("the interfaces of " + file, interfaces, Arrays.asList(published.interfaces));
            compared++;
        }
        assertEquals("the classes compared", 5, compared);
        assertNull("the header of a class that the class loader stamps", others.header("FactsShapes$Both\u27e6FactsShapes$Square,3\u27e7"));
    }

    /** The facts with the library's component that declares the numbers called LIB. */
    private static List<String> library(List<String> facts) {
        List<String> l = new ArrayList<String>();
        for (String f : facts) l.add(f.replace("CompilerBuiltin.", "LIB."));
        return l;
    }

    public void testAFactsFileIsReadAsItWasWritten() throws Throwable {
        Map<String, List<String>> facts = new HashMap<String, List<String>>();
        facts.put("method T +", Arrays.asList("(b)", "(a)"));
        facts.put("fn f", Arrays.asList("(c \"a b\")"));
        File f = File.createTempFile("ComponentFactsJUTest", "." + ComponentFacts.SUFFIX);
        ComponentFacts.of("C", facts).write(f);
        assertEquals("the file", "facts 1 C\nfn f\n (c \"a b\")\nmethod T +\n (a)\n (b)\n",
                     new String(Files.readAllBytes(f.toPath()), StandardCharsets.UTF_8));
        ComponentFacts back = ComponentFacts.read(f);
        assertEquals("the group of a key", Arrays.asList("(a)", "(b)"), back.get("method T +"));
        assertEquals("the digest of nothing", ComponentFacts.NOTHING, ComponentFacts.digest(back.get("fn g")));
        assertFalse("the digest of one fact and of two", ComponentFacts.digest(back.get("fn f")).equals(ComponentFacts.digest(back.get("method T +"))));
    }
}
