package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Enumeration;
import java.util.List;
import java.util.TreeMap;
import java.util.TreeSet;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.TestCaseWrapper;

/** A dotted call of a generic method that the receiver inherits and declares again names one finder on every compile: that of the receiver's own declaration, which has replaced the inherited one, whatever the identity hashes. */
public class GenericFinderOrderJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "GenericFinderOrder";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait G[\\E extends Object\\]\n" +
        "  g1[\\R extends Object\\](b: E -> R): R\n" +
        "  g2[\\R extends Object\\](b: E -> R): R\n" +
        "  g3[\\R extends Object\\](b: E -> R): R\n" +
        "  g4[\\R extends Object\\](b: E -> R): R\n" +
        "  g5[\\R extends Object\\](b: E -> R): R\n" +
        "end\n" +
        "object O extends G[\\ZZ32\\]\n" +
        "  g1[\\R extends Object\\](b: ZZ32 -> R): R = b(1)\n" +
        "  g2[\\R extends Object\\](b: ZZ32 -> R): R = b(2)\n" +
        "  g3[\\R extends Object\\](b: ZZ32 -> R): R = b(3)\n" +
        "  g4[\\R extends Object\\](b: ZZ32 -> R): R = b(4)\n" +
        "  g5[\\R extends Object\\](b: ZZ32 -> R): R = b(5)\n" +
        "end\n" +
        "id(x: ZZ32): ZZ32 = x\n" +
        "run(): () = println(O.g1[\\ZZ32\\](id) + O.g2[\\ZZ32\\](id) + O.g3[\\ZZ32\\](id) + O.g4[\\ZZ32\\](id) + O.g5[\\ZZ32\\](id))\n" +
        "end\n";

    private static final String FINDER_SIG = "(JLjava/lang/String;)Ljava/lang/Object;";

    private static TreeMap<String, TreeSet<String>> called;

    private static synchronized TreeMap<String, TreeSet<String>> findersCalled() throws Throwable {
        if (called != null) return called;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "GenericFinderOrderJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final TreeMap<String, TreeSet<String>> found = new TreeMap<String, TreeSet<String>>();
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, String name, String desc,
                                                 String signature, String[] exceptions) {
                    if (!name.equals("run")) return null;
                    return new MethodVisitor(Opcodes.ASM9) {
                        public void visitMethodInsn(int opcode, String owner, String mname, String mdesc, boolean itf) {
                            if (!mdesc.equals(FINDER_SIG)) return;
                            String plain = Naming.demangleFortressIdentifier(mname);
                            String g = plain.replaceAll("^[^g]*(g[1-5]).*$", "$1");
                            TreeSet<String> names = found.get(g);
                            if (names == null) found.put(g, names = new TreeSet<String>());
                            names.add(plain.substring(plain.indexOf(g) + 2));
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        called = found;
        return called;
    }

    public void testEachCallNamesTheFinderOfTheReceiversDeclaration() throws Throwable {
        TreeMap<String, TreeSet<String>> seen = findersCalled();
        assertEquals("the five generic methods called", "[g1, g2, g3, g4, g5]", seen.keySet().toString());
        List<String> names = new ArrayList<String>();
        for (TreeSet<String> s : seen.values()) names.add(s.toString());
        String first = names.get(0);
        for (int k = 1; k < names.size(); k++)
            assertEquals("g" + (k + 1) + " calls the finder that g1 calls, by the same declaration", first, names.get(k));
        assertTrue("each call names the object's declaration, which takes ZZ32: " + first, first.contains("FZZ32"));
    }
}
