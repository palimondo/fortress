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

import com.sun.fortress.repository.ComponentFacts;
import com.sun.fortress.repository.ProjectProperties;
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
