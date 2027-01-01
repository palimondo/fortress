/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.codegen;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.IdentityHashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Consumer;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.OverloadSet;
import com.sun.fortress.compiler.OverloadSet.CapStructure;
import com.sun.fortress.compiler.OverloadSet.OperatorStructure;
import com.sun.fortress.compiler.OverloadSet.SelfTypeStructure;
import com.sun.fortress.compiler.OverloadSet.SizeLiteralStructure;
import com.sun.fortress.compiler.OverloadSet.TypeStructure;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.Method;
import com.sun.fortress.compiler.index.ObjectTraitIndex;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AbbreviatedType;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.BaseType;
import com.sun.fortress.nodes.BoolArg;
import com.sun.fortress.nodes.BoolBase;
import com.sun.fortress.nodes.BoolRef;
import com.sun.fortress.nodes.BottomType;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.IntArg;
import com.sun.fortress.nodes.IntBase;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.KindInt;
import com.sun.fortress.nodes.KindNat;
import com.sun.fortress.nodes.KindOp;
import com.sun.fortress.nodes.KindType;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.NodeDepthFirstVisitor_void;
import com.sun.fortress.nodes.Op;
import com.sun.fortress.nodes.OpArg;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TraitSelfType;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.TypeArg;
import com.sun.fortress.nodes.VarType;
import com.sun.fortress.nodes.WhereConstraint;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.SizeConditions;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.Condition;
import com.sun.fortress.scala_src.overloading.ExtendsCondition;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.overloading.Reading;
import com.sun.fortress.scala_src.overloading.Signature;
import com.sun.fortress.scala_src.overloading.SizeCondition;
import com.sun.fortress.scala_src.overloading.UnreadCondition;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.MultiMap;
import com.sun.fortress.useful.Pair;
import com.sun.fortress.useful.Useful;

import org.objectweb.asm.MethodVisitor;

/**
 * Whether one declaration runs with the values that a dispatch method takes, and at which static
 * arguments: what the method tests of each value, what gives each static argument, and how the
 * values go to the declaration.  It is made at compile time and writes nothing; the dispatch
 * method writes its branch from it (OverloadSet.generateCall).
 *
 * The declaration applies where some static arguments within their bounds take the values
 * (overloading.tex, section "Overloading Resolution").  A static parameter that is an argument
 * of a value's type is fixed by it.  One that is a parameter's whole type only lies above the
 * value's type, and its argument is the least of its upper bounds: those that it declares, and
 * those that the static type of the call places on it through the declaration's result type.
 * Where the static types of the call tell every static argument, the declaration is called at
 * them, and each value is tested against its parameter's type there.  A call that writes the
 * static arguments gives them itself, and the declaration applies only where it takes them.
 * The variables of a where clause are found as the static parameters are, and what the clause
 * asks beside their bounds is held against the arguments found (trait-parameters.tex, section
 * "Where Clauses").
 */
public final class Arm {

    /** What a dispatch method knows of its calls, over its own static parameters. */
    public static final class Call {
        /* The component or api that writes the dispatch method. */
        final APIName in;
        final OverloadingOracle types;
        /* The dispatch method's static parameters with their bounds. */
        final TypeAnalyzer scope;
        /* The static type of a call. */
        final Type result;

        public Call(APIName in, OverloadingOracle types, TypeAnalyzer scope, Type result) {
            this.in = in;
            this.types = types;
            this.scope = scope;
            this.result = result;
        }
    }

    /**
     * Where the dispatch method takes values whose number only a run tells, those of a varargs
     * parameter or of one value that can be a tuple: the number at which this arm reads the
     * declaration.
     * Where it is open, the arm runs at each greater number too, and each value from the last
     * one that it reads is of that one's type.  Where it is together, the declaration's one
     * parameter takes the values as one, a tuple, whatever their number.
     */
    public static final class Listed {
        public final int count;
        public final boolean open, together;

        public Listed(int count, boolean open) {
            this(count, open, false);
        }

        private Listed(int count, boolean open, boolean together) {
            this.count = count;
            this.open = open;
            this.together = together;
        }

        public static Listed together() {
            return new Listed(1, false, true);
        }
    }

    /** Null where the dispatch method has each value in a local of its own from the start. */
    public final Listed listed;

    /** What is tested of each value that the declaration takes, in its order; null at self, which needs no test. */
    public final TypeStructure[] tests;

    /** The type of the declaration's domain, a tuple type or (), where the dispatch method takes a value of it as one value; else null. */
    public final TupleType whole;

    /** Whether the dispatch method takes the elements of the declaration's one parameter, of a tuple type. */
    public final boolean elements;

    /** The number of values before those that go into the declaration's varargs array; of all of them where it has none. */
    public final int plain;

    /** The type of the elements of the declaration's varargs array, null where it has none. */
    public final Type varargs;

    /** The static arguments, in the declaration's order, where the static types of the call tell them all; else null. */
    public final List<StaticArg> instance;

    /** The static parameters, and after them the variables of the where clause, where the static types do not tell every argument; else empty. */
    public final List<Unknown> unknowns = new ArrayList<Unknown>();

    /** What the dispatch method finds of their arguments in the values, in order. */
    public final List<Step> steps = new ArrayList<Step>();

    /** Those that no value fixes, in the order in which their arguments are chosen after that. */
    public final List<Unknown> chosen = new ArrayList<Unknown>();

    /** What is left of the condition once the bounds are taken out and what the static types tell of it: each has to hold. */
    public final List<Condition> conditions = new ArrayList<Condition>();

    /** Whether the declaration applies to no call, since the static types break its condition or a bound. */
    public final boolean never;

    /**
     * A static parameter that has no bound to be its argument, as a size, and whose argument
     * neither a value nor the call tells; null where there is none.  A call that gets to the
     * declaration fails, and no other declaration answers it.
     */
    public final StaticParam missing;

