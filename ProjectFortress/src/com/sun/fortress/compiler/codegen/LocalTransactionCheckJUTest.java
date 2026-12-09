package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A compiled access of a mutable local that no closure, task or atomic block names asks no transaction, and one of a local that a closure or a block names asks. */
public class LocalTransactionCheckJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "TransactionCheckLocals";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "sumTo(n: ZZ32): ZZ32 = do\n" +
        "  acc: ZZ32 := 0\n" +
        "  i: ZZ32 := 0\n" +
        "  while i < n do\n" +
        "    acc += i\n" +
        "    i += 1\n" +
        "  end\n" +
        "  acc\n" +
        "end\n" +
        "sumCaptured(n: ZZ32): ZZ32 = do\n" +
        "  acc: ZZ32 := 0\n" +
        "  for i <- 0#n do atomic do acc += i end end\n" +
        "  acc\n" +
        "end\n" +
        "setInBlock(n: ZZ32): ZZ32 = do\n" +
        "  acc: ZZ32 := 0\n" +
        "  atomic do acc := n end\n" +
        "  acc\n" +
        "end\n" +
        "run(): () = println(sumTo(4) + sumCaptured(4) + setInBlock(4))\n" +
        "end\n";

    private static Map<String, Integer> checks;

    private static synchronized Map<String, Integer> checksByMethod() throws Throwable {
        if (checks != null) return checks;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "LocalTransactionCheckJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final Map<String, Integer> found = new HashMap<String, Integer>();
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, final String name, String desc,
                                                 String signature, String[] exceptions) {
                    found.put(name, 0);
                    return new MethodVisitor(Opcodes.ASM9) {
                        public void visitMethodInsn(int op, String owner, String m, String d, boolean itf) {
                            if (m.equals("inATransaction") && owner.endsWith("BaseTask"))
                                found.put(name, found.get(name) + 1);
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        checks = found;
        return checks;
    }

    private static int checksIn(String method) throws Throwable {
        Integer n = checksByMethod().get(method);
        assertNotNull("the method " + method + " in the component's class", n);
        return n;
    }

    public void testUncapturedLocalsAskNothing() throws Throwable {
        assertEquals("checks in a while loop over two locals", 0, checksIn("sumTo"));
    }

    public void testCapturedLocalAsks() throws Throwable {
        assertTrue("checks at a local that a loop's closure writes", checksIn("sumCaptured") > 0);
    }

    public void testLocalNamedInABlockAsks() throws Throwable {
        assertTrue("checks at a local that an atomic block writes", checksIn("setInBlock") > 0);
    }
}
