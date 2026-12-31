package com.sun.fortress.runtimeSystem;

import java.lang.classfile.ClassFile;
import java.lang.classfile.constantpool.PoolEntry;
import java.lang.classfile.constantpool.Utf8Entry;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayDeque;
import java.util.Collection;
import java.util.Deque;
import java.util.List;
import java.util.Set;
import java.util.TreeSet;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;
import java.util.stream.Stream;

import junit.framework.TestCase;

/* The built classes of the run time, and those that they reach, name no class of the compiler, of the checker or of the syntax tree. */
public class RunTimeAloneJUTest extends TestCase {

    private static final String FORTRESS = "com/sun/fortress/";

    private static final List<String> RUN_TIME =
        List.of(FORTRESS + "runtimeSystem/", FORTRESS + "compiler/runtimeValues/", FORTRESS + "nativeHelpers/");

    /* What the run time shares with the compiler and with walk; each class of these that it reaches is read too. */
    private static final List<String> SHARED =
        List.of(FORTRESS + "useful/", FORTRESS + "numerics/", FORTRESS + "repository/ProjectProperties");

    /* A class or a package of this tree as a class file names it: a class, a type in a descriptor, or a name in a string. */
    private static final Pattern NAME = Pattern.compile("com[/.]sun[/.]fortress(?:[/.][\\w$]+)+");

    private static Path build() throws Exception {
        return Paths.get(RunTimeAloneJUTest.class.getProtectionDomain().getCodeSource().getLocation().toURI());
    }

    private static boolean under(Collection<String> places, String name) {
        return places.stream().anyMatch(place -> (name + "/").startsWith(place));
    }

    private static boolean ofTheRunTime(String name) {
        return under(RUN_TIME, name) || under(SHARED, name);
    }

    private static Path classFile(List<Path> folders, String name) {
        return folders.stream().map(f -> f.resolve(name + ".class")).filter(Files::exists).findFirst().orElse(null);
    }

    private static Set<String> names(Path classFile) throws Exception {
        Set<String> names = new TreeSet<String>();
        for (PoolEntry e : ClassFile.of().parse(Files.readAllBytes(classFile)).constantPool())
            if (e instanceof Utf8Entry) {
                Matcher m = NAME.matcher(((Utf8Entry) e).stringValue());
                while (m.find()) names.add(m.group().replace('.', '/'));
            }
        return names;
    }

    /* The classes under the run time's folders, and those of the default package, as a union's descriptor. */
    private static Set<String> runTimeClasses(List<Path> folders) throws Exception {
        Set<String> classes = new TreeSet<String>();
        for (Path folder : folders) {
            classes.addAll(classesIn(folder, "", 1));
            for (String place : RUN_TIME) classes.addAll(classesIn(folder, place, Integer.MAX_VALUE));
        }
        return classes;
    }

    private static List<String> classesIn(Path folder, String place, int depth) throws Exception {
        if (!Files.isDirectory(folder.resolve(place))) return List.of();
        try (Stream<Path> files = Files.walk(folder.resolve(place), depth)) {
            return files.map(p -> folder.relativize(p).toString().replace('\\', '/'))
                        .filter(p -> p.endsWith(".class") && !p.contains("JUTest"))
                        .map(p -> p.substring(0, p.length() - ".class".length()))
                        .collect(Collectors.toList());
        }
    }

    /* Each use of a class beyond the run time and what it shares, by the classes given and by those that they reach; reached gets every class read. */
    private static Set<String> usesBeyond(List<Path> folders, Collection<String> classes, Set<String> reached) throws Exception {
        Set<String> beyond = new TreeSet<String>();
        Deque<String> toRead = new ArrayDeque<String>(classes);
        reached.addAll(classes);
        while (!toRead.isEmpty()) {
            String reader = toRead.remove();
            for (String name : names(classFile(folders, reader))) {
                if (!ofTheRunTime(name)) {
                    if (!name.equals(reader)) beyond.add(reader.replace('/', '.') + " uses " + name.replace('/', '.'));
                } else if (classFile(folders, name) != null && reached.add(name)) {
                    toRead.add(name);
                }
            }
        }
        return beyond;
    }

    private static void assertAlone(List<Path> folders) throws Exception {
        Set<String> reached = new TreeSet<String>();
        Set<String> beyond = usesBeyond(folders, runTimeClasses(folders), reached);
        assertTrue("read " + reached, reached.contains(FORTRESS + "runtimeSystem/InstantiatingClassloader")
                                      && reached.contains(FORTRESS + "useful/Useful") && reached.contains("Union$RTTIc"));
        assertTrue(beyond.size() + " uses: " + String.join("; ", beyond), beyond.isEmpty());
    }

    public void testTheRunTime() throws Exception {
        assertAlone(List.of(build()));
    }

    /* With the one library, its folder of the run time's classes comes first on the class path. */
    public void testTheRunTimeOfTheOneLibrary() throws Exception {
        Path one = build().resolveSibling("build-one");
        assertTrue(one + " is built", Files.isDirectory(one));
        assertAlone(List.of(one, build()));
    }

    /* The same reading names what a class of the compiler uses. */
    public void testAUseOfTheCompilerIsNamed() throws Exception {
        Set<String> beyond = usesBeyond(List.of(build()), Set.of(FORTRESS + "compiler/codegen/VarCodeGen"), new TreeSet<String>());
        assertTrue(beyond.toString(), beyond.contains("com.sun.fortress.compiler.codegen.VarCodeGen uses com.sun.fortress.nodes.Type"));
    }
}