    /**
     * A static parameter of the declaration, and what gives its argument.  A place is the local
     * that holds a type, or a size, that a test found in a value.
     */
    public static final class Unknown {
        public final StaticParam parameter;
        /** The local that takes the argument. */
        public final int local;
        /** The places that the argument equals, lies above, and lies below. */
        public final List<Integer> exact = new ArrayList<Integer>(), below = new ArrayList<Integer>(), above = new ArrayList<Integer>();
        /** The parameters that this one bounds and that a value fixes: its argument lies above each one's. */
        public final List<Unknown> bounded = new ArrayList<Unknown>();
        /** Its own bounds that name no static parameter of the declaration. */
        public final List<Type> bounds = new ArrayList<Type>();
        /** Its own bounds that name one. */
        public final List<Type> openBounds = new ArrayList<Type>();
        /** The argument that the call writes, else null, and the place that takes it, which fixes it. */
        public StaticArg written;
        public int writtenAt;
        /** The argument, where no value fixes it and the call tells it; else null. */
        public StaticArg given;
        /** Where that is null too: its upper bounds that name no static parameter of the declaration, without those that lie above another. */
        public final List<Type> upper = new ArrayList<Type>();
        /** And those that name one, whose argument is chosen before. */
        public final List<Type> openUpper = new ArrayList<Type>();
        /**
         * Where the types of further values have a say in it (Listed.open): the local of the
         * greatest type below all that lie above the argument, and that of the join of those
         * below it, each null at first; else 0.
         */
        public int leastOfAll, joinOfAll;

        private boolean matched;

        private Unknown(StaticParam parameter, int local) {
            this.parameter = parameter;
            this.local = local;
        }

        /** Whether a value fixes the argument. */
        public boolean isFixed() {
            return !exact.isEmpty();
        }

        /** The places of the types that the argument lies above, those of the parameters that this one bounds among them. */
        public List<Integer> lowers() {
            List<Integer> all = new ArrayList<Integer>(below);
            for (Unknown b : bounded) all.add(b.local);
            return all;
        }

        private String name() {
            return parameter.getName().getText();
        }
    }

    /**
     * Either the argument of a parameter that a value fixes is held against all that is known of
     * it, and kept; or each type that lies below the argument of one that no value has fixed is
     * held against its bounds, which can fix that and other parameters.
     */
    public static final class Step {
        public final Unknown of;
        public final boolean fixed;
        /** What the bounds that name static parameters, and are none alone, ask of it. */
        public final List<Match> matches = new ArrayList<Match>();

        private Step(Unknown of, boolean fixed) {
            this.of = of;
            this.fixed = fixed;
        }
    }

    /** What a bound that names static parameters asks of the type at a place. */
    public static final class Match {
        public final int place;
        public final TypeStructure bound;
        /** The parameters whose arguments were found before, each with the place at which this match finds one again. */
        public final List<Pair<Unknown, Integer>> again = new ArrayList<Pair<Unknown, Integer>>();

        private Match(int place, TypeStructure bound) {
            this.place = place;
            this.bound = bound;
        }
    }

    /**
     * Where the type t names static parameters of the declaration in the parameter type of an
     * arrow: the type at the place lies above t at their arguments.
     */
    public static final class Cap {
        public final int place;
        public final Type type;

        private Cap(int place, Type type) {
            this.place = place;
            this.type = type;
        }
    }

    public final List<Cap> caps = new ArrayList<Cap>();

    /**
     * The ways of the arm after this one for the same values, null where this is the last.  The
     * type of an arrow's parameter lies above the one that the declaration asks there.  So where
     * the latter names static parameters, a value fixes them if its own type is an instance of
     * that type or of one that it extends, and otherwise not, and an arm is made for each.
     */
    public final List<Integer> nextWays;

    /** Names the type of self in the closure of a generic method, at its declaring type's static parameters. */
    public interface SelfTypes {
        TraitType selfType(Method closure);
    }

    /* The component or api that writes the dispatch method. */
    private final APIName in;
    private final SelfTypes selfTypes;
    private final TypeAnalyzer scope;
    private final Told told;
    private int firstArgument;
    private StaticParam untold;

