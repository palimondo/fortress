/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.runtimeSystem;

// This class allows us to wrap ClassWriters.
// It gives us the ability to turn bytecode debugging on and off.

import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.*;
import org.objectweb.asm.util.*;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.Useful;

// Under ASM 3 this class subclassed ClassWriter directly and overrode its
// visit methods to mangle names on the way in.  ASM 4+ makes every
// ClassWriter.visit* method final, so the mangling now lives in a
// ClassVisitor that delegates to an internal ClassWriter; only
// getCommonSuperClass still needs a ClassWriter subclass.
public class ManglingClassWriter extends ClassVisitor {

    public final static boolean TRACE_METHODS = ProjectProperties.getBoolean("fortress.bytecode.list", false);
    public final static boolean TWEAK_ERASED_UNIONS = true;

    /*
     * The frames registry.  ASM computes a method's stack-map frames when the method ends, and
     * asks getCommonSuperClass for the common superclass of the two class types at each join.
     * ASM's own answer loads both classes; this one loads none.  It reads each class's header,
     * its access, superclass and interfaces, from the first of:
     *   - the class under construction, as its visit gives it;
     *   - every class that a writer has begun, the class loader's since the JVM started, the code
     *     generator's since the jar that it writes started, as its visit gave it (WRITTEN);
     *   - the class's file: in the jar being written (PENDING), in the bytecode cache's jar of
     *     its component, or on the class path;
     *   - for a name that the class loader stamps from a template, the template's header put
     *     through the loader's Instantiater, as the loader stamps it, without defining it.
     * A join with a name that none of these holds answers java/lang/Object.  The code
     * generator's classes are held until their jar closes, and their frames are then computed
     * again (recomputeFrames), when every class of the component is known.
     */

    /** What a join needs of a class. */
    private static final class Header {
        final int access;
        final String superName;
        final String[] interfaces;
        Header(int access, String superName, String[] interfaces) {
            this.access = access;
            this.superName = superName;
            this.interfaces = interfaces == null ? new String[0] : interfaces;
        }
        boolean isInterface() {
            return (access & Opcodes.ACC_INTERFACE) != 0;
        }
    }

    /** A name whose header the registry does not hold. */
    private static final class Unknown extends Exception {
        Unknown(String name) {
            super(name, null, false, false);
        }
    }

    private static final Map<String, Header> WRITTEN = new ConcurrentHashMap<String, Header>();
    private static final Map<String, byte[]> PENDING = new ConcurrentHashMap<String, byte[]>();
    private static final Map<String, Header> READ = new ConcurrentHashMap<String, Header>();
    private static final Map<String, OpenJar> JARS = new ConcurrentHashMap<String, OpenJar>();

    /** The component whose code is being made, or null: its name still means its earlier code, which is not read. */
    private static volatile String inTheMaking = null;

    public static void startComponent(String name) {
        inTheMaking = name;
        READ.clear();
    }

    /** A jar of the bytecode cache, open while its file is unchanged. */
    private static final class OpenJar {
        final JarFile jar;
        final long modified;
        final long length;
        OpenJar(File f) throws IOException {
            this.modified = f.lastModified();
            this.length = f.length();
            this.jar = new JarFile(f);
        }
    }

    /** The bytecode cache's jar of the named class's component, or null. */
    private static JarFile componentJar(String name) {
        String top = InstantiatingClassloader.topLevelName(name);
        if (top == null || top.equals(inTheMaking)) return null;
        File f = new File(ProjectProperties.fileName(ProjectProperties.BYTECODE_CACHE_DIR, top, "jar"));
        OpenJar o = JARS.get(f.getPath());
        if (o != null && o.modified == f.lastModified() && o.length == f.length()) return o.jar;
        if (o != null) {
            JARS.remove(f.getPath());
            READ.clear();
            try {
                o.jar.close();
            } catch (IOException e) {
                // the old file is not read again
            }
        }
        if (!f.isFile()) return null;
        try {
            o = new OpenJar(f);
        } catch (IOException e) {
            return null;   // a jar still being written has no central directory yet
        }
        JARS.put(f.getPath(), o);
        return o.jar;
    }

    /** A class's file ("class") or a template's translation ("xlation"), as its jar or the class path holds it, or null. */
    private static byte[] classFile(String name, String suffix) {
        String file = name + "." + suffix;
        byte[] b = PENDING.get(file);
        if (b != null) return b;
        try {
            JarFile jar = componentJar(name);
            JarEntry e = jar == null ? null : jar.getJarEntry(file);
            InputStream in = e != null ? jar.getInputStream(e) : ClassLoader.getSystemResourceAsStream(file);
            if (in == null) return null;
            try {
                return in.readAllBytes();
            } finally {
                in.close();
            }
        } catch (IOException e) {
            return null;
        }
    }

    /** The header of a class that the class under construction is not, or null. */
    private static Header header(String name) {
        Header h = WRITTEN.get(name);
        if (h == null) h = READ.get(name);
        if (h != null) return h;
        byte[] b = classFile(name, "class");
        if (b != null) {
            ClassReader cr = new ClassReader(b);
            h = new Header(cr.getAccess(), cr.getSuperName(), cr.getInterfaces());
        } else {
            h = stampedHeader(name);
        }
        if (h != null) READ.put(name, h);
        return h;
    }

