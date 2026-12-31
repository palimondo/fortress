package com.sun.fortress.compiler;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.codegen.Arm;
import com.sun.fortress.compiler.codegen.CodeGen;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.ObjectTraitIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.scala_src.typechecker.IndexBuilder;
import com.sun.fortress.scala_src.typechecker.TraitTable;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes.Expr;
import com.sun.fortress.nodes.FnRef;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.LocalVarDecl;
import com.sun.fortress.nodes.NodeDepthFirstVisitor_void;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleExpr;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.VarRef;
import com.sun.fortress.nodes._RewriteFnApp;
import com.sun.fortress.nodes_util.ASTIO;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.repository.FortressRepository;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.overloading.Reading;
import com.sun.fortress.scala_src.overloading.Signature;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.TestCaseWrapper;
import com.sun.fortress.useful.Useful;

/**
 * Where the type of each value of a call is known, an object's type or a tuple of such, the arms
 * of the dispatch (Arm) tell which declaration it runs: the first one that takes these types.
 * Here a reader of the arms chooses for each call of a program, most of whose values stand in
 * variables of type Any, and the program runs the same.
 */
public class StaticChoiceJUTest extends TestCaseWrapper {

    private static final String COMPONENT = "StaticChoice";

    private static final String BOXED = "r[\\T extends Shape\\](x: Box[\\T\\]): Box[\\Box[\\T\\]\\] = Box[\\Box[\\T\\]\\](\"r b\")";

    /* Each declaration of a name of one letter answers that and a letter of its own; each call of run prints its answer. */
    private static final String[] PROGRAM = {
        "component " + COMPONENT,
        "export Executable",
        "trait Shape end",
        "trait Round extends Shape end",
        "object Dot extends Round end",
        "object Bar extends Shape end",
        "object Box[\\T\\](v: Object) getter asString(): String = \"\" || v end",
        "object Vec[\\nat n\\](v: Any) end",
        "object Flag[\\bool b\\](v: Any) end",
        "object With[\\opr ODOT\\](v: Any) end",
        // numbers of values
        "p(x: Any): String = \"p a\"",
        "p(a: Round, b: Shape): String = \"p b\"",
        "p(t: (Dot, Dot)): String = \"p c\"",
        "p(): String = \"p d\"",
        // each kind of static argument
        "g(x: Any): String = \"g a\"",
        "g[\\T extends Shape\\](x: Box[\\T\\]): String = \"g b\"",
        "g[\\nat n\\](x: Vec[\\n\\]): String = \"g c\"",
        "g(x: Vec[\\3\\]): String = \"g d\"",
        "g(x: Flag[\\true\\]): String = \"g e\"",
        "g[\\opr ODOT\\](x: With[\\ODOT\\]): String = \"g f\"",
        "g[\\T extends Shape\\](x: T): String = \"g g\"",
        // one static argument for two values
        "s(x: Any, y: Any): String = \"s a\"",
        "s[\\T\\](x: Box[\\T\\], y: Box[\\T\\]): String = \"s b\"",
        "s[\\T extends Shape\\](x: T, y: T): String = \"s c\"",
        // conditions
        "c(x: Any): String = \"c a\"",
        "c[\\nat n\\](x: Vec[\\n\\]): String where { n > 5 } = \"c b\"",
        "c[\\T\\](x: Box[\\T\\]): String where { T extends Shape } = \"c c\"",
        // a result type that names the static argument
        "r(x: Any): Object = \"r a\"",
        BOXED,
        "run(): () = do",
        "  dot: Any = Dot",
        "  bar: Any = Bar",
        "  dots: Any = (Dot, Dot)",
        "  mixed: Any = (Dot, Bar)",
        "  other: Any = (Bar, Dot)",
        "  nothing: Any = ()",
        "  ofDot: Any = Box[\\Dot\\](1)",
        "  ofBar: Any = Box[\\Bar\\](1)",
        "  ofNumber: Any = Box[\\ZZ32\\](1)",
        "  three: Any = Vec[\\3\\](1)",
        "  six: Any = Vec[\\6\\](1)",
        "  lit: Any = Flag[\\true\\](1)",
        "  dark: Any = Flag[\\false\\](1)",
        "  plus: Any = With[\\+\\](1)",
        "  println(p(Dot))",
        "  println(p(Dot, Dot))",
        "  println(p(Dot, Bar))",
        "  println(p())",
        "  println(p(dot))",
        "  println(p(dot, dot))",
        "  println(p(dot, bar))",
        "  println(p(bar, dot))",
        "  println(p(dots))",
        "  println(p(mixed))",
        "  println(p(other))",
        "  println(p(nothing))",
        "  println(p(dot, dot, dot))",
        "  println(g(ofDot))",
        "  println(g(ofNumber))",
        "  println(g(three))",
        "  println(g(six))",
        "  println(g(lit))",
        "  println(g(dark))",
        "  println(g(plus))",
        "  println(g(bar))",
        "  println(g(dots))",
        "  println(s(ofDot, ofDot))",
        "  println(s(ofDot, ofBar))",
        "  println(s(dot, bar))",
        "  println(s(dot, ofNumber))",
        "  println(c(six))",
        "  println(c(three))",
        "  println(c(ofDot))",
        "  println(c(ofNumber))",
        "  println(r(ofNumber))",
        "  println(r(ofDot))",
        "end",
        "end" };