    /**
     * What the declaration f, which takes what signature says, asks of a call.  statics are f's
     * static parameters with their bounds, null where it has none.  taken are the static types
     * of the values that the dispatch method takes, in the order in which f does, null where
     * none is known.  at are the static arguments where f is the declaration that the call
     * names, else null.  self is the place of self among f's parameters where the dispatch
     * method takes it as its receiver.  called gives a parameter the argument that the call has
     * at its place, or null, which leaves it to its bounds, and written says that the call
     * writes it.  listed is null, or says for how many values this arm is.  free is the first
     * local that the arm can use; one that is listed takes its values to the first ones there.
     * ways are none for the first arm, and then each one's nextWays.
     */
    public Arm(Call call, Functional f, Signature signature, List<StaticParam> statics, List<Type> taken, List<StaticArg> at,
               int self, SelfTypes selfTypes, F<StaticParam, StaticArg> called, boolean written, Listed listed, int free, List<Integer> ways) {
        this.in = call.in;
        this.scope = call.scope;
        this.selfTypes = selfTypes;
        this.listed = listed;
        List<Reading> readings = signature.readingsOf(taken.size());
        Reading reading = readings.isEmpty() || readings.get(0).whole() ? null : readings.get(0);
        List<Type> own = signature.parameterTypes();
        /* A closure takes self beside the parameter of a tuple type. */
        boolean besideSelf = reading == null && taken.size() != 1 && own.size() == 2 && own.get(1) instanceof TupleType
            && ((TupleType) own.get(1)).getElements().size() == taken.size() - 1;
        List<Type> asked = besideSelf ? Useful.concat(own.subList(0, 1), ((TupleType) own.get(1)).getElements())
            : reading == null ? Useful.list(signature.domain()) : reading.typeList();
        if (reading == null && !besideSelf && taken.size() != 1)
            throw new CompilerError(f.getSpan(), "An arm for " + taken.size() + " values of a declaration that takes other numbers of values");
        elements = besideSelf || reading != null && reading.elements();
        plain = reading == null ? taken.size() : reading.varargsFrom();

        int declared = statics == null ? 0 : statics.size();
        List<StaticParam> variables = new ArrayList<StaticParam>();
        if (at == null)
            for (StaticParam sp : signature.staticParameters())
                if (signature.isWhereVariable(sp)) variables.add(sp);
        if (!variables.isEmpty()) statics = statics == null ? variables : Useful.concat(statics, variables);
        told = statics == null || at != null ? null : new Told(call, f, statics, asked, taken, called, written, ways);
        nextWays = told == null ? null : told.nextWays();
        List<StaticArg> args = told == null ? at : told.all();
        instance = args == null || declared == 0 ? null : args.subList(0, declared);
        if (args != null && statics != null) {
            StaticTypeReplacer there = new StaticTypeReplacer(statics, args);
            List<Type> instances = new ArrayList<Type>();
            for (Type t : asked) instances.add(there.replaceIn(t));
            asked = instances;
            signature = signature.at(statics, args);
            statics = null;
        }
        whole = reading == null && !besideSelf ? (TupleType) asked.get(0) : null;
        varargs = signature.varargsType().unwrap(null);

        MultiMap<String, TypeStructure> places = new MultiMap<String, TypeStructure>();
        tests = new TypeStructure[asked.size()];
        int next = listed == null ? free : free + tests.length;
        for (int j = 0; j < tests.length; j++) {
            if (j == self) continue;
            tests[j] = makeTypeStructure(asked.get(j), places, 1, next, statics, f);
            next = tests[j].successorIndex;
        }
        if (statics != null) infer(statics, places, next);
        boolean broken = told != null && told.breaksABound;
        if (at == null) // else the checker has found that the condition holds
            for (Condition c : signature.conditions()) broken |= isBroken(c);
        for (Cap cap : caps)
            broken |= untold != null && names(cap.type, Collections.singleton(untold.getName().getText()));
        never = broken;
        missing = untold;
        if (missing != null)
            for (Unknown u : unknowns)
                if (!u.isFixed())
                    for (Iterator<Condition> c = conditions.iterator(); c.hasNext();)
                        if (names(c.next(), Collections.singleton(u.name()))) c.remove();
    }

    /*
     * Whether the static types tell that c does not hold.  Where they tell neither that nor that
     * it holds, it goes to conditions.
     */
    private boolean isBroken(Condition c) {
        if (c instanceof UnreadCondition)
            throw new CompilerError(((UnreadCondition) c).node(), "Can't compile a declaration with this where clause among others of its name yet.");
        if (c instanceof ExtendsCondition) {
            Type tested = ((ExtendsCondition) c).tested(), bound = ((ExtendsCondition) c).bound();
            if (!names(tested) && !names(bound)) {
                if (scope.lteq(tested, bound)) return false;
                if (!namesParameter(tested) && !namesParameter(bound)) return true;
            }
        } else {
            WhereConstraint asked = ((SizeCondition) c).constraint();
            if (SizeConditions.unmet(asked, Collections.<String, java.math.BigInteger>emptyMap())) return true;
            if (SizeConditions.decide(asked, Collections.<String, java.math.BigInteger>emptyMap()) != null) return false;
        }
        conditions.add(c);
        return false;
    }

    /** Whether the dispatch method finds static arguments in the values. */
    public boolean isInferred() {
        return !unknowns.isEmpty();
    }

    /** The local that takes the argument of the declaration's static parameter at the place i. */
    public int argument(int i) {
        return firstArgument + i;
    }

    /*
     * What gives each of statics, a parameter after those whose bounds name it: the places where
     * the tests find it, and what its bounds find in the types there.  local is the first free
     * local.
     */
    private void infer(List<StaticParam> statics, MultiMap<String, TypeStructure> places, int local) {
        List<Unknown> all = new ArrayList<Unknown>();
        Set<String> names = names(statics);
        firstArgument = local;
        for (StaticParam sp : statics) all.add(new Unknown(sp, local++));
        for (Unknown u : all) {
            // a size has no bound its descriptor could meet, so its extends clause is skipped
            if (u.parameter.getKind() instanceof KindNat || u.parameter.getKind() instanceof KindInt) continue;
            for (BaseType b : u.parameter.getExtendsClause())
                if (names(b, names)) u.openBounds.add(b);
                else if (!(b instanceof AnyType)) u.bounds.add(b);
        }
        Collections.reverse(all);
        for (Unknown u : all) boundsLast(u, all);
        for (Unknown u : all) {
            u.written = u.parameter.getKind() instanceof KindOp ? null : told.written(u.parameter);
            if (u.written != null) u.exact.add(u.writtenAt = local++);
            Set<TypeStructure> found = places.get(u.name());
            if (found != null) for (TypeStructure t : found) add(u, t);
            if (u.name().equals(Naming.UP_INDEX)) {
                // no static parameter of the declaration's: the closure of a method takes self at the receiver's own type
                u.exact.addAll(u.below);
                u.below.clear();
            }
            /* The places in the parameters' order, by their locals: found is a set
             * that iterates in the order of the TypeStructures' identity hashes, so that
             * two compiles chose another first place and compared the others in another
             * order (R-996). */
            Collections.sort(u.exact);
            Collections.sort(u.below);
            Collections.sort(u.above);
        }
        List<Unknown> left = new ArrayList<Unknown>(unknowns);
        while (!left.isEmpty()) {
            Unknown u = left.get(0);
            for (int i = left.size() - 1; i >= 0; i--)
                if (left.get(i).isFixed() || !left.get(i).lowers().isEmpty()) u = left.get(i);
            left.remove(u);
            boolean fixed = u.isFixed();
            local = step(u, fixed, statics, left, local);
            u.matched = true;
            /* A bound at the parameter itself, as T extends Eq[\T\], fixes it by a type below it. */
            if (!fixed && u.isFixed()) local = step(u, true, statics, left, local);
            for (Type b : u.openBounds)
                if (b instanceof VarType) {
                    Unknown bound = named(((VarType) b).getName().getText());
                    if (u.isFixed()) bound.bounded.add(u); else bound.below.addAll(u.below);
                }
        }
        for (Unknown u : unknowns) {
            if (u.isFixed()) continue;
            u.given = told.argument(u.parameter);
            if (u.given == null && !(u.parameter.getKind() instanceof KindType)) {
                if (untold == null) untold = u.parameter;
                continue;
            }
            chosen.add(0, u);
            u.upper.addAll(told.upper(u.parameter, false));
            for (Type b : u.openBounds)
                if (told.there(b, u.parameter, null) == null && !names(b, Collections.singleton(u.name()))) u.openUpper.add(b);
            if (u.upper.get(0) instanceof AnyType && !(u.openUpper.isEmpty() && u.above.isEmpty())) u.upper.clear();
            if (listed != null && listed.open && u.given == null &&
                (!u.above.isEmpty() || u.upper.size() + u.openUpper.size() > 1 && !u.lowers().isEmpty())) {
                u.leastOfAll = local++;
                u.joinOfAll = local++;
            }
        }
    }

