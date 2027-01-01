package com.sun.fortress.compiler.codegen;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.IdentityHashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.Types;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.FunctionalMethod;
import com.sun.fortress.compiler.index.HasSelfType;
import com.sun.fortress.compiler.index.TraitIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.Instantiater;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.overloading.Signature;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer;
import com.sun.fortress.scala_src.typechecker.Members;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.Useful;

import edu.rice.cs.plt.tuple.Option;

/**
 * The plan of the classes that the code generator writes for one trait or object: every slot
 * of them, and what stands in each.
 *
 * A slot is the name and the descriptor of a JVM method.  Each method declaration that the
 * type has, its own or a supertype's, provided or not, asks for a slot, at the type's
 * instance: a caller that knows the value by a supertype calls it by that supertype's
 * declaration.  What answers there follows from the declarations that the type provides
 * (Specification/basic/traits.tex, "Method Declarations") and from the choice of the most
 * specific one that applies (Specification/basic/overloading.tex, "Overloading Resolution"),
 * and from nothing else: not from the order of the extends clause.
 *
 * CodeGen writes the code of each declaration while it visits it, and every other method of
 * the class from its plan: writePlanned, and the dispatch methods with
 * generateTopLevelOverloads.  ClassPlanComparison compares a class with its plan, where the
 * property fortress.class.plan asks for it.
 */
public final class ClassPlan {

    /** Whether, and into which file, the code generator compares the classes it writes with their plans. */
    static final String COMPARE_INTO = System.getProperty("fortress.class.plan");

    /** Whether the code generator also prints the plan of each class before it writes the first, into the same file. */
    static final boolean SHOW = COMPARE_INTO != null && Boolean.getBoolean("fortress.class.plan.show");

    /** What stands in a slot. */
    enum Kind {
        /** The code of the type's own declaration. */
        BODY,
        /** A call of the code of an inherited or own declaration, a static method of the class of the trait that declares it. */
        FORWARD,
        /** A call of another slot of the same value: the slot of the declaration that answers here, whose descriptor or name is another. */
        BRIDGE,
        /** The choice, by the arguments, among the declaration that answers here and those more specific than it. */
        DISPATCH,
        /** No code: an interface's method. */
        ABSTRACT
    }

    /** One slot of a class, and what stands there. */
    static final class Entry {
        final String name;
        final String desc;
        final Kind kind;
        /** BRIDGE: the slot called, toClass null.  FORWARD: the static method called, and its class. */
        final String toClass, toName, toDesc;
        /** The declaration that answers, and those more specific than it, which DISPATCH chooses among. */
        final Answer answer;
        /** DISPATCH: how each arm calls its declaration. */
        final List<String> arms;
        /** Whether the class of the first supertrait answers so already, and this class writes nothing. */
        boolean inherited;
        /** BRIDGE: the tuple that one of the two methods takes as one value and the other as its elements; takesTuple: whether this one takes it as one. */
        TupleType tuple;
        boolean takesTuple;
        /** The declaration for which the slot is asked first. */
        final Member asked;

        Entry(String name, String desc, Kind kind, String toClass, String toName, String toDesc, List<String> arms, Answer answer, Member asked) {
            this.name = name;
            this.desc = desc;
            this.kind = kind;
            this.toClass = toClass;
            this.toName = toName;
            this.toDesc = toDesc;
            this.arms = arms;
            this.answer = answer;
            this.asked = asked;
        }

        Entry(String name, String desc, Kind kind, List<String> arms, Answer answer, Member asked) {
            this(name, desc, kind, null, null, null, arms, answer, asked);
        }

        /** The declarations that DISPATCH chooses among: those more specific than the answer, and the answer. */
        List<Member> among() {
            List<Member> among = new ArrayList<Member>(answer.below);
            among.add(answer.top);
            return among;
        }

        /**
         * Whether DISPATCH stands at the slot of a declaration that is not among them, and to
         * which no bridge can lead (Member.apartFrom): the choice is written here, also among one
         * alone.
         */
        boolean apart() {
            return kind == Kind.DISPATCH && asked.apartFrom(answer.top);
        }

        /**
         * Whether the declaration asked leaves its own slot to another, which answers there: at
         * some instances it does not stand there (leavesAtSome), and the dispatch, which tests
         * its where clause, calls its code.
         */
        boolean leaves() {
            return answer.below.contains(asked);
        }

        String key() {
            return name + desc;
        }

        /** The method called, its class before it where it is another's. */
        String target() {
            return toClass == null ? toName + toDesc : toClass + "." + toName + toDesc;
        }

        /** What stands here, as ClassPlanComparison reads it from a class file. */
        String content() {
            switch (kind) {
            case BODY: return "body";
            case ABSTRACT: return "abstract";
            case FORWARD: return "forward " + target();
            case BRIDGE: return "bridge " + target();
            default:
                List<String> sorted = new ArrayList<String>(arms);
                Collections.sort(sorted);
                return "dispatch " + sorted;
            }
        }
    }

    /** The declaration that runs at a slot when no other is more specific, and the more specific ones. */
    static final class Answer {
        final Member top;
        final List<Member> below;

        Answer(Member top, List<Member> below) {
            this.top = top;
            this.below = below;
        }

        /** Whether the two run the same declaration for each call. */
        boolean same(Answer o) {
            if (top.functional != o.top.functional || below.size() != o.below.size()) return false;
            Set<Functional> mine = Collections.newSetFromMap(new IdentityHashMap<Functional, Boolean>());
            for (Member m : below) mine.add(m.functional);
            for (Member m : o.below) if (!mine.contains(m.functional)) return false;
            return true;
        }

        public String toString() {
            StringBuilder b = new StringBuilder(top.toString());
            for (Member m : below) b.append(" | ").append(m);
            return b.toString();
        }
    }

    /** A method declaration that a type has, at the instance at which the type has it. */
    public final class Member {
        private final scala.Tuple3<Functional, StaticTypeReplacer, TraitType> declaration;
        final Functional functional;
        final StaticTypeReplacer instance;
        /** The type that declares it, at its instance. */
        final TraitType owner;
        final boolean own;
        final int self;
        /** The name by which declarations overload each other: the declaration's, an operator parameter's at the instance. */
        final String overloadName;
        /** Its static parameters, renamed by their places, with their bounds at the instance. */
        final List<StaticParam> places;
        /** The type of its parameters at the instance, its static parameters renamed by their places (Signature.besideSelf). */
        final Type domain;
        /** The same as a schema over its own static parameters, or null where a parameter has no type. */
        final Type schema;
        /** How many parameters it has beside a varargs one, self among a functional method's. */
        final int plain;
        /** The type of each value that its varargs parameter takes at the instance, or null. */
        final Type varargs;
        final boolean hasBody;

