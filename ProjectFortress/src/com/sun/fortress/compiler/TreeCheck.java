package com.sun.fortress.compiler;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.IdentityHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.index.TraitIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.exceptions.CompilerBug;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.useful.STypesUtil;

import edu.rice.cs.plt.tuple.Option;

/**
 * What the syntax tree of a component holds once its types are checked, on which the later phases and the code
 * generator rely, as one walk that asks each node for it. The rules are those of Rule, asked at two stages:
 *
 *   CHECKED    after the type check
 *   DESUGARED  after the desugarings that follow it, which make nodes of their own
 *
 * What a rule is asked of is a kind: the class of the node, with the part of it where the rule looks at one part, as
 * If.arm. A node that breaks a rule is a defect of the compiler and not of the program, so a compile stops there with
 * the node's place, before a wrong type can become a wrong value. The exceptions, the kinds of which a compile is
 * known to leave some that break the rule, are listed in OPEN, and each line of the list is a defect of the phase
 * that writes the node. Whoever sets a listener gets every answer, and no compile is stopped.
 */
public final class TreeCheck extends NodeDepthFirstVisitor_void {

    /** When the tree is looked at. */
    public enum Stage {
        CHECKED("the type check"), DESUGARED("the desugaring");
        final String after;
        Stage(String after) { this.after = after; }
    }

    /** What a node must hold, in the words of a node that does not. */
    public enum Rule {
        /** No node is left of a kind that a phase before replaces by others. */
        GONE("should be gone"),
        /** An expression, a variable's binding and a function's result have a type. */
        TYPED("has no type"),
        /** A type holds no inference variable, no unknown type and no abbreviation. */
        SOLVED("holds a type that is not solved"),
        /** A type names only the static parameters that are in scope where it stands. */
        BOUND("holds a type that names a static parameter that is not in scope"),
        /**
         * A type is in the normal form of the checker, so that two nodes of one type say so alike. The type of an
         * overloaded function as a value is all its declarations' types, also one that another covers: the code
         * generator asks each how many arguments it takes. The type of a declaration that a call chose is its own as it is
         * written, with the static arguments in it, by which the code generator names the JVM's method: a union there,
         * which names a static parameter, can hold one type twice.
         */
        NORMAL("holds a type that is not in normal form"),
        /** The type of a value has no static parameters of its own: they have been given their arguments. */
        INSTANCE("has a type whose static arguments are not given"),
        /** Each declaration of a function that is named with static arguments and not called takes as many. */
        ARGUED("has static arguments that a declaration of its name does not take"),
        /** A type given as a static argument names nothing that the checker opened, of which there is no class. */
        CLOSED("has a static argument of which there is no class"),
        /** A call holds the declaration that the checker chose for it. */
        CHOSEN("does not hold the declaration that was chosen for it"),
        /** A node's type fits those of its parts. */
        FITS("has a type that does not fit its parts");
        final String broken;
        Rule(String broken) { this.broken = broken; }
    }

    /**
     * The kinds that are not refused, as stage, rule and kind: a compile is known to leave some that break the rule. A
     * line goes when the phase that is named above it writes what the rule asks.
     */
    private static final Set<String> OPEN = new LinkedHashSet<String>(Arrays.asList(
        // Decls.checkLetBody and TempVarDecl.makeLocalVarDecl make the body of a local declaration, and Decls the tuple
        // of the values of a declaration of several variables, without a type. What a case or a coercion that is
        // checked once more has inside it (CaseExprDesugarer, STypesUtil.mergeArgs) can lose its type too.
        "CHECKED TYPED Block", "DESUGARED TYPED Block",
        "CHECKED TYPED TupleExpr", "DESUGARED TYPED TupleExpr",
        // DesugaringVisitor.makeGetter reads the field without its type.
        "DESUGARED TYPED VarRef",
        // CaseExprDesugarer drops the errors of its second check, and with them the types.
        "DESUGARED TYPED _RewriteFnApp", "DESUGARED FITS _RewriteFnApp.function",
        // It applies the operator of a clause as a function.
        "DESUGARED FITS _RewriteFnApp.operator",
        // TypeAscriptionDesugarer does not look inside an ascription, and leaves the value at its own type where the
        // ascribed one is wider: at the end of a block, in an atomic expression, as the function of a call.
        "DESUGARED GONE AsExpr", "DESUGARED FITS Block", "DESUGARED FITS AtomicExpr", "DESUGARED FITS TryAtomicExpr",
        "DESUGARED FITS _RewriteFnApp.above",
        // Functionals.joinInto gives the block of each arm, and an atomic expression in it, the type of all arms together.
        "CHECKED FITS Block", "CHECKED FITS AtomicExpr", "CHECKED FITS TryAtomicExpr",
        // Functionals.checkFunctional gives a reference that is no call the type of its declarations as they are written, a
        // generic function's with its static parameters. The two operators of a case are such references.
        "CHECKED INSTANCE FnRef", "DESUGARED INSTANCE FnRef",
        "CHECKED INSTANCE OpRef", "DESUGARED INSTANCE OpRef",
        // CoercionOracle names a coercion by the trait that declares it, and not by its declaration.
        "CHECKED CHOSEN FnRef.declaration", "DESUGARED CHOSEN FnRef.declaration",
        // The checker reads a type variable of a trait's where clause off a value and gives it to a generic function,
        // operator or method, though no value says at run time what it is.
        "CHECKED CLOSED FnRef.argument", "DESUGARED CLOSED FnRef.argument",
        "CHECKED CLOSED OpRef.argument", "DESUGARED CLOSED OpRef.argument",
        "CHECKED CLOSED MethodInvocation.argument", "DESUGARED CLOSED MethodInvocation.argument",
        // Misc makes the type of a tuple with a part that gives no value, and that of a typecase clause's name. Whatever
        // is bound to such a value or passes it on takes the type over, a block or a function's result as well, so the
        // kind is that of the type (Looked.raw).
        "CHECKED NORMAL TupleType", "DESUGARED NORMAL TupleType",
        "CHECKED NORMAL IntersectionType", "DESUGARED NORMAL IntersectionType"));