    /* Puts u among the unknowns, after those of all whose bounds name it. */
    private void boundsLast(Unknown u, List<Unknown> all) {
        if (u.matched || unknowns.contains(u)) return;
        u.matched = true; // while those before it are put there
        Set<String> name = Collections.singleton(u.name());
        for (Unknown v : all)
            for (Type b : v.openBounds)
                if (names(b, name)) boundsLast(v, all);
        u.matched = false;
        unknowns.add(u);
    }

    private Unknown named(String name) {
        for (Unknown u : unknowns)
            if (u.name().equals(name)) return u;
        throw new CompilerError("No static parameter of this arm: " + name);
    }

    private static void add(Unknown u, TypeStructure t) {
        (t.variance == TypeStructure.INVARIANT ? u.exact : t.variance == TypeStructure.COVARIANT ? u.below : u.above).add(t.localIndex);
    }

    /* The step of u, its argument fixed or not; local is the first free local, and the answer the first after it. */
    private int step(Unknown u, boolean fixed, List<StaticParam> statics, List<Unknown> left, int local) {
        Step step = new Step(u, fixed);
        steps.add(step);
        for (int place : fixed ? u.exact.subList(0, 1) : u.lowers())
            for (Type b : u.openBounds) {
                if (b instanceof VarType) continue;
                MultiMap<String, TypeStructure> found = new MultiMap<String, TypeStructure>();
                Match m = new Match(place, makeTypeStructure(b, found, TypeStructure.COVARIANT, local, statics, null));
                local = m.bound.successorIndex;
                step.matches.add(m);
                for (StaticParam sp : statics) {
                    Set<TypeStructure> at = found.get(sp.getName().getText());
                    if (at == null) continue;
                    List<TypeStructure> inOrder = new ArrayList<TypeStructure>(at);
                    Collections.sort(inOrder, IN_ORDER);
                    Unknown v = named(sp.getName().getText());
                    for (TypeStructure t : inOrder)
                        if (fixed && v == u || v.matched && v.isFixed()) {
                            m.again.add(new Pair<Unknown, Integer>(v, t.localIndex));
                        } else {
                            add(v, t);
                            if (v.matched) left.add(v); // fixed only now, after its step
                        }
                }
            }
        return local;
    }

    private static final Comparator<TypeStructure> IN_ORDER = new Comparator<TypeStructure>() {
        public int compare(TypeStructure a, TypeStructure b) {
            return a.localIndex - b.localIndex;
        }
    };

    private static Set<String> names(List<StaticParam> statics) {
        Set<String> names = new HashSet<String>();
        for (StaticParam sp : statics) names.add(sp.getName().getText());
        return names;
    }

    /** Whether t, a type or a condition, names a static parameter whose name is one of names. */
    public static boolean names(Node t, final Set<String> names) {
        final boolean[] found = { false };
        t.accept(new NodeDepthFirstVisitor_void() {
            private void see(IdOrOp name) {
                if (names.contains(name.getText())) found[0] = true;
            }
            @Override public void forVarType(VarType v) { see(v.getName()); }
            @Override public void forIntRef(IntRef r) { see(r.getName()); }
            @Override public void forBoolRef(BoolRef r) { see(r.getName()); }
            @Override public void forOpArg(OpArg a) { see(a.getId()); }
        });
        return found[0];
    }

    private static boolean names(Condition c, Set<String> names) {
        return c instanceof SizeCondition ? names(((SizeCondition) c).constraint(), names)
            : names(((ExtendsCondition) c).tested(), names) || names(((ExtendsCondition) c).bound(), names);
    }

    /* Whether the type t names a static parameter, of the declaration's or of the dispatch method's, or an operator, which can be one. */
    private static boolean namesParameter(Type t) {
        final boolean[] found = { false };
        t.accept(new NodeDepthFirstVisitor_void() {
            @Override public void forVarType(VarType v) { found[0] = true; }
            @Override public void forIntRef(IntRef r) { found[0] = true; }
            @Override public void forBoolRef(BoolRef r) { found[0] = true; }
            @Override public void forOpArg(OpArg a) { found[0] = true; }
        });
        return found[0];
    }

    /** The name that the static argument a is alone, of a type variable, a size, a boolean or an operator; else null. */
    public static IdOrOp nameOf(StaticArg a) {
        if (a instanceof OpArg) return ((OpArg) a).getId();
        if (a instanceof IntArg && ((IntArg) a).getIntVal() instanceof IntRef)
            return ((IntRef) ((IntArg) a).getIntVal()).getName();
        if (a instanceof BoolArg && ((BoolArg) a).getBoolArg() instanceof BoolRef)
            return ((BoolRef) ((BoolArg) a).getBoolArg()).getName();
        if (a instanceof TypeArg && ((TypeArg) a).getTypeArg() instanceof VarType)
            return ((VarType) ((TypeArg) a).getTypeArg()).getName();
        return null;
    }

    /** Whether the type t names a static parameter whose argument the dispatch method finds. */
    public boolean names(Type t) {
        for (Unknown u : unknowns)
            if (names(t, Collections.singleton(u.name()))) return true;
        return false;
    }