        Member(scala.Tuple3<Functional, StaticTypeReplacer, TraitType> declaration, boolean own) {
            Functional f = declaration._1();
            this.declaration = declaration;
            this.functional = f;
            this.instance = declaration._2();
            this.owner = declaration._3();
            this.own = own;
            this.self = ((HasSelfType) f).selfPosition();
            this.overloadName = NodeUtil.nameString(instance.replaceIn(f.name())) + (f instanceof FunctionalMethod ? " self " + self : "");
            this.hasBody = CodeGen.hasBodyInItsTrait(f, owner);
            Span span = NodeUtil.getSpan(f.name());
            List<StaticParam> sps = Signature.boundedParameters(f);
            StaticTypeReplacer byPlace = byPlace(sps, span);
            List<StaticParam> renamed = new ArrayList<StaticParam>();
            for (int i = 0; i < sps.size(); i++) {
                StaticParam sp = sps.get(i);
                List<BaseType> bounds = new ArrayList<BaseType>();
                for (BaseType b : sp.getExtendsClause()) {
                    Type t = instance.replaceIn(byPlace.replaceIn(b));
                    if (t instanceof BaseType) bounds.add((BaseType) t);
                }
                IdOrOp place = placeName(sp, i, span);
                renamed.add(place instanceof Id ? NodeFactory.makeStaticParam(sp, (Id) place, bounds)
                                                : new StaticParam(sp.getInfo(), sp.getVariance(), place, bounds, sp.getDominatesClause(), sp.getDimParam(), sp.isAbsorbsParam(), sp.getKind()));
            }
            this.places = renamed;
            Signature signature = Signature.of(f).get();
            this.domain = instance.replaceIn(byPlace.replaceIn(signature.besideSelf()));
            this.schema = has.besideSelf(declaration).get();
            this.plain = signature.parameterTypes().size();
            Type v = signature.varargsType().unwrap(null);
            this.varargs = v == null ? null : instance.replaceIn(byPlace.replaceIn(v));
        }

        /** Whether it has static parameters of its own: its slots hold finders, which give its closure at an instance. */
        boolean generic() {
            return !places.isEmpty();
        }

        /**
         * Whether no bridge leads from its slot to that of o, which answers there: one is generic
         * and the other plain, whose names no call has in common; one takes an array of its
         * further arguments, and the other not an array of that type of as many; or both are
         * generic, whose closures take one value each parameter, and they have not as many.
         */
        boolean apartFrom(Member o) {
            if (generic() != o.generic() || (varargs == null) != (o.varargs == null)) return true;
            if (varargs != null) return plain != o.plain || !analyzer.equiv(varargs, o.varargs);
            return generic() && plain != o.plain;
        }

        /** Whether it takes values as a getter does, none, or as a setter does, one. */
        private boolean accessor(int values) {
            return !generic() && varargs == null && plain == values && !(functional instanceof FunctionalMethod);
        }

        private Type result() {
            return instance.replaceIn(functional.getReturnType().unwrap());
        }

        /**
         * Whether it sets what o reads.  The two are methods of one name by now
         * (DesugaringVisitor), and an assignment of () runs the setter.  No overloads are so: the
         * getter, which () reaches too, does not return the setter's ().
         */
        private boolean setterOf(Member o) {
            return accessor(1) && o.accessor(0) && analyzer.equiv(result(), Types.VOID) && !analyzer.lteq(o.result(), Types.VOID);
        }

        /** Whether some call hands over a number of values that both it and o take. */
        boolean meets(Member o) {
            if (setterOf(o) || o.setterOf(this)) return false;
            int n = least(), its = o.least();
            return n == ANY || its == ANY || (n < its ? varargs != null : n == its || o.varargs != null);
        }

        /** The least number of values that it takes, or ANY where its one parameter, or that of its expansion to one, can hold the tuple of them all. */
        private int least() {
            if (!(domain instanceof TupleType)) return Signature.canHoldTuple(domain) ? ANY : 1;
            scala.Option<Type> one = Signature.expansionToOne(domain);
            return one.isDefined() && Signature.canHoldTuple(one.get()) ? ANY : ((TupleType) domain).getElements().size();
        }
        private static final int ANY = -1;

        /* The names and descriptors of its slots: where a declaration's code stands, and by
         * which method a caller reaches it.  The methods from here to staticDesc are the one
         * place at which the plan asks that. */

        private String methodName;
        /** The name of the method by which a caller reaches it: one that an operator parameter names has the operator's at the instance. */
        public String methodName() {
            if (methodName == null) {
                IdOrOp name = (IdOrOp) instance.replaceIn(functional.name());
                methodName = generic() ? NamingCzar.genericMethodName(name, new FnNameInfo(functional, api), self, api)
                                       : Naming.fmDottedName(NamingCzar.idOrOpToString(name), self);
            }
            return methodName;
        }

        /** Its parameters' type for a descriptor: a tuple at a parameter whose declared type is none is one value. */
        private Type parameterType() {
            Type declared = NodeUtil.getParamType(functional.parameters(), NodeUtil.getSpan(functional.name()));
            Type t = instance.replaceIn(declared);
            if (!(declared instanceof TupleType) && t instanceof TupleType && !NodeUtil.isVoidType(t))
                return NodeFactory.makeTupleType(NodeUtil.getSpan(t), Useful.list(t));
            return t;
        }

        /** The one parameter's tuple at the instance, where its declared type is no tuple type and the method takes it as one value, else null. */
        TupleType boxedTuple() {
            if (generic() || functional.parameters().size() != 1 || functional instanceof FunctionalMethod) return null;
            Type t = parameterType();
            if (!(t instanceof TupleType) || ((TupleType) t).getElements().size() != 1) return null;
            Type e = ((TupleType) t).getElements().get(0);
            return e instanceof TupleType ? (TupleType) e : null;
        }