    /** The kinds that a compile leaves unrefused, each as stage, rule and kind, for whoever counts. */
    public static Set<String> open() { return Collections.unmodifiableSet(OPEN); }

    /** Gets every answer in place of the refusal, for whoever counts. */
    public interface Listener {
        void answer(Stage stage, Rule rule, String kind, Node node, boolean holds, String detail);
    }

    private static volatile Listener listener = null;

    public static void setListener(Listener l) { listener = l; }

    private final Stage stage;
    private final Listener told = listener;
    private final Set<String> broken = new LinkedHashSet<String>();
    private Node firstBroken = null;

    /** The types of the names in scope that are not static parameters: null for a name without one. */
    private final Map<String, ArrayDeque<Binding>> names = new HashMap<String, ArrayDeque<Binding>>();
    private final Map<String, Type> labels = new HashMap<String, Type>();
    private TypeAnalyzer analyzer;
    /** What has been found of each type in the present scope of static parameters, since many nodes share a type. */
    private Map<Type, Looked> looked = new IdentityHashMap<Type, Looked>();
    private Node owner;
    private String part = "";

    /** The type of a name, and whether a reference may have one below it, as a typecase clause's name has. */
    private static final class Binding {
        final Type type;
        final boolean orBelow;
        Binding(Type type, boolean orBelow) { this.type = type; this.orBelow = orBelow; }
    }

    private TreeCheck(Stage stage, TypeAnalyzer analyzer) {
        this.stage = stage;
        this.analyzer = analyzer;
    }

    /** Looks through a component. */
    public static void check(Stage stage, Component component, TypeAnalyzer analyzer) {
        // The questions put to the analyzer may open sizes and types of their own. Class files hold the names of
        // those that the checker opened, so the count of the names is given back.
        KindEnv.Opened opened = KindEnv.openedSoFar();
        try {
            TreeCheck walk = new TreeCheck(stage, analyzer);
            walk.recur(component);
            walk.refuse();
        } finally {
            KindEnv.giveBackOpened(opened);
        }
    }

    /**
     * Refuses a component or an api of which the type check left a node that later phases do not know, before anything
     * else asks about it (Rule.GONE at the stage CHECKED, which check asks again with the other rules).
     */
    public static void refuseLeftNodes(Node unit) {
        if (listener != null) return;
        final TreeCheck walk = new TreeCheck(Stage.CHECKED, null);
        // A type or an overloading that many nodes share, as a declaration's in each reference to its name, is
        // looked through once.
        final Set<Node> seen = Collections.newSetFromMap(new IdentityHashMap<Node, Boolean>());
        new NodeDepthFirstVisitor_void() {
            @Override public void recur(Node that) {
                if ((that instanceof Type || that instanceof Overloading) && !seen.add(that)) return;
                if (that instanceof OutAfterTypeChecking) walk.ask(Rule.GONE, kindOf(that), that, false, () -> that);
                that.accept(this);
            }
            @Override public void defaultTemplateGap(TemplateGap t) {}
            // A grammar's templates are checked where they expand.
            @Override public void forGrammarDecl(GrammarDecl that) {}
        }.recur(unit);
        walk.refuse();
    }

    private void refuse() {
        if (broken.isEmpty()) return;
        StringBuilder all = new StringBuilder("A defect of the compiler, found in the tree that " + stage.after + " left:");
        int shown = 0;
        for (String b : broken) {
            if (++shown > 10) { all.append("\n        and " + (broken.size() - 10) + " more"); break; }
            all.append("\n        ").append(b);
        }
        throw new CompilerBug(firstBroken, all.toString());
    }

    /* A detail is made only where it is told. */
    private interface Detail { Object get(); }

    private boolean ask(Rule rule, String kind, Node node, boolean holds, Detail detail) {
        if (told != null)
            told.answer(stage, rule, kind, node, holds, holds ? "" : String.valueOf(detail.get()));
        else if (!holds && !OPEN.contains(stage + " " + rule + " " + kind)) {
            if (firstBroken == null) firstBroken = node;
            Object more = detail.get();
            broken.add(node.at() + ": " + kind + " " + rule.broken + (more == node ? "" : ": " + more));
        }
        return holds;
    }

    private static String kindOf(Node n) { return n.getClass().getSimpleName(); }

    // ------------------------------------------------------------------ the walk

    @Override
    public void recur(Node that) {
        if (that instanceof Type) {
            type((Type) that);
            return;
        }
        if (that instanceof StaticArg) {
            argument((StaticArg) that);
            return;
        }
        // The numerals in a size are no values.
        if (that instanceof StaticExpr) {
            names(that);
            return;
        }
        Node outer = owner;
        String outerPart = part;
        if (!(that instanceof InfoNode)) { owner = that; part = ""; }
        that.accept(this);
        owner = outer;
        part = outerPart;
    }

