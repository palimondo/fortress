package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.io.InputStream;
import java.nio.file.Files;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.tree.AbstractInsnNode;
import org.objectweb.asm.tree.ClassNode;
import org.objectweb.asm.tree.FieldInsnNode;
import org.objectweb.asm.tree.MethodInsnNode;
import org.objectweb.asm.tree.MethodNode;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes.Decl;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.ObjectDecl;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.TraitObjectDecl;
import com.sun.fortress.nodes_util.ASTIO;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.TestCaseWrapper;
import com.sun.fortress.useful.Useful;

/**
 * The entry that Entry gives for a declaration is the method that the compiled component holds:
 * its class, name and signature, and whether that class and method are called as the entry says.
 */
public class EntryJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "EntryMethods";

    private static final String SOURCE =
        "component " + COMPONENT + "\n" +
        "export Executable\n" +
        "trait Shape\n" +
        "  scale(k: ZZ32): ZZ32 = k\n" +
        "  veiled(k: ZZ32): ZZ32\n" +
        "  paired(p: (ZZ32, String)): ZZ32 = 1\n" +
        "  same[\\T extends Any\\](x: T): T = x\n" +
        "  whole[\\T extends Any\\](p: (T, ZZ32)): T = do (x, y) = p; x end\n" +
        "  grow(k: ZZ32, self): ZZ32 = k\n" +
        "  grown[\\T extends Any\\](k: T, self, j: ZZ32): T = k\n" +
        "end\n" +
        "trait Box[\\T extends Any\\]\n" +
        "  held(x: T): T = x\n" +
        "  wrap[\\U extends Any\\](x: U, y: T): U = x\n" +
        "  into(self, x: T): T = x\n" +
        "end\n" +
        "object Dot(side: ZZ32) extends Shape\n" +
        "  veiled(k: ZZ32): ZZ32 = side\n" +
        "  far(x: ZZ32): ZZ32 = x\n" +
        "  far(x: Any): ZZ32 = side\n" +
        "end\n" +
        "object Pack[\\T extends Any\\](first: T, p: (T, ZZ32)) extends Box[\\T\\] end\n" +
        "one(p: (ZZ32, String)): ZZ32 = 1\n" +
        "two(x: ZZ32, y: String): ZZ32 = 2\n" +
        "none(): () = ()\n" +
        "over(x: ZZ32): ZZ32 = x\n" +
        "over(x: Any): ZZ32 = 0\n" +
        "generic[\\T extends Any\\](x: T): T = x\n" +
        "run(): () = do\n" +
        "  println(generic[\\ZZ32\\](3))\n" +
        "  println(over(4))\n" +
        "  println(Pack[\\ZZ32\\](5, (6, 7)).held(8))\n" +
        "  box: Box[\\(ZZ32, String)\\] = Pack[\\(ZZ32, String)\\]((1, \"a\"), ((2, \"b\"), 3))\n" +
        "  (n, s) = box.held((4, \"c\"))\n" +
        "  println(n)\n" +
        "  f: (ZZ32, String) -> ZZ32 = two\n" +
        "  println(f(9, \"d\"))\n" +
        "end\n" +
        "end\n";

    private static Component tree;
    private static File jar;

    private static synchronized Component program() throws Throwable {
        if (tree != null) return tree;
        Shell.useCompilerLibraries();
        File dir = Files.createTempDirectory("EntryJUTest").toFile();
        File src = new File(dir, COMPONENT + ".fss"), out = new File(dir, COMPONENT + ".tfs");
        Files.write(src.toPath(), SOURCE.getBytes("UTF-8"));
        assertEquals("the compile", 0, Shell.subMain(new String[] { "compile", src.getPath() }));
        jar = new File(ProjectProperties.BYTECODE_CACHE_DIR, COMPONENT + ".jar");
        assertEquals("the phases up to the desugaring", 0, Shell.subMain(new String[] { "desugar", "-out", out.getPath(), src.getPath() }));
        return tree = (Component) ASTIO.readJavaAst(out.getPath()).unwrap();
    }

    private static APIName here() throws Throwable {
        return program().getName();
    }

    private static TraitObjectDecl type(String name) throws Throwable {
        for (Decl d : program().getDecls())
            if (d instanceof TraitObjectDecl && NodeUtil.nameString(((TraitObjectDecl) d).getHeader().getName()).equals(name))
                return (TraitObjectDecl) d;
        throw new AssertionError("no type " + name);
    }

    /** What an entry reads of the declaration name of the type in, or of the top level, where in is null; the nth of its overloads. */
    private static FnNameInfo declaration(String in, String name, int nth) throws Throwable {
        TraitObjectDecl declarer = in == null ? null : type(in);
        for (Decl d : in == null ? program().getDecls() : declarer.getHeader().getDecls())
            if (d instanceof FnDecl && NodeUtil.nameString(((FnDecl) d).getHeader().getName()).equals(name) && nth-- == 0)
                return new FnNameInfo((FnDecl) d, declarer, here());
        throw new AssertionError("no declaration " + name);
    }

    private static ClassNode classOf(Entry e) throws Throwable {
        // A generic type's class file leaves the static parameters out of its name, as a template's does.
        String file = Naming.mangleFortressIdentifier(
            e.isTemplate() ? e.templateClass() : e.owner.replaceFirst("\u27e6T\u27e7", "\u27e6\u27e7")) + ".class";
        JarFile jf = new JarFile(jar);
        try {
            JarEntry je = jf.getJarEntry(file);
            assertNotNull("the class " + file + " of " + e, je);
            InputStream in = jf.getInputStream(je);
            ClassNode c = new ClassNode();
            new ClassReader(in).accept(c, 0);
            return c;
        } finally {
            jf.close();
        }
    }

    private static MethodNode methodOf(ClassNode c, Entry e) {
        for (MethodNode m : c.methods)
            if (m.name.equals(Naming.mangleMemberName(e.name)) && m.desc.equals(Naming.mangleMethodSignature(e.signature())))
                return m;
        return null;
    }

    /** The compiled component holds the entry of the declaration at the place, and it is of the kind and takes the parameters given. */
    private static Entry holds(FnNameInfo d, Entry.Place place, Entry.Call call, int... parameters) throws Throwable {
        Entry e = Entry.of(d, place, null);
        holds(e);
        assertEquals("the call of " + e, call, e.call);
        int[] from = new int[e.parameters.size()];
        for (int i = 0; i < from.length; i++) from[i] = e.parameters.get(i).parameter;
        assertEquals("the parameters of " + e, java.util.Arrays.toString(parameters), java.util.Arrays.toString(from));
        return e;
    }

    private static MethodNode holds(Entry e) throws Throwable {
        ClassNode c = classOf(e);
        if (e.isTemplate())
            assertEquals("the class in the template's file", Naming.mangleFortressIdentifier(e.owner), c.name);
        assertEquals("the class of " + e + " is an interface", e.call == Entry.Call.INTERFACE, (c.access & Opcodes.ACC_INTERFACE) != 0);
        MethodNode m = methodOf(c, e);
        assertNotNull("the method " + e, m);
        assertEquals("the method " + e + " is static", e.call == Entry.Call.STATIC, (m.access & Opcodes.ACC_STATIC) != 0);
        return m;
    }

    private static final int SELF = Entry.Passed.SELF;

    public void testFunctions() throws Throwable {
        holds(declaration(null, "one", 0), Entry.Place.FUNCTION, Entry.Call.STATIC, 0, 0);
        holds(declaration(null, "two", 0), Entry.Place.FUNCTION, Entry.Call.STATIC, 0, 1);
        holds(declaration(null, "none", 0), Entry.Place.FUNCTION, Entry.Call.STATIC);
        holds(declaration(null, "generic", 0), Entry.Place.FUNCTION, Entry.Call.STATIC, 0);
    }

    public void testMethodsOfATrait() throws Throwable {
        holds(declaration("Shape", "scale", 0), Entry.Place.METHOD, Entry.Call.INTERFACE, 0);
        holds(declaration("Shape", "scale", 0), Entry.Place.BODY, Entry.Call.STATIC, SELF, 0);
        holds(declaration("Shape", "veiled", 0), Entry.Place.METHOD, Entry.Call.INTERFACE, 0);
        holds(declaration("Shape", "paired", 0), Entry.Place.METHOD, Entry.Call.INTERFACE, 0, 0);
        holds(declaration("Shape", "paired", 0), Entry.Place.BODY, Entry.Call.STATIC, SELF, 0, 0);
        holds(declaration("Box", "held", 0), Entry.Place.METHOD, Entry.Call.INTERFACE, 0);
        holds(declaration("Box", "held", 0), Entry.Place.BODY, Entry.Call.STATIC, SELF, 0);
    }

    public void testMethodsWithStaticParameters() throws Throwable {
        for (String in : new String[] { "Shape", "Box" }) {
            FnNameInfo d = declaration(in, in.equals("Shape") ? "same" : "wrap", 0);
            Entry finder = holds(d, Entry.Place.METHOD, Entry.Call.INTERFACE);
            assertEquals("a finder's signature", Entry.FINDER_SIGNATURE, finder.signature());
            assertTrue("the body stands in a template", Entry.of(d, Entry.Place.BODY, null).isTemplate());
        }
        holds(declaration("Shape", "same", 0), Entry.Place.BODY, Entry.Call.STATIC, SELF, 0);
        holds(declaration("Box", "wrap", 0), Entry.Place.BODY, Entry.Call.STATIC, SELF, 0, 1);
        // The closure of the method takes a tuple parameter whole.
        holds(declaration("Shape", "whole", 0), Entry.Place.BODY, Entry.Call.STATIC, SELF, 0);
    }

    public void testFunctionalMethods() throws Throwable {
        holds(declaration("Shape", "grow", 0), Entry.Place.FUNCTION, Entry.Call.STATIC, 0, 1);
        holds(declaration("Shape", "grow", 0), Entry.Place.METHOD, Entry.Call.INTERFACE, 0);
        holds(declaration("Shape", "grow", 0), Entry.Place.BODY, Entry.Call.STATIC, 1, 0);
        holds(declaration("Shape", "grown", 0), Entry.Place.FUNCTION, Entry.Call.STATIC, 0, 1, 2);
        holds(declaration("Shape", "grown", 0), Entry.Place.METHOD, Entry.Call.INTERFACE);
        holds(declaration("Shape", "grown", 0), Entry.Place.BODY, Entry.Call.STATIC, 1, 0, 2);
        assertTrue("the function of a generic type's method stands in a template",
                   holds(declaration("Box", "into", 0), Entry.Place.FUNCTION, Entry.Call.STATIC, 0, 1).isTemplate());
    }

    public void testObjects() throws Throwable {
        holds(declaration("Dot", "veiled", 0), Entry.Place.METHOD, Entry.Call.CLASS, 0);
        holds(declaration("Dot", "veiled", 0), Entry.Place.BODY, Entry.Call.CLASS, 0);
        FnNameInfo dot = new FnNameInfo((ObjectDecl) type("Dot"), here()), pack = new FnNameInfo((ObjectDecl) type("Pack"), here());
        holds(dot, Entry.Place.FUNCTION, Entry.Call.STATIC, 0);
        holds(pack, Entry.Place.FUNCTION, Entry.Call.STATIC, 0, 1);
        for (FnNameInfo d : new FnNameInfo[] { dot, pack }) {
            Entry init = Entry.of(d, Entry.Place.INIT, null);
            boolean called = false;
            for (AbstractInsnNode i : holds(Entry.of(d, Entry.Place.FUNCTION, null)).instructions)
                if (i instanceof MethodInsnNode && i.getOpcode() == init.call.opcode)
                    called |= ((MethodInsnNode) i).name.equals(init.name) && ((MethodInsnNode) i).desc.equals(Naming.mangleMethodSignature(init.signature()));
            assertTrue("the object's function calls " + init, called);
        }
    }

    /** Beside a dispatch method that takes its name, a declaration's own method has another. */
    public void testOverloadedDeclarations() throws Throwable {
        for (String in : new String[] { null, "Dot" }) {
            Entry e = Entry.of(declaration(in, in == null ? "over" : "far", 1), in == null ? Entry.Place.FUNCTION : Entry.Place.METHOD, null);
            NamingCzar.OverloadNames taken = new NamingCzar.OverloadNames();
            assertSame("no dispatch method", e, e.own(taken));
            taken.take(e.nameAtInstance());
            assertFalse("another name", e.own(taken).name.equals(e.name));
            holds(e);
            holds(e.own(taken));
        }
    }

    /** What the function run names: the methods that it calls, with their signatures, and the closures that it reads. */
    private static Set<String> namedByRun() throws Throwable {
        Set<String> named = new HashSet<String>();
        for (AbstractInsnNode i : holds(Entry.of(declaration(null, "run", 0), Entry.Place.FUNCTION, null)).instructions)
            if (i instanceof MethodInsnNode)
                named.add(((MethodInsnNode) i).owner + "." + ((MethodInsnNode) i).name + ((MethodInsnNode) i).desc);
            else if (i instanceof FieldInsnNode && ((FieldInsnNode) i).name.equals(Naming.CLOSURE_FIELD_NAME))
                named.add(((FieldInsnNode) i).owner);
        return named;
    }

    private static String methodAsNamed(Entry e) {
        return Naming.mangleFortressIdentifier(e.owner) + "." + Naming.mangleMemberName(e.name) + Naming.mangleMethodSignature(e.signature());
    }

    /** A call names the declaration's entry at the call's static arguments: its class's closure, or the method. */
    public void testInstances() throws Throwable {
        Set<String> named = namedByRun();
        FnNameInfo over = declaration(null, "over", 0);
        List<StaticArg> zz32 = Useful.<StaticArg>list(NodeFactory.makeTypeArg(over.returnType()));
        for (FnNameInfo d : new FnNameInfo[] { declaration(null, "generic", 0), new FnNameInfo((ObjectDecl) type("Pack"), here()) }) {
            Entry e = Entry.of(d, Entry.Place.FUNCTION, zz32);
            assertTrue("run reads the closure of " + e + " among " + named, named.contains(Naming.mangleFortressIdentifier(e.owner)));
        }
        Entry e = Entry.of(over, Entry.Place.FUNCTION, Collections.<StaticArg>emptyList());
        assertTrue("run calls " + e + " among " + named, named.contains(methodAsNamed(e)));
    }

    /** A parameter whose declared type is a static parameter is one JVM parameter, also at an instance that makes it a tuple type. */
    public void testAnInstanceAtATuple() throws Throwable {
        List<StaticArg> pair = Useful.<StaticArg>list(NodeFactory.makeTypeArg(declaration(null, "one", 0).paramType()));
        Entry e = Entry.of(declaration("Box", "held", 0), Entry.Place.METHOD, pair);
        assertEquals("the parameters of " + e, 1, e.parameters.size());
        Set<String> named = namedByRun();
        assertTrue("run calls " + e + " among " + named, named.contains(methodAsNamed(e)));
    }

    /** A function as a value is its entry's closure. */
    public void testClosures() throws Throwable {
        MethodNode pushes = new MethodNode();
        Entry.of(declaration(null, "two", 0), Entry.Place.FUNCTION, null).pushClosure(pushes);
        String closure = Naming.mangleFortressIdentifier(((FieldInsnNode) pushes.instructions.getFirst()).owner);
        Set<String> named = namedByRun();
        assertTrue("run reads " + closure + " among " + named, named.contains(closure));
    }
}
