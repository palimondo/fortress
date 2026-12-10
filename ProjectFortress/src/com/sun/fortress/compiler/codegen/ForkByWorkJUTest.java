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

/** Two calls fork where their function does work, a recursive one or one declared below that loops, and not where it is cheap, though declared above them. */
public class ForkByWorkJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "ForkByWork";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "next(x: ZZ32): ZZ32 = x + 1\n" +
        "cheapPair(x: ZZ32): ZZ32 = next(x) + next(x + 1)\n" +
        "fib(n: ZZ32): ZZ32 = if n < 2 then n else fib(n - 1) + fib(n - 2) end\n" +
        "loopPair(n: ZZ32): ZZ32 = spin(n) + spin(n + 1)\n" +
        "spin(n: ZZ32): ZZ32 = do\n" +
        "  acc: ZZ32 := 0\n" +
        "  i: ZZ32 := 0\n" +
        "  while i < n do\n" +
        "    acc := acc + i\n" +
        "    i := i + 1\n" +
        "  end\n" +
        "  acc\n" +
        "end\n" +
        "run(): () = println(cheapPair(3) + fib(10) + loopPair(100))\n" +
        "end\n";

    private static Map<String, Integer> forks;

    private static synchronized Map<String, Integer> forksByMethod() throws Throwable {
        if (forks != null) return forks;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "ForkByWorkJUTest-" + System.nanoTime());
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
                            if (m.equals("forkIfProfitable"))
                                found.put(name, found.get(name) + 1);
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        forks = found;
        return forks;
    }

    private static int forksIn(String method) throws Throwable {
        Integer n = forksByMethod().get(method);
        assertNotNull("the method " + method + " in the component's class", n);
        return n;
    }

    public void testRecursiveCallsFork() throws Throwable {
        assertEquals("forks of fib's two recursive calls", 1, forksIn("fib"));
    }

    public void testCheapCallsDeclaredAboveDoNotFork() throws Throwable {
        assertEquals("forks of two calls of next, declared above them, which does no work", 0, forksIn("cheapPair"));
    }

    public void testLoopingCallsDeclaredBelowFork() throws Throwable {
        assertEquals("forks of two calls of spin, declared below them, which loops", 1, forksIn("loopPair"));
    }
}