        private String resultDesc() {
            return NamingCzar.jvmTypeDesc(result(), api, Flatten.Role.RESULT);
        }

        private String desc;
        /** The descriptor of the method by which a caller reaches it. */
        String desc() {
            if (desc == null) {
                if (generic()) desc = CodeGen.genericMethodClosureFinderSig;
                else {
                    desc = NamingCzar.jvmSignatureFor(parameterType(), resultDesc(), -1, owner, api);
                    if (functional instanceof FunctionalMethod) desc = Naming.removeNthSigParameter(desc, self);
                }
            }
            return desc;
        }

        /** The class that holds its code: the class of the trait that declares it. */
        public String codeClass() {
            return own ? codeClass : NamingCzar.jvmTypeDesc(owner, api, Flatten.Role.INTERFACE) + NamingCzar.springBoard;
        }

        private Boolean besideItsReplacer;
        /**
         * Whether the declaration that replaces it at some instances alone (replacesAtSome) has its
         * slot.  A dispatch then calls the code of this one, and the slot is the other's.
         */
        public boolean besideItsReplacer() {
            if (besideItsReplacer == null) {
                besideItsReplacer = false;
                if (!generic())
                    for (Member o : byName.get(overloadName))
                        if (!o.generic() && o.slot().equals(slot()) && replacesAtSome(o, this)) besideItsReplacer = true;
            }
            return besideItsReplacer;
        }

        /** The descriptor of its code's static method there. */
        String staticDesc() {
            if (generic()) return CodeGen.genericMethodClosureFinderSig;
            String s = NamingCzar.jvmSignatureFor(parameterType(), resultDesc(), 0, owner, api);
            return functional instanceof FunctionalMethod ? Naming.removeNthSigParameter(s, self + 1) : s;
        }

        public TraitType owner() {
            return owner;
        }

        public Functional functional() {
            return functional;
        }

        /** The JVM method in which it stands, in the type that declares it: a finder at the type's instance, a body's template over the type's own static parameters. */
        public com.sun.fortress.compiler.codegen.Entry entry(com.sun.fortress.compiler.codegen.Entry.Place place) {
            return com.sun.fortress.compiler.codegen.Entry.of(new FnNameInfo(functional, declaringTrait(), api), place,
                place == com.sun.fortress.compiler.codegen.Entry.Place.BODY ? null : owner.getArgs());
        }

        /** The static method that holds the code of an inherited one without static parameters, at the type's instance. */
        public com.sun.fortress.compiler.codegen.Entry code() {
            return com.sun.fortress.compiler.codegen.Entry.of(new FnNameInfo(functional, declaringTrait(), api),
                com.sun.fortress.compiler.codegen.Entry.Place.BODY, com.sun.fortress.compiler.codegen.Entry.writtenIn(api, owner.getArgs()));
        }

        /** The type that declares it, with its api where another component declares it. */
        public Id declaringTrait() {
            return owner.getName();
        }

        /** The static arguments at which the type has the type that declares it. */
        public List<StaticArg> declaringArgs() {
            return owner.getArgs();
        }

        /** The api, or this component, whose class holds its code. */
        public APIName declaringApi() {
            return owner.getName().getApiName().unwrap(api);
        }

        /** Whether it answers the type of no value, at a descriptor of its own. */
        boolean returnsBottom() {
            return functional.getReturnType().isSome() && instance.replaceIn(functional.getReturnType().unwrap()) instanceof BottomType;
        }

        String staticName() {
            return generic() ? methodName() + Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT : methodName();
        }

        /** The static field that caches its closures, under the name that its declaration gives. */
        String table() {
            return "table " + codeClass() + "." + Naming.cacheTableName(NamingCzar.genericMethodName(new FnNameInfo(functional, api), self, api));
        }

        String slot() {
            return methodName() + desc();
        }

        public String toString() {
            Span s = functional.getSpan();
            return owner.getName().getText() + (owner.getArgs().isEmpty() ? "" : owner.getArgs().toString()) + "." + functional.name() + functional.staticParameters() + functional.parameters() + "@" +
                new java.io.File(s.getFileName()).getName() + ":" + s.getBegin().getLine();
        }
    }

    private static IdOrOp placeName(StaticParam sp, int i, Span span) {
        String place = Naming.UP_INDEX + "place" + i;
        return sp.getName() instanceof Op ? NodeFactory.makeOp(span, place) : NodeFactory.makeId(span, place);
    }

    private static StaticTypeReplacer byPlace(List<StaticParam> sps, Span span) {
        List<StaticArg> places = new ArrayList<StaticArg>();
        for (int i = 0; i < sps.size(); i++) {
            IdOrOp place = placeName(sps.get(i), i, span);
            places.add(place instanceof Op ? NodeFactory.makeOpArg(span, (Op) place)
                       : STypesUtil.staticParamToArg(NodeFactory.makeStaticParam(sps.get(i), (Id) place, sps.get(i).getExtendsClause())));
        }
        return new StaticTypeReplacer(sps, places);
    }

    final TraitType type;
    final boolean isTrait;
    /** Which methods the type has. */
    final Members has;
    private final TypeAnalyzer analyzer;
    private final APIName api;
    /** The class that holds the type's own code, and the interface or class by which its value's methods are called. */
    private final String codeClass;
    final List<Member> members = new ArrayList<Member>();
    private final Map<String, List<Member>> byName = new LinkedHashMap<String, List<Member>>();
    private final Map<Functional, Functional> overriddenBy = new IdentityHashMap<Functional, Functional>();
    private final Map<Member, Answer> answers = new IdentityHashMap<Member, Answer>();

    /**
     * The plan of the type, as inside reads it, whose own code stands in codeClass; api names
     * the component that is compiled.
     */
    ClassPlan(TraitType type, boolean isTrait, TypeAnalyzer inside, APIName api, String codeClass) {
        this.type = type;
        this.isTrait = isTrait;
        this.analyzer = inside;
        this.plain = new View(inside);
        this.api = api;
        this.codeClass = codeClass;
        this.has = Members.of(type.getName(), inside.traits()).get();
        for (scala.Tuple3<Functional, StaticTypeReplacer, TraitType> t : CodeGen.byPlace(has.all())) {
            Member m = new Member(t, has.isOwn(t));
            members.add(m);
            List<Member> group = byName.get(m.overloadName);
            if (group == null) byName.put(m.overloadName, group = new ArrayList<Member>());
            group.add(m);
        }
        /* One that stands there at every instance before one that leaves it at some. */
        for (boolean sometimes : new boolean[] { false, true })
            for (scala.Tuple3<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>, scala.Tuple3<Functional, StaticTypeReplacer, TraitType>, Object> h : CodeGen.overriddenByPlace(has))
                if (has.leaves(h._1(), h._2()) == sometimes && !overriddenBy.containsKey(h._2()._1())) overriddenBy.put(h._2()._1(), h._1()._1());
    }