    @Override
    public void defaultTemplateGap(TemplateGap t) {
        ask(Rule.GONE, kindOf((Node) t), (Node) t, false, () -> t);
    }

    // A grammar's templates are checked where they expand.
    @Override
    public void forGrammarDecl(GrammarDecl that) {}

    @Override
    public void forAbstractNodeDoFirst(AbstractNode that) {
        if (that instanceof OutAfterTypeChecking || goneAt(that)) ask(Rule.GONE, kindOf(that), that, false, () -> that);
        else if (that instanceof Expr) ask(Rule.GONE, kindOf(that), that, true, null);
    }

    /* The kinds that a desugaring that is switched on replaces by others. */
    private boolean goneAt(AbstractNode n) {
        if (stage != Stage.DESUGARED) return false;
        if (n instanceof CaseExpr || n instanceof AsExpr) return Shell.getCompiledExprDesugaring();
        if (n instanceof CoercionInvocation) return Shell.getCoercionDesugaring();
        if (n instanceof FieldRef) return Shell.getGetterSetterDesugaring();
        return n instanceof DummyExpr;
    }

    // ------------------------------------------------------------------ types

    /** What a type says of itself. */
    private static final class Looked {
        String unsolved, unbound, notNormal;
        /* Where the type is not in normal form, the kind of the part that Misc is known to write so, null where it has none. */
        String raw;
    }

    private Looked look(Type t) {
        Looked l = looked.get(t);
        if (l == null) {
            l = new Looked();
            new Look(l).recur(t);
            if (l.unsolved == null && l.unbound == null) l.notNormal = notNormal(t);
            if (l.notNormal != null) l.raw = raw(t);
            looked.put(t, l);
        }
        return l;
    }

    private void type(Type t) { type(t, false); }

    /* Asks about a type; declared, where it is that of a declaration at the static arguments of a call. */
    private void type(Type t, boolean declared) {
        if (!written(t) || !bound(t)) return;
        Looked l = look(t);
        boolean normal = l.notNormal == null || declared && notNormal(normalUnions(t)) == null;
        ask(Rule.NORMAL, l.raw == null ? kindOf(owner) + part : l.raw, owner, normal, () -> t + " is " + l.notNormal);
    }

    private boolean written(Type t) {
        return ask(Rule.SOLVED, kindOf(owner) + part, owner, look(t).unsolved == null, () -> look(t).unsolved + " in " + t);
    }

    private boolean bound(Type t) {
        return ask(Rule.BOUND, kindOf(owner) + part, owner, look(t).unbound == null, () -> look(t).unbound + " in " + t);
    }

    private void argument(StaticArg that) {
        String outer = part;
        part = ".argument";
        if (that instanceof TypeArg) {
            type(((TypeArg) that).getTypeArg());
            // An opened size that is an argument itself is read off the call's values when the call runs.
            ask(Rule.CLOSED, kindOf(owner) + part, owner, !namesOpened(that), () -> that);
        } else names(that);
        part = outer;
    }

    /* The source cannot write this sign, which the names have that the checker gives to a size or a type that it opens
     * (KindEnv). */
    private static boolean namesOpened(Node that) { return that.toString().indexOf('#') >= 0; }

    /* Asks for the names in a node that is no type. */
    private void names(Node that) {
        Looked l = new Looked();
        new Look(l).recur(that);
        ask(Rule.SOLVED, kindOf(owner) + part, owner, l.unsolved == null, () -> l.unsolved + " in " + that);
        ask(Rule.BOUND, kindOf(owner) + part, owner, l.unbound == null, () -> l.unbound + " in " + that);
    }

    private String notNormal(Type t) {
        Type n;
        try {
            n = analyzer.normalize(t);
        } catch (RuntimeException e) {
            return "without a normal form: " + e;
        }
        return alike(n, t) || alike(n, normalFunctions(t)) ? null : n.toString();
    }

    /* The type of a tuple of which a part gives no value, or the intersection of a typecase clause's type and the
     * selector's, which a name has. An overloaded function's type is an intersection too, of arrows (normalFunctions). */
    private String raw(Type t) {
        String[] found = { null };
        t.accept(new NodeDepthFirstVisitor_void() {
            @Override
            public void forTupleTypeOnly(TupleType that) {
                if (that.getElements().stream().anyMatch(e -> e instanceof BottomType)) found[0] = kindOf(that);
            }
            @Override
            public void forIntersectionTypeOnly(IntersectionType that) {
                if (that.getElements().stream().noneMatch(e -> e instanceof ArrowType) && notNormal(that) != null) found[0] = kindOf(that);
            }
        });
        return found[0];
    }

    /* The type with the declarations of each overloaded function in it reduced, if each is in normal form itself. */
    private Type normalFunctions(Type t) {
        return (Type) new NodeUpdateVisitor() {
            @Override
            public Node forIntersectionType(IntersectionType that) {
                for (Type e : that.getElements())
                    if (!(e instanceof ArrowType) || notNormal(e) != null) return super.forIntersectionType(that);
                return analyzer.normalize(that);
            }
        }.recur(t);
    }

    private Type normalUnions(Type t) {
        return (Type) new NodeUpdateVisitor() {
            @Override
            public Node forUnionType(UnionType that) { return analyzer.normalize(that); }
        }.recur(t);
    }

