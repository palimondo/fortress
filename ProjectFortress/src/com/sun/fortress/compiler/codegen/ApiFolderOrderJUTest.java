package com.sun.fortress.compiler.codegen;

import java.io.File;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;

import com.sun.fortress.compiler.OverloadRewriteVisitor;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.FunctionalRef;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.Op;
import com.sun.fortress.nodes.Overloading;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.ExprFactory;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

import edu.rice.cs.plt.tuple.Option;

/** A program that imports two apis compiles to the same class files, or gets the same refusal, whichever of the two folders in which they lie comes first by name: a folder has no part in the order of declarations. */
public class ApiFolderOrderJUTest extends TestCaseWrapper {

    /** The file of the unit whose text starts with its name, as "api a.Shapes", in the folder: a dot of the name is a folder more. */
    private static File file(File dir, String[] lines) throws Exception {
        String[] unit = lines[0].split(" ");
        File f = new File(dir, unit[1].replace('.', '/') + (unit[0].equals("api") ? ".fsi" : ".fss"));
        assertTrue("the folder of " + f, f.getParentFile().isDirectory() || f.getParentFile().mkdirs());
        Files.writeString(f.toPath(), String.join("\n", lines) + "\n");
        return f;
    }

    /** The errors of the program's compile where the first api lies in the folder firstIn and the second in secondIn, all in a new folder. */
    private static String compile(String component, String[] program, String[] first, String firstIn,
                                  String[] second, String secondIn) throws Throwable {
        File dir = new File(System.getProperty("java.io.tmpdir"), component + "-" + System.nanoTime());
        File a = new File(dir, firstIn), b = new File(dir, secondIn);
        file(a, first);
        file(b, second);
        file(dir, program);
        // The command compile sets the switches of a compile.  It searches the folder of its file alone, so that the
        // program, whose apis lie in two others, is compiled after it, over a path of its own.
        File other = file(dir, new String[] { "component ApiFolderSwitches", "export Executable", "run(): () = ()", "end" });
        assertEquals("the compile of another program", 0, com.sun.fortress.Shell.subMain(new String[] { "compile", other.getPath() }));
        StringBuilder errors = new StringBuilder();
        for (StaticError e : com.sun.fortress.Shell.compilerPhases(
                 ProjectProperties.SOURCE_PATH.prepend(b).prepend(a).prepend(dir), component + ".fss"))
            errors.append(e).append("\n");
        return errors.toString();
    }

    private static Map<String, String> compiled(String component, String[] program, String[] first, String firstIn,
                                                String[] second, String secondIn) throws Throwable {
        assertEquals("the compile's errors", "", compile(component, program, first, firstIn, second, secondIn));
        return SiblingFolderJUTest.filesOf(component);
    }

    private static void assertNoPartOfTheFolders(String component, String[] program, String[] first, String[] second) throws Throwable {
        SiblingFolderJUTest.assertSame(compiled(component, program, first, "one", second, "two"),
                                       compiled(component, program, first, "two", second, "one"));
    }

    private static void bridges(String c, String a, String b) throws Throwable {
        assertNoPartOfTheFolders(c,
            new String[] { "component " + c, "import " + a + ".{ Ka }", "import " + b + ".{ Kb }", "export Executable",
                           "object O extends { Ka, Kb }", "  m(): O = O", "end",
                           "run(): () = println(\"PASS\")", "end" },
            new String[] { "api " + a, "trait Ka", "  m(): Ka", "end", "end" },
            new String[] { "api " + b, "trait Kb", "  m(): Kb", "end", "end" });
    }

    private static void tiedCall(String c, String a, String b) throws Throwable {
        assertNoPartOfTheFolders(c,
            new String[] { "component " + c, "import " + a + ".{...}", "import " + b + ".{...}", "export Executable",
                           "call(m: Both): String = choose(m)",
                           "run(): () = println(\"PASS\")", "end" },
            new String[] { "api " + a, "trait Left comprises { OnlyLeft, Low } end", "trait Right comprises { Low, OnlyRight } end",
                           "trait OnlyLeft extends Left excludes OnlyRight end", "trait OnlyRight extends Right end",
                           "trait Both extends { Left, Right } comprises { Low } end", "trait Low extends Both end",
                           "choose(x: Left): String", "end" },
            new String[] { "api " + b, "import " + a + ".{...} except { choose }", "", "", "", "", "",
                           "choose(x: Right): String", "choose(x: Low): String", "end" });
    }