    /* The relations between two declarations of one name. */

    /**
     * What is known of the type's static parameters where a value of the type is held by a type
     * that it extends: the conditions of the conditional extends entries that lead there.
     */
    private static final class View {
        final TypeAnalyzer analyzer;
        final TypeSchemaAnalyzer schemas;
        private final OverloadingOracle oracle;
        private final Map<Member, TypeAnalyzer> inside = new IdentityHashMap<Member, TypeAnalyzer>();
        final Map<Member, Member> provided = new IdentityHashMap<Member, Member>();

        View(TypeAnalyzer analyzer) {
            this.analyzer = analyzer;
            this.schemas = new TypeSchemaAnalyzer(analyzer);
            this.oracle = new OverloadingOracle(analyzer);
        }

        /** The analyzer inside m, its static parameters named by their places. */
        TypeAnalyzer inside(Member m) {
            if (m.places.isEmpty()) return analyzer;
            TypeAnalyzer in = inside.get(m);
            if (in == null) inside.put(m, in = analyzer.extendJ(m.places, Option.<WhereClause>none()));
            return in;
        }

        /**
         * Whether b takes each argument list that a takes: a's parameter types lie below b's.  Two
         * declarations with as many static parameters of their own are compared place by place, as
         * a call hands its static arguments to whichever declaration it reaches; else some
         * instance of b takes them.  Of a varargs declaration each number of values counts.
         */
        boolean takesAll(Member b, Member a) {
            if (a.places.size() == b.places.size()) return inside(a).lteq(a.domain, b.domain);
            return instancesTakeAll(b, a);
        }

        /** Whether for each argument list that a takes, at its bounds, some instance of b within b's bounds takes it. */
        private boolean instancesTakeAll(Member b, Member a) {
            return schemas.subtypeED(a.schema, b.schema);
        }

        /**
         * Whether b takes each argument list that a takes, and a not each that b takes.  The arm
         * of a dispatch finds the static arguments of its declaration from the arguments, so two
         * generic declarations are compared by their instances too: m[\X\](x: X) takes more than
         * m[\E\](x: Box[\E\]), which place by place does not lie below it, and
         * m[\X extends Object\](x: X) more than m[\X extends Fruit\](x: X).
         */
        boolean takesMore(Member b, Member a) {
            return takesAll(b, a) && !takesAll(a, b) ||
                a.generic() && b.generic() && instancesTakeAll(b, a) && !instancesTakeAll(a, b);
        }

        /** Whether each static argument list that a's bounds take, b's take, where the two have as many. */
        boolean boundsWithin(Member a, Member b) {
            if (a.places.size() != b.places.size()) return true;
            for (int i = 0; i < a.places.size(); i++)
                if (a.places.get(i).getKind() instanceof KindType)
                    for (BaseType bound : b.places.get(i).getExtendsClause())
                        if (!inside(a).lteq(NodeFactory.makeVarType(NodeUtil.getSpan(a.places.get(i)), (Id) a.places.get(i).getName()), bound))
                            return false;
            return true;
        }

        boolean sameParameters(Member a, Member b) {
            return (a.varargs == null) == (b.varargs == null) && (a.varargs == null || a.plain == b.plain) &&
                takesAll(a, b) && takesAll(b, a);
        }

        /** Whether a call that b takes can run a in its place, where one of the two has a varargs parameter. */
        boolean replaces(Member a, Member b) {
            return oracle.replaces(a.owner, a.schema, b.owner, b.schema);
        }

        /** Whether the result of a lies strictly below that of b. */
        boolean narrower(Member a, Member b) {
            if (a.functional.getReturnType().isNone() || b.functional.getReturnType().isNone()) return false;
            Type ra = a.instance.replaceIn(a.functional.getReturnType().unwrap());
            Type rb = b.instance.replaceIn(b.functional.getReturnType().unwrap());
            return analyzer.lteq(ra, rb) && !analyzer.lteq(rb, ra);
        }
    }

    private final View plain;
    private final Map<String, View> views = new java.util.HashMap<String, View>();
    /** What is known where a value of the type is held by the type that declares m. */
    private View at(Member m) {
        String name = m.owner.getName().toString();
        View v = views.get(name);
        if (v == null) {
            List<WhereConstraint> under = has.conditionsTo(m.owner.getName());
            views.put(name, v = under.isEmpty() ? plain : new View(where(under, analyzer)));
        }
        return v;
    }

    /** What is known besides v where both a and b are there: the conditions that their where clauses state (Members.conditionsStatedBy). */
    private View both(Member a, Member b, View v) {
        List<WhereConstraint> stated = new ArrayList<WhereConstraint>(has.conditionsStatedBy(a.declaration));
        stated.addAll(has.conditionsStatedBy(b.declaration));
        return stated.isEmpty() ? v : new View(where(stated, v.analyzer));
    }

    private TypeAnalyzer where(List<WhereConstraint> conditions, TypeAnalyzer in) {
        return in.extendJ(Collections.<StaticParam>emptyList(),
            Option.some(NodeFactory.makeWhereClause(NodeUtil.getSpan(type), Collections.<WhereBinding>emptyList(), conditions)));
    }

    /**
     * What is known inside the type where every type is above it that it extends under some
     * condition: there a dispatch orders its arms (OverloadSet), since one declaration is more
     * specific than another only where its type extends the other's.
     */
    TypeAnalyzer underItsConditions() {
        return has.inside().analyzer();
    }