    /* The order of a union's or an intersection's types says nothing. The analyzer's memo gives an arrow back without
     * its method's place of self, so where the nodes differ, the text is compared. */
    private static boolean alike(Type a, Type b) {
        if (a instanceof BoundType && b instanceof BoundType && a.getClass() == b.getClass()) {
            List<Type> as = ((BoundType) a).getElements(), bs = ((BoundType) b).getElements();
            return as.size() == bs.size() && as.stream().allMatch(x -> bs.stream().anyMatch(y -> alike(x, y)));
        }
        return a.equals(b) || a.toString().equals(b.toString());
    }

    private final class Look extends NodeDepthFirstVisitor_void {
        private final Looked l;
        private final ArrayDeque<Set<String>> own = new ArrayDeque<Set<String>>();

        Look(Looked l) { this.l = l; }

        /* A type can have static parameters of its own, as a generic function's has. */
        @Override
        public void recur(Node that) {
            if (!(that instanceof Type)) { that.accept(this); return; }
            TypeInfo info = ((Type) that).getInfo();
            boolean traitType = that instanceof TraitType && !((TraitType) that).getTraitStaticParams().isEmpty();
            Option<WhereClause> listed = that instanceof TraitSelfType ? whereOf(((TraitSelfType) that).getNamed()) : Option.<WhereClause>none();
            if (info.getStaticParams().isEmpty() && info.getWhereClause().isNone() && listed.isNone() && !traitType) { that.accept(this); return; }
            Set<String> declared = new HashSet<String>();
            for (StaticParam p : info.getStaticParams()) declared.add(text(p.getName()));
            if (traitType)
                for (StaticParam p : ((TraitType) that).getTraitStaticParams()) declared.add(text(p.getName()));
            for (Option<WhereClause> where : Arrays.asList(info.getWhereClause(), listed))
                if (where.isSome())
                    for (WhereBinding b : where.unwrap().getBindings()) declared.add(text(b.getName()));
            own.push(declared);
            that.accept(this);
            own.pop();
        }

        /* The types that self's trait lists may name the variables of the trait's own where clause. */
        private Option<WhereClause> whereOf(BaseType t) {
            if (!(t instanceof TraitType)) return Option.none();
            Option<TypeConsIndex> index = analyzer.traits().typeCons(((TraitType) t).getName());
            return index.isSome() && index.unwrap() instanceof TraitIndex
                ? ((TraitObjectDecl) ((TraitIndex) index.unwrap()).ast()).getHeader().getWhereClause() : Option.<WhereClause>none();
        }

        private String text(IdOrOp name) { return name.getText(); }

        private void named(IdOrOp name) {
            if (l.unbound != null) return;
            for (Set<String> declared : own) if (declared.contains(text(name))) return;
            if (!analyzer.env().contains(name) && !namesOpened(name)) l.unbound = text(name);
        }

        @Override public void for_InferenceVarType(_InferenceVarType that) { l.unsolved = that.toString(); }
        @Override public void for_InferenceVarInt(_InferenceVarInt that) { l.unsolved = that.toString(); }
        @Override public void for_InferenceVarOp(_InferenceVarOp that) { l.unsolved = that.toString(); }
        @Override public void forUnknownType(UnknownType that) { l.unsolved = "an unknown type"; }
        @Override public void forArrayType(ArrayType that) { l.unsolved = that.toString(); }
        @Override public void forMatrixType(MatrixType that) { l.unsolved = that.toString(); }
        @Override public void forVarType(VarType that) { named(that.getName()); }
        @Override public void forIntRef(IntRef that) { named(that.getName()); }
        @Override public void forBoolRef(BoolRef that) { named(that.getName()); }
    }

    @Override
    public void forExprInfo(ExprInfo that) {
        if (!(owner instanceof Expr)) return;
        Expr e = (Expr) owner;
        Option<Type> t = that.getExprType();
        if (!ask(Rule.TYPED, kindOf(e), e, t.isSome(), () -> e)) return;
        type(t.unwrap(), e instanceof FunctionalRef);
        ask(Rule.INSTANCE, kindOf(e), e, isInstance(t.unwrap()), () -> t.unwrap());
    }

    private static boolean isInstance(Type t) {
        return t.getInfo().getStaticParams().isEmpty() &&
            (!(t instanceof BoundType) || ((BoundType) t).getElements().stream().allMatch(TreeCheck::isInstance));
    }

    /** The type of the expression where it can be asked about, else null. */
    private Type typeOf(Expr e) {
        Option<Type> t = e.getInfo().getExprType();
        return t.isNone() ? null : usable(t.unwrap());
    }

    private Type usable(Type t) { return look(t).unsolved == null && look(t).unbound == null ? t : null; }

    private Type usable(Option<Type> t) { return t.isNone() ? null : usable(t.unwrap()); }

    /* Asks whether the type below is a subtype of the type above; a type that broke a rule before is asked nothing. */
    private void below(String kind, Node node, Type below, Type above) {
        if (below == null || above == null) return;
        ask(Rule.FITS, kind, node, lteq(below, above), () -> below + " is not a subtype of " + above);
    }

    private void same(String kind, Node node, Type one, Type other) {
        if (one == null || other == null) return;
        ask(Rule.FITS, kind, node, one.equals(other) || lteq(one, other) && lteq(other, one), () -> one + " is not " + other);
    }

    /* An expression whose value is another's has the other's type; where the other gives no value, it may have any. */
    private void passed(String kind, Expr node, Type of) {
        if (!(of instanceof BottomType)) same(kind, node, typeOf(node), of);
    }

