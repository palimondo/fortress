package com.sun.fortress.runtimeSystem;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.WholeFile;

import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;

/**
 * What the wrappers of imported Java classes were made from.  A caches folder has one wrapper for a class, which each compile
 * that imports the class writes anew, so the note beside it says for which build of the compiler and which version of the
 * class it stands.
 */
public final class NativeWrappers {

    private NativeWrappers() {}

    /** What the note's name has after the wrapper's. */
    private static final String NOTE = ".fingerprint";

    /** The wrapper's place in a caches folder's wrappers, and among the class path's files. */
    private static String wrapper(String javaClass) {
        return Naming.NATIVE_PREFIX_DOT.replace('.', '/') + javaClass + ".class";
    }

    /** What the note of the class's wrapper starts with where this build made it for the class with this hash; with any hash, where that is null. */
    private static String start(String javaClass, String hash) {
        return "compiler " + ProjectProperties.IMPLEMENTATION_STAMP + "\njava " + javaClass + " " + (hash == null ? "" : hash + "\n");
    }

    private static File inCaches(String file) {
        return new File(ProjectProperties.NATIVE_WRAPPER_CACHE_DIR, file);
    }

    /** The class's wrapper has just been made. */
    public static void made(String javaClass, long hash) throws IOException {
        WholeFile.write(inCaches(wrapper(javaClass) + NOTE), start(javaClass, Long.toString(hash)));
    }

    /** The Java class whose wrapper has this dotted name, or null. */
    static String wrapped(String name) {
        return name.startsWith(Naming.NATIVE_PREFIX_DOT) ? name.substring(Naming.NATIVE_PREFIX_DOT.length()).replace('.', '/') : null;
    }

    /** Whether the class's wrapper is there and what this build makes for the class with this hash, or with any: the one of a run's class path, or the caches folder's. */
    static boolean fits(String javaClass, String hash, boolean running) throws IOException {
        String wrapper = wrapper(javaClass), beside = wrapper + NOTE;
        if (running ? ClassLoader.getSystemResource(wrapper) == null : !inCaches(wrapper).isFile() || !inCaches(beside).isFile()) return false;
        try (InputStream note = running ? ClassLoader.getSystemResourceAsStream(beside) : new FileInputStream(inCaches(beside))) {
            return note != null && new String(note.readAllBytes(), StandardCharsets.UTF_8).startsWith(start(javaClass, hash));
        }
    }
}