    /** Whether a's type extends b's, by the extends clauses, whatever condition one of them has. */
    private boolean declaredBelow(Member a, Member b) {
        String of = a.owner.getName().toString();
        Set<String> above = supertypes.get(of);
        if (above == null) {
            above = new java.util.HashSet<String>();
            Option<TypeConsIndex> index = analyzer.traits().typeCons(a.owner.getName());
            if (index.isSome() && index.unwrap() instanceof TraitIndex)
                for (Id s : STypesUtil.allSupertraitsAndStaticArgs((TraitIndex) index.unwrap(), analyzer).keySet()) above.add(s.toString());
            above.remove(of);
            supertypes.put(of, above);
        }
        return above.contains(b.owner.getName().toString());
    }
    private final Map<String, Set<String>> supertypes = new java.util.HashMap<String, Set<String>>();

    /** Whether o takes p's arguments in its place, by the receiver: it is declared by a type below p's, at p's parameter types, and at each of p's static arguments. */
    private boolean replaces(Member o, Member p, View v) {
        return o != p && declaredBelow(o, p) && v.sameParameters(o, p) && v.boundsWithin(p, o);
    }

    /**
     * Whether o takes p's arguments in its place, or overrides it, at some of the type's instances
     * and leaves it at others: where the condition that o's where clause states does not hold
     * (Specification/basic/trait-parameters.tex, "Where Clauses").  A dispatch tests the condition
     * and goes on to p, which has a body.
     */
    boolean replacesAtSome(Member o, Member p) {
        return p.hasBody && leavesAtSome(o, p);
    }

    /** replacesAtSome, and also where p has no body, so that another declaration has to take its arguments there. */
    private boolean leavesAtSome(Member o, Member p) {
        return o != p && has.leaves(o.declaration, p.declaration) && declaredBelow(o, p) &&
            (overriddenBy.get(p.functional) == o.functional || replaces(o, p, at(p)));
    }

    /** The declaration that the type provides in p's place, p itself where it provides p. */
    private Member providedFor(Member p, View v) {
        if (v.provided.containsKey(p)) return v.provided.get(p);
        Member found = p;
        List<Member> group = byName.get(p.overloadName);
        Functional override = overriddenBy.get(p.functional);
        if (override != null) {
            for (Member o : group)
                if (o.functional == override && !replacesAtSome(o, p)) found = o;
        } else {
            for (Member o : group)
                if (replaces(o, p, v) && !replacesAtSome(o, p) && (found == p || lower(o, found, v))) found = o;
        }
        v.provided.put(p, p);
        if (found != p) found = providedFor(found, v);
        v.provided.put(p, found);
        return found;
    }

    /** Of two declarations that replace one: a is declared below b, or, neither below the other, has the narrower result. */
    private boolean lower(Member a, Member b, View v) {
        return declaredBelow(a, b) || (!declaredBelow(b, a) && v.narrower(a, b));
    }

    boolean provided(Member m) {
        return providedFor(m, at(m)) == m;
    }

    /**
     * What runs at the slot that m asks for: of the provided declarations that take each call of
     * m, the most specific one, and those more specific than it, of whatever numbers of
     * parameters, that a call of m can reach.
     */
    Answer answer(Member m) {
        Answer a = answers.get(m);
        if (a == null) {
            View v = at(m);
            Member top = providedFor(m, v);
            List<Member> group = byName.get(top.overloadName);
            /* One that stands there at some instances alone leaves the slot to another at the others:
             * to the one that it replaces, whose slot it is too, or the one that the type provides
             * in that one's place. */
            Member asks = m;
            for (Member o : group)
                if (leavesAtSome(top, o) && (m == top ? o.slot().equals(m.slot()) : v.takesAll(o, m))) {
                    top = providedFor(o, v);
                    asks = o;
                }
            for (Member o : group)
                if (o != top && providedFor(o, v) == o && v.takesAll(o, m) && v.boundsWithin(m, o) && v.takesMore(top, o) &&
                    !has.leaves(o.declaration, asks.declaration)) top = o;
            List<Member> below = new ArrayList<Member>();
            for (Member o : group)
                if (o != top && providedFor(o, v) == o && m.meets(o) && moreSpecific(o, top, v)) below.add(o);
            a = new Answer(top, below);
            answers.put(m, a);
        }
        return a;
    }

    /**
     * Whether a call that top takes can run o in top's place: o replaces top at some instances
     * (replacesAtSome), or o is the more specific one, or of two of which one has a varargs
     * parameter one that a dispatch can try first (OverloadingOracle.replaces).  At parameter
     * types that are equal place by place, a declaration below top does so too whose bounds leave
     * out some of top's static arguments: one that takes them all replaces top.  The two are
     * compared where both are there: the dispatch tests o's where clause.
     */
    private boolean moreSpecific(Member o, Member top, View slot) {
        if (replacesAtSome(o, top) || replacesAtSome(top, o)) return replacesAtSome(o, top);
        View v = both(o, top, slot);
        return (o.varargs == null && top.varargs == null ? v.takesMore(top, o) : v.replaces(o, top)) ||
            v.takesAll(top, o) && v.takesAll(o, top) && declaredBelow(o, top) && !v.boundsWithin(top, o);
    }

    /* The plan. */

    /**
     * The slots of the interface that a trait compiles to: those that its own declarations ask
     * for.  exported holds the declarations of the component's traits in the apis that it
     * exports.  An object of another component that has the trait does not know of a method
     * that the trait's declaration there does not have, so the interface answers such a slot
     * by a default method.  It does so where the trait declares the method, and where the
     * supertraits, which extendsClause names as outside reads it, do not all give the trait's
     * answer, as where a second one brings a more specific declaration.
     *
     * The JVM initializes with a class each interface with a default method that it has.  A
     * trait's interface has a static initializer, which can ask for the object that is being
     * initialized.  So the default methods stand in an interface of their own, which the
     * trait's one extends (NamingCzar.unexportedMethods, takeUnexported).
     */
    Map<String, Entry> interfaceEntries(Map<String, TraitIndex> exported, List<TraitTypeWhere> extendsClause, TypeAnalyzer outside) {
        Map<String, Entry> out = new TreeMap<String, Entry>();
        Map<String, Entry> answered = null;
        List<ClassPlan> above = null;
        for (Member m : members) {
            boolean known = known(exported, m);
            if (!known) {
                if (answered == null) {
                    answered = slots(null);
                    above = ofSupertraits(extendsClause, outside, api);
                }
                if (!m.own && answeredByEach(above, m)) continue;
            }
            for (String name : names(m)) {
                Entry e = known ? null : answered.get(name + m.desc());
                if (e != null) put(out, e);
                else if (m.own) put(out, new Entry(name, m.desc(), Kind.ABSTRACT, null, new Answer(m, Collections.<Member>emptyList()), m));
            }
            String elements = known ? null : elementsDesc(m);
            if (elements != null && answered.containsKey(m.methodName() + elements)) put(out, answered.get(m.methodName() + elements));
        }
        for (Member m : members) {
            String elements = elementsDesc(m);
            if (elements != null && known(exported, m) && !out.containsKey(m.methodName() + elements) && !takenAtElements(m, elements))
                put(out, new Entry(m.methodName(), elements, Kind.ABSTRACT, null, answer(m), m));
        }
        return out;
    }