    /** The local that holds the argument of the static parameter of the name, and whether there is one. */
    public int local(IdOrOp name) {
        return named(name.getText()).local;
    }

    public boolean isOwn(IdOrOp name) {
        for (Unknown u : unknowns)
            if (u.name().equals(name.getText())) return true;
        return false;
    }

    /*
     * What the static types of a call tell of the static arguments of the declaration f that a
     * dispatch method runs, each over the dispatch method's static parameters.
     */
    private static final class Told {
        private final Call call;
        private final List<StaticParam> statics;
        private final F<StaticParam, StaticArg> called;
        private final boolean written;
        /* By a static parameter's name: the argument that the values' static types fix and that
           the call's fixes, and the upper bounds that the call's places on it. */
        private final Map<String, StaticArg> byValues = new HashMap<String, StaticArg>(), byResult = new HashMap<String, StaticArg>();
        private final Map<String, List<Type>> aboveByResult = new HashMap<String, List<Type>>();
        /* The static parameters that a value's type fixes, and those that it fixes or places below a type. */
        private final Set<String> fixed = new HashSet<String>();
        private final Set<String> inValues = new HashSet<String>();
        /* For the parameter type of an arrow that names some, by its node: the type of which the
           value's is an instance there, that one or one that it extends; null where the value's
           type tells no argument. */
        private final Map<Type, Type> patterns = new IdentityHashMap<Type, Type>();
        /* At each choice of a pattern: the one taken, and the number of them. */
        private final List<Integer> ways = new ArrayList<Integer>(), waysThere = new ArrayList<Integer>();
        private final Map<String, StaticArg> arguments = new HashMap<String, StaticArg>();

        Told(Call call, Functional f, List<StaticParam> statics, List<Type> asked, List<Type> taken, F<StaticParam, StaticArg> called, boolean written, List<Integer> ways) {
            this.call = call;
            this.statics = statics;
            this.called = called;
            this.written = written;
            Set<String> names = names(statics);
            List<Type> below = new ArrayList<Type>();
            for (int i = 0; i < taken.size(); i++) {
                Type t = declared(asked.get(i));
                see(t, TypeStructure.COVARIANT, names, below);
                if (taken.get(i) != null) match(t, declared(taken.get(i)), byValues, null);
            }
            if (names.contains(Naming.UP_INDEX)) {
                /* The closure of a method finds the arguments of its type in self. */
                inValues.add(Naming.UP_INDEX);
                for (StaticParam sp : ((Method) f).traitStaticParameters())
                    if (!(sp.getKind() instanceof KindOp)) inValues.add(sp.getName().getText());
                fixed.addAll(inValues);
            }
            fixed.addAll(byValues.keySet());
            for (StaticParam sp : statics) if (written(sp) != null) fixed.add(sp.getName().getText());
            for (Type t : below) {
                List<Type> patternsOf = new ArrayList<Type>();
                if (!fixed.containsAll(named(t, names))) {
                    patternsOf.add(t);
                    for (TraitType s : call.scope.ancestorsInOrder((TraitType) t))
                        if (!named(s, names).isEmpty() && !namesOperator(s)) patternsOf.add(s);
                }
                patternsOf.add(null);
                int way = this.ways.size() < ways.size() ? ways.get(this.ways.size()) : 0;
                this.ways.add(way);
                waysThere.add(patternsOf.size());
                Type pattern = patternsOf.get(way);
                patterns.put(t, pattern);
                if (pattern != null) {
                    fixed.addAll(named(pattern, names));
                    inValues.addAll(named(pattern, names));
                }
            }
            match(declared(call.types.getRangeType(f)), declared(call.result), byResult, aboveByResult);
            for (StaticParam sp : statics) argument(sp);
        }

        private static Set<String> named(Type t, Set<String> names) {
            Set<String> named = new HashSet<String>();
            for (String name : names)
                if (names(t, Collections.singleton(name))) named.add(name);
            return named;
        }

        private static boolean namesOperator(TraitType t) {
            for (StaticArg a : t.getArgs()) if (a instanceof OpArg) return true;
            return false;
        }

        List<Integer> nextWays() {
            for (int i = ways.size() - 1; i >= 0; i--)
                if (ways.get(i) + 1 < waysThere.get(i))
                    return Useful.concat(ways.subList(0, i), Useful.list(ways.get(i) + 1));
            return null;
        }

        private static Type declared(Type t) {
            return t instanceof TraitSelfType ? ((TraitSelfType) t).getNamed() : t;
        }

        /* Which static parameters the type t names, and how a value of it gives them.  To below come the
           types that name some and lie below a type of the value. */
        private void see(Type t, int variance, Set<String> names, List<Type> below) {
            if (t instanceof VarType) {
                String name = ((VarType) t).getName().getText();
                if (names.contains(name) && variance != TypeStructure.COVARIANT) inValues.add(name);
                if (names.contains(name) && variance == TypeStructure.INVARIANT) fixed.add(name);
            } else if (variance == TypeStructure.CONTRAVARIANT && t instanceof TraitType) {
                if (names(t, names)) below.add(t);
            } else if (t instanceof TupleType) {
                for (Type e : ((TupleType) t).getElements()) see(e, variance, names, below);
            } else if (t instanceof ArrowType) {
                see(((ArrowType) t).getDomain(), -variance, names, below);
                see(((ArrowType) t).getRange(), variance, names, below);
            } else {
                fixed.addAll(named(t, names));
                inValues.addAll(named(t, names));
            }
        }

        /** The type of which a value's is an instance at the place of t, t itself but in an arrow's parameter type; null where it only lies above t. */
        Type pattern(Type t) {
            return patterns.containsKey(t) ? patterns.get(t) : t;
        }

        /** Whether an instance of t at a place where a value's type lies above t can be of a type below t. */
        boolean hasSubtypes(TraitType t) {
            return patterns.containsKey(t) && !namesOperator(t) && !(call.scope.typeCons(t.getName()) instanceof ObjectTraitIndex);
        }

