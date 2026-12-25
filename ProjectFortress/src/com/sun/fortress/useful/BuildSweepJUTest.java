package com.sun.fortress.useful;

import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.attribute.FileTime;
import java.util.List;
import java.util.TreeSet;

import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Opcodes;

/** The build keeps no class that a build from nothing would not make: of a source that is gone, or edited since. */
public class BuildSweepJUTest extends TestCaseWrapper {

    private Path build, sources;

    protected void setUp() throws Exception {
        Path folder = Files.createTempDirectory("BuildSweepJUTest");
        build = Files.createDirectory(folder.resolve("build"));
        sources = Files.createDirectory(folder.resolve("src"));
    }

    private void source(String place, String... lines) throws Exception {
        Path f = sources.resolve(place);
        Files.createDirectories(f.getParent());
        Files.write(f, List.of(lines));
    }

    /** A class file in the build, made from this source, with a field of each of the types. */
    private void made(String name, String source, String... types) throws Exception {
        ClassWriter w = new ClassWriter(0);
        w.visit(Opcodes.V25, Opcodes.ACC_PUBLIC, name, null, "java/lang/Object", null);
        w.visitSource(source, null);
        for (String t : types) w.visitField(Opcodes.ACC_PUBLIC, "of" + t.length(), "L" + t + ";", null, null);
        w.visitEnd();
        Path f = build.resolve(name + ".class");
        Files.createDirectories(f.getParent());
        Files.write(f, w.toByteArray());
    }

    /** The classes that are left are these. */
    private void sweepLeaves(String... names) throws Exception {
        List<String> removed = BuildSweep.sweep(build, sources);
        TreeSet<String> left = new TreeSet<String>();
        for (Path f : BuildSweep.files(build, ".class")) left.add(build.relativize(f).toString().replace(".class", ""));
        assertEquals("the classes left, with " + removed + " removed", new TreeSet<String>(List.of(names)), left);
    }

    public void testAClassGoesWithItsSource() throws Exception {
        source("a/Kept.java");
        made("a/Kept", "Kept.java");
        made("a/Kept$Inner", "Kept.java");
        made("a/Gone", "Gone.java");
        made("a/Gone$Inner", "Gone.java");
        made("a/Gone2", "Gone.java");
        sweepLeaves("a/Kept", "a/Kept$Inner");
    }

    public void testASourceMovedToAnotherPackageIsGoneFromItsOldOne() throws Exception {
        source("b/Moved.java", "package b;");
        made("a/Moved", "Moved.java");
        made("b/Moved", "Moved.java");
        sweepLeaves("b/Moved");
    }

    public void testAScalaSourceMayLieOutsideItsPackagesFolder() throws Exception {
        source("tests/Several.scala", "package a", "class One; class Two");
        made("a/One", "Several.scala");
        made("a/Two", "Several.scala");
        made("b/Three", "Several.scala");
        sweepLeaves("a/One", "a/Two");
    }

    public void testASourceThatUsesAGoneClassIsCompiledAgain() throws Exception {
        source("a/User.java");
        source("a/Other.java");
        made("a/Gone", "Gone.java");
        made("a/User", "User.java");
        made("a/User$Inner", "User.java", "a/Gone");
        made("a/Other", "Other.java", "a/User");
        sweepLeaves("a/Other");
    }

    /* Neither compiler sees that a Java source uses a class of the edited Scala source, which may be gone from it. */
    public void testAnEditedSourceAndWhatUsesItsClassesAreCompiledAgain() throws Exception {
        source("a/Edited.scala");
        source("a/User.java");
        source("a/Other.java");
        made("a/Edited", "Edited.scala");
        made("a/Dropped", "Edited.scala");
        made("a/User", "User.java", "a/Dropped");
        made("a/Other", "Other.java", "a/User");
        Files.setLastModifiedTime(sources.resolve("a/Edited.scala"), FileTime.fromMillis(System.currentTimeMillis() + 2000));
        sweepLeaves("a/Other");
    }

    public void testNothingGoesWhereEverySourceIsThere() throws Exception {
        source("a/User.java");
        made("a/User", "User.java", "a/Library");
        sweepLeaves("a/User");
    }
}