    private boolean lteq(Type below, Type above) {
        try {
            return below.equals(above) || analyzer.lteq(below, above);
        } catch (RuntimeException e) {
            return false;
        }
    }

    // ------------------------------------------------------------------ scopes

    private void bind(String name, Type t, boolean orBelow) {
        ArrayDeque<Binding> stack = names.get(name);
        if (stack == null) names.put(name, stack = new ArrayDeque<Binding>());
        stack.push(new Binding(t, orBelow));
    }

    private void unbind(String name) { names.get(name).pop(); }

    private void bindValues(List<? extends com.sun.fortress.nodes.Binding> values) {
        for (com.sun.fortress.nodes.Binding b : values) bind(b.getName().getText(), typeOf(b), false);
    }

    private void unbindValues(List<? extends com.sun.fortress.nodes.Binding> values) {
        for (com.sun.fortress.nodes.Binding b : values) unbind(b.getName().getText());
    }

    private Type typeOf(com.sun.fortress.nodes.Binding b) {
        if (b instanceof Param && NodeUtil.isVarargsParam((Param) b)) return null;
        return usable(NodeUtil.optTypeOrPatternToType(b.getIdType()));
    }

    /* A walk in the scope of static parameters, which gives the names in it another meaning. */
    private void within(TypeAnalyzer inner, Runnable walk) {
        TypeAnalyzer outer = analyzer;
        Map<Type, Looked> outerLooked = looked;
        analyzer = inner;
        looked = new IdentityHashMap<Type, Looked>();
        walk.run();
        analyzer = outer;
        looked = outerLooked;
    }

    @Override
    public void forComponent(Component that) {
        List<LValue> variables = fields(that.getDecls());
        bindValues(variables);
        super.forComponent(that);
        unbindValues(variables);
    }

    private static List<LValue> fields(List<Decl> decls) {
        List<LValue> result = new ArrayList<LValue>();
        for (Decl d : decls) if (d instanceof VarDecl) result.addAll(((VarDecl) d).getLhs());
        return result;
    }

    private void members(TraitTypeHeader header, Runnable walk) {
        within(STypesUtil.analyzerInside(header, analyzer), () -> {
            List<com.sun.fortress.nodes.Binding> fields = new ArrayList<com.sun.fortress.nodes.Binding>(fields(header.getDecls()));
            if (header.getParams().isSome()) fields.addAll(header.getParams().unwrap());
            bindValues(fields);
            walk.run();
            unbindValues(fields);
        });
    }

    @Override public void forTraitDecl(TraitDecl that) { members(that.getHeader(), () -> super.forTraitDecl(that)); }
    @Override public void forObjectDecl(ObjectDecl that) { members(that.getHeader(), () -> super.forObjectDecl(that)); }
    @Override public void forObjectExpr(ObjectExpr that) { members(that.getHeader(), () -> super.forObjectExpr(that)); }

    @Override
    public void forFnDecl(FnDecl that) {
        FnHeader header = that.getHeader();
        within(STypesUtil.analyzerInside(that, analyzer), () -> {
            bindValues(header.getParams());
            super.forFnDecl(that);
            Type result = usable(header.getReturnType());
            if (that.getBody().isSome()) below("FnDecl.body", that, typeOf(that.getBody().unwrap()), result);
            unbindValues(header.getParams());
        });
    }

    @Override
    public void forFnHeader(FnHeader that) {
        if (owner instanceof FnDecl)
            ask(Rule.TYPED, "FnDecl.result", owner, that.getReturnType().isSome(), () -> that.getName());
        super.forFnHeader(that);
    }

    @Override
    public void forFnExpr(FnExpr that) {
        bindValues(that.getHeader().getParams());
        super.forFnExpr(that);
        Type t = typeOf(that);
        if (ask(Rule.FITS, "FnExpr", that, t == null || t instanceof ArrowType, () -> t) && t != null) {
            same("FnExpr.parameters", that, parameters(that.getHeader().getParams()), usable(((ArrowType) t).getDomain()));
            below("FnExpr.body", that, typeOf(that.getBody()), usable(((ArrowType) t).getRange()));
        }
        unbindValues(that.getHeader().getParams());
    }

    private Type parameters(List<Param> params) {
        List<Type> ts = new ArrayList<Type>();
        for (Param p : params) {
            Type t = typeOf(p);
            if (t == null) return null;
            ts.add(t);
        }
        return tuple(ts);
    }

    private static Type tuple(List<Type> ts) {
        return ts.size() == 1 ? ts.get(0) : NodeFactory.makeTupleType(NodeFactory.internalSpan, ts);
    }

    /* The type of the values together, or null if one of them has none to ask about. */
    private Type together(List<? extends Expr> es) {
        List<Type> ts = new ArrayList<Type>();
        for (Expr e : es) {
            Type t = typeOf(e);
            if (t == null) return null;
            ts.add(t);
        }
        return tuple(ts);
    }

    // ------------------------------------------------------------------ bindings and references

    @Override
    public void forLValueDoFirst(LValue that) {
        ask(Rule.TYPED, "LValue", that, that.getIdType().isSome(), () -> that.getName());
    }

    @Override
    public void forParamDoFirst(Param that) {
        ask(Rule.TYPED, "Param", that, that.getIdType().isSome() || that.getVarargsType().isSome(), () -> that.getName());
    }