        /* The static parameter that the type t is, else null. */
        private StaticParam parameter(Type t) {
            return t instanceof VarType ? parameter(((VarType) t).getName().getText()) : null;
        }

        private StaticParam parameter(String name) {
            for (StaticParam sp : statics)
                if (sp.getName().getText().equals(name)) return sp;
            return null;
        }

        /*
         * What is known where the type mine of the declaration, at its static arguments, and the
         * type theirs of the call have a value in common; or, where above is not null, where mine
         * lies below theirs.  No value has two instances of one trait among its types, so the
         * arguments of mine there and of theirs are equal.
         */
        private void match(Type mine, Type theirs, Map<String, StaticArg> equal, Map<String, List<Type>> above) {
            StaticParam sp = parameter(mine);
            if (sp != null) {
                if (above == null || theirs instanceof AnyType) return;
                String name = sp.getName().getText();
                if (!above.containsKey(name)) above.put(name, new ArrayList<Type>());
                above.get(name).add(theirs);
            } else if (mine instanceof TraitType && theirs instanceof TraitType) {
                TraitType there = call.scope.instanceAbove((TraitType) mine, ((TraitType) theirs).getName());
                if (there != null) equal(there.getArgs(), ((TraitType) theirs).getArgs(), equal);
            } else if (mine instanceof TupleType && theirs instanceof TupleType) {
                List<Type> m = ((TupleType) mine).getElements(), t = ((TupleType) theirs).getElements();
                if (m.size() == t.size() && ((TupleType) mine).getVarargs().isNone() && ((TupleType) theirs).getVarargs().isNone())
                    for (int i = 0; i < m.size(); i++) match(m.get(i), t.get(i), equal, above);
            } else if (mine instanceof ArrowType && theirs instanceof ArrowType) {
                match(((ArrowType) mine).getRange(), ((ArrowType) theirs).getRange(), equal, above);
            }
        }

        private void equal(List<StaticArg> mine, List<StaticArg> theirs, Map<String, StaticArg> equal) {
            if (mine.size() != theirs.size()) return;
            for (int i = 0; i < mine.size(); i++) {
                StaticArg m = mine.get(i), t = theirs.get(i);
                IdOrOp name = nameOf(m);
                if (name != null && parameter(name.getText()) != null) {
                    if (!equal.containsKey(name.getText())) equal.put(name.getText(), t);
                } else if (m instanceof TypeArg && t instanceof TypeArg) {
                    equal(((TypeArg) m).getTypeArg(), ((TypeArg) t).getTypeArg(), equal);
                }
            }
        }

        private void equal(Type mine, Type theirs, Map<String, StaticArg> equal) {
            if (mine instanceof TraitType && theirs instanceof TraitType) {
                if (((TraitType) mine).getName().equals(((TraitType) theirs).getName()))
                    equal(((TraitType) mine).getArgs(), ((TraitType) theirs).getArgs(), equal);
            } else if (mine instanceof TupleType && theirs instanceof TupleType) {
                List<Type> m = ((TupleType) mine).getElements(), t = ((TupleType) theirs).getElements();
                if (m.size() == t.size())
                    for (int i = 0; i < m.size(); i++) equalArg(m.get(i), t.get(i), equal);
            } else if (mine instanceof ArrowType && theirs instanceof ArrowType) {
                equalArg(((ArrowType) mine).getDomain(), ((ArrowType) theirs).getDomain(), equal);
                equalArg(((ArrowType) mine).getRange(), ((ArrowType) theirs).getRange(), equal);
            }
        }

        private void equalArg(Type mine, Type theirs, Map<String, StaticArg> equal) {
            equal(Useful.<StaticArg>list(NodeFactory.makeTypeArg(mine)), Useful.<StaticArg>list(NodeFactory.makeTypeArg(theirs)), equal);
        }

        /** Every argument, in the parameters' order; null where one is not known, or where it is not known to meet its bounds. */
        List<StaticArg> all() {
            List<StaticArg> all = new ArrayList<StaticArg>();
            boolean known = true;
            for (StaticParam sp : statics) {
                StaticArg a = argument(sp);
                known &= a != null && withinBounds(sp, a);
                all.add(a);
            }
            return known ? all : null;
        }

        /** Whether an argument that the values' static types fix does not meet a bound; known after all(). */
        boolean breaksABound;

        /** The argument that the call writes for sp; null where it writes none. */
        StaticArg written(StaticParam sp) {
            return written ? called.apply(sp) : null;
        }

        /** The argument of sp where the static types tell it; null where a value does, or where it is chosen at run time. */
        StaticArg argument(StaticParam sp) {
            if (written(sp) != null) return written(sp);
            String name = sp.getName().getText();
            if (arguments.containsKey(name)) return arguments.get(name);
            arguments.put(name, null); // a bound that comes back to sp leaves its argument to the values
            StaticArg a = byValues.get(name);
            if (a == null && !inValues.contains(name)) {
                a = byResult.get(name);
                if (a == null) a = called.apply(sp);
                if (a == null && sp.getKind() instanceof KindType) {
                    List<Type> least = upper(sp, true);
                    if (least != null && least.size() == 1) a = NodeFactory.makeTypeArg(least.get(0));
                }
            }
            arguments.put(name, a);
            return a;
        }

        private boolean withinBounds(StaticParam sp, StaticArg a) {
            for (BaseType b : sp.getExtendsClause()) {
                Type bound = there(b, sp, a);
                if (bound == null || !(a instanceof TypeArg)) return false;
                Type t = ((TypeArg) a).getTypeArg();
                if (call.scope.lteq(t, bound)) continue;
                breaksABound |= a == byValues.get(sp.getName().getText()) && !namesParameter(t) && !namesParameter(bound);
                return false;
            }
            return true;
        }

