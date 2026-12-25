package com.sun.fortress.useful;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.stream.Collectors;
import java.util.stream.Stream;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.Opcodes;

/**
 * Takes out of a build folder, before the build compiles into it, the classes that a build from nothing would not make:
 * those whose source is gone, and those that an edited source may no longer declare.  Neither javac nor scalac removes a
 * class, so that a test that reads every class of the build would judge it, and a source that still uses it would compile.
 * A source that uses one of these classes loses its own too, so that it is compiled again, and refused where what it uses
 * is gone.
 */
public final class BuildSweep {

    /** A class file: the class's name as class files write it, its source by the folder of its package, and its bytes as text. */
    private record Made(Path file, String name, String source, String bytes) {}

    private BuildSweep() {}

    /** Sweeps each build folder by the folder of its sources: build, sources, build, sources ... */
    public static void main(String[] folders) throws IOException {
        for (int i = 0; i + 1 < folders.length; i += 2) {
            List<String> removed = sweep(Path.of(folders[i]), Path.of(folders[i + 1]));
            if (!removed.isEmpty()) System.out.println(removed.size() + " classes removed: their sources are gone or edited, or use a class of such a source");
        }
    }

    /** Removes the classes and answers their names. */
    static List<String> sweep(Path build, Path sources) throws IOException {
        List<Made> made = files(build, ".class").parallelStream().map(BuildSweep::read).filter(m -> m.source != null).toList();
        Map<String, List<Path>> named = files(sources, "").stream().collect(Collectors.groupingBy(f -> f.getFileName().toString()));
        Set<String> changed = new HashSet<String>();    // the classes whose source is gone or edited
        for (Made m : made) {
            Path source = find(m.source, sources, named);
            if (source == null || Files.getLastModifiedTime(m.file).compareTo(Files.getLastModifiedTime(source)) < 0) changed.add(m.name);
        }
        Set<String> swept = made.parallelStream()       // the sources whose classes go
            .filter(m -> changed.contains(m.name) || changed.stream().anyMatch(m.bytes::contains))
            .map(Made::source).collect(Collectors.toSet());
        List<String> removed = new ArrayList<String>();
        for (Made m : made)
            if (swept.contains(m.source)) {
                Files.delete(m.file);
                removed.add(m.name);
            }
        return removed;
    }

    /* A source lies in the folder of its package, or elsewhere, as scalac allows, and says which package it is in. */
    private static Path find(String source, Path sources, Map<String, List<Path>> named) {
        Path usual = sources.resolve(source);
        if (Files.exists(usual)) return usual;
        int slash = source.lastIndexOf('/');
        String header = "package " + source.substring(0, Math.max(slash, 0)).replace('/', '.');
        for (Path f : named.getOrDefault(source.substring(slash + 1), List.of()))
            if (new String(bytes(f), StandardCharsets.UTF_8).lines().anyMatch(line -> line.strip().equals(header))) return f;
        return null;
    }

    private static Made read(Path file) {
        byte[] bytes = bytes(file);
        ClassReader reader = new ClassReader(bytes);
        String name = reader.getClassName();
        String[] source = { null };
        reader.accept(new ClassVisitor(Opcodes.ASM9) {
            public void visitSource(String file, String debug) {
                if (file != null) source[0] = name.substring(0, name.lastIndexOf('/') + 1) + file;
            }
        }, ClassReader.SKIP_CODE | ClassReader.SKIP_FRAMES);
        return new Made(file, name, source[0], new String(bytes, StandardCharsets.ISO_8859_1));
    }

    private static byte[] bytes(Path file) {
        try {
            return Files.readAllBytes(file);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    static List<Path> files(Path folder, String suffix) throws IOException {
        if (!Files.isDirectory(folder)) return List.of();
        try (Stream<Path> all = Files.walk(folder)) {
            return all.filter(f -> f.toString().endsWith(suffix) && !Files.isDirectory(f)).toList();
        }
    }
}