    /* With the one library, varargs declarations too. */
    private static final String[] VARARGS_DECLARATIONS = {
        "v(x: Any): String = \"v a\"",
        "v(xs: Shape...): String = \"v b\"",
        "v(x: Round, ys: Round...): String = \"v c\"",
        "v(x: Round, y: Shape): String = \"v d\"",
        "v[\\T extends Shape\\](x: Box[\\T\\], ys: Shape...): String = \"v e\"" };
    private static final String[] VARARGS_CALLS = {
        "  println(v(nothing))",
        "  println(v(dot))",
        "  println(v(bar))",
        "  println(v(dot, dot))",
        "  println(v(dots))",
        "  println(v(dot, bar))",
        "  println(v(bar, dot))",
        "  println(v(dot, dot, dot))",
        "  println(v(dot, dot, bar))",
        "  println(v(dot, dot, ofDot))",
        "  println(v(ofDot))",
        "  println(v(ofDot, bar, dot))",
        "  println(v(ofNumber, bar, dot))" };

    private TypeAnalyzer types;
    private Map<IdOrOpOrAnonymousName, Set<Functional>> overloads;
    private final Map<String, Type> initializers = new HashMap<String, Type>();
    private APIName component;

    /** Whether a value of the static type t is of that type and of none below it. */
    private boolean isLeaf(Type t) {
        if (t instanceof TupleType) {
            for (Type e : ((TupleType) t).getElements()) if (!isLeaf(e)) return false;
            return true;
        }
        if (!(t instanceof TraitType)) return false;
        edu.rice.cs.plt.tuple.Option<TypeConsIndex> c = types.traits().typeCons(((TraitType) t).getName());
        return c.isSome() && c.unwrap() instanceof ObjectTraitIndex;
    }

    /** What a declaration asks of a call: the arm, and at its static arguments the type of each value and the result's. */
    private static final class Asked {
        final Arm arm;
        final List<Type> values;
        final Type result;

        Asked(Arm arm, List<Type> values, Type result) {
            this.arm = arm;
            this.values = values;
            this.result = result;
        }
    }

    /** Null where f takes no such number of values, or no value of one of the types. */
    private Asked asked(Functional f, List<Type> values, Type result) {
        Signature s = Signature.of(f).get();
        if (s.readingsOf(values.size()).isEmpty()) return null;
        List<Type> asked = types(s, values.size()), given = asGiven(values, asked), taken = new ArrayList<Type>();
        for (int i = 0; i < asked.size(); i++) taken.add(above(given.get(i), asked.get(i)));
        if (taken.contains(null)) return null;
        List<StaticParam> statics = f.staticParameters().isEmpty() ? null : Signature.boundedParameters(f);
        Arm arm = new Arm(new Arm.Call(component, new OverloadingOracle(types), types, result), f, s, statics, taken, null, Naming.NO_SELF, null,
                          new F<StaticParam, StaticArg>() { public StaticArg apply(StaticParam sp) { return null; } }, false, null, taken.size(), Collections.<Integer>emptyList());
        if (arm.instance != null) s = s.at(statics, arm.instance);
        if (s.readingsOf(values.size()).isEmpty()) return null; // a bound that holds no tuple
        return new Asked(arm, types(s, values.size()), s.resultType().unwrap());
    }