    /** The bridges of an object's method, one for each trait that it narrows. */
    public void testBridgesOfTwoApis() throws Throwable {
        bridges("ApiFolderBridges", "ApiFolderBridgesA", "ApiFolderBridgesB");
    }

    /** A call of two declarations of which none is the more specific, and whose overlap a third declaration covers. */
    public void testTiedCallOfTwoApis() throws Throwable {
        tiedCall("ApiFolderTie", "ApiFolderTieA", "ApiFolderTieB");
    }

    /** The same where the two apis' files have one name, and declare the two at one line and column. */
    public void testApisInFilesOfOneName() throws Throwable {
        bridges("ApiFolderTwinBridges", "a.ApiFolderTwins", "b.ApiFolderTwins");
        tiedCall("ApiFolderTwinTie", "a.ApiFolderTwins", "b.ApiFolderTwins");
    }

    private static Overloading member(String api, String folder) {
        Span s = NodeFactory.makeSpan(folder + "/Twins.fsi", 3, 1, 9);
        Id name = NodeFactory.makeId(s, NodeFactory.makeAPIName(s, api), "|" + folder + "|Twins.fsi:3:1-9");
        return NodeFactory.makeOverloading(NodeFactory.makeSpanInfo(s), name, name, Option.<ArrowType>none(), Option.<ArrowType>none());
    }

    /** The order in which the name of a set lists the declarations of two such files. */
    public void testMembersInFilesOfOneName() {
        assertTrue(OverloadRewriteVisitor.overloadComparator.compare(member("a.Twins", "one"), member("b.Twins", "two")) < 0);
        assertTrue(OverloadRewriteVisitor.overloadComparator.compare(member("a.Twins", "two"), member("b.Twins", "one")) < 0);
    }

    /** A reference to + at the line of a component, as walk reads it: the component's own + at the place of the reference, an api's, and an operator named by an opr parameter that the component declares at line 11. */
    private static FunctionalRef walksReference(int line) {
        Span s = NodeFactory.makeSpan("Aa.fss", line, 1, 1);
        Op plus = NodeFactory.makeOpInfix(s, "+");
        List<Overloading> offered = new ArrayList<Overloading>();
        for (Op o : new Op[] { plus,
                               NodeFactory.makeOp(NodeFactory.makeAPIName(s, "Bb"), NodeFactory.makeOpInfix(NodeFactory.makeSpan("Bb.fsi", 3, 1, 1), "+")),
                               NodeFactory.makeOpInfix(NodeFactory.makeSpan("Aa.fss", 11, 1, 4), "ODOT") })
            offered.add(NodeFactory.makeOverloading(NodeFactory.makeSpanInfo(s), o, plus, Option.<ArrowType>none(), Option.<ArrowType>none()));
        return ExprFactory.makeOpRef(s, false, Option.<Type>none(), Collections.<StaticArg>emptyList(), 0, plus,
                                     Collections.<IdOrOp>singletonList(plus), offered, Collections.<Overloading>emptyList(), Option.<Type>none());
    }

    /** Under walk two references to one name share one set, before and after the declaration of another member. */
    public void testWalksSetOfTwoReferences() {
        OverloadRewriteVisitor visitor = new OverloadRewriteVisitor(true);
        walksReference(4).accept(visitor);
        walksReference(19).accept(visitor);
        assertEquals("the sets of +", 1, visitor.getOverloadedOperators().size());
    }

    /** The refusal of two declarations of one domain, which prints it as the first of them writes it. */
    public void testDuplicatesOfTwoApis() throws Throwable {
        String c = "ApiFolderDuplicates";
        String[] program = { "component " + c, "import " + c + "A.{...}", "import " + c + "B.{...}", "export Executable",
                             "run(): () = println(\"PASS\")", "end" };
        String[] first = { "api " + c + "A", "pick[\\Ta extends Object\\](x: Ta): String", "end" };
        String[] second = { "api " + c + "B", "pick[\\Tb extends Object\\](x: Tb): String", "end" };
        String refusal = "There are multiple declarations of pick with the same parameter type: Ta";
        for (String[] in : new String[][] { { "one", "two" }, { "two", "one" } }) {
            String errors = compile(c, program, first, in[0], second, in[1]);
            assertTrue("the refusal with the first api in the folder " + in[0] + ": " + errors, errors.contains(refusal));
        }
    }
}