    /**
     * The header that the class loader gives a name that it stamps from a template, worked out
     * without defining it: the template's header put through the loader's Instantiater.  Null for
     * a closure, a generic function's instance, a class that the loader makes from no template
     * (an arrow, a tuple, a union), and a name of no class.
     */
    private static Header stampedHeader(String name) {
        if (name.indexOf(Naming.LEFT_OXFORD_CHAR) < 0 || name.contains(Naming.ENVELOPE) || name.contains(Naming.GEAR))
            return null;
        String dename = Naming.demangleFortressIdentifier(name);
        ArrayList<String> sargs = new ArrayList<String>();
        String template = InstantiatingClassloader.genericTemplateName(dename, Naming.LEFT_OXFORD_CHAR, Naming.RIGHT_OXFORD_CHAR, sargs);
        byte[] xb = classFile(template, "xlation");
        byte[] tb = xb == null ? null : classFile(template, "class");
        if (tb == null) return null;
        final Header[] got = new Header[1];
        try {
            Naming.XlationData xl = Naming.XlationData.fromBytes(xb);
            ClassVisitor recorder = new ClassVisitor(Opcodes.ASM9) {
                public void visit(int version, int access, String n, String sig, String sup, String[] ifs) {
                    String[] mangled = new String[ifs == null ? 0 : ifs.length];
                    for (int i = 0; i < mangled.length; i++) mangled[i] = Naming.mangleFortressIdentifier(ifs[i]);
                    got[0] = new Header(access, Naming.mangleFortressIdentifier(sup), mangled);
                }
            };
            new ClassReader(tb).accept(new Instantiater(recorder, Useful.map(xl.staticParameterNames(), sargs),
                                                        Useful.map(xl.staticParameterNames(), sargs, xl.isOprKind()),
                                                        dename, null),
                                       ClassReader.SKIP_CODE | ClassReader.SKIP_DEBUG | ClassReader.SKIP_FRAMES);
        } catch (Exception e) {
            return null;   // a template that does not fit the name gives no header
        }
        return got[0];
    }

    /** The class file with its frames computed again, now that the registry knows every class of its jar. */
    protected static byte[] recomputeFrames(byte[] bytes) {
        ClassReader cr = new ClassReader(bytes);
        // Not new ClassWriter(cr, ...), which copies an unchanged method as it is, frames and all.
        FortressClassWriter w = new FortressClassWriter(ClassWriter.COMPUTE_FRAMES);
        w.noteThis(cr.getAccess(), cr.getClassName(), cr.getSuperName(), cr.getInterfaces());
        cr.accept(w, ClassReader.SKIP_FRAMES);
        return w.toByteArray();
    }

    /** A class file or translation of the jar being written, which the registry reads until the jar closes. */
    protected static void notePending(String file, byte[] bytes) {
        PENDING.put(file, bytes);
    }

    protected static void forgetPending(String file) {
        PENDING.remove(file);
    }

    /** A jar starts: of the other components' classes, the registry knows what their jars hold now. */
    protected static void startJar() {
        PENDING.clear();   // also the files of a compile that stopped before its jar closed
        WRITTEN.clear();
        READ.clear();
    }

    private static class FortressClassWriter extends ClassWriter {
        FortressClassWriter(int flags) {
            super(flags);
        }

        /* The class under construction, as its visit gives it (names mangled). */
        private String thisName;
        private Header thisHeader;

        void noteThis(int access, String name, String superName, String[] interfaces) {
            thisName = name;
            thisHeader = new Header(access, superName, interfaces);
            WRITTEN.put(name, thisHeader);
        }

        private Header lookup(String name) throws Unknown {
            Header h = name.equals(thisName) ? thisHeader : header(name);
            if (h == null) throw new Unknown(name);
            return h;
        }

        /** Whether a is b or below it. */
        private boolean below(String a, String b) throws Unknown {
            if (a.equals(b) || b.equals(Naming.javaObject)) return true;
            Header h = lookup(a);
            if (h.superName != null && below(h.superName, b)) return true;
            for (String i : h.interfaces)
                if (below(i, b)) return true;
            return false;
        }

        /** The class and its superclasses, to java/lang/Object. */
        private List<String> superclasses(String t) throws Unknown {
            List<String> chain = new ArrayList<String>();
            for (String c = t; c != null; c = lookup(c).superName) {
                chain.add(c);
                if (c.equals(Naming.javaObject)) break;
            }
            return chain;
        }