    private void initialized(String kind, Node at, List<LValue> lhs, Option<Expr> init) {
        if (init.isNone()) return;
        List<Type> ts = new ArrayList<Type>();
        for (LValue l : lhs) {
            Type t = typeOf(l);
            if (t == null) return;
            ts.add(t);
        }
        below(kind + ".value", at, typeOf(init.unwrap()), tuple(ts));
    }

    @Override
    public void forVarDeclOnly(VarDecl that) { initialized("VarDecl", that, that.getLhs(), that.getInit()); }

    @Override
    public void forLocalVarDecl(LocalVarDecl that) {
        recur(that.getInfo());
        recurOnListOfLValue(that.getLhs());
        recurOnOptionOfExpr(that.getRhs());
        initialized("LocalVarDecl", that, that.getLhs(), that.getRhs());
        bindValues(that.getLhs());
        recur(that.getBody());
        unbindValues(that.getLhs());
        passed("LocalVarDecl", that, typeOf(that.getBody()));
    }

    @Override public void forLetFnOnly(LetFn that) { passed("LetFn", that, typeOf(that.getBody())); }

    @Override
    public void forVarRefOnly(VarRef that) {
        if (that.getVarId().getApiName().isSome()) return;
        ArrayDeque<Binding> stack = names.get(that.getVarId().getText());
        Binding b = stack == null ? null : stack.peek();
        if (b == null || b.type == null) return;
        if (b.orBelow) below("VarRef.binding", that, typeOf(that), b.type);
        // A call of a variable that holds an overloaded function names the arrow that it takes.
        else if (typeOf(that) instanceof ArrowType) below("VarRef.binding", that, b.type, typeOf(that));
        else same("VarRef.binding", that, typeOf(that), b.type);
    }

    // ------------------------------------------------------------------ expressions

    private static final Type VOID = Types.VOID;

    @Override
    public void forBlockOnly(Block that) {
        List<Expr> es = that.getExprs();
        passed("Block", that, es.isEmpty() ? VOID : typeOf(es.get(es.size() - 1)));
    }

    @Override
    public void forDoOnly(Do that) {
        List<Block> fronts = that.getFronts();
        if (fronts.size() == 1) passed("Do", that, typeOf(fronts.get(0)));
        else {
            same("Do", that, typeOf(that), VOID);
            for (Block b : fronts) below("Do.arm", that, typeOf(b), VOID);
        }
    }

    private void arm(String kind, Expr whole, Expr arm) { below(kind + ".arm", arm, typeOf(arm), typeOf(whole)); }

    private void condition(String kind, GeneratorClause test) {
        if (test.getBind().isEmpty()) below(kind + ".test", test.getInit(), typeOf(test.getInit()), Types.BOOLEAN);
    }

    @Override
    public void forIfOnly(If that) {
        for (IfClause c : that.getClauses()) {
            condition("If", c.getTestClause());
            arm("If", that, c.getBody());
        }
        if (that.getElseClause().isSome()) arm("If", that, that.getElseClause().unwrap());
        else same("If", that, typeOf(that), VOID);
    }

    @Override
    public void forWhileOnly(While that) {
        condition("While", that.getTestExpr());
        same("While", that, typeOf(that), VOID);
    }

    @Override
    public void forAssignment(Assignment that) {
        forAssignmentDoFirst(that);
        recur(that.getInfo());
        List<Type> places = new ArrayList<Type>();
        for (Lhs l : that.getLhs()) {
            if (l instanceof FieldRef) setter((FieldRef) l);
            else recur(l);
            places.add(l instanceof Expr ? typeOf((Expr) l) : null);
        }
        recurOnOptionOfFunctionalRef(that.getAssignOp());
        recur(that.getRhs());
        recurOnListOfCompoundAssignmentInfo(that.getAssignmentInfos());
        same("Assignment", that, typeOf(that), VOID);
        if (that.getAssignOp().isNone() && !places.contains(null))
            below("Assignment.value", that, typeOf(that.getRhs()), tuple(places));
    }

    /* A field on the left of an assignment holds its setter, whose domain is the field's type. */
    private void setter(FieldRef that) {
        Node outer = owner;
        owner = that;
        forFieldRefDoFirst(that);
        recur(that.getInfo());
        recur(that.getObj());
        chosen("FieldRef", that, choice(that), Option.<Type>none(), new ArrayList<StaticArg>());
        Type set = usable(choice(that));
        if (set != null && ask(Rule.FITS, "FieldRef.setter", that, set instanceof ArrowType, () -> set))
            below("FieldRef.setter", that, typeOf(that), usable(((ArrowType) set).getDomain()));
        owner = outer;
    }

    @Override
    public void forCaseExprOnly(CaseExpr that) {
        for (CaseClause c : that.getClauses()) arm("CaseExpr", that, c.getBody());
        if (that.getElseClause().isSome()) arm("CaseExpr", that, that.getElseClause().unwrap());
    }

    @Override
    public void forTypecaseClause(TypecaseClause that) {
        List<String> bound = new ArrayList<String>();
        TypeOrPattern match = that.getMatchType();
        if (that.getName().isSome()) {
            bind(that.getName().unwrap().getText(), match instanceof Type ? usable((Type) match) : null, true);
            bound.add(that.getName().unwrap().getText());
        }
        if (match instanceof Pattern) bindPattern((Pattern) match, bound);
        super.forTypecaseClause(that);
        for (String name : bound) unbind(name);
    }