    /** Takes out of a trait's interfaceEntries those with code, which stand in the interface of the unexported methods. */
    static Map<String, Entry> takeUnexported(Map<String, Entry> entries) {
        Map<String, Entry> out = new TreeMap<String, Entry>();
        for (Entry e : entries.values()) if (e.kind != Kind.ABSTRACT) out.put(e.key(), e);
        entries.keySet().removeAll(out.keySet());
        return out;
    }

    /** The names at which a trait's interface has the method m: a caller's, and for its own plain one a dispatch's. */
    private static String[] names(Member m) {
        return m.own && !m.generic() ? new String[] { m.methodName(), NamingCzar.ownName(m.methodName(), true) } : new String[] { m.methodName() };
    }

    /** Whether each of the supertraits above that has m gives this type's answer at its slot. */
    private boolean answeredByEach(List<ClassPlan> above, Member m) {
        for (ClassPlan p : above)
            if (p.member(m.functional) != null && !answeredBy(p, m, answer(m))) return false;
        return true;
    }

    /** Whether a component that imports the type of m, as exported declares it, knows of m. */
    private boolean known(Map<String, TraitIndex> exported, Member m) {
        Option<APIName> from = m.owner.getName().getApiName();
        if (from.isSome() && !from.unwrap().equals(api)) return true;
        TraitIndex t = exported.get(m.owner.getName().getText());
        return t == null || declares(t, m);
    }

    /**
     * The own methods of a trait that its declaration in the api does not have, each with a
     * method of its name that another component knows the trait to have.  The specification
     * allows none (Specification/basic/components/source-code.tex, "Export Statements"): an
     * object of that component answers a call of either by what it knows.
     */
    Map<Member, Member> hiddenBesideKnown(Map<String, TraitIndex> exported) {
        Map<Member, Member> out = new LinkedHashMap<Member, Member>();
        for (Member m : members)
            if (m.own && !known(exported, m))
                for (Member o : byName.get(m.overloadName))
                    if (known(exported, o) && !out.containsKey(m)) out.put(m, o);
        return out;
    }

    private static boolean declares(TraitIndex t, Member m) {
        Set<? extends IdOrOpOrAnonymousName> names = m.functional instanceof FunctionalMethod
            ? t.functionalMethods().firstSet() : t.dottedMethods().firstSet();
        String name = NodeUtil.nameString(m.functional.name());
        for (IdOrOpOrAnonymousName n : names)
            if (NodeUtil.nameString(n).equals(name)) return true;
        if (m.functional instanceof FunctionalMethod) return false;
        for (Id n : t.getters().keySet()) if (n.getText().equals(name)) return true;
        for (Id n : t.setters().keySet()) if (n.getText().equals(name)) return true;
        return false;
    }

    /** The descriptor at which a caller passes the elements of the tuple that m takes as one value at the type's instance, or null. */
    private String elementsDesc(Member m) {
        return m.boxedTuple() == null ? null : Flatten.spreadParameter(m.desc());
    }

    private boolean takenAtElements(Member m, String elements) {
        for (Member o : byName.get(m.overloadName))
            if (o != m && !o.generic() && o.boxedTuple() == null &&
                Naming.sigRet(o.desc()).length() > 0 && params(o.desc()).equals(params(elements))) return true;
        return false;
    }

    static String params(String desc) {
        return desc.substring(0, desc.lastIndexOf(')') + 1);
    }

    private void put(Map<String, Entry> out, Entry e) {
        Entry there = out.get(e.key());
        if (there == null) out.put(e.key(), e);
        else if (!there.answer.same(e.answer))
            clashes.add(e.key() + "\n      " + there.answer + "\n      " + e.answer);
    }

    /** The slots that two declarations ask for and at which each would have another answer. */
    final Set<String> clashes = new java.util.LinkedHashSet<String>();

    /**
     * What the class of the type holds: of an object, its class; of a trait, the class beside
     * its interface, with the code of the trait's own declarations in static methods.  first
     * is the plan of the first supertrait, whose class this one extends, or null where it
     * extends no trait's class.
     *
     * A trait's class leaves out a slot whose name and descriptor the code of a declaration
     * has (takenByCode), and those that only methods ask for that no api of the component,
     * exported, declares.  The interface of the unexported methods answers these
     * (interfaceEntries), and the JVM takes a class's method before an interface's: an object
     * of another component would run it beside a second supertrait's more specific one, of
     * which that component does not know.  An object of this one writes each itself.
     */
    Map<String, Entry> classEntries(ClassPlan first, Map<String, TraitIndex> exported) {
        Set<String> known = new java.util.HashSet<String>(), unexported = new java.util.HashSet<String>();
        for (Member m : members) {
            Set<String> asked = known(exported, m) ? known : unexported;
            for (String name : new String[] { m.methodName(), NamingCzar.ownName(m.methodName(), true) }) asked.add(name + m.desc());
            if (elementsDesc(m) != null) asked.add(m.methodName() + elementsDesc(m));
        }
        unexported.removeAll(known);
        Map<String, Entry> out = new TreeMap<String, Entry>();
        for (Member m : members)
            if (m.own && m.hasBody && isTrait)
                put(out, new Entry(m.generic() && dispatches(m) ? NamingCzar.ownName(m.methodName(), true) + Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT
                                   : m.staticName(), m.staticDesc(), Kind.BODY, null, new Answer(m, Collections.<Member>emptyList()), m));
        for (Entry e : slots(first).values()) {
            if (unexported.contains(e.key())) e.inherited = false;
            if (!isTrait || !unexported.contains(e.key()) && !out.containsKey(e.key())) put(out, e);
        }
        return out;
    }