        /* The bound b of sp at the arguments known, a for sp; null where it names another that is not. */
        private Type there(Type b, StaticParam sp, StaticArg a) {
            List<StaticParam> named = new ArrayList<StaticParam>();
            List<StaticArg> args = new ArrayList<StaticArg>();
            for (StaticParam p : statics)
                if (names(b, Collections.singleton(p.getName().getText()))) {
                    StaticArg known = p == sp ? a : argument(p);
                    if (known == null) return null;
                    named.add(p);
                    args.add(known);
                }
            return named.isEmpty() ? b : new StaticTypeReplacer(named, args).replaceIn(b);
        }

        /**
         * The upper bounds of sp, without those that lie above another, Any where there is none.
         * Those that name a static parameter whose argument is not known are left out; where every is
         * true, null in their place.
         */
        List<Type> upper(StaticParam sp, boolean every) {
            List<Type> all = new ArrayList<Type>();
            String name = sp.getName().getText();
            if (aboveByResult.containsKey(name)) all.addAll(aboveByResult.get(name));
            for (BaseType b : sp.getExtendsClause()) {
                Type bound = there(b, sp, null);
                if (bound != null) all.add(bound);
                else if (every) return null;
            }
            List<Type> least = new ArrayList<Type>();
            for (int i = 0; i < all.size(); i++) {
                boolean above = all.get(i) instanceof AnyType;
                for (int j = 0; j < all.size() && !above; j++)
                    above = i != j && call.scope.lteq(all.get(j), all.get(i)) && (j < i || !call.scope.lteq(all.get(i), all.get(j)));
                if (!above) least.add(all.get(i));
            }
            if (least.isEmpty()) least.add(NodeFactory.makeAnyType(NodeUtil.getSpan(sp)));
            return least;
        }
    }