    /** The types that the declaration asks of n values: one for them all where it takes them as a tuple. */
    private static List<Type> types(Signature s, int n) {
        Reading r = s.readingsOf(n).get(0);
        return r.whole() ? Collections.singletonList(s.domain()) : r.typeList();
    }

    private static List<Type> asGiven(List<Type> values, List<Type> asked) {
        return asked.size() == values.size() ? values : Collections.singletonList(together(values));
    }

    /** The type of a value of the leaf type t that a declaration sees which asks for a type of declared's form; null where no such value has one. */
    private Type above(Type t, Type declared) {
        if (declared instanceof TraitType) return t instanceof TraitType ? types.instanceAbove((TraitType) t, ((TraitType) declared).getName()) : null;
        if (!(declared instanceof TupleType)) return t;
        List<Type> mine = ((TupleType) declared).getElements(), its = t instanceof TupleType ? ((TupleType) t).getElements() : null, all = new ArrayList<Type>();
        if (its == null || its.size() != mine.size()) return null;
        for (int i = 0; i < its.size(); i++) all.add(above(its.get(i), mine.get(i)));
        return all.contains(null) ? null : together(all);
    }

    private static Type together(List<Type> values) {
        return NodeFactory.makeMaybeTupleType(NodeFactory.makeSpan(COMPONENT), values);
    }

    /** The declaration that a call of statically with values of these types runs, null where the types leave it open. */
    private Functional chosen(Functional statically, List<Type> values) {
        OverloadSet set = setBelow(statically);
        if (set == null) return statically;
        for (OverloadSet.TaggedFunctionName f : set.specificDispatchOrder) {
            Asked a = asked(f.getF(), values, set.getRange());
            if (a == null || a.arm.never) continue;
            if (a.arm.isInferred() || a.arm.missing != null) return null;
            if (!types.lteq(together(asGiven(values, a.values)), together(a.values))) continue;
            assertTrue("the result of " + f + " lies below the call's", types.lteq(a.result, set.getRange()));
            return f.getF();
        }
        return null;
    }

    /** The declaration that the checker chose for a call. */
    private Functional statically(FnRef x) {
        return at(NodeUtil.getSpan(x.getNewOverloadings().get(0).getUnambiguousName()).getBegin().getLine());
    }

    private Functional at(int line) {
        for (Set<Functional> fs : overloads.values())
            for (Functional f : fs)
                if (f.getSpan().getBegin().getLine() == line) return f;
        throw new AssertionError("no function at line " + line);
    }

    /** The declaration and those below it, among which a call of it chooses; null where there are none. */
    private OverloadSet setBelow(Functional f) {
        for (Map.Entry<IdOrOpOrAnonymousName, Set<Functional>> e : overloads.entrySet()) {
            if (!e.getValue().contains(f)) continue;
            OverloadSet all = OverloadSet.localFactory.make(component, e.getKey(), types, e.getValue());
            all.split(true);
            for (OverloadSet s : Useful.concat(Collections.singletonList(all), new ArrayList<OverloadSet>(all.getOverloadSubsets().values())))
                if (s.principalMember != null && s.principalMember.getF() == f && s.specificDispatchOrder.length > 1) return s;
        }
        return null;
    }

    /** The types of the values of an argument: a variable's value is its initializer's. */
    private List<Type> values(Expr argument) {
        List<Type> l = new ArrayList<Type>();
        if (argument instanceof TupleExpr) for (Expr e : ((TupleExpr) argument).getExprs()) l.addAll(values(e));
        else {
            Type t = argument instanceof VarRef && initializers.containsKey(((VarRef) argument).getVarId().getText())
                ? initializers.get(((VarRef) argument).getVarId().getText()) : NodeUtil.getExprType(argument).unwrap();
            assertTrue("an object's type: " + t, isLeaf(t));
            if (t instanceof TupleType) l.addAll(((TupleType) t).getElements());
            else l.add(t);
        }
        return l;
    }

