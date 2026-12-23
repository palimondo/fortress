package com.sun.fortress.repository;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.TaggedApiName;
import com.sun.fortress.nodes.APIName;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.jar.JarFile;

/**
 * The code of components.  Each component's code is a jar in the store beside its tree, which never changes.  The folder
 * bytecode_cache is the map from names to components: for each name a link to the code that it means now.
 */
public final class ComponentCode {

    private ComponentCode() {}

    /** The place of the component's name. */
    public static File named(APIName component) {
        return new File(ProjectProperties.BYTECODE_CACHE_DIR, NamingCzar.javaPackageClassForApi(component, ".") + ".jar");
    }

    /** The code that the component's name means now, or null. */
    public static File of(APIName component) throws IOException {
        Path name = named(component).toPath();
        return Files.isSymbolicLink(name) ? name.getParent().resolve(Files.readSymbolicLink(name)).normalize().toFile() : null;
    }

    /** The file in which this JVM makes new code for the component, until it is kept. */
    public static File inTheMaking(APIName component) {
        return new File(ProjectProperties.ANALYZED_CACHE_DIR, component.getText() + "-code." + ProcessHandle.current().pid() + ".part");
    }

    static File entry(TaggedApiName name) {
        return new File(ProjectProperties.ANALYZED_CACHE_DIR, NamingCzar.deCaseName(name) + ".jar");
    }

    /** Whether the store has this code, whole. */
    static boolean has(TaggedApiName name) {
        File f = entry(name);
        if (!f.exists()) return false;
        try {
            new JarFile(f).close();
            return true;
        } catch (IOException e) {
            return false;   // damaged since it was made
        }
    }

    /** Puts the code that was made for the component into the store, and lets the component's name mean it. */
    static void keep(APIName component, Fingerprint madeFrom) throws IOException {
        TaggedApiName name = madeFrom.name(component);
        madeFrom.writeBeside(entry(name));
        Files.move(inTheMaking(component).toPath(), entry(name).toPath(), StandardCopyOption.REPLACE_EXISTING, StandardCopyOption.ATOMIC_MOVE);
        bind(component, name);
        StoreSweep.sweep(ProjectProperties.ANALYZED_CACHE_DIR, component);
    }

    /** From now on the component's name means this code. */
    static void bind(APIName component, TaggedApiName code) throws IOException {
        Path name = named(component).toPath().toAbsolutePath();
        Path to = name.getParent().relativize(entry(code).toPath().toAbsolutePath());
        if (Files.isSymbolicLink(name) && Files.readSymbolicLink(name).equals(to)) return;
        Path part = name.resolveSibling(name.getFileName() + "." + ProcessHandle.current().pid() + ".part");
        Files.deleteIfExists(part);
        Files.createSymbolicLink(part, to);
        Files.move(part, name, StandardCopyOption.ATOMIC_MOVE);
    }
}