    /**
     * Returns a type decision structure for the given input type.
     * 
     * @param t the type to build the structure for.
     * @param spmap map recording occurrences of static parameter names. 
     *         Can be null for return types; these are not looked up at run time
     * @param variance context -- how must the type match?
     * @param storeAtIndex after the type test returns, store the result here.
     * @param staticParams the static parameters for this arm of the dispatch.
     * @return
     */
    private TypeStructure makeTypeStructure(Type t, MultiMap<String, TypeStructure> spmap,
            int variance, int storeAtIndex,
            List<StaticParam> staticParams,
            Functional eff) {
        String fullname = NamingCzar.jvmTypeDesc(t, in, Flatten.Role.CAST_TARGET);
        String rttiStem = null;
        TypeStructure[] parameters = null;
        int[] variances = null;
        List<Type> type_elements = null;
        Map<Integer, String> size_literals = new HashMap<Integer, String>();
        boolean hasTypeVariables = false;
        boolean isVarType = false;
        boolean isObject = false;
        /* A trait's or an object's class holds its descriptor; for a static parameter around, the instance tells what is there. */
        Consumer<MethodVisitor> descriptor = t instanceof TraitType ? null :
            mv -> OverloadSet.emitDescriptor(mv, t, null, in, OverloadSet.operatorsAround(t, scope));
        
        if (staticParams != null && variance == TypeStructure.CONTRAVARIANT && t instanceof TraitType) {
            Type pattern = told.pattern(t);
            if (pattern != t || told.hasSubtypes((TraitType) t)) caps.add(new Cap(storeAtIndex, t));
            if (pattern == null) return new CapStructure(fullname, storeAtIndex);
            if (pattern != t) return makeTypeStructure(pattern, spmap, variance, storeAtIndex, staticParams, eff);
        }
        if (t instanceof TupleType) {
            type_elements = ((TupleType) t).getElements();
            int numStaticArgs = type_elements.size();
            variances = arrayOfInt(numStaticArgs, variance);
            rttiStem = Naming.TUPLE_RTTI_TAG + numStaticArgs;
            
        } else if (t instanceof ArrowType) {
            
            ArrowType at = ((ArrowType) t);
            Type range = at.getRange();
            Type domain = at.getDomain();
            if (false && domain instanceof TupleType) {
                type_elements = Useful.<Type,Type>list(((TupleType) domain).getElements(), range);
            } else {
                type_elements = Useful.<Type>list(domain, range);
            }
            int l = type_elements.size();
            variances = arrayOfInt(l, -variance);
            variances[l-1] = variance;
            rttiStem = Naming.ARROW_RTTI_TAG + l;
            
        } else if (t instanceof TraitSelfType) {
            return makeTypeStructure(((TraitSelfType)t).getNamed(), spmap,
                    variance, storeAtIndex, staticParams, eff);
            
        } else if (t instanceof TraitType) {
            // Would love to inquire if this is an object type
            TraitType tt = (TraitType) t;
            List<StaticArg> tt_sa = tt.getArgs();
            Id tt_id = tt.getName();
            List<String> tt_sa_oprs = new ArrayList<String>();
            List<StaticArg> tt_sa_no_oprs = new ArrayList<StaticArg>();
            boolean open_opr = false;
            for (StaticArg sta : tt_sa) {
                if (sta instanceof OpArg) {
                    open_opr |= isOneOf(staticParams, ((OpArg) sta).getId());
                    tt_sa_oprs.add(((OpArg) sta).getId().getText());
                } else {
                    tt_sa_no_oprs.add(sta);
                }
            }
            rttiStem = CodeGen.stemFromId(tt_id, NamingCzar.javaPackageClassForApi(in));
            /* The names of a type's descriptors hold its operators, so where the value tells
             * one, the test finds the type's arguments by the type's name. */
            if (open_opr) tt_sa_no_oprs = tt_sa;
            else rttiStem = Naming.oprArgAnnotatedRTTI(rttiStem, tt_sa_oprs);
            if (tt_sa.size() > 0) {
                // process args into types. Non-type args will be somewhat problematic at first.
                type_elements = new ArrayList<Type>();
                // need to figure out how to normalize array length if non-type args.
                variances = arrayOfInt(tt_sa_no_oprs.size(), 0);
                int variance_index = 0;
                for (StaticArg sta : tt_sa_no_oprs) {
                    if (sta instanceof TypeArg) {
                        TypeArg sta_ta = (TypeArg) sta;
                        type_elements.add( sta_ta.getTypeArg() );
                        // if interesting variance, change it here.
                    } else if (sta instanceof IntArg && ((IntArg) sta).getIntVal() instanceof IntRef) {
                        // a size symbol is inferred as a type variable is
                        IntRef ir = (IntRef) ((IntArg) sta).getIntVal();
                        type_elements.add(NodeFactory.makeVarType(NodeUtil.getSpan(ir), ir.getName()));
                    } else if (sta instanceof BoolArg && ((BoolArg) sta).getBoolArg() instanceof BoolRef) {
                        BoolRef br = (BoolRef) ((BoolArg) sta).getBoolArg();
                        type_elements.add(NodeFactory.makeVarType(NodeUtil.getSpan(br), br.getName()));
                    } else if (sta instanceof OpArg && isOneOf(staticParams, ((OpArg) sta).getId())) {
                        Op op = ((OpArg) sta).getId();
                        type_elements.add(NodeFactory.makeVarType(NodeUtil.getSpan(op), NodeFactory.makeId(NodeUtil.getSpan(op), op.getText())));
                    } else if (sta instanceof OpArg || sta instanceof BoolArg && ((BoolArg) sta).getBoolArg() instanceof BoolBase ||
                               sta instanceof IntArg && ((IntArg) sta).getIntVal() instanceof IntBase) {
                        size_literals.put(variance_index, sta.accept(NamingCzar.spkTagger(null)).getB());
                        type_elements.add(null);
                    } else {
                        // unhandled case.
                        throw new CompilerError("Only handling some static args of generic types");
                    }
                    variance_index++;
                }
            }

        } else if (t instanceof VarType) {
            VarType tt = (VarType) t;
            Id tt_id = tt.getName();
            rttiStem = tt_id.getText(); // DO NOT API-ANNOTATE!
            
            // If the overload arm has no static parameters, or if they
            // come from an enclosing scope (from a trait type, if this is
            // a method), then we do not care about them, they are effectively
            // type constants.
            
            if (staticParams != null) {
                for (StaticParam sp : staticParams) {
                    IdOrOp spn = sp.getName();
                    if (spn.getText().equals(rttiStem)) {
                        hasTypeVariables = true;
                        isVarType = true;
                        break;
                    }
                    
                }
            }

        } else if (t instanceof BottomType) {
            // Do nothing, see how that works....
          //   throw new CompilerError("Not handling Bottom type yet in generic overload dispatch");

        } else if (t instanceof AnyType) {
            // throw new CompilerError("Not handling Any type yet in generic overload dispatch");
            // might need to init "stem"
        } else if (t instanceof AbbreviatedType) {
            throw new CompilerError("Not handling Abbreviated type yet in generic overload dispatch");

        } else {
            throw new CompilerError("Not handling " + t.getClass() + " type yet in generic overload dispatch");
        }
        
        if (type_elements != null) {
            parameters = new TypeStructure[type_elements.size()];
            int i = 0;
            int next_index = storeAtIndex+1;
            for (Type tt : type_elements) {
                TypeStructure ts = tt == null ?
                        new SizeLiteralStructure(size_literals.get(i), next_index, variances[i]) :
                        makeTypeStructure(tt, spmap, variances[i], next_index, staticParams, null);
                
                //has type variable if it or any nested structures have type variables
                hasTypeVariables = hasTypeVariables || ts.containsTypeVariables;
                parameters[i++] = ts;
                next_index = ts.successorIndex;
            }
            
            if (t instanceof TraitType && hasOpenOperator((TraitType) t, staticParams))
                return new OperatorStructure(fullname, rttiStem, operatorPlaces((TraitType) t), parameters, storeAtIndex, next_index, variance);
            return new TypeStructure(fullname, rttiStem, parameters, storeAtIndex, next_index, variance, hasTypeVariables, isObject, descriptor);
        } else if (isVarType) {
            TypeStructure x = null;
            /* If fullname is UP_INDEX, then this is "self", and we need to examine the
             * declared method to see if it has any static parameters.  The inference
             * will trivially succeed, but we need to extract the parameters, so for now,
             * just do the inference.
             */
            if (fullname.equals(Naming.UP_INDEX)) {
                // has to be a declared method
                Method dm = (Method) eff;
                if (dm.traitStaticParameters().size() > 0) {
                    TraitType tt = selfTypes.selfType(dm);
                    x = makeTypeStructure(tt, spmap,
                                          variance, storeAtIndex,
                                          staticParams,
                                          eff);
                }
            }
            if (x == null)
                x = new TypeStructure(fullname, rttiStem, parameters,
                        storeAtIndex, storeAtIndex+1, variance, hasTypeVariables, isObject);
            else
                x = new SelfTypeStructure(fullname, rttiStem, parameters,
                        storeAtIndex, x.successorIndex, variance, hasTypeVariables, isObject, x);
            if (spmap != null)
                spmap.putItem(rttiStem, x);
            return x;
        } else { 
            return new TypeStructure(fullname, rttiStem, parameters, storeAtIndex, storeAtIndex+1, variance, hasTypeVariables, isObject, descriptor);
        }        
    }
    
    /**
     * @param size
     * @param initial
     */
    private static int[] arrayOfInt(int size, int initial) {
        int[] variances = new int[size];
        Arrays.fill(variances, initial);
        return variances;
    }

    private static boolean isOneOf(List<StaticParam> statics, IdOrOp name) {
        if (statics != null)
            for (StaticParam sp : statics)
                if (sp.getName().getText().equals(name.getText())) return true;
        return false;
    }

    private static boolean hasOpenOperator(TraitType t, List<StaticParam> statics) {
        for (StaticArg a : t.getArgs())
            if (a instanceof OpArg && isOneOf(statics, ((OpArg) a).getId())) return true;
        return false;
    }

    /* A letter for each static argument of t, o for an operator and t for another. */
    private static String operatorPlaces(TraitType t) {
        StringBuilder b = new StringBuilder();
        for (StaticArg a : t.getArgs()) b.append(a instanceof OpArg ? 'o' : 't');
        return b.toString();
    }
}
