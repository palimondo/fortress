package com.sun.fortress.repository;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.attribute.FileTime;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.Enumeration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.Shell;
import com.sun.fortress.nodes_util.ASTIO;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.TestCaseWrapper;

/**
 * The store of components: what a compile makes is what a run runs, whatever lay in the store before; nothing in it changes
 * once it is made; and what is there is not made again.
 */
public class ComponentStoreJUTest extends TestCaseWrapper {

    private static final String TMP = new File(System.getProperty("java.io.tmpdir")).getAbsolutePath();
    private static int folders = 0;

    /** A new folder for a test's sources. */
    static File folder(String name) {
        File f = new File(new File(TMP, "ComponentStoreJUTest-" + System.nanoTime() + "-" + folders++), name);
        assertTrue("a scratch folder", f.mkdirs());
        return f;
    }

    static File write(File dir, String name, String... lines) throws Exception {
        File f = new File(dir, name);
        Files.write(f.toPath(), Arrays.asList(lines), StandardCharsets.UTF_8);
        return f;
    }

    private static File program(File dir, String name, String prints) throws Exception {
        return write(dir, name + ".fss", "component " + name, "export Executable", "run(): () = println(\"" + prints + "\")", "end");
    }

    /** The exit code of the command, run in this JVM. */
    static int fortress(String command, File src) throws Throwable {
        Shell.useCompilerLibraries();
        return Shell.subMain(new String[] { command, src.getPath() });
    }

    static void compiles(String when, File src) throws Throwable {
        assertEquals("the exit code of the compile " + when, 0, fortress("compile", src));
    }

    static File jar(String component) {
        return new File(ProjectProperties.BYTECODE_CACHE_DIR, component + ".jar");
    }

    /** Removes what an earlier run of these tests left of the component, in a caches folder that is not new. */
    static void forget(String component) throws Exception {
        Files.deleteIfExists(jar(component).toPath());
        for (File f : new File(ProjectProperties.ANALYZED_CACHE_DIR).listFiles((dir, name) -> name.startsWith(component + "-")))
            assertTrue("" + f, f.delete());
    }

