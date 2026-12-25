package com.sun.fortress.runtimeSystem;

import java.io.InputStream;
import java.io.PrintWriter;
import java.util.List;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.util.TraceClassVisitor;

import com.sun.fortress.useful.Useful;

/**
 * Stamping makes the class of an instance, as Box at ZZ32, from the class of its template, Box at its static
 * parameters.  It is a function from a class file and static arguments to a class file: it loads and defines no
 * class, and needs no class loader.  What it asks of other classes it reads from their files.  The writer of
 * the instance's class (ManglingClassWriter) also asks for the class that two types on one stack share.  It
 * knows each class that it has written in this JVM, and reads the file of any other.
 */
public final class Stamping {
    private Stamping() {}

    private static final boolean LOG_FUNCTION_EXPANSION = false;

    /** The files of the classes that a template names, by name.  In a run the class loader answers from its class path. */
    public interface ClassFiles {
        /** The translation data of the template of the named instance. */
        Naming.XlationData xlationForGeneric(String instance);

        /** The file of that path, a class's internal name and its suffix, or null where there is none. */
        InputStream getResourceAsStream(String file);
    }

    /**
     * The class file of an instance.
     *
     * @param template    the class file of the template
     * @param xldata      the template's static parameters and conditions
     * @param instance    the name of the instance, demangled
     * @param sargs       the static arguments, demangled, one for each static parameter
     * @param classFiles  the files of the classes that the template names
     * @throws Error where the arguments are outside their parameters' kinds, or fail a condition of the template
     */
    public static byte[] stamp(byte[] template, Naming.XlationData xldata, String instance, List<String> sargs,
                               ClassFiles classFiles) {
        List<String> xl = xldata.staticParameterNames();
        String refused = Naming.refusedInstance(instance, xldata, sargs);
        if (refused != null) throw new Error(refused);

        ManglingClassWriter cw = new ManglingClassWriter(ClassWriter.COMPUTE_MAXS|ClassWriter.COMPUTE_FRAMES);
        ClassVisitor cvcw = LOG_FUNCTION_EXPANSION ? new TraceClassVisitor(cw, new PrintWriter(System.err)) : cw;
        new ClassReader(template).accept(new Instantiater(cvcw, Useful.map(xl, sargs), Useful.map(xl, sargs, xldata.isOprKind()),
                                                          instance, classFiles), 0);
        return cw.toByteArray();
    }
}
