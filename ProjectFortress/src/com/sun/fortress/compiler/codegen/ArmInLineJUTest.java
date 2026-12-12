package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.FileWriter;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassVisitor;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/** A group's later arm asks BaseTask.armInLine before it makes the arm's task, and has a path that runs the arm in line under its stand-in, unless the arm holds a try, which keeps its task and asks nothing. */
public class ArmInLineJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "ArmInLine";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "object Stop extends CheckedException end\n" +
        "both(n: ZZ32): ZZ32 = do\n" +
        "  var a: ZZ32 := 0\n" +
        "  var b: ZZ32 := 0\n" +
        "  do\n" +
        "    a := n + 1\n" +
        "  also do\n" +
        "    b := n + 2\n" +
        "  end\n" +
        "  a + b\n" +
        "end\n" +
        "guarded(n: ZZ32): ZZ32 = do\n" +
        "  var a: ZZ32 := 0\n" +
        "  var b: ZZ32 := 0\n" +
        "  do\n" +
        "    a := n + 1\n" +
        "  also do\n" +
        "    try\n" +
        "      if n > 100 then throw Stop end\n" +
        "      b := n + 2\n" +
        "    catch e\n" +
        "      Stop => b := 0\n" +
        "    end\n" +
        "  end\n" +
        "  a + b\n" +
        "end\n" +
        "run(): () = println(both(3) + guarded(3))\n" +
        "end\n";

    private static Map<String, List<String>> steps;

    private static synchronized Map<String, List<String>> stepsByMethod() throws Throwable {
        if (steps != null) return steps;
        com.sun.fortress.Shell.useCompilerLibraries();
        File dir = new File(System.getProperty("java.io.tmpdir"), "ArmInLineJUTest-" + System.nanoTime());
        assertTrue("a scratch folder for the program", dir.mkdirs());
        File src = new File(dir, COMPONENT + ".fss");
        FileWriter w = new FileWriter(src);
        w.write(SOURCE);
        w.close();
        com.sun.fortress.Shell.subMain(new String[] { "compile", src.getPath() });
        File jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertTrue("the program's jar " + jar, jar.length() > 0);
        final Map<String, List<String>> found = new HashMap<String, List<String>>();
        JarFile jf = new JarFile(jar);
        try {
            JarEntry e = jf.getJarEntry(COMPONENT + ".class");
            assertNotNull("the component's class in " + jar, e);
            InputStream in = jf.getInputStream(e);
            new ClassReader(in).accept(new ClassVisitor(Opcodes.ASM9) {
                public MethodVisitor visitMethod(int access, final String name, String desc,
                                                 String signature, String[] exceptions) {
                    final List<String> seen = new ArrayList<String>();
                    found.put(name, seen);
                    return new MethodVisitor(Opcodes.ASM9) {
                        public void visitTypeInsn(int op, String type) {
                            if (op == Opcodes.NEW && type.contains("$task"))
                                seen.add("new task");
                        }
                        public void visitMethodInsn(int op, String owner, String m, String d, boolean itf) {
                            if (op == Opcodes.INVOKESTATIC && owner.equals("com/sun/fortress/runtimeSystem/BaseTask"))
                                seen.add(m);
                        }
                    };
                }
            }, 0);
            in.close();
        } finally {
            jf.close();
        }
        steps = found;
        return steps;
    }

    private static List<String> stepsIn(String method) throws Throwable {
        List<String> s = stepsByMethod().get(method);
        assertNotNull("the method " + method + " in the component's class", s);
        return s;
    }

    public void testTheArmAsksBeforeItsTaskIsMade() throws Throwable {
        List<String> s = stepsIn("both");
        int asked = s.indexOf("armInLine");
        int made = s.indexOf("new task");
        assertTrue("both asks armInLine: " + s, asked >= 0);
        assertTrue("both still makes the arm's task where it can fork: " + s, made >= 0);
        assertTrue("armInLine is asked before the arm's task is made: " + s, asked < made);
    }

    public void testTheArmHasItsInLinePath() throws Throwable {
        List<String> s = stepsIn("both");
        int taken = s.indexOf("childGamma");
        int entered = s.indexOf("enterArmInLine");
        int left = s.lastIndexOf("leaveArmInLine");
        assertTrue("the arm's place in the pedigree is taken at the group's start, before its task would be made: " + s,
                   taken >= 0 && taken < s.indexOf("new task"));
        assertTrue("the arm in line runs under its stand-in, entered and then left: " + s,
                   entered > taken && left > entered);
    }

    public void testAnArmWithATryKeepsItsTask() throws Throwable {
        List<String> s = stepsIn("guarded");
        assertTrue("guarded makes the arm's task: " + s, s.contains("new task"));
        assertFalse("guarded asks nothing for an arm that holds a try: " + s, s.contains("armInLine"));
        assertFalse("guarded has no in-line path for an arm that holds a try: " + s, s.contains("enterArmInLine"));
    }
}
