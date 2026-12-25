package com.sun.fortress.compiler;

import java.io.File;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.List;

import com.sun.fortress.Shell;
import com.sun.fortress.nodes.CompilationUnit;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.MethodInvocation;
import com.sun.fortress.nodes.NodeDepthFirstVisitor_void;
import com.sun.fortress.nodes.Overloading;
import com.sun.fortress.nodes_util.ASTIO;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.TestCaseWrapper;

/**
 * Each dotted call of a checked component, a field's read and assignment among them, holds the
 * declaration that the checker chose, by a name that one declaration has: in the desugared
 * component, or in the api that the name gives.
 */
public class ChosenDeclarationJUTest extends TestCaseWrapper {

    private static final String[] PROGRAM = {
        "component ChosenDeclaration",
        "export Executable",
        "trait Shape",
        "  area: ZZ32",
        "  getter twice(): ZZ32 (* abstract *)",
        "  getter lent(): ZZ32 = 5",
        "  scale(k: Any): ZZ32 (* abstract *)",
        "end",
        "object Square(side: ZZ32, var width: ZZ32) extends Shape",
        "  var depth: ZZ32 := 1",
        "  getter area(): ZZ32 = side",
        "  getter twice(): ZZ32 = side + side",
        "  getter tall(): ZZ32 = depth",
        "  setter tall(v: ZZ32): () = depth := v",
        "  scale(k: Any): ZZ32 = 0",
        "  scale(k: ZZ32): ZZ32 = side + k",
        "  same[\\T extends Any\\](x: T): T = x",
        "  own(): ZZ32 = scale(3)",
        "  opr [i: ZZ32]: ZZ32 = i",
        "  opr [i: ZZ32] := (v: ZZ32): () = width := v",
        "end",
        "run(): () = do",
        "  s = Square(3, 1)",
        "  t: Shape = s",
        "  println(s.side)",
        "  println(s.width)",
        "  s.width := 2",
        "  println(s.depth)",
        "  s.depth := 4",
        "  println(s.area)",
        "  println(t.area)",
        "  println(t.twice)",
        "  println(s.lent)",
        "  println(s.scale(\"a\"))",
        "  println(s.scale(5))",
        "  println(t.scale(6))",
        "  println(s.same[\\ZZ32\\](7))",
        "  println(s.same(true))",
        "  println(s.tall)",
        "  s.tall := 8",
        "  println(s[9])",
        "  s[10] := 11",
        "  println(\"abc\".asString)",
        "end",
        "end" };

    /** The one line of the program that holds the text, counted from 1. */
    private static int line(String text) {
        int found = 0;
        for (int i = 0; i < PROGRAM.length; i++)
            if (PROGRAM[i].contains(text)) {
                assertEquals("one line holds " + text, 0, found);
                found = i + 1;
            }
        assertTrue("a line holds " + text, found > 0);
        return found;
    }

    private final List<MethodInvocation> calls = new ArrayList<MethodInvocation>();
    private final List<FnDecl> declarations = new ArrayList<FnDecl>();

    private Overloading chosen(String call) {
        Overloading found = null;
        for (MethodInvocation x : calls)
            if (NodeUtil.getSpan(x).getBegin().getLine() == line(call)) {
                assertNull("one call at " + call, found);
                assertTrue("the call " + call + " holds a declaration", x.getOverloading().isSome());
                found = x.getOverloading().unwrap();
                assertEquals("the call's name", x.getMethod().getText(), found.getOriginalName().getText());
                assertTrue("the arrow at the call " + call, found.getType().isSome());
            }
        assertNotNull("a call at " + call, found);
        return found;
    }

    /** The call holds the declaration whose line is given, and one declaration of the component has its name. */
    private void holds(String call, String declaration, boolean generic) {
        IdOrOp name = chosen(call).getUnambiguousName();
        assertTrue("the component's own declaration at " + call, name.getApiName().isNone());
        FnDecl found = null;
        for (FnDecl f : declarations)
            if (f.getUnambiguousName().getText().equals(name.getText())) {
                assertNull("one declaration has the name " + name, found);
                found = f;
            }
        assertNotNull("a declaration has the name " + name, found);
        assertEquals("the declaration that " + call + " chose", line(declaration), NodeUtil.getSpan(found).getBegin().getLine());
        assertEquals("the declaration's name", chosen(call).getOriginalName().getText(), NodeUtil.nameString(found.getHeader().getName()));
        assertEquals("static parameters", generic, !found.getHeader().getStaticParams().isEmpty());
    }

    public void testEachDottedCallHoldsItsDeclaration() throws Throwable {
        Shell.useCompilerLibraries();
        File dir = Files.createTempDirectory("ChosenDeclarationJUTest").toFile();
        File src = new File(dir, "ChosenDeclaration.fss"), out = new File(dir, "ChosenDeclaration.tfs");
        Files.write(src.toPath(), (String.join("\n", PROGRAM) + "\n").getBytes("UTF-8"));
        assertEquals("the phases up to the desugaring", 0, Shell.subMain(new String[] { "desugar", "-out", out.getPath(), src.getPath() }));
        CompilationUnit tree = ASTIO.readJavaAst(out.getPath()).unwrap();
        tree.accept(new NodeDepthFirstVisitor_void() {
            @Override public void forMethodInvocationDoFirst(MethodInvocation x) { calls.add(x); }
            @Override public void forFnDeclDoFirst(FnDecl x) { declarations.add(x); }
        });

        holds("s.side", "object Square", false);
        holds("println(s.width", "object Square", false);
        holds("s.width :=", "object Square", false);
        holds("println(s.depth", "var depth", false);
        holds("s.depth :=", "var depth", false);
        assertFalse("a field's getter and its setter have two names",
                    chosen("println(s.depth").getUnambiguousName().getText().equals(chosen("s.depth :=").getUnambiguousName().getText()));
        holds("s.area", "getter area", false);
        holds("t.area", "  area: ZZ32", false);
        holds("t.twice", "getter twice(): ZZ32 (*", false);
        holds("s.lent", "getter lent", false);
        holds("s.scale(\"a\")", "scale(k: Any): ZZ32 = 0", false);
        holds("s.scale(5)", "scale(k: ZZ32)", false);
        holds("t.scale(6)", "scale(k: Any): ZZ32 (*", false);
        holds("s.same[\\", "same[\\T extends", true);
        holds("s.same(true)", "same[\\T extends", true);
        holds("= scale(3)", "scale(k: ZZ32)", false);
        holds("println(s.tall", "getter tall", false);
        holds("s.tall :=", "setter tall", false);
        holds("println(s[9])", "opr [i: ZZ32]: ZZ32", false);
        holds("s[10]", "opr [i: ZZ32] := (", false);

        IdOrOp imported = chosen("\"abc\".asString").getUnambiguousName();
        assertTrue("an api's declaration is named with its api", imported.getApiName().isSome());
        String file = NodeUtil.getSpan(imported).getBegin().getFileName();
        String declared = Files.readAllLines(new File(file).toPath()).get(NodeUtil.getSpan(imported).getBegin().getLine() - 1);
        assertTrue("the getter of String: " + declared, declared.contains("getter asString"));
        assertTrue("its api's file: " + file, file.endsWith(imported.getApiName().unwrap().getText().replaceAll(".*[.]", "") + ".fsi"));
    }
}
