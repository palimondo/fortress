package com.sun.fortress.runtimeSystem;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.WholeFile;

import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.Collection;

/**
 * What the wrappers of imported Java classes were made from.  A caches folder has one wrapper for a class, which each compile
 * that imports the class writes anew, so the note beside it says for which build of the compiler and which version of the
 * class it stands.
 */
public final class NativeWrappers {

    private NativeWrappers() {}

    /** The note's place in a caches folder's wrappers, and among the class path's files. */
    private static String note(String javaClass) {
        return Naming.NATIVE_PREFIX_DOT.replace('.', '/') + javaClass + ".class.fingerprint";
    }

    /** What the note of the class's wrapper says where this build made it for the class with this hash. */
    private static String of(String javaClass, String hash) {
        return "compiler " + ProjectProperties.IMPLEMENTATION_STAMP + "\njava " + javaClass + " " + hash + "\n";
    }

    /** The class's wrapper has just been made. */
    public static void made(String javaClass, Long hash) {
        if (hash == null) return;   // no unit imports the class: only another class's methods name it
        try {
            WholeFile.write(new File(ProjectProperties.NATIVE_WRAPPER_CACHE_DIR, note(javaClass)), of(javaClass, hash.toString()));
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    /** Whether the wrappers of these classes, each a name and a hash, are what this build makes for them. */
    public static boolean are(Collection<String> javaClasses) throws IOException {
        for (String c : javaClasses) {
            String[] nameAndHash = c.split(" ");
            File note = new File(ProjectProperties.NATIVE_WRAPPER_CACHE_DIR, note(nameAndHash[0]));
            if (!note.isFile() || !Files.readString(note.toPath()).equals(of(nameAndHash[0], nameAndHash[1]))) return false;
        }
        return true;
    }

    /** The same of one class for a program that runs, whose class path has the wrappers; also where the class has none. */
    static boolean fits(String javaClass, String hash) throws IOException {
        try (InputStream note = ClassLoader.getSystemResourceAsStream(note(javaClass))) {
            return note == null || new String(note.readAllBytes(), StandardCharsets.UTF_8).equals(of(javaClass, hash));
        }
    }
}