    public void testAReaderOfTheArmsChoosesAsTheProgramRuns() throws Throwable {
        Shell.useCompilerLibraries();
        final List<String> program = new ArrayList<String>(Arrays.asList(PROGRAM));
        if (WellKnownNames.compiledPathUsesOneLibrary) {
            program.addAll(program.size() - 2, Arrays.asList(VARARGS_CALLS));
            program.addAll(program.indexOf("run(): () = do"), Arrays.asList(VARARGS_DECLARATIONS));
        }
        File dir = Files.createTempDirectory("StaticChoiceJUTest").toFile();
        File src = new File(dir, COMPONENT + ".fss"), out = new File(dir, COMPONENT + ".tfs");
        Files.write(src.toPath(), (String.join("\n", program) + "\n").getBytes(StandardCharsets.UTF_8));
        assertEquals("the link", 0, Shell.subMain(new String[] { "link", src.getPath() }));
        assertEquals("the phases up to the desugaring", 0, Shell.subMain(new String[] { "desugar", "-out", out.getPath(), src.getPath() }));
        component = NodeFactory.makeAPIName(NodeFactory.makeSpan(COMPONENT), COMPONENT);
        Component tree = (Component) ASTIO.readJavaAst(out.getPath()).unwrap();
        FortressRepository repository = Shell.specificRepository(ProjectProperties.SOURCE_PATH.prepend(dir.getPath()));
        repository.getComponent(component);
        ComponentIndex index = IndexBuilder.buildComponents(Collections.singletonList(tree), 0).components().get(component);
        types = com.sun.fortress.scala_src.types.TypeAnalyzer$.MODULE$.make(new TraitTable(index, new GlobalEnvironment.FromMap(repository.apis())));
        overloads = CodeGen.overloads(index.functions());

        final List<String> chosen = new ArrayList<String>();
        tree.accept(new NodeDepthFirstVisitor_void() {
            @Override public void forLocalVarDeclOnly(LocalVarDecl x) {
                if (x.getLhs().size() == 1 && x.getRhs().isSome())
                    initializers.put(x.getLhs().get(0).getName().getText(), NodeUtil.getExprType(x.getRhs().unwrap()).unwrap());
            }
        });
        tree.accept(new NodeDepthFirstVisitor_void() {
            @Override public void for_RewriteFnAppOnly(_RewriteFnApp x) {
                FnRef f = (FnRef) x.getFunction();
                if (NodeUtil.nameString(f.getOriginalName()).length() != 1) return;
                Functional d = StaticChoiceJUTest.this.chosen(statically(f), values(x.getArgument()));
                chosen.add(d == null ? "open" : program.get(d.getSpan().getBegin().getLine() - 1).replaceAll(".*\"(.*)\".*", "$1"));
            }
        });

        Asked box = asked(at(program.indexOf(BOXED) + 1), Collections.singletonList(initializers.get("ofDot")), types.top());
        assertEquals("the types that it asks for and its result's, at the static argument that the value gives",
                     "[Box[\\Dot\\]] -> Box[\\Box[\\Dot\\]\\]", box.values + " -> " + box.result);

        Process run = new ProcessBuilder(ProjectProperties.FORTRESS_AUTOHOME + "/bin/fortress", "run", COMPONENT)
            .directory(dir).redirectError(ProcessBuilder.Redirect.INHERIT).start();
        List<String> ran = Arrays.asList(new String(run.getInputStream().readAllBytes(), StandardCharsets.UTF_8).trim().split("\n"));
        assertEquals("the run", 0, run.waitFor());
        assertEquals("the declarations chosen from the static types, and those that ran", String.join("\n", ran), String.join("\n", chosen));
        int calls = 0;
        for (String line : program) if (line.startsWith("  println(")) calls++;
        assertEquals("the calls", calls, ran.size());
    }
}