    /** Each slot of the type, and what a value of the type answers there. */
    Map<String, Entry> slots(ClassPlan first) {
        Map<String, Entry> out = new TreeMap<String, Entry>();
        /* A provided declaration's own slots before those of the ones that it answers for. */
        for (int pass = 0; pass < 2; pass++)
            for (Member m : members)
                if (provided(m) == (pass == 0)) slots(m, first, out);
        return out;
    }

    private boolean dispatches(Member m) {
        return !answer(m).below.isEmpty() && !(isTrait && m.generic() && !withBodies(answer(m)));
    }

    /**
     * Whether m's slot, where a answers, only calls the slot of the declaration that answers,
     * which chooses among those more specific than it.
     */
    private static boolean passesOn(Member m, Answer a) {
        return !a.top.slot().equals(m.slot()) && !m.apartFrom(a.top);
    }

    private void slots(Member m, ClassPlan first, Map<String, Entry> out) {
        Answer a = answer(m);
        Member top = a.top;
        Entry e = null;
        boolean apart = m.apartFrom(top);
        if (passesOn(m, a))
            e = joined(new Entry(m.methodName(), m.desc(), Kind.BRIDGE, null, top.methodName(), top.desc(), null, a, m), top);
        else if (apart || !a.below.isEmpty()) {
            List<String> arms = new ArrayList<String>(Useful.list(arm(top)));
            for (Member o : a.below) arms.add(arm(o));
            if (isTrait && m.generic()) {
                /* A trait's finder is a static method, and the slot's instance method calls it.
                 * An object that has the trait provides a body for each arm that has none here,
                 * and so answers otherwise. */
                if (!withBodies(a)) return;
                Entry s = new Entry(m.staticName(), m.desc(), Kind.DISPATCH, arms, a, m);
                s.inherited = answeredBy(first, m, a);
                put(out, s);
                e = new Entry(m.methodName(), m.desc(), Kind.FORWARD, codeClass, m.staticName(), m.desc(), null, a, m);
            } else
                e = new Entry(m.methodName(), m.desc(), Kind.DISPATCH, arms, a, m);
        } else if (top.hasBody) {
            e = !top.own || isTrait
                ? new Entry(m.methodName(), m.desc(), Kind.FORWARD, top.codeClass(), top.staticName(), top.staticDesc(), null, a, m)
                : top.generic() ? new Entry(m.methodName(), m.desc(), Kind.BODY, null, a, m)
                : new Entry(m.methodName(), m.desc(), Kind.BRIDGE, null, NamingCzar.ownName(m.methodName(), true), m.desc(), null, a, m);
        }
        if (e != null) {
            e.inherited = answeredBy(first, m, a) && !first.takenByCode(first.member(m.functional));
            put(out, e);
        }
        /* A dispatch reaches a generic declaration by the table of its closures, and any other by this name. */
        if (provided(m) && m.hasBody && !m.generic() && !m.besideItsReplacer()) {
            String own = NamingCzar.ownName(m.methodName(), true);
            Entry o = m.own && !isTrait
                ? new Entry(own, m.desc(), Kind.BODY, null, new Answer(m, Collections.<Member>emptyList()), m)
                : new Entry(own, m.desc(), Kind.FORWARD, m.codeClass(), m.staticName(), m.staticDesc(), null,
                            new Answer(m, Collections.<Member>emptyList()), m);
            Member there = first == null ? null : first.member(m.functional);
            o.inherited = there != null && first.provided(there) && !there.besideItsReplacer();
            put(out, o);
        }
        String elements = elementsDesc(m);
        if (elements != null && !takenAtElements(m, elements)) {
            Entry t = new Entry(m.methodName(), elements, Kind.BRIDGE, null, m.methodName(), m.desc(), null, a, m);
            t.inherited = first != null && first.member(m.functional) != null;
            t.tuple = m.boxedTuple();
            put(out, t);
        }
    }

    /**
     * The flags of the methods written at entries, by key, that say which gives way where an
     * instance of the type gives two one name and descriptor (Instantiater).
     * Of two declarations that meet so, the more specific one here takes each call there, at
     * whichever of the two slots it comes, so its code and what calls that alone stay.
     * Where a third, more specific than both, meets neither there, both of them give way, and
     * the class loader keeps the first of the two in the class file.  So the flags are in the
     * order in which the class has to hold the methods: each before those of less specific
     * declarations, which have it and all those more specific than it among the more specific.
     */
    Map<String, Integer> atInstance(Map<String, Entry> entries) {
        Map<String, Integer> flags = new LinkedHashMap<String, Integer>();
        if (type.getArgs().isEmpty()) return flags;
        Map<String, Integer> alike = new java.util.HashMap<String, Integer>();
        for (Entry e : entries.values()) {
            String shape = e.name + " " + Flatten.parameterCount(e.desc);
            Integer n = alike.get(shape);
            alike.put(shape, n == null ? 1 : n + 1);
        }
        List<Entry> mostSpecificFirst = new ArrayList<Entry>(entries.values());
        mostSpecificFirst.sort(Comparator.comparingInt(e -> answer(e.asked).below.size()));
        for (Entry e : mostSpecificFirst) {
            if (e.inherited || alike.get(e.name + " " + Flatten.parameterCount(e.desc)) == 1) continue;
            if (e.kind == Kind.BRIDGE && e.name.equals(e.toName)) flags.put(e.key(), Instantiater.PASSES_ON);
            else if (e.kind == Kind.DISPATCH || e.kind == Kind.ABSTRACT || !answer(e.asked).below.isEmpty()) flags.put(e.key(), Instantiater.GIVES_WAY);
        }
        return flags;
    }

    /** The bridge e to the slot of to, with the tuple that one of the two takes as one value where the other takes its elements. */
    private Entry joined(Entry e, Member to) {
        if (e.asked.generic() || to.generic() || Flatten.parameterCount(e.desc) == Flatten.parameterCount(e.toDesc) &&
            (e.asked.boxedTuple() == null) == (to.boxedTuple() == null)) return e;
        e.takesTuple = e.asked.boxedTuple() != null;
        e.tuple = e.takesTuple ? e.asked.boxedTuple() : (TupleType) e.asked.parameterType();
        return e;
    }

