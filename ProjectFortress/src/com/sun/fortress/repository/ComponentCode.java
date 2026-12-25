package com.sun.fortress.repository;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.TaggedApiName;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.runtimeSystem.ProgramParts;
import com.sun.fortress.useful.WholeFile;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.ArrayList;
import java.util.Collection;
import java.util.List;

/**
 * The code of components.  Each component's code is a jar in the store beside its tree, which never changes.  The folder
 * bytecode_cache is the map from names to components: for each name a link to the code that it means now, and, for a program
 * that was linked, the folder NAME.parts with such links to its parts, which it keeps whatever is compiled later.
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

    /**
     * Whether the store has this code, as it was made, and the caches folder the wrappers of Java classes that it calls.  A
     * component's name leads to the code, so that a tool can write over it; and each compile that uses a Java class writes its
     * wrapper anew.
     */
    static boolean has(TaggedApiName name) throws IOException {
        return Fingerprint.holds(entry(name)) && ProgramParts.hasItsWrappers(entry(name));
    }

    /** Puts the code that was made for the component into the store, and lets the component's name mean it. */
    static void keep(APIName component, Fingerprint madeFrom, ComponentFacts facts) throws IOException {
        keep(component, madeFrom, facts.digests());
    }

    private static void keep(APIName component, Fingerprint madeFrom, String digests) throws IOException {
        TaggedApiName name = madeFrom.name(component);
        madeFrom.writeBeside(entry(name), inTheMaking(component));
        WholeFile.write(ProgramParts.beside(entry(name)), ProgramParts.asked(inTheMaking(component), digests));
        Files.move(inTheMaking(component).toPath(), entry(name).toPath(), StandardCopyOption.REPLACE_EXISTING, StandardCopyOption.ATOMIC_MOVE);
        bind(component, name);
        StoreSweep.sweep(ProjectProperties.ANALYZED_CACHE_DIR, component);
    }

    /** As keep, for code that a link made out of the component's code by putting names in the place of others. */
    public static void keepLinked(APIName component, File from, List<String> links) throws IOException {
        Fingerprint madeFrom = Fingerprint.readBeside(from).add("code", from.getName());
        for (String link : links) madeFrom.add("link", link);
        keep(component, madeFrom, ProgramParts.digests(from));
    }

    /** From now on the component's name means this code.  Where it meant other code, this one is linked to nothing yet. */
    static void bind(APIName component, TaggedApiName code) throws IOException {
        Path name = named(component).toPath().toAbsolutePath();
        Path to = name.getParent().relativize(entry(code).toPath().toAbsolutePath());
        if (Files.isSymbolicLink(name) && Files.readSymbolicLink(name).equals(to)) return;
        unlink(component);
        Path part = name.resolveSibling(name.getFileName() + "." + ProcessHandle.current().pid() + ".part");
        Files.deleteIfExists(part);
        Files.createSymbolicLink(part, to);
        Files.move(part, name, StandardCopyOption.ATOMIC_MOVE);
    }

    private static File parts(APIName program) {
        return new File(ProjectProperties.BYTECODE_CACHE_DIR, program.getText() + ".parts");
    }

    /** From now on the program that this name means runs with the code that these components' names mean now. */
    static void link(APIName program, Collection<APIName> components) throws IOException {
        File parts = parts(program);
        File made = new File(parts.getPath() + "." + ProcessHandle.current().pid() + ".part");
        delete(made);
        Files.createDirectory(made.toPath());
        for (APIName c : components) {
            File code = of(c);
            if (code != null)
                Files.createSymbolicLink(made.toPath().resolve(named(c).getName()),
                                         parts.toPath().toAbsolutePath().relativize(code.toPath().toAbsolutePath()));
        }
        delete(parts);
        Files.move(made.toPath(), parts.toPath(), StandardCopyOption.ATOMIC_MOVE);
    }

    /** From now on the program runs with what the names of its parts mean when it runs. */
    static void unlink(APIName program) {
        delete(parts(program));
    }

    /** The links of the folder that maps names, and those of its linked programs. */
    static List<Path> links() throws IOException {
        List<Path> found = new ArrayList<Path>();
        File[] names = new File(ProjectProperties.BYTECODE_CACHE_DIR).listFiles();
        if (names == null) return found;
        for (File f : names) {
            File[] parts = f.getName().contains(".parts") ? f.listFiles() : null;
            for (File link : parts == null ? new File[] { f } : parts)
                if (Files.isSymbolicLink(link.toPath())) found.add(link.toPath());
        }
        return found;
    }

    private static void delete(File folder) {
        File[] files = folder.listFiles();
        if (files != null) for (File f : files) f.delete();
        folder.delete();
    }
}