        /**
         * ASM's rule (ClassWriter.getCommonSuperClass), over headers: between two classes, the first
         * superclass of the first that the second is below.  Where one is an interface, the other if it
         * is below it, else java/lang/Object, which the type-checking verifier takes wherever an
         * interface is wanted (JVMS 4.10.1.2); so also where an interface's supertypes are unknown.
         */
        @Override
        protected String getCommonSuperClass(String type1, String type2) {
            try {
                if (lookup(type1).isInterface() || lookup(type2).isInterface()) {
                    try {
                        if (below(type2, type1)) return type1;
                        if (below(type1, type2)) return type2;
                    } catch (Unknown u) {
                        // java/lang/Object
                    }
                    return Naming.javaObject;
                }
                List<String> second = superclasses(type2);
                for (String c : superclasses(type1))
                    if (second.contains(c)) return c;
            } catch (Unknown u) {
                // java/lang/Object
            }
            return Naming.javaObject;
        }
    }

    private final FortressClassWriter writer;

    public ManglingClassWriter(int flags) {
        this(new FortressClassWriter(flags));
    }

    private ManglingClassWriter(FortressClassWriter writer) {
        super(Opcodes.ASM9, writer);
        this.writer = writer;
    }

    public byte[] toByteArray() {
        return writer.toByteArray();
    }

    /**
     * Whether the class is written with each union and intersection type in a descriptor erased to Object, its
     * text joined to the member's name.  A declaration and each use of it follow the same rule.
     */
    protected boolean erases() {
        return true;
    }

    /**
     * Mangles name/desc/sig before handing off.
     */
    public MethodVisitor visitMethod(int access, String name, String desc, String signature, String[] exceptions) {
        StringBuilder erasedContent = new StringBuilder();
        signature = Naming.mangleFortressIdentifier(signature);
        desc = Naming.mangleMethodSignature(desc, erasedContent, erases());
        boolean is_not_special = ! Naming.pointyDelimitedInitMethod(name);
        name = Naming.mangleMemberName(TWEAK_ERASED_UNIONS && is_not_special ? name + erasedContent: name); // Need to mangle somehow if NOT ERASED

        return visitNoMangleMethod(access, name, desc, signature, exceptions);
    }

    public MethodVisitor visitCGMethod(int access, String name, String desc, String signature, String[] exceptions) {
        name = Naming.mangleMemberName(name);
        signature = Naming.mangleFortressIdentifier(signature);
        desc = Naming.mangleMethodSignature(desc);

        return visitNoMangleMethod(access, name, desc, signature, exceptions);
    }

    /**
     * Does not mangle name/desc/sig; takes them as provided.
     *
     * @param access
     * @param name
     * @param desc
     * @param signature
     * @param exceptions
     * @return
     */
    public ManglingMethodVisitor visitNoMangleMethod(int access, String name, String desc, String signature, String[] exceptions) {
        MethodVisitor mv = super.visitMethod(access, name, desc, signature, exceptions);
        return new ManglingMethodVisitor(TRACE_METHODS ? new TraceMethodVisitor(mv, new Textifier()) : mv, access, name, desc, erases());
    }

    @Override
    public void visit(int version, int access, String name, String signature,
            String superName, String[] interfaces) {
        signature = Naming.mangleFortressIdentifier(signature);
        name = Naming.mangleFortressIdentifier(name);
        superName = Naming.mangleFortressIdentifier(superName);

        String[] _interfaces =
            interfaces == null ? null : new String[interfaces.length];
        if (interfaces != null)
            for (int i = 0; i < interfaces.length; i++)
                _interfaces[i] = Naming.mangleFortressIdentifier(interfaces[i]);

        if (TRACE_METHODS) {
            System.out.println(name  + " extends " + superName + " implements " + Useful.listInCurlies(interfaces));
        }

        writer.noteThis(access, name, superName, _interfaces);
        super.visit(version, access, name, signature, superName, _interfaces);
    }


    @Override
    public FieldVisitor visitField(int access, String name, String desc,
            String signature, Object value) {
        StringBuilder erasedContent = new StringBuilder();
        signature = Naming.mangleFortressIdentifier(signature);
        desc = Naming.mangleFortressDescriptor(desc, erasedContent, erases());
        name = Naming.mangleMemberName(TWEAK_ERASED_UNIONS ? name + erasedContent: name); // Need to mangle somehow if NOT ERASED
        if (TRACE_METHODS) {
                System.out.println(desc + " " + name);
        }
        return super.visitField(access, name, desc, signature, value);
    }


    @Override
    public void visitInnerClass(String name, String outerName,
            String innerName, int access) {
        name = Naming.mangleFortressIdentifier(name);
        outerName = Naming.mangleFortressIdentifier(outerName);
        innerName = Naming.mangleFortressIdentifier(innerName);
        super.visitInnerClass(name, outerName, innerName, access);
    }


    @Override
    public void visitOuterClass(String owner, String name, String desc) {
        name = Naming.mangleFortressIdentifier(name);
        owner = Naming.mangleFortressIdentifier(owner);
        desc = Naming.mangleFortressDescriptor(desc);
        super.visitOuterClass(owner, name, desc);
    }


    /**
     * A class's SourceFile attribute names its source file without the file's
     * folders, as javac's does, so that the class does not depend on where the
     * source sits on disk.
     */
    @Override
    public void visitSource(String file, String debug) {
        if (file != null) file = new java.io.File(file).getName();
        super.visitSource(file, debug);
    }

}