    /** What runs at the slot of the answer a: by the parameters of each declaration of a, its code. */
    Map<String, String> effect(Answer a) {
        Map<String, String> effect = new LinkedHashMap<String, String>();
        for (Member o : a.below) effect.put(effectKey(o), code(o));
        effect.put(effectKey(a.top), code(a.top));
        return effect;
    }

    private String effectKey(Member m) {
        return m.generic() || m.besideItsReplacer() ? code(m) : params(m.desc());
    }

    /** The code of m: the static method that holds it, the object's own method, or the table of its closures. */
    private String code(Member m) {
        if (!m.hasBody) return "abstract " + m.slot();
        if (m.generic()) return m.table();
        String own = NamingCzar.ownName(m.methodName(), true) + m.desc();
        return m.own && !isTrait ? "own " + own : "forward " + m.codeClass() + "." + m.staticName() + m.staticDesc();
    }

    /** The declarations of a that stand before one more specific than they, in the order of the parameters given. */
    List<String> outOfOrder(Entry e, List<String> params) {
        Answer a = e.answer;
        View v = at(e.asked);
        Map<String, Member> at = new LinkedHashMap<String, Member>();
        for (Member o : a.below) at.put(effectKey(o), o);
        at.put(effectKey(a.top), a.top);
        List<Member> order = new ArrayList<Member>();
        for (String p : params) if (at.containsKey(p)) order.add(at.get(p));
        List<String> wrong = new ArrayList<String>();
        for (int i = 0; i < order.size(); i++)
            for (int j = i + 1; j < order.size(); j++)
                if (moreSpecific(order.get(j), order.get(i), v) && !moreSpecific(order.get(i), order.get(j), v))
                    wrong.add(order.get(i) + " before " + order.get(j));
        return wrong;
    }

    private static boolean withBodies(Answer a) {
        for (Member o : a.below) if (!o.hasBody) return false;
        return a.top.hasBody;
    }

    private String arm(Member m) {
        return m.generic() || m.besideItsReplacer() ? code(m) : (dispatches(m) ? NamingCzar.ownName(m.methodName(), true) : m.methodName()) + m.desc();
    }

    private Map<Functional, Member> byFunctional;
    Member member(Functional f) {
        if (byFunctional == null) {
            byFunctional = new IdentityHashMap<Functional, Member>();
            for (Member m : members) byFunctional.put(m.functional, m);
        }
        return byFunctional.get(f);
    }

    /**
     * Whether the class of the first supertrait, which this one extends, gives the answer a at
     * the slot that m asks for.  Its own answer need not be a: where its method calls another
     * slot of the value, this class answers there.
     */
    private boolean answeredBy(ClassPlan first, Member m, Answer a) {
        Member there = first == null ? null : first.member(m.functional);
        if (there == null) return false;
        Answer its = first.answer(there);
        if (passesOn(there, its)) {
            Member called = member(its.top.functional);
            return !called.slot().equals(m.slot()) && answer(called).same(a);
        }
        if (there.generic() && !withBodies(its)) return false;
        if (its.below.isEmpty() || its.top.generic() || !its.top.slot().equals(there.slot()))
            return (its.top.hasBody || !its.below.isEmpty()) && its.same(a);
        /* Its dispatch: as many arms, and one that runs each declaration of a. */
        if (its.below.size() != a.below.size() || !reachedByArm(its.top, a.top)) return false;
        for (Member b : a.below) {
            boolean reached = false;
            for (Member o : its.below) reached |= reachedByArm(o, b);
            if (!reached) return false;
        }
        return true;
    }

    /**
     * Whether the code of one of the trait's own declarations takes the place of m's slot in
     * the trait's class: the static method that holds it has the trait's value as its first
     * parameter, as m() and m(x: Node) of a trait Node have one name and descriptor.
     */
    private boolean takenByCode(Member m) {
        for (Member o : byName.get(m.overloadName))
            if (o.own && o.hasBody && !o.generic() && (o.staticName() + o.staticDesc()).equals(m.slot())) return true;
        return false;
    }

    /**
     * Whether the arm that a dispatch of the first supertrait's class has for its declaration
     * o runs b on a value of this type: the arm of a generic one asks the table of o itself,
     * that of one whose slot is another's (besideItsReplacer) calls the code of o, and that of
     * any other calls a slot of the value.
     */
    private boolean reachedByArm(Member o, Member b) {
        if (o.generic() || o.besideItsReplacer()) return o.functional == b.functional;
        Member here = member(o.functional);
        return answer(here).top == b && here.slot().equals(b.slot());
    }

    /** The plans of the supertraits of the type, as the extends clause names them. */
    private static List<ClassPlan> ofSupertraits(List<TraitTypeWhere> extendsClause, TypeAnalyzer analyzer, APIName api) {
        List<ClassPlan> out = new ArrayList<ClassPlan>();
        for (TraitTypeWhere t : extendsClause) {
            ClassPlan p = t.getBaseType() instanceof TraitType ? ofTrait(((TraitType) t.getBaseType()).getName(), analyzer, api) : null;
            if (p != null) out.add(p);
        }
        return out;
    }

    /** The plan of the first supertrait of the type, as the extends clause names it. */
    static ClassPlan ofFirstSupertrait(List<TraitTypeWhere> extendsClause, TypeAnalyzer analyzer, APIName api) {
        if (extendsClause.isEmpty() || !(extendsClause.get(0).getBaseType() instanceof TraitType)) return null;
        return ofTrait(((TraitType) extendsClause.get(0).getBaseType()).getName(), analyzer, api);
    }

    /** The plan of the class beside the interface of the trait name, or null where the name is no trait's. */
    static ClassPlan ofTrait(Id name, TypeAnalyzer analyzer, APIName api) {
        Option<TypeConsIndex> index = analyzer.traits().typeCons(name);
        if (index.isNone() || !(index.unwrap() instanceof TraitIndex)) return null;
        TraitIndex ti = (TraitIndex) index.unwrap();
        TraitType self = NodeFactory.makeTraitType(NodeUtil.getSpan(name), false, name, STypesUtil.staticParamsToArgs(ti.staticParameters()));
        return new ClassPlan(self, true, STypesUtil.analyzerInside(((TraitObjectDecl) ti.ast()).getHeader(), analyzer), api,
                             NamingCzar.jvmTypeDesc(self, api, Flatten.Role.INTERFACE) + NamingCzar.springBoard);
    }
}