    private void bindPattern(Pattern p, List<String> bound) {
        for (PatternBinding pb : p.getPatterns().getPatterns()) {
            if (pb instanceof NestedPattern) bindPattern(((NestedPattern) pb).getPat(), bound);
            if (!(pb instanceof PlainPattern)) continue;
            PlainPattern pp = (PlainPattern) pb;
            TypeOrPattern t = pp.getIdType().unwrap(null);
            bind(pp.getName().getText(), t instanceof Type ? usable((Type) t) : null, true);
            bound.add(pp.getName().getText());
            if (t instanceof Pattern) bindPattern((Pattern) t, bound);
        }
    }

    @Override
    public void forTypecaseOnly(Typecase that) {
        for (TypecaseClause c : that.getClauses()) arm("Typecase", that, c.getBody());
        if (that.getElseClause().isSome()) arm("Typecase", that, that.getElseClause().unwrap());
    }

    @Override
    public void forCatch(Catch that) {
        for (CatchClause c : that.getClauses()) {
            bind(that.getName().getText(), usable(c.getMatchType()), false);
            recur(c);
            unbind(that.getName().getText());
        }
    }

    @Override
    public void forTryOnly(Try that) {
        arm("Try", that, that.getBody());
        if (that.getCatchClause().isSome())
            for (CatchClause c : that.getCatchClause().unwrap().getClauses()) arm("Try", that, c.getBody());
    }

    @Override
    public void forLabel(Label that) {
        Type outer = labels.put(that.getName().getText(), typeOf(that));
        super.forLabel(that);
        arm("Label", that, that.getBody());
        labels.put(that.getName().getText(), outer);
    }

    @Override
    public void forExitOnly(Exit that) {
        if (that.getTarget().isSome() && that.getReturnExpr().isSome())
            below("Exit.value", that, typeOf(that.getReturnExpr().unwrap()), labels.get(that.getTarget().unwrap().getText()));
    }

    @Override
    public void forAsExprOnly(AsExpr that) {
        same("AsExpr", that, typeOf(that), usable(that.getAnnType()));
        below("AsExpr.value", that, typeOf(that.getExpr()), usable(that.getAnnType()));
    }

    @Override
    public void forAsIfExprOnly(AsIfExpr that) {
        same("AsIfExpr", that, typeOf(that), usable(that.getAnnType()));
        if (!lastOfUnion(that)) below("AsIfExpr.value", that, typeOf(that.getExpr()), usable(that.getAnnType()));
    }

    /* The coercion of a value of a union type reads the value at the union's last type where it is of no other
     * (CoercionDesugarer.desugarUnionCoercion). Every ascription of the program is asked after the type check. */
    private boolean lastOfUnion(AsIfExpr that) {
        Type t = typeOf(that.getExpr());
        return stage == Stage.DESUGARED && t instanceof UnionType && ((UnionType) t).getElements().contains(that.getAnnType());
    }

    @Override public void forAtomicExprOnly(AtomicExpr that) { passed("AtomicExpr", that, typeOf(that.getExpr())); }
    @Override public void forTryAtomicExprOnly(TryAtomicExpr that) { passed("TryAtomicExpr", that, typeOf(that.getExpr())); }
    @Override public void forVoidLiteralExprOnly(VoidLiteralExpr that) { same("VoidLiteralExpr", that, typeOf(that), VOID); }

    @Override
    public void forBooleanLiteralExprOnly(BooleanLiteralExpr that) { same("BooleanLiteralExpr", that, typeOf(that), Types.BOOLEAN); }

    /* A tuple is made at its own type, and each part is cast to the element that takes it (CodeGen.forTupleExpr). So a
     * written tuple among the results of a join has the join's type, which may lie above its parts' (Functionals.joinInto). */
    @Override
    public void forTupleExprOnly(TupleExpr that) {
        if (that.getVarargs().isSome() || !that.getKeywords().isEmpty()) return;
        Type own = typeOf(that), parts = together(that.getExprs());
        if (own instanceof TupleType && parts instanceof TupleType &&
            ((TupleType) own).getElements().size() == ((TupleType) parts).getElements().size())
            below("TupleExpr", that, parts, own);
        else same("TupleExpr", that, own, parts);
    }

    // ------------------------------------------------------------------ calls

    /** The function of the call that is being looked through. */
    private Expr called = null;

    /* A call at an arrow type: its argument is below the domain, and its type is the range, or below it where several
     * declarations take the call, each with a range of its own. */
    private void call(String kind, Expr call, Type function, Type argument) {
        if (function == null) return;
        if (!ask(Rule.FITS, kind + ".function", call, function instanceof ArrowType, () -> function)) return;
        ArrowType arrow = (ArrowType) function;
        if (!arrow.getInfo().getStaticParams().isEmpty()) return;
        // The checker opened the argument's type where the domain names a type of its own.
        if (!namesOpened(arrow.getDomain())) below(kind + ".argument", call, argument, usable(arrow.getDomain()));
        Type value = typeOf(call), range = usable(arrow.getRange());
        // The call of a function that was ascribed a wider arrow type is a kind of its own: it has the ascribed range.
        boolean above = value != null && range != null && !lteq(value, range) && lteq(range, value);
        below(above ? kind + ".above" : kind, call, value, range);
    }