    /** The strings that the component's classes load, and the owners of the methods that they call. */
    private static TreeSet<String> code(String component) throws Exception {
        final TreeSet<String> found = new TreeSet<String>();
        if (!jar(component).exists()) return found;
        JarFile jar = new JarFile(jar(component));
        try {
            for (Enumeration<JarEntry> es = jar.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                if (!e.getName().endsWith(".class")) continue;
                InputStream in = jar.getInputStream(e);
                new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                    public MethodVisitor visitMethod(int access, String name, String desc, String signature, String[] exceptions) {
                        return new MethodVisitor(Opcodes.ASM9) {
                            public void visitLdcInsn(Object k) {
                                if (k instanceof String) found.add((String) k);
                            }
                            public void visitMethodInsn(int op, String owner, String name, String desc, boolean itf) {
                                found.add(owner);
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

    private static void prints(String when, String text, String component) throws Exception {
        assertTrue("the text \"" + text + "\" in " + component + "'s jar " + when + ": " + code(component), code(component).contains(text));
    }

    /** The files of the component of that kind in one of the folders of the caches, the last made first. */
    private static List<File> entries(String folder, String component, String suffix) {
        File[] found = new File(folder).listFiles((dir, name) -> name.startsWith(component + "-") && name.endsWith("." + suffix));
        Arrays.sort(found, Comparator.comparingLong(File::lastModified).reversed());
        return Arrays.asList(found);
    }

    /** The component's tree in one of the folders of trees, the last made. */
    private static File tree(String cache, File src) {
        List<File> trees = entries(cache, src.getName().substring(0, src.getName().length() - 4), "tfs");
        assertFalse("no tree of " + src + " in " + cache, trees.isEmpty());
        return trees.get(0);
    }

    private static void cutInHalf(File f) throws Exception {
        assertTrue("the entry " + f, f.length() > 0);
        byte[] b = Files.readAllBytes(f.toPath());
        Files.write(f.toPath(), Arrays.copyOf(b, b.length / 2));
    }

    /** What a command prints that is run in a JVM of its own, or a script, over this JVM's caches, and its exit code. */
    static String[] run(File dir, List<String> command, String... environment) throws Exception {
        ProcessBuilder b = new ProcessBuilder(command).directory(dir).redirectErrorStream(true);
        Map<String, String> env = b.environment();
        env.remove("JAVA_TOOL_OPTIONS");
        env.remove("FORTRESS_LIBRARY");
        env.put("FORTRESS_HOME", ProjectProperties.FORTRESS_AUTOHOME);
        env.put("FORTRESS_CACHES", ProjectProperties.CACHES);
        env.put("JAVA_FLAGS", "-Xmx2g -Xss64m -Djava.io.tmpdir=" + TMP);
        for (String s : environment) {
            int i = s.indexOf('=');
            if (i < 0) env.remove(s);
            else env.put(s.substring(0, i), s.substring(i + 1));
        }
        Process p = b.start();
        p.getOutputStream().close();
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        p.getInputStream().transferTo(out);
        // A JVM says which options it takes from the environment.
        return new String[] { String.valueOf(p.waitFor()), out.toString("UTF-8").replaceAll("(?m)^Picked up .*\\R", "").trim() };
    }

    static String bin(String script) {
        return ProjectProperties.FORTRESS_AUTOHOME + "/bin/" + script;
    }

    /* R-757 */
    public void testAnEditThatWasTypecheckedFirstIsCompiled() throws Throwable {
        File src = program(folder("step"), "CacheStep", "before the edit");
        compiles("of the program", src);
        prints("before the edit", "before the edit", "CacheStep");
        program(src.getParentFile(), "CacheStep", "after the edit");
        assertEquals("the exit code of the typecheck", 0, fortress("typecheck", src));
        compiles("after the typecheck", src);
        prints("after an edit, a typecheck and a compile", "after the edit", "CacheStep");
        assertTrue("the jar deleted", jar("CacheStep").delete());
        compiles("with the jar gone", src);
        prints("deleted and compiled again", "after the edit", "CacheStep");
    }

    /* R-1612 */
    public void testTheLastCompiledOfTwoProgramsOfOneNameIsThere() throws Throwable {
        File a = program(folder("a"), "CacheTwin", "the program of folder a");
        File b = program(folder("b"), "CacheTwin", "the program of folder b");
        compiles("of a", a);
        compiles("of b", b);
        prints("after b", "the program of folder b", "CacheTwin");
        compiles("of a again", a);
        prints("after a again", "the program of folder a", "CacheTwin");
    }

    /* R-1613 */
    public void testASourceReplacedByAnOlderFileIsCompiled() throws Throwable {
        File src = program(folder("older"), "CacheOlder", "the newer text");
        compiles("of the newer text", src);
        program(src.getParentFile(), "CacheOlder", "the older text");
        Files.setLastModifiedTime(src.toPath(), FileTime.from(java.time.Instant.parse("2026-01-01T00:00:00Z")));
        compiles("of the older text", src);
        prints("after the older file took its place", "the older text", "CacheOlder");
    }

    /* R-1614 */
    public void testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished() throws Throwable {
        File dir = folder("alias");
        write(dir, "CacheLengths.fsi", "api CacheLengths", "type Len = ZZ32", "twice(n: Len): Len", "end");
        File lengths = write(dir, "CacheLengths.fss", "component CacheLengths", "export CacheLengths", "type Len = ZZ32", "twice(n: Len): Len = n + n", "end");
        File use = write(dir, "CacheUseLengths.fss", "component CacheUseLengths", "import CacheLengths.{...}", "export Executable",
                         "run(): () = do", "  k: ZZ32 = twice(21)", "  println(k)", "end", "end");
        assertEquals("the exit code of the disambiguate", 0, fortress("disambiguate", use));
        compiles("of a component whose api was disambiguated", lengths);
        compiles("of its user", use);
    }

    /* R-1615 */
    public void testAnApiThatARootApiImportsIsReadByIt() throws Throwable {
        // The library's CompilerBuiltin.fsi imports StandardTotalOrder from this copy, which lies nearer.
        File dir = folder("Library");
        File algebra = new File(dir, "CompilerAlgebra.fsi");
        String text = new String(Files.readAllBytes(ProjectProperties.SOURCE_PATH.findFile("CompilerAlgebra.fsi").toPath()), StandardCharsets.UTF_8);
        assertTrue("the trait in the library's api", text.contains("StandardTotalOrder"));
        write(dir, "CompilerAlgebra.fsi", text);
        File src = program(dir, "CacheRoots", "over a copy of CompilerAlgebra.fsi");
        compiles("over the copy", src);
        write(dir, "CompilerAlgebra.fsi", text.replace("StandardTotalOrder", "TotalOrder"));
        assertFalse("the compile exits 0 with a name gone that a root api imports", fortress("compile", src) == 0);
        write(dir, "CompilerAlgebra.fsi", text);
        compiles("with the name back", src);
    }

    /* R-1616 */
    public void testAnEntryCutInHalfIsMadeAgain() throws Throwable {
        File src = program(folder("torn"), "CacheTorn", "whole");
        compiles("of the program", src);
        File tree = tree(ProjectProperties.ANALYZED_CACHE_DIR, src);
        long whole = tree.length();
        cutInHalf(tree);
        compiles("over half of its tree", src);
        assertEquals("the length of the tree", whole, tree.length());
        prints("after half a tree", "whole", "CacheTorn");
        cutInHalf(jar("CacheTorn"));
        compiles("over half of its jar", src);
        prints("after half a jar", "whole", "CacheTorn");
    }

    /* R-1616 */
    public void testAnEntryOfWalkCutInHalfIsMadeAgain() throws Throwable {
        File src = program(folder("walk"), "CacheTornWalk", "walked");
        List<String> walk = Arrays.asList(bin("fortress"), "walk", src.getName());
        assertEquals("walk", "0 walked", String.join(" ", run(src.getParentFile(), walk)));
        for (String cache : new String[] { ProjectProperties.INTERPRETER_PARSED_CACHE_DIR, ProjectProperties.INTERPRETER_CACHE_DIR }) {
            cutInHalf(tree(cache, src));
            String[] again = run(src.getParentFile(), walk);   // which may say what it found before it makes the tree again
            assertTrue("walk over half of its tree in " + cache + ": " + again[1], again[0].equals("0") && again[1].endsWith("walked"));
        }
    }

    /** The dates of the program's tree and jar. */
    private static List<FileTime> written(File src, String component) throws Exception {
        return Arrays.asList(Files.getLastModifiedTime(tree(ProjectProperties.ANALYZED_CACHE_DIR, src).toPath()),
                             Files.getLastModifiedTime(jar(component).toPath()));
    }

    public void testAnUnchangedProgramIsNotCompiledAgain() throws Throwable {
        File src = program(folder("same"), "CacheSame", "the same");
        compiles("of the program", src);
        List<FileTime> written = written(src, "CacheSame");
        compiles("of the program again", src);
        assertEquals("the dates of its tree and jar after a second compile", written, written(src, "CacheSame"));
        assertEquals("the exit code of a typecheck", 0, fortress("typecheck", src));
        assertEquals("the dates after a typecheck", written, written(src, "CacheSame"));
        Files.setLastModifiedTime(src.toPath(), FileTime.fromMillis(System.currentTimeMillis() + 2000));
        compiles("of the program with a later date and the same text", src);
        assertEquals("the dates after the source's date alone changed", written, written(src, "CacheSame"));
    }

    public void testAnEntryIsNamedByWhatItWasMadeFromAndNeverChanges() throws Throwable {
        forget("CacheNamed");
        File src = program(folder("named"), "CacheNamed", "one");
        compiles("of the first text", src);
        Map<File, byte[]> first = store("CacheNamed");
        assertEquals("the entries of one compile, each with its fingerprint: " + first.keySet(), 4, first.size());
        program(src.getParentFile(), "CacheNamed", "two");
        compiles("of the second text", src);
        prints("after the second", "two", "CacheNamed");
        assertEquals("the entries of two compiles", 8, store("CacheNamed").size());
        for (Map.Entry<File, byte[]> e : first.entrySet())
            assertTrue("changed: " + e.getKey(), Arrays.equals(e.getValue(), Files.readAllBytes(e.getKey().toPath())));
        for (File f : store("CacheNamed").keySet()) {
            if (!f.getName().endsWith(".fingerprint")) continue;
            // The lines of what it was made from give the name; a jar's last line says what came out.
            String lines = new String(Files.readAllBytes(f.toPath()), StandardCharsets.UTF_8).replaceFirst("(?m)^content .*\n\\z", "");
            String hash = java.util.HexFormat.of().formatHex(java.security.MessageDigest.getInstance("SHA-1").digest(lines.getBytes(StandardCharsets.UTF_8)));
            assertTrue("the name of " + f, hash.startsWith(f.getName().replaceAll(".*-([0-9a-f]{20})\\..*", "$1")));
            for (String line : new String[] { "unit CacheNamed.fss", "compiler ", "library CompilerLibrary ",
                                              "source CacheNamed.fss ", "source CompilerBuiltin.fsi ", "source Executable.fsi " })
                assertTrue("the line " + line + " in " + lines, ("\n" + lines).contains("\n" + line));
        }
    }

    /** The component's trees and jars in the store and their fingerprints, with their content. */
    private static Map<File, byte[]> store(String component) throws Exception {
        Map<File, byte[]> found = new java.util.TreeMap<File, byte[]>();
        for (File f : new File(ProjectProperties.ANALYZED_CACHE_DIR).listFiles((dir, name) -> name.startsWith(component + "-")))
            if (f.getName().matches(".*\\.(tfs|jar)(\\.fingerprint)?")) found.put(f, Files.readAllBytes(f.toPath()));
        return found;
    }

    public void testAJarThatSomethingWroteOverIsMadeAgain() throws Throwable {
        File src = program(folder("over"), "CacheOver", "one");
        compiles("of the first text", src);
        byte[] old = Files.readAllBytes(jar("CacheOver").toPath());
        program(src.getParentFile(), "CacheOver", "two");
        compiles("of the second text", src);
        // As "cat old.jar > CacheOver.jar" does: through the link, into the store.
        Files.write(jar("CacheOver").toPath(), old);
        prints("written over", "one", "CacheOver");
        compiles("over the other jar", src);
        prints("after a compile", "two", "CacheOver");
        // One byte changed, the size and the date as they were.
        byte[] bytes = Files.readAllBytes(jar("CacheOver").toPath());
        bytes[bytes.length / 2] ^= 1;
        FileTime made = Files.getLastModifiedTime(jar("CacheOver").toPath());
        Files.write(jar("CacheOver").toPath(), bytes);
        Files.setLastModifiedTime(jar("CacheOver").toPath(), made);
        compiles("over a jar of the same size and date", src);
        assertFalse("the changed jar is still there", Arrays.equals(bytes, Files.readAllBytes(jar("CacheOver").toPath())));
        prints("after another compile", "two", "CacheOver");
    }

    public void testATypecheckIsKeptAndNeverTakenForACompile() throws Throwable {
        forget("CacheChecked");
        File src = program(folder("checked"), "CacheChecked", "checked");
        assertEquals("the exit code of a typecheck", 0, fortress("typecheck", src));
        File tree = tree(ProjectProperties.ANALYZED_CACHE_DIR, src);
        FileTime made = Files.getLastModifiedTime(tree.toPath());
        assertEquals("the exit code of a second typecheck", 0, fortress("typecheck", src));
        assertEquals("the trees after the second", Arrays.asList(tree), entries(ProjectProperties.ANALYZED_CACHE_DIR, "CacheChecked", "tfs"));
        assertEquals("the date of the tree after the second", made, Files.getLastModifiedTime(tree.toPath()));
        assertFalse("a typecheck makes code", jar("CacheChecked").exists());
        compiles("after two typechecks", src);
        prints("after two typechecks and a compile", "checked", "CacheChecked");
        assertEquals("the trees after the compile", 2, entries(ProjectProperties.ANALYZED_CACHE_DIR, "CacheChecked", "tfs").size());
        // The compile's tree serves a typecheck, where the typecheck's own is gone.
        assertTrue(tree.delete());
        assertEquals("the exit code of a typecheck after the compile", 0, fortress("typecheck", src));
        assertEquals("the trees after it", 1, entries(ProjectProperties.ANALYZED_CACHE_DIR, "CacheChecked", "tfs").size());
        write(src.getParentFile(), "CacheChecked.fss", "component CacheChecked", "export Executable", "run(): () = println(nobody)", "end");
        assertFalse("a typecheck of another text, with an undefined name, exits 0", fortress("typecheck", src) == 0);
    }

    /** The tree that the command writes, which stops before a compile does. */
    private static String treeOut(String command, File src) throws Throwable {
        File out = new File(src.getParentFile(), command + ".tfs");
        Files.deleteIfExists(out.toPath());
        Shell.useCompilerLibraries();
        assertEquals("the exit code of " + command, 0, Shell.subMain(new String[] { command, "-out", out.getPath(), src.getPath() }));
        return new String(Files.readAllBytes(out.toPath()), StandardCharsets.UTF_8);
    }

    public void testATreeThatACommandWritesIsItsOwnAfterACompileToo() throws Throwable {
        forget("CacheWritten");
        File src = write(folder("written"), "CacheWritten.fss", "component CacheWritten", "export Executable", "f(x: ZZ32): String = \"n\"",
                         "f(x: String): String = x", "run(): () = println(f(\"s\"))", "end");
        String checked = treeOut("typecheck", src), desugared = treeOut("desugar", src);
        assertTrue("the overloadings of the calls in the desugared tree", desugared.contains("_newOverloadings"));
        compiles("between", src);
        assertEquals("the tree of a typecheck after a compile", checked, treeOut("typecheck", src));
        compiles("after it", src);
        assertEquals("the tree of a desugaring after a compile", desugared, treeOut("desugar", src));
    }

    /** The exit code of the command with this switch off, where one is named. */
    private static int without(String property, String command, File src) throws Throwable {
        if (property == null) return fortress(command, src);
        System.setProperty(property, "false");
        try {
            return fortress(command, src);
        } finally {
            System.clearProperty(property);
        }
    }

    public void testACheckWithASwitchTurnedDoesItsWork() throws Throwable {
        forget("CacheSwitched");
        File src = program(folder("switched"), "CacheSwitched", "switched");
        String[] switches = { null, "fortress.analyzer.answers.cache", "fortress.analyzer.overload.cache", "fortress.disable.contravariance" };
        for (int round = 0; round < 2; round++)
            for (int i = 0; i < switches.length; i++) {
                String when = switches[i] == null ? "as it is" : "without " + switches[i];
                assertEquals("the exit code of a typecheck " + when, 0, without(switches[i], "typecheck", src));
                assertEquals("the trees after a typecheck " + when + ", round " + round, round == 0 ? i + 1 : switches.length,
                             entries(ProjectProperties.ANALYZED_CACHE_DIR, "CacheSwitched", "tfs").size());
            }
    }

    /* The code generator does not infer T over the domain of an arrow type once contravariance counts. */
    public void testACompileWithASwitchTurnedGivesItsOwnAnswer() throws Throwable {
        File src = write(folder("arrows"), "CacheArrows.fss", "component CacheArrows", "export Executable",
            "trait Shape end",
            "which[\\T extends Shape\\](f: T -> ZZ32): String = \"of a shape\"", "which(f: Any): String = \"any\"",
            "ofShape(s: Shape): ZZ32 = 1",
            "run(): () = do", "  g: Shape -> ZZ32 = ofShape", "  x: Any = g", "  println(which(x))", "end", "end");
        List<String> compile = Arrays.asList(bin("fortress"), "compile", src.getPath());
        String turned = "JAVA_FLAGS=-Xmx2g -Xss64m -Djava.io.tmpdir=" + TMP + " -Dfortress.disable.contravariance=false";
        compiles("of the program", src);
        String[] after = run(src.getParentFile(), compile, turned);
        for (File f : store("CacheArrows").keySet()) assertTrue(f.delete());
        String[] alone = run(src.getParentFile(), compile, turned);
        assertEquals("the exit code and messages of a compile with contravariance after one without", String.join(" ", alone), String.join(" ", after));
    }

    public void testASwitchThatNoListHoldsIsRefused() {
        try {
            ProjectProperties.getBoolean("fortress.analyzer.unlisted.cache", true);
        } catch (Error e) {
            assertTrue(e.getMessage(), e.getMessage().contains("fortress.analyzer.unlisted.cache"));
            return;
        }
        fail("a switch that no list of ProjectProperties holds is read");
    }

    public void testATextThatComesBackIsNotCompiledAgain() throws Throwable {
        File src = program(folder("back"), "CacheBack", "one");
        compiles("of the first text", src);
        List<FileTime> written = written(src, "CacheBack");
        program(src.getParentFile(), "CacheBack", "two");
        compiles("of the second text", src);
        program(src.getParentFile(), "CacheBack", "one");
        compiles("of the first text again", src);
        prints("with the first text back", "one", "CacheBack");
        assertEquals("the date of its jar", written.get(1), Files.getLastModifiedTime(jar("CacheBack").toPath()));
    }

    public void testOldEntriesGoAndTheNamedOneStays() throws Throwable {
        File src = program(folder("many"), "CacheMany", "text 0");
        for (int i = 1; i <= 7; i++) {
            program(src.getParentFile(), "CacheMany", "text " + i);
            compiles("of text " + i, src);
        }
        prints("after seven texts", "text 7", "CacheMany");
        for (String kind : new String[] { "tfs", "jar" })
            assertEquals("the entries that are left", 4, entries(ProjectProperties.ANALYZED_CACHE_DIR, "CacheMany", kind).size());
    }

    public void testARefusedCompileLeavesTheNameAsItWas() throws Throwable {
        File src = program(folder("refused"), "CacheRefused", "accepted");
        compiles("of a program", src);
        write(src.getParentFile(), "CacheRefused.fss", "component CacheRefused", "export Executable", "run(): () = println(nobody)", "end");
        assertFalse("the compile of a program with an undefined name exits 0", fortress("compile", src) == 0);
        prints("after a refused compile", "accepted", "CacheRefused");
    }

    /* R-1617 */
    public void testARenamedHelperIsRefusedAtTheCompile() throws Throwable {
        File dir = folder("helper");
        File src = write(dir, "CacheBound.fss", "component CacheBound", "export Executable",
                         "pick(n: ZZ32): ZZ32 = builtinPrimitive(\"com.sun.fortress.nativeHelpers.CacheProbeOps.pick\")",
                         "run(): () = println(pick(41))", "end");
        File helpers = new File(dir, "classes");
        String classPath = helpers + File.pathSeparator + System.getProperty("java.class.path");
        List<String> compile = Arrays.asList(System.getProperty("java.home") + "/bin/java", "-Xmx1g", "-Xss64m", "-Dfile.encoding=UTF-8",
            "-Djava.io.tmpdir=" + TMP, "-Dfortress.caches=" + ProjectProperties.CACHES,
            "-cp", classPath, "com.sun.fortress.Shell", "compile", src.getPath());
        helper(helpers, "pick");
        String[] first = run(dir, compile);
        assertEquals("the compile with the helper: " + first[1], "0", first[0]);
        helper(helpers, "choose");
        String[] second = run(dir, compile);
        assertTrue("the compile with the helper's method renamed, exit " + second[0] + ": " + second[1],
                   !second[0].equals("0") && second[1].contains("names no static helper"));
    }

    /** A helper class with one method, from an int to an int. */
    private static void helper(File dir, String method) throws Exception {
        String name = "com/sun/fortress/nativeHelpers/CacheProbeOps";
        ClassWriter w = new ClassWriter(0);
        w.visit(Opcodes.V1_8, Opcodes.ACC_PUBLIC, name, null, "java/lang/Object", null);
        MethodVisitor m = w.visitMethod(Opcodes.ACC_PUBLIC | Opcodes.ACC_STATIC, method, "(I)I", null, null);
        m.visitCode();
        m.visitVarInsn(Opcodes.ILOAD, 0);
        m.visitInsn(Opcodes.IRETURN);
        m.visitMaxs(1, 1);
        m.visitEnd();
        w.visitEnd();
        File f = new File(dir, name + ".class");
        f.getParentFile().mkdirs();
        Files.write(f.toPath(), w.toByteArray());
    }

    /* R-1618 */
    public void testTheScriptsAndTheCompilerNameOneFolder() throws Throwable {
        File dir = folder("work");
        String home = ProjectProperties.FORTRESS_AUTOHOME;
        String f = new File(dir, "F").getPath();
        folderIs(dir, f, "FORTRESS_CACHES=" + f);
        folderIs(dir, f, "FORTRESS_CACHES", "JAVA_FLAGS=-Xmx1g -Dfortress.caches=" + f);
        folderIs(dir, f, "FORTRESS_CACHES=" + f + "2", "JAVA_FLAGS=-Dfortress.caches=" + f);
        folderIs(dir, home + "/default_repository/caches", "FORTRESS_CACHES", "JAVA_FLAGS=-Xmx1g");
        folderIs(dir, home + "/default_repository/caches-one", "FORTRESS_CACHES", "JAVA_FLAGS=-Dfortress.library=one -Xmx1g");
        folderIs(dir, home + "/default_repository/caches-one", "FORTRESS_CACHES", "FORTRESS_LIBRARY=one");
        File user = new File(dir, ".fortress");
        assertTrue(user.mkdir());
        write(user, "configuration", "fortress.caches=" + dir + "/${NAMED}/F");
        folderIs(dir, dir + "/named/F", "FORTRESS_CACHES", "NAMED=named");
    }

    /** With these settings both a run's class path and the compiler name this caches folder. */
    private static void folderIs(File dir, String folder, String... environment) throws Exception {
        String settings = " with " + Arrays.asList(environment);
        String[] classPath = run(dir, Arrays.asList(bin("run_classpath")), environment);
        assertEquals("the first folder of a run's class path" + settings, folder + "/bytecode_cache", classPath[1].split(File.pathSeparator)[0]);
        List<String> java = new ArrayList<String>(Arrays.asList(System.getProperty("java.home") + "/bin/java"));
        for (String s : environment)
            if (s.startsWith("JAVA_FLAGS=")) java.addAll(Arrays.asList(s.substring("JAVA_FLAGS=".length()).split(" ")));
        java.addAll(Arrays.asList("-cp", System.getProperty("java.class.path"), "com.sun.fortress.Shell", "expand", "CACHES"));
        assertEquals("the compiler's folder" + settings, folder, run(dir, java, environment)[1]);
    }

    /* R-1619 */
    public void testTheLastCompilesLibraryGivesTheJar() throws Throwable {
        File dir = folder("both");
        write(dir, "CacheGreeting.fsi", "api CacheGreeting", "greet(name: String): String", "end");
        File src = write(dir, "CacheGreeting.fss", "component CacheGreeting", "export CacheGreeting", "greet(name: String): String = \"hello \" || name", "end");
        compiles("with the prelude", src);
        TreeSet<String> prelude = code("CacheGreeting");
        String[] one = run(dir, Arrays.asList(bin("fortress"), "compile", src.getName()), "FORTRESS_LIBRARY=one");
        assertEquals("the compile with the one library: " + one[1], "0", one[0]);
        assertFalse("the code of the two libraries' compiles is the same: " + prelude, prelude.equals(code("CacheGreeting")));
        compiles("with the prelude again", src);
        assertEquals("the code after the prelude's compile", prelude, code("CacheGreeting"));
    }

    /** What bin/fortress prints for this command, in a JVM of its own; it exits 0. */
    private static String prints(File dir, String... command) throws Exception {
        List<String> words = new ArrayList<String>(Arrays.asList(command));
        words.set(0, bin(command[0]));
        String[] out = run(dir, words);
        assertEquals(words + ": " + out[1], "0", out[0]);
        return out[1];
    }

    public void testALinkedProgramKeepsItsParts() throws Throwable {
        File dir = folder("parts");
        String[] api = { "api CacheParts", "once(n: ZZ32): ZZ32", "end" };
        String[] component = { "component CacheParts", "export CacheParts", "once(n: ZZ32): ZZ32 = n + 1", "end" };
        write(dir, "CacheParts.fsi", api);
        File parts = write(dir, "CacheParts.fss", component);
        File use = write(dir, "CacheUseParts.fss", "component CacheUseParts", "import CacheParts.{...}", "export Executable",
                         "run(): () = println(once(41))", "end");
        assertEquals("the exit code of the link", 0, fortress("link", use));
        assertEquals("the program linked", "42", prints(dir, "fortress", "run", "CacheUseParts"));
        // The part gets another function in the place of its one, and is compiled again.
        api[1] = "twice(n: ZZ32): ZZ32";
        component[2] = "twice(n: ZZ32): ZZ32 = n + n";
        write(dir, "CacheParts.fsi", api);
        write(dir, "CacheParts.fss", component);
        compiles("of the part", parts);
        assertEquals("the program with the parts that it was linked to", "42", prints(dir, "fortress", "run", "CacheUseParts"));
        assertFalse("a link of a program that names a function that is gone exits 0", fortress("link", use) == 0);
        assertEquals("the program after a refused link", "42", prints(dir, "fortress", "run", "CacheUseParts"));
        for (int i = 0; i < 6; i++) {
            component[2] = "twice(n: ZZ32): ZZ32 = n + n + " + i;
            write(dir, "CacheParts.fss", component);
            compiles("of the part again", parts);
        }
        assertEquals("the program after six more parts", "42", prints(dir, "fortress", "run", "CacheUseParts"));
    }

    /* A link that is refused at one part, whatever it made before it came to that part. */
    public void testARefusedLinkLeavesTheProgramAsItWas() throws Throwable {
        File dir = folder("unlinked");
        String[] says = { "component CacheSays", "export CacheSays", "says(): String = \"one\"", "end" };
        String[] adds = { "component CacheAdds", "export CacheAdds", "adds(): String = \" and more\"", "end" };
        String[] use = { "component CacheUnlinked", "import CacheSays.{...}", "import CacheAdds.{...}", "export Executable",
                         "run(): () = println(says() || adds())", "end" };
        write(dir, "CacheSays.fsi", "api CacheSays", "says(): String", "end");
        write(dir, "CacheAdds.fsi", "api CacheAdds", "adds(): String", "end");
        write(dir, "CacheAdds.fss", adds);
        File first = write(dir, "CacheSays.fss", says), src = write(dir, "CacheUnlinked.fss", use);
        assertEquals("the exit code of the link", 0, fortress("link", src));
        assertEquals("the program linked", "one and more", prints(dir, "fortress", "run", "CacheUnlinked"));

        // One part is compiled again, and the other gets an error.
        says[2] = "says(): String = \"two\"";
        write(dir, "CacheSays.fss", says);
        compiles("of a part", first);
        write(dir, "CacheAdds.fss", adds[0], adds[1], "adds(): String = nobody", "end");
        assertFalse("a link with an error in a part exits 0", fortress("link", src) == 0);
        assertEquals("the program after a link that is refused", "one and more", prints(dir, "fortress", "run", "CacheUnlinked"));

        // The program itself passes, and calls what the part with the error does not have yet.
        write(dir, "CacheAdds.fsi", "api CacheAdds", "addsMore(): String", "end");
        use[4] = "run(): () = println(says() || addsMore())";
        write(dir, "CacheUnlinked.fss", use);
        assertFalse("a link of another text with an error in a part exits 0", fortress("link", src) == 0);
        assertEquals("the program after another refused link", "one and more", prints(dir, "fortress", "run", "CacheUnlinked"));

        write(dir, "CacheAdds.fss", adds[0], adds[1], "addsMore(): String = \" and still more\"", "end");
        assertEquals("the exit code of the link without the error", 0, fortress("link", src));
        assertEquals("the program linked again", "two and still more", prints(dir, "fortress", "run", "CacheUnlinked"));
    }

    /* A program that is also a part of another one: a link of that one finds it, and does not compile it again. */
    public void testALinkOfAnotherProgramLeavesAPartsOwnParts() throws Throwable {
        File dir = folder("inner");
        String[] deep = { "component CacheDeep", "export CacheDeep", "deep(): String = \"one\"", "end" };
        write(dir, "CacheDeep.fsi", "api CacheDeep", "deep(): String", "end");
        File low = write(dir, "CacheDeep.fss", deep);
        write(dir, "CacheInner.fsi", "api CacheInner", "inner(): String", "end");
        File inner = write(dir, "CacheInner.fss", "component CacheInner", "import CacheDeep.{...}", "export { CacheInner, Executable }",
                           "inner(): String = \"inner \" || deep()", "run(): () = println(inner())", "end");
        File outer = write(dir, "CacheOuter.fss", "component CacheOuter", "import CacheInner.{...}", "export Executable",
                           "run(): () = println(\"outer \" || inner())", "end");
        assertEquals("the exit code of the link", 0, fortress("link", inner));
        deep[2] = "deep(): String = \"two\"";
        write(dir, "CacheDeep.fss", deep);
        assertEquals("the exit code of the other program's link", 0, fortress("link", outer));
        assertEquals("the other program", "outer inner two", prints(dir, "fortress", "run", "CacheOuter"));
        assertEquals("the program that is a part of it", "inner one", prints(dir, "fortress", "run", "CacheInner"));
        compiles("of the program that is a part", inner);
        assertEquals("the same once it is compiled", "inner two", prints(dir, "fortress", "run", "CacheInner"));
    }

    /* What a tool leaves that copies the new files of a caches folder over another copy: the parts that older code was linked to. */
    public void testThePartsOfOlderCodeAreNotRun() throws Throwable {
        File src = program(folder("beside"), "CacheBeside", "linked");
        File parts = new File(ProjectProperties.BYTECODE_CACHE_DIR, "CacheBeside.parts"), aside = new File(parts.getPath() + ".aside");
        assertEquals("the exit code of the link", 0, fortress("link", src));
        assertEquals("the program linked", "linked", prints(src.getParentFile(), "fortress", "run", "CacheBeside"));
        assertTrue("the parts laid aside", parts.renameTo(aside));
        program(src.getParentFile(), "CacheBeside", "edited");
        compiles("of the program edited", src);
        assertTrue("the parts put back", aside.renameTo(parts));
        assertEquals("the edited program beside the older one's parts", "edited", prints(src.getParentFile(), "fortress", "run", "CacheBeside"));
    }

    /* R-1684 */
    public void testAProgramLinkedToAnotherImplementationIsLinkedAgain() throws Throwable {
        File dir = folder("relink");
        write(dir, "CacheGreeter.fsi", "api CacheGreeter", "greet(): String", "end");
        write(dir, "CacheRalph.fss", "component CacheRalph", "export CacheGreeter", "greet(): String = \"Ralph\"", "end");
        String[] asks = { "component CacheAsks", "import CacheGreeter.{...}", "export Executable", "run(): () = println(\"who? \" || greet())", "end" };
        write(dir, "CacheAsks.fss", asks);
        prints(dir, "comp/tlink", "alink", "CacheGreeter", "CacheRalph");
        try {
            prints(dir, "fortress", "link", "CacheAsks.fss");
            assertEquals("the program linked", "who? Ralph", prints(dir, "fortress", "run", "CacheAsks"));
            asks[3] = asks[3].replace("who?", "and now?");
            write(dir, "CacheAsks.fss", asks);
            prints(dir, "fortress", "link", "CacheAsks.fss");
            assertEquals("the program edited and linked again", "and now? Ralph", prints(dir, "fortress", "run", "CacheAsks"));
            prints(dir, "fortress", "link", "CacheAsks.fss");
            assertEquals("the program linked once more", "and now? Ralph", prints(dir, "fortress", "run", "CacheAsks"));
        } finally {
            prints(dir, "comp/tlink", "arm", "CacheGreeter");
        }
    }

    /** The exit code and the messages of a compile that makes all of the program, in a JVM of its own or in this one, and its class files. */
    private static Map<String, String> made(File src, boolean alone) throws Throwable {
        String component = src.getName().replace(".fss", "");
        for (File f : store(component).keySet()) assertTrue(f.delete());
        jar(component).delete();
        Map<String, String> made = new java.util.TreeMap<String, String>();
        made.put("", String.join(" ", alone ? run(src.getParentFile(), Arrays.asList(bin("fortress"), "compile", src.getPath())) : saidHere(src)));
        if (!jar(component).exists()) return made;
        JarFile jar = new JarFile(jar(component));
        try {
            for (Enumeration<JarEntry> es = jar.entries(); es.hasMoreElements(); ) {
                JarEntry e = es.nextElement();
                made.put(e.getName(), new String(jar.getInputStream(e).readAllBytes(), StandardCharsets.ISO_8859_1));
            }
        } finally {
            jar.close();
        }
        return made;
    }

    private static String[] saidHere(File src) throws Throwable {
        java.io.PrintStream out = System.out, err = System.err;
        ByteArrayOutputStream said = new ByteArrayOutputStream();
        java.io.PrintStream to = new java.io.PrintStream(said, true, "UTF-8");
        System.setOut(to);
        System.setErr(to);
        try {
            int rc = fortress("compile", src);
            return new String[] { String.valueOf(rc & 0xff), said.toString("UTF-8").trim() };
        } finally {
            System.setOut(out);
            System.setErr(err);
        }
    }

    private static void assertSame(String when, Map<String, String> expected, Map<String, String> made) {
        assertEquals("the exit code and messages of the compile " + when, expected.get(""), made.get(""));
        assertEquals("the files of the jar " + when, expected.keySet().toString(), made.keySet().toString());
        for (String file : expected.keySet()) assertTrue("the bytes of " + file + " " + when, expected.get(file).equals(made.get(file)));
    }

    /** A program that asks one question of a call twice.  The interface decides it: which declaration takes Ann. */
    private static File asks(File dir, String function) throws Exception {
        return write(dir, "CacheAsksFolk.fss", "component CacheAsksFolk", "import CacheFolk.{...}", "export Executable",
                     "run(): () = do", "  println(" + function + "(Ann))", "  println(" + function + "(Ann))", "end", "end");
    }

    private static void folk(File dir, String ann) throws Exception {
        write(dir, "CacheFolk.fsi", "api CacheFolk", "trait Folk end", "object Ann" + ann + " end", "pick(x: Folk): String", "pick(x: Any): Object",
              "greet(x: Folk): String", "greet(x: ZZ32): String", "end");
    }

    /** The checker keeps its answers, and the compiler the interfaces that it read, no longer than they hold: pick(Ann) is
     *  a String where Ann is a Folk, and an Object where it is none; there greet(Ann) is refused. */
    public void testAnInterfaceOfOneNameInAnotherFolder() throws Throwable {
        for (String function : new String[] { "pick", "greet" }) {
            File one = folder("one"), two = folder("two");
            folk(one, " extends Folk");
            folk(two, "");
            File first = asks(one, function), second = asks(two, function);
            Map<String, String> ofFirst = made(first, true), ofSecond = made(second, true);
            assertTrue("the first program alone: " + ofFirst.get(""), ofFirst.get("").equals("0 "));
            assertFalse("the two folders give one result for " + function, ofFirst.equals(ofSecond));
            assertSame("of " + function + " in the first folder", ofFirst, made(first, false));
            assertSame("in the second folder after the first", ofSecond, made(second, false));
            assertSame("in the first folder after the second", ofFirst, made(first, false));
        }
    }

    public void testAnInterfaceEditedBetweenTwoCompilesOfOneJVM() throws Throwable {
        for (String function : new String[] { "pick", "greet" }) {
            File dir = folder("edited"), src = asks(dir, function);
            String[] texts = { " extends Folk", "" };
            List<Map<String, String>> alone = new ArrayList<Map<String, String>>();
            for (String text : texts) {
                folk(dir, text);
                alone.add(made(src, true));
            }
            assertFalse("the two texts give one result for " + function, alone.get(0).equals(alone.get(1)));
            for (int i = 0; i < 4; i++) {
                folk(dir, texts[i % 2]);
                assertSame("of " + function + " after " + i + " edits of the interface", alone.get(i % 2), made(src, false));
            }
        }
    }

    /* R-1667 */
    public void testTheNamesOfOpenedTypesFromOneCompileToTheNext() throws Throwable {
        File src = write(folder("opened"), "CacheOpened.fss", "component CacheOpened", "export Executable",
            "trait Foo", "  mark(): ZZ32", "end", "object FooOne extends Foo", "  mark(): ZZ32 = 7", "end",
            "trait AnyBox comprises { Box[\\E\\] } where [\\E\\] { E extends Foo }", "end",
            "object Box[\\E extends Foo\\](item: E) extends AnyBox", "  get(): E = item", "end",
            "mkBox(): AnyBox = Box[\\FooOne\\](FooOne)",
            "ofBox[\\E extends Foo\\](b: Box[\\E\\]): ZZ32 = b.get().mark()",
            "inBox[\\E extends Foo\\](b: Box[\\E\\]): E = b.get()",
            "rank(x: Foo): ZZ32 = x.mark()", "rank(x: FooOne): ZZ32 = 2",
            "run(): () = println(ofBox(mkBox()) + rank(inBox(mkBox())))", "end");
        Map<String, String> first = made(src, false);
        assertTrue("a class of the jar names an opened type", first.toString().contains("E#"));
        assertSame("of the same program again", first, made(src, false));
    }

    public void testTheLibrarysEntriesHoldNoPlaceOnTheDisk() throws Throwable {
        compiles("of a program", program(folder("place"), "CachePlace", "placed"));
        String tree = ProjectProperties.FORTRESS_AUTOHOME + "/";
        File api = entries(ProjectProperties.ANALYZED_CACHE_DIR, "CompilerLibrary", "tfi").get(0);
        for (File f : new File[] { api, new File(api + ".fingerprint") }) {
            String text = new String(Files.readAllBytes(f.toPath()), StandardCharsets.UTF_8);
            assertTrue("the place in the checkout, in " + f, text.contains("$TREE/Library/CompilerLibrary.fsi"));
            assertFalse("the checkout's own place, in " + f, text.contains(tree));
        }
        assertEquals("the file that the tree names, read again", tree + "Library/CompilerLibrary.fsi",
                     NodeUtil.getSpan(ASTIO.readJavaAst(api.getPath()).unwrap()).begin.getFileName());
    }
}