    @Override
    public void for_RewriteFnApp(_RewriteFnApp that) {
        for_RewriteFnAppDoFirst(that);
        recur(that.getInfo());
        called = that.getFunction();
        recur(called);
        recur(that.getArgument());
        // An operator is applied by an OpExpr.
        ask(Rule.FITS, "_RewriteFnApp.operator", that, !(that.getFunction() instanceof OpRef), () -> that.getFunction());
        call("_RewriteFnApp", that, typeOf(that.getFunction()), typeOf(that.getArgument()));
    }

    @Override
    public void forOpExpr(OpExpr that) {
        forOpExprDoFirst(that);
        recur(that.getInfo());
        called = that.getOp();
        recur(called);
        recurOnListOfExpr(that.getArgs());
        call("OpExpr", that, typeOf(that.getOp()), together(that.getArgs()));
    }

    @Override
    public void forMethodInvocation(MethodInvocation that) {
        forMethodInvocationDoFirst(that);
        recur(that.getInfo());
        recur(that.getObj());
        recurOnListOfStaticArg(that.getStaticArgs());
        recur(that.getArg());
        chosen("MethodInvocation", that, choice(that), schema(that), that.getStaticArgs());
        call("MethodInvocation", that, usable(choice(that)), typeOf(that.getArg()));
    }

    @Override
    public void forFieldRef(FieldRef that) {
        forFieldRefDoFirst(that);
        recur(that.getInfo());
        recur(that.getObj());
        chosen("FieldRef", that, choice(that), Option.<Type>none(), new ArrayList<StaticArg>());
        call("FieldRef", that, usable(choice(that)), VOID);
    }

    /* A declaration that a builtinPrimitive string binds holds the Java method that the checker picked for its types. */
    @Override
    public void forNativeOperationOnly(NativeOperation that) {
        if (!ask(Rule.CHOSEN, "NativeOperation", that, that.getHelper().isSome(), () -> that.getText())) return;
        NativeHelper helper = that.getHelper().unwrap();
        ask(Rule.FITS, "NativeOperation.arguments", that, helper.getDomain().size() == that.getArgs().size(),
            () -> that.getArgs().size() + " for " + helper.getMethod() + helper.getDescriptor());
    }

    /* What a field read, an assignment to a field and a method call hold of the declaration that the checker chose: its
     * type, and a method's its schema. */
    private static Option<Type> choice(FieldRef that) { return typeOf(that.getOverloading()); }
    private static Option<Type> choice(MethodInvocation that) { return typeOf(that.getOverloading()); }
    private static Option<Type> schema(MethodInvocation that) {
        return that.getOverloading().isNone() ? Option.<Type>none() : (Option) that.getOverloading().unwrap().getSchema();
    }
    private static Option<Type> typeOf(Option<Overloading> o) {
        return o.isNone() ? Option.<Type>none() : (Option) o.unwrap().getType();
    }

    /* Asks for the declaration that the checker chose for a call. */
    private void chosen(String kind, Expr call, Option<Type> type, Option<Type> schema, List<StaticArg> sargs) {
        if (!ask(Rule.CHOSEN, kind, call, type.isSome(), () -> call)) return;
        // An overloaded reference has the intersection of its declarations' types here, each as it is.
        boolean set = call instanceof FunctionalRef;
        part = ".choice";
        if (set) { if (written(type.unwrap())) bound(type.unwrap()); }
        else {
            type(type.unwrap(), true);
            ask(Rule.INSTANCE, kind + part, call, isInstance(type.unwrap()), () -> type.unwrap());
        }
        part = ".schema";
        // A method's names the static parameters of the trait that declares it, which the call does not hold.
        if (schema.isSome() && written(schema.unwrap()) && set) bound(schema.unwrap());
        part = "";
        if (!sargs.isEmpty()) ask(Rule.CHOSEN, kind + ".schema", call, schema.isSome(), () -> call);
    }

    private void functional(FunctionalRef that) {
        String kind = kindOf(that);
        recur(that.getInfo());
        recurOnListOfStaticArg(that.getStaticArgs());
        part = ".candidate";
        for (List<Overloading> os : Arrays.asList(that.getInterpOverloadings(), that.getNewOverloadings()))
            for (Overloading o : os)
                if (o.getType().isSome() && written(o.getType().unwrap())) bound(o.getType().unwrap());
        part = "";
        chosen(kind, that, that.getOverloadingType(), that.getOverloadingSchema(), that.getStaticArgs());
        ask(Rule.CHOSEN, kind + ".declaration", that, !that.getNewOverloadings().isEmpty(), () -> that.getOriginalName());
        List<StaticArg> given = that.getStaticArgs();
        if (that != called && !given.isEmpty() && that.getOverloadingSchema().isSome())
            ask(Rule.ARGUED, kind, that, takes(that.getOverloadingSchema().unwrap(), given.size()),
                () -> given + " for " + that.getOverloadingSchema().unwrap());
    }

    /* Whether a declaration, or each of several, takes that many static arguments: a functional method's type and a
     * coercion's have the static parameters of the trait too, which a coercion alone is given. */
    private static boolean takes(Type schema, int given) {
        if (schema instanceof IntersectionType)
            return ((IntersectionType) schema).getElements().stream().allMatch(e -> takes(e, given));
        List<StaticParam> all = schema.getInfo().getStaticParams();
        return given == all.size() || given == all.stream().filter(p -> !p.isLifted()).count();
    }

    @Override public void forFnRef(FnRef that) { forFnRefDoFirst(that); functional(that); }
    @Override public void forOpRef(OpRef that) { forOpRefDoFirst(that); functional(that); }
}
