/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.values;

import com.sun.fortress.compiler.WellKnownNames;
import com.sun.fortress.exceptions.FortressException;
import static com.sun.fortress.exceptions.InterpreterBug.bug;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.interpreter.env.BetterEnv;
import com.sun.fortress.interpreter.evaluator.BuildEnvironments;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.EvalType;
import com.sun.fortress.interpreter.evaluator.EvalVarsEnvironment;
import com.sun.fortress.interpreter.evaluator.types.*;
import com.sun.fortress.interpreter.glue.NativeApp;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.*;
import edu.rice.cs.plt.tuple.Option;

import java.util.*;

public class Constructor extends NonPrimitive {

    // TODO need to be more organized about all the names
    // that get rewritten.
    //   public HashSet<String> parameterNames = new HashSet<String>();

    private HasAt at;
    protected FTypeObject selfType;

    @Override
    public HasAt getAt() {
        return at;
    }

    @Override
    String ownTypeParameterAt(int i) {
        return at instanceof ObjectConstructor && params.isSome() ?
               ownTypeParameterAt(params.unwrap(), ((ObjectConstructor) at).getHeader().getStaticParams(), i) :
               null;
    }

    public String stringName() {
        return "Constructor for " + selfType;
    }

    public boolean seqv(FValue v) {
        return false;
    }

    boolean finished = false;

    IdOrOpOrAnonymousName cfn;
    List<Decl> defs;
    Option<List<Param>> params;

    MultiMap<FTraitOrObject, SingleFcn> traitsToMethodSets = new MultiMap<FTraitOrObject, SingleFcn>();

    MultiMap<String, MethodClosure> namesToSignatureSets = new MultiMap<String, MethodClosure>();

    MultiMap<FTraitOrObject, String> traitsToNamesReferenced = new MultiMap<FTraitOrObject, String>();

    // sets of strings (can't be explicit due to erasure)
    Set<?>[] traitNameReferenceArray;

    FTraitOrObject[] traitArray;
    MethodClosure[] methodsArray;
    MethodClosure[] closuresArray;
    int[] traitIndexForMethod; // 0 = object
    int[] overloadMembership;  // 0 = no overload
    int overloadCount = 0; // first overload is indexed at 1.

    Environment methodsEnv;

    public Constructor(Environment env, FTypeObject selfType, ObjectConstructor def) {
        this(env,
             selfType,
             (HasAt) def,
             NodeFactory.makeConstructorFnName(def),
             NodeUtil.getDecls(def),
             NodeUtil.getParams(def));
        //       addParamsToCollection(def, parameterNames);
    }

    public Constructor(Environment env, FTypeObject selfType, ObjectConstructor def, Option<List<Param>> params) {
        this(env, selfType, (HasAt) def, NodeFactory.makeConstructorFnName(def), NodeUtil.getDecls(def), params);
        //       addParamsToCollection(def, parameterNames);
    }


    /**
     * @param def
     */
    //    static public void addParamsToCollection(
    //          HasParams def, Collection<String> parameterNames) {
    //        addParamsToCollection(def.getParams(), parameterNames);
    //
    //    }
    //    static public void addParamsToCollection(
    //          Option<List<Param>> opt_params, Collection<String> parameterNames) {
    //        if (opt_params.isSome()) {
    //            addParamsToCollection(opt_params.unwrap(), parameterNames);
    //        }
    //    }
    //    static public void addParamsToCollection(
    //          List<Param> params, Collection<String> parameterNames) {
    //        for (Param p : params) {
    //                if (!NodeUtil.isTransient(p))
    //                    parameterNames.add(p.getName().getId().getText());
    //       }
    //    }
    //    static public void removeParamsFromCollection(
    //          ObjectDecl def, Collection<String> parameterNames) {
    //        removeParamsFromCollection(def.getParams(), parameterNames);
    //
    //    }
    //    static public void removeParamsFromCollection(
    //          Option<List<Param>> opt_params, Collection<String> parameterNames) {
    //        if (opt_params.isSome()) {
    //            removeParamsFromCollection(opt_params.unwrap(), parameterNames);
    //        }
    //    }
    //    static public void removeParamsFromCollection(
    //          List<Param> params,Collection<String> parameterNames) {
    //        for (Param p : params) {
    //            if (!NodeUtil.isTransient(p))
    //                parameterNames.remove(p.getName().getId().getText());
    //   }
    //}

    // TODO need to copy the field names
    public Constructor(Environment env,
                       FTypeObject selfType,
                       HasAt def,
                       IdOrOpOrAnonymousName name,
                       List<Decl> defs,
                       Option<List<Param>> params) {
        super(env); // TODO verify that this is the proper env.
        this.selfType = selfType;
        this.at = def;
        this.cfn = name;
        this.defs = defs;
        this.params = params;
    }

    /**
     * Figure out the methods inherited from the super-traits.
     */
    public void finishInitializing() {
        // Next build a bogus environment to help us figure out
        // overloading, shadowing, etc.  First puts win.
        if (params.isSome()) {
            List<Parameter> fparams = EvalType.paramsToParameters(getWithin(), params.unwrap());
            setParams(fparams);
        } else {
            setParams(Collections.<Parameter>emptyList());
        }

        Environment bte = selfType.getMethodExecutionEnv(); // new BetterEnv(getWithin(), getAt());
        selfType.getMembers(); // has initializing side-effect.
        finishInitializing(bte);
    }

    private void finishInitializing(Environment bte) {

        // HashSet<String> fields = new HashSet<String>();
        // HashMap<String, String> com.sun.fortress.interpreter.rewrite =
        //  new HashMap<String, String>();

        //  BuildObjectEnvironment bt =
        //      new BuildObjectEnvironment(bte, selfType.getWithin(), selfType, fields);

        // Inject methods into this environment
        // This should create new MethodClosures
        // visitDefs(bt);

        GHashMap<SingleFcn, FTraitOrObject> signaturesToTraitsContainingMethods =
                new GHashMap<SingleFcn, FTraitOrObject>(SingleFcn.signatureEquivalence);

        MultiMap<String, GenericMethod> generics = new MultiMap<String, GenericMethod>();

        // TODO deal with ORDER and ambiguity.  TransitiveExtends returns
        // a topological sort, which is close, but not perfect.
        //
        List<FType> extendedTraits = selfType.getProperTransitiveExtends();

        // First process all the generics, so we can form generic functions
        // TODO this is approximate; add generics in reversed order.
        for (FType t : new ReversedList<FType>(extendedTraits)) {
            FTypeTrait ft = (FTypeTrait) t;
            BetterEnv e = ft.getMembers(); // This is correct, it enumerates the methods.
            accumulateGenericMethods(generics, ft, e);
        }

        // This also enumerates the methods.
        accumulateGenericMethods(generics, selfType, bte);

        // For each set of generic methods (with same name and kinds of
        // static parameters, genericKey) create a list of symbolic values
        // to substitute for the type parameters so that the methods may be
        // pseudo-instantiated and plugged into the trait/object and
        // overloading definition machinery.
        Map<String, List<FType>> genericArgs = new HashMap<String, List<FType>>();
        for (Map.Entry<String, Set<GenericMethod>> s : generics.entrySet()) {
            // All the methods are similarly parameterized, so the
            // first generic in the set (generics is a multimap)
            // is as good as any other for this purpose.
            GenericMethod g = s.getValue().iterator().next();

            Applicable ap = g.getDef();
            List<FType> instantiationTypes = SingleFcn.createSymbolicInstantiation(bte, ap, getAt());
            genericArgs.put(s.getKey(), instantiationTypes);
        }

        //        final NodeVisitor_void overrideFinder = new NodeAbstractVisitor_void() {
        //
        //            FnDecl current;
        //
        //            public void forModifierOverride(ModifierOverride mo) {
        //                overridden.add(current.stringName());
        //                System.err.println("Override of " + current.stringName());
        //            }
        //
        //            @Override
        //            public void forFnDecl(FnDecl that) {
        //                current = that;
        //                for (Modifier m : that.getMods()) {
        //                    m.accept(this);
        //                }
        //            }
        //
        //        };


        //  Find all the methods in selfType, using the containing environment
        // to give them meaning.
        accumulateEnvMethods(null,
                             signaturesToTraitsContainingMethods,
                             generics,
                             genericArgs,
                             selfType,
                             bte);

        //        for (AbsDeclOrDecl d : defs ) {
        //            d.accept(overrideFinder);
        //        }
        // Accumulate all the trait methods, evaluated against their
        // trait environments.
        // TODO The signature map uses EQUALITY, and that might be wrong,
        // if the object can implement with a more general signature.
        // The checks of the declarations at load read the types without static
        // parameters; an instance of a generic object is not checked, and its
        // declaration's overrides are checked at its static parameters
        // (BuildEnvironments.checkGenericOverrides).
        boolean declared = !(selfType instanceof GenericTypeInstance);
        Map<FType, List<MethodClosure>> provided = new IdentityHashMap<FType, List<MethodClosure>>();
        List<MethodClosure> inheritable = new ArrayList<MethodClosure>();
        for (FType s : selfType.getExtends()) {
            inheritable.addAll(providedByTrait(s, provided, new HashSet<FType>(), declared));
        }
        List<MethodClosure> own = declaredIn(bte);
        // a method that leaves out its parameter types takes them from the declaration that it implements
        Map<MethodClosure, MethodClosure> typed = typedFromImplemented(own, inheritable);
        for (int i = 0; i < own.size(); i++) {
            MethodClosure t = typed.get(own.get(i));
            if (t == null) continue;
            signaturesToTraitsContainingMethods.remove(own.get(i));
            signaturesToTraitsContainingMethods.putIfAbsent(t, selfType);
            own.set(i, t);
        }
        if (declared) checkOverrides(selfType, own, inheritable);
        Set<Applicable> notInherited = overriddenInTraits(provided, inheritable);
        for (MethodClosure m : inheritable) {
            if (overriddenBy(m, own)) notInherited.add(m.getDef());
        }
        for (FType t : extendedTraits) {
            FTypeTrait ft = (FTypeTrait) t;
            BetterEnv e = ft.getMembers();
            accumulateEnvMethods(notInherited,
                                 signaturesToTraitsContainingMethods,
                                 generics,
                                 genericArgs,
                                 ft,
                                 e);
        }

        // A member whose condition fails at this instance stays, to refuse a
        // call, only where nothing else has its name.
        Set<String> named = new HashSet<String>();
        List<SingleFcn> unmet = new ArrayList<SingleFcn>();
        for (SingleFcn sf : signaturesToTraitsContainingMethods.keySet()) {
            if (FunctionClosure.isUnmet(sf)) unmet.add(sf);
            else named.add(sf.asMethodName());
        }
        for (SingleFcn sf : unmet) {
            if (!named.add(sf.asMethodName())) signaturesToTraitsContainingMethods.remove(sf);
        }

        // Check that all methods are defined, also check to see
        // if the object defines any of them.
        boolean objectDefinesAny = false;
        for (Map.Entry<SingleFcn, FTraitOrObject> ent : (Set<Map.Entry<SingleFcn, FTraitOrObject>>) signaturesToTraitsContainingMethods
                .entrySet()) {
            SingleFcn sf = ent.getKey();
            FTraitOrObject too = ent.getValue();

            if (too instanceof FTypeObject) objectDefinesAny = true;
            checkForDef(sf, too, declared, signaturesToTraitsContainingMethods.keySet());
        }

        // Plan to iterate over traits at instantiation, and form closures
        // for methods defined there based on the trait environment and
        // a filter of the object environment into that trait.
        // Duplication of symbols into the per-method environements is
        // ok because the symbols duplicated are immutably bound (are
        // methods).
        traitsToMethodSets.addInverse(signaturesToTraitsContainingMethods);

        // Count traits and create an array of trait types, so that
        // the constructor can build things without thinking.
        // int traitCount = traitsToMethodSets.size() + (objectDefinesAny ? 0 : 1);
        int traitCount = traitsToNamesReferenced.size() + (objectDefinesAny ? 0 : 1);

        HashMap<FTraitOrObject, Integer> traitToIndex = new HashMap<FTraitOrObject, Integer>();

        traitArray = new FTraitOrObject[traitCount];
        traitNameReferenceArray = new Set<?>[traitCount];

        traitArray[0] = selfType;
        traitToIndex.put(selfType, Integer.valueOf(0));
        int trait_i = 1;
        for (FTraitOrObject too : traitsToNamesReferenced.keySet()) { // was traitsToMethodSets.keySet()
            if (too != selfType) {
                traitArray[trait_i] = too;
                traitToIndex.put(too, Integer.valueOf(trait_i));
                traitNameReferenceArray[trait_i] = traitsToNamesReferenced.get(too);
                trait_i++;
            }
        }

        /* At construction time,
          1) create an array of environments (one per trait)
          2) iterate over the methods, and assign each of them the appropriate
             environment to form closures, setting the results aside.
          3) then form any overloads necessary
          4) then iterate over the traits, binding names to method values.
         */
        int signatureCount = signaturesToTraitsContainingMethods.size() + 1;
        methodsArray = new MethodClosure[signatureCount];
        closuresArray = new MethodClosure[signatureCount];
        HashMap<MethodClosure, Integer> methodsIndex = new HashMap<MethodClosure, Integer>();

        traitIndexForMethod = new int[signatureCount];
        overloadMembership = new int[signatureCount];

        // Iterate over the signatures to create a map from names to sets
        // of functions, for use by overloading.  Also create indexing
        // for methods, and initialize arrays from method (signature)
        // index to partially defined method (carries base environment),
        // and trait index.
        int sig_i = 1;

        for (Map.Entry<SingleFcn, FTraitOrObject> ent : (Set<Map.Entry<SingleFcn, FTraitOrObject>>) signaturesToTraitsContainingMethods
                .entrySet()) {

            SingleFcn sf = ent.getKey();
            /*
             * This is a moderate hack.  Because the methods for any
             * particular trait must obey the overloading rules individually,
             * overloaded things also get bound "as methods".  However, the
             * the rules for binding methods to actual objects behave as-if the
             * overloaded method is dismantled and separately overridden.  To
             * take advantage of the SingleFcn-specific machinery in
             * OverloadedFunctions, the type signature of the "early" data
             * structures in this process allow SingleFcn's to appear, but
             * now (right here) they had better be gone.
             *
             */
            if (!(sf instanceof MethodClosure)) {
                bug(errorMsg("Internal error, non-method ", sf));
            }
            MethodClosure mc = (MethodClosure) sf;
            FTraitOrObject too = ent.getValue();

            Set<MethodClosure> s = namesToSignatureSets.putItem(sf.asMethodName(), mc);
            if (s.size() == 2) overloadCount++;
            methodsArray[sig_i] = mc;
            methodsIndex.put(mc, Integer.valueOf(sig_i));
            traitIndexForMethod[sig_i] = traitToIndex.get(too).intValue();

            sig_i++;
        }

        // If the same method name is defined with more than one signature,
        // then it is overloaded.  If a method is part of an overload,
        // record its membership in the overloadIndex array.
        int overloadIndex = 1;
        for (Map.Entry<String, Set<MethodClosure>> ent : namesToSignatureSets.entrySet()) {
            Set<MethodClosure> s = ent.getValue();
            if (s.size() > 1) {
                // This will pop an error if the set of defined functions is
                // a bad overload.  Discard the value.  A dotted method is
                // compared with its receiver, the type that declares it
                // (Overload.MethodOverload), as the rules for dotted methods
                // read it (Specification/advanced/overloading.tex).
                OverloadedMethod check = new OverloadedMethod(ent.getKey(), getWithin());
                for (MethodClosure m : s) check.addOverload(Overload.MethodOverload.of(m));
                check.finishInitializingSecondPart();

                for (MethodClosure m : s) {
                    overloadMembership[methodsIndex.get(m).intValue()] = overloadIndex;
                }
                overloadIndex++;
            }
        }

        // Experimental early computation of this information.
        for (int i = 1; i < methodsArray.length; i++) {
            // Closure cl = methodsArray[i].completeClosure(trait_envs[traitIndexForMethod[i]]);
            MethodClosure cl = methodsArray[i];
            // .completeClosure(traitArray[traitIndexForMethod[i]].getEnv());
            closuresArray[i] = cl;
        }


        methodsEnv = within.extend();
        addMethodsToEnv(methodsEnv);
        methodsEnv.bless();

        finished = true;
    }

    /**
     * Checks for definition of sf from supertrait too, fails if absent.
     * When declared, an abstract method declaration fails too, unless the
     * declarations with a body among provided at narrower parameter types
     * together cover sf's (definedBelow): the object defines the method by a
     * body at its parameter types, or by bodies at narrower parameter types
     * that together cover them, comprises clauses read.
     *
     * @param sf
     * @param too
     * @return
     */
    private void checkForDef(SingleFcn sf, FTraitOrObject too, boolean declared, Set<SingleFcn> provided) {
        if (too instanceof FTypeObject || FunctionClosure.isUnmet(sf)) return;
        if (sf instanceof MethodClosure) {
            MethodClosure pdm = (MethodClosure) sf;
            Applicable a = pdm.getDef();
            if (a instanceof NativeApp) return;
            if (a instanceof FnDecl && (hasBody(pdm) || !declared || definedBelow(pdm, provided))) return;
            if (a.at().equals(sf.at())) {
                error(cfn, errorMsg("Object ",
                                    cfn.stringName(),
                                    " does not define an abstract method declared in type ",
                                    too.getName(),
                                    ":\n",
                                    sf.getString()));
            } else {
                error(cfn, errorMsg("Object ",
                                    cfn.stringName(),
                                    " does not define an abstract method declared in type ",
                                    too.getName(),
                                    ":\n",
                                    sf.getString(),
                                    "\n Instead found: \n",
                                    a.at(),
                                    ": ",
                                    a));
            }
        }
        bug(errorMsg("Unexpected symbolic method binding ", sf));
        return;
    }

    /**
     * Each method of own that leaves out the type of a parameter other than
     * self, and has no static parameters of its own, typed as the one
     * abstract declaration among inheritable that it implements types it: a
     * declaration of its name and self parameter position, without static
     * parameters, of as many parameters, whose type at each parameter that
     * the method types is the method's.  The method's closure is made again,
     * each parameter that it leaves out at the declaration's type at that
     * position; its return type stays its own.  A method that implements no
     * such declaration, or several of different parameter types, is left as
     * it is.  So an object's method takes the types that it leaves out from
     * the abstract method that it implements (traits.tex, "Method
     * Declarations"; objects.tex, the example of Cons).
     */
    private static Map<MethodClosure, MethodClosure> typedFromImplemented(List<MethodClosure> own,
                                                                           List<MethodClosure> inheritable) {
        Map<MethodClosure, MethodClosure> res = new IdentityHashMap<MethodClosure, MethodClosure>();
        for (MethodClosure m : own) {
            Applicable a = m.getDef();
            if (!(a instanceof FnDecl) || !NodeUtil.getStaticParams(a).isEmpty()) continue;
            List<Param> ps = NodeUtil.getParams(a);
            List<Integer> left = new ArrayList<Integer>(); // the positions, in the domain, of the types left out
            int at = 0;
            for (int j = 0; j < ps.size(); j++) {
                if (j == m.selfParameterIndex) continue;
                Param p = ps.get(j);
                if (p.getIdType().isNone() && !NodeUtil.isVarargsParam(p)) left.add(at);
                at++;
            }
            if (left.isEmpty()) continue;
            List<FType> found = null;
            boolean several = false;
            try {
                List<FType> dm = m.getDomain();
                for (MethodClosure k : inheritable) {
                    Applicable ka = k.getDef();
                    if (hasBody(k) || !(ka instanceof FnDecl) || !NodeUtil.getStaticParams(ka).isEmpty() ||
                        k.selfParameterIndex != m.selfParameterIndex || !k.asMethodName().equals(m.asMethodName()))
                        continue;
                    List<FType> dk = k.getDomain();
                    if (dk.size() != dm.size()) continue;
                    boolean fits = true;
                    for (int i = 0; fits && i < dm.size(); i++) {
                        fits = left.contains(i) || sameType(dm.get(i), dk.get(i));
                    }
                    if (!fits) continue;
                    if (found == null) found = dk;
                    else if (!sameTypes(found, dk)) several = true;
                }
            }
            catch (FortressException ex) {
                continue;
            }
            if (found == null || several) continue;
            List<Parameter> fparams = new ArrayList<Parameter>(EvalType.paramsToParameters(m.getEvalEnv(), ps));
            at = 0;
            for (int j = 0; j < fparams.size(); j++) {
                if (j == m.selfParameterIndex) continue;
                if (left.contains(at)) {
                    Parameter p = fparams.get(j);
                    fparams.set(j, new Parameter(p.getName(), found.get(at), p.getMutable()));
                }
                at++;
            }
            MethodClosure t = new MethodClosure(m.getWithin(), a, m.definer);
            t.setParamsAndReturnType(fparams, m.returnType);
            res.put(m, t);
        }
        return res;
    }

    private static boolean sameType(FType x, FType y) {
        return x.subtypeOf(y) && y.subtypeOf(x);
    }

    private static boolean sameTypes(List<FType> x, List<FType> y) {
        if (x.size() != y.size()) return false;
        for (int i = 0; i < x.size(); i++) if (!sameType(x.get(i), y.get(i))) return false;
        return true;
    }

    /** m's declaration has a body, or is a native. */
    private static boolean hasBody(MethodClosure m) {
        Applicable a = m.getDef();
        return a instanceof NativeApp || (a instanceof FnDecl && ((FnDecl) a).getBody().isSome());
    }

    /**
     * The declarations with a body among provided that have the name and self
     * parameter position of the abstract declaration m, and parameter types,
     * the self parameter's not counted, each a subtype of m's, together cover
     * m's parameter types.  A body at m's own parameter types covers them.
     * Otherwise the parameter types of m are split, position by position, into
     * parts through comprises clauses read at the level of values
     * (coverParts), and every combination of parts across the positions must
     * lie inside the domain of one such declaration
     * (OverloadedFunction.someBelow), as walk's Meet Rule check reads an
     * overlap (OverloadedFunction.overlapCoveredBy).  With no such declaration
     * m is not covered.  A declaration whose domain cannot be read is not
     * among them.  A search that meets a cycle or a symbolic type, or goes
     * beyond the bounds of the Meet Rule check's (OVERLAP_STEPS,
     * OVERLAP_PARTS), does not settle, and m is not covered, as the Meet Rule
     * check refuses an overlap whose search does not settle and as the
     * compiled type checker refuses there.
     */
    private static boolean definedBelow(MethodClosure m, Set<SingleFcn> provided) {
        List<List<FType>> covers = new ArrayList<List<FType>>();
        List<FType> dm = null;
        for (SingleFcn sf : provided) {
            if (sf == m || !(sf instanceof MethodClosure)) continue;
            MethodClosure k = (MethodClosure) sf;
            if (!hasBody(k) || k.selfParameterIndex != m.selfParameterIndex ||
                !k.asMethodName().equals(m.asMethodName())) continue;
            try {
                List<FType> dk = k.getDomain();
                dm = m.getDomain();
                if (dk.size() != dm.size()) continue;
                boolean below = true;
                boolean equal = true;
                for (int i = 0; below && i < dk.size(); i++) {
                    below = dk.get(i).subtypeOf(dm.get(i));
                    equal = equal && below && dm.get(i).subtypeOf(dk.get(i));
                }
                if (!below) continue;
                if (equal) return true;
                covers.add(dk);
            }
            catch (FortressException ex) {
                continue;
            }
        }
        if (covers.isEmpty()) return false;
        int n = dm.size();
        int[] steps = {OverloadedFunction.OVERLAP_STEPS};
        List<List<Set<FType>>> parts = new ArrayList<List<Set<FType>>>(n);
        long combinations = 1;
        for (int i = 0; i < n; i++) {
            List<FType> at = new ArrayList<FType>(covers.size());
            for (List<FType> c : covers) at.add(c.get(i));
            List<Set<FType>> pi = coverParts(dm.get(i), at, new HashSet<FType>(), steps);
            if (pi == null) return false;
            parts.add(pi);
            combinations *= pi.size();
            if (combinations > OverloadedFunction.OVERLAP_PARTS) return false;
        }
        int[] index = new int[n];
        while (true) {
            boolean covered = false;
            for (List<FType> c : covers) {
                boolean inside = true;
                for (int i = 0; inside && i < n; i++) {
                    inside = OverloadedFunction.someBelow(parts.get(i).get(index[i]), c.get(i));
                }
                if (inside) {
                    covered = true;
                    break;
                }
            }
            if (!covered) return false;
            int i = 0;
            while (i < n && ++index[i] == parts.get(i).size()) {
                index[i] = 0;
                i++;
            }
            if (i == n) return true;
        }
    }

    /**
     * Parts whose union holds every value of t, each part a set of one type:
     * t itself when t is a subtype of every type of at, the parameter types of
     * the covering declarations at one position, or when t has no comprises
     * clause; otherwise the parts of each type that t's comprises clause
     * lists.  Null when the search meets a cycle or runs out of steps, or a
     * type is symbolic.
     */
    private static List<Set<FType>> coverParts(FType t, List<FType> at, Set<FType> path, int[] steps) {
        if (--steps[0] < 0) return null;
        if (t instanceof SymbolicType) return null;
        List<Set<FType>> res = new ArrayList<Set<FType>>();
        try {
            boolean belowAll = true;
            for (int j = 0; belowAll && j < at.size(); j++) belowAll = t.subtypeOf(at.get(j));
            Set<FType> tc = t.getComprises();
            if (belowAll || tc == null) {
                res.add(Collections.singleton(t));
                return res;
            }
            if (!path.add(t)) return null;
            for (FType c : tc) {
                List<Set<FType>> sub = coverParts(c, at, path, steps);
                if (sub == null) return null;
                res.addAll(sub);
            }
            path.remove(t);
            return res;
        }
        catch (FortressException ex) {
            return null;
        }
    }

    /**
     * The method declarations of the traits that selfType extends that
     * selfType does not inherit: a trait inherits from its immediate
     * supertraits the declarations they provide, except those that its own
     * declarations with the modifier override override, so a declaration that
     * such a declaration overrides on every path from selfType is not
     * inherited.  selfType's own override declarations are applied in the
     * same way (finishInitializing).  provided holds what each trait above selfType
     * provides, and inheritable what selfType's immediate supertraits provide
     * (providedByTrait).
     */
    private static Set<Applicable> overriddenInTraits(Map<FType, List<MethodClosure>> provided,
                                                      List<MethodClosure> inheritable) {
        Set<Applicable> inherited = Collections.newSetFromMap(new IdentityHashMap<Applicable, Boolean>());
        for (MethodClosure m : inheritable) inherited.add(m.getDef());
        Set<Applicable> res = Collections.newSetFromMap(new IdentityHashMap<Applicable, Boolean>());
        for (List<MethodClosure> l : provided.values()) {
            for (MethodClosure m : l) {
                if (!inherited.contains(m.getDef())) res.add(m.getDef());
            }
        }
        return res;
    }

    /**
     * The non-generic method declarations that the trait t provides: those it
     * declares, and those it inherits.  When check, refuses one of its
     * declarations with the modifier override that overrides no inherited
     * declaration (checkOverrides).
     */
    private static List<MethodClosure> providedByTrait(FType t, Map<FType, List<MethodClosure>> provided,
                                                       Set<FType> path, boolean check) {
        List<MethodClosure> res = provided.get(t);
        if (res != null) return res;
        res = new ArrayList<MethodClosure>();
        if (!(t instanceof FTypeTrait) || !path.add(t)) return res;
        List<MethodClosure> own = declaredBy((FTypeTrait) t);
        res.addAll(own);
        List<MethodClosure> inheritable = new ArrayList<MethodClosure>();
        for (FType s : t.getExtends()) inheritable.addAll(providedByTrait(s, provided, path, check));
        if (check) checkOverrides((FTypeTrait) t, own, inheritable);
        for (MethodClosure m : inheritable) {
            if (!overriddenBy(m, own) && !res.contains(m)) res.add(m);
        }
        path.remove(t);
        provided.put(t, res);
        return res;
    }

    /**
     * Refuses a declaration with the modifier override of the trait t, or of
     * a trait above it, that overrides no inherited declaration, as an
     * object's are refused where its methods are built (finishInitializing).
     */
    public static void checkTraitOverrides(FTypeTrait t) {
        providedByTrait(t, new IdentityHashMap<FType, List<MethodClosure>>(), new HashSet<FType>(), true);
    }

    /**
     * Refuses a declaration with the modifier override of the trait or
     * object t, or of a trait above it, that overrides no inherited
     * declaration, as a declared trait's (checkTraitOverrides) and a declared
     * object's (finishInitializing) are refused.  t is the type that stands
     * for every instance of a declaration with static parameters
     * (BuildEnvironments.checkGenericOverrides).
     */
    public static void checkTypeOverrides(FTraitOrObject t) {
        if (t instanceof FTypeTrait) {
            checkTraitOverrides((FTypeTrait) t);
            return;
        }
        t.getMembers();
        Map<FType, List<MethodClosure>> provided = new IdentityHashMap<FType, List<MethodClosure>>();
        List<MethodClosure> inheritable = new ArrayList<MethodClosure>();
        for (FType s : t.getExtends()) {
            inheritable.addAll(providedByTrait(s, provided, new HashSet<FType>(), true));
        }
        checkOverrides(t, declaredIn(((FTypeObject) t).getMethodExecutionEnv()), inheritable);
    }

    /**
     * Refuses the trait t, without static parameters, where its dotted
     * methods of a name break the rules for dotted methods, the name one that
     * t declares a dotted method of and that t also inherits: its own and
     * those its immediate supertraits provide (providedByTrait), less those
     * an override of t overrides (overriddenBy) and those at the parameter
     * types of another of the name (SingleFcn.signatureEquivalence, t's own
     * first), each read with its receiver, the type that declares it
     * (Overload.MethodOverload), as an object's are where its methods are
     * built (finishInitializing).  A name one of whose methods has static
     * parameters of its own, or parameter types walk cannot read, is not
     * read here.  A method of t that leaves out a parameter's type is read at
     * the type of the abstract declaration that it implements
     * (typedFromImplemented; traits.tex, "Method Declarations"), not at the
     * Any that walk binds it to.
     */
    public static void checkTraitDottedMethods(FTypeTrait t) {
        List<MethodClosure> own = declaredBy(t);
        Map<FType, List<MethodClosure>> provided = new IdentityHashMap<FType, List<MethodClosure>>();
        List<MethodClosure> inheritable = new ArrayList<MethodClosure>();
        for (FType s : t.getExtends()) {
            inheritable.addAll(providedByTrait(s, provided, new HashSet<FType>(), false));
        }
        Map<MethodClosure, MethodClosure> typed = typedFromImplemented(own, inheritable);
        for (int i = 0; i < own.size(); i++) {
            MethodClosure m = typed.get(own.get(i));
            if (m == null) continue;
            own.set(i, m);
        }
        Map<String, List<MethodClosure>> byName = new LinkedHashMap<String, List<MethodClosure>>();
        Set<String> unread = new HashSet<String>();
        Set<String> inherits = new HashSet<String>();
        for (MethodClosure m : own) {
            if (!Overload.MethodOverload.dotted(m)) continue;
            if (!OverloadedFunction.plainDottedMethod(m) || unreadable(m)) unread.add(m.asMethodName());
            List<MethodClosure> l = byName.get(m.asMethodName());
            if (l == null) byName.put(m.asMethodName(), l = new ArrayList<MethodClosure>());
            l.add(m);
        }
        for (MethodClosure m : inheritable) {
            List<MethodClosure> l = byName.get(m.asMethodName());
            if (l == null || !Overload.MethodOverload.dotted(m) || unread.contains(m.asMethodName())) continue;
            if (!OverloadedFunction.plainDottedMethod(m) || unreadable(m)) {
                unread.add(m.asMethodName());
                continue;
            }
            if (overriddenBy(m, own)) continue;
            boolean same = false;
            for (MethodClosure k : l) same |= k == m || SingleFcn.signatureEquivalence.equiv(k, m);
            if (same) continue;
            l.add(m);
            inherits.add(m.asMethodName());
        }
        for (Map.Entry<String, List<MethodClosure>> ent : byName.entrySet()) {
            if (!inherits.contains(ent.getKey()) || unread.contains(ent.getKey())) continue;
            OverloadedMethod check = new OverloadedMethod(ent.getKey(), t.getWithin());
            for (MethodClosure m : ent.getValue()) check.addOverload(new Overload.MethodOverload(m));
            check.finishInitializingSecondPart();
        }
    }

    /**
     * Refuses an object with static parameters whose own dotted methods of one
     * name, without static parameters of their own, break the rules for dotted
     * methods read over every instance (OverloadedFunction.refuseOverInstances).
     * t is the type that stands for every instance of the object
     * (BuildEnvironments.checkGenericDottedMethods).  Each method is made
     * from its declaration at t's symbolic static arguments, as t's members
     * are (BuildObjectEnvironment), without the check of each name's
     * overloads that building the members runs, which may refuse a pair at
     * the symbolic static arguments; a name one of whose methods walk cannot
     * make there, as a builtinPrimitive binding whose self no Java type
     * carries, or whose parameter types it cannot read there, is not read.
     * A method that leaves out a parameter's type is read at the type of the
     * abstract declaration that it implements (typedFromImplemented;
     * traits.tex, "Method Declarations"), as a trait's own methods are
     * (checkTraitDottedMethods), not at the Any that walk binds it to; where
     * walk cannot read the declarations of t's supertraits there, at Any.
     */
    public static void checkGenericObjectDottedMethods(FTypeObject t) {
        Map<String, List<MethodClosure>> byName = new LinkedHashMap<String, List<MethodClosure>>();
        Set<String> unread = new HashSet<String>();
        for (Decl d : t.getASTmembers()) {
            if (!(d instanceof FnDecl) || !NodeUtil.getStaticParams((FnDecl) d).isEmpty()) continue;
            MethodClosure m;
            try {
                m = new MethodClosure(t.getMethodExecutionEnv(), (FnDecl) d, t);
                if (!OverloadedFunction.plainDottedMethod(m)) continue;
                m.finishInitializing();
            }
            catch (FortressException ex) {
                unread.add(NodeUtil.nameString(NodeUtil.getName((FnDecl) d)));
                continue;
            }
            List<MethodClosure> l = byName.get(m.asMethodName());
            if (l == null) byName.put(m.asMethodName(), l = new ArrayList<MethodClosure>());
            l.add(m);
        }
        List<MethodClosure> inheritable = null; // read where some name has two methods
        for (Map.Entry<String, List<MethodClosure>> ent : byName.entrySet()) {
            List<MethodClosure> own = ent.getValue();
            if (own.size() < 2 || unread.contains(ent.getKey())) continue;
            if (inheritable == null) {
                inheritable = new ArrayList<MethodClosure>();
                try {
                    Map<FType, List<MethodClosure>> provided = new IdentityHashMap<FType, List<MethodClosure>>();
                    for (FType s : t.getExtends()) {
                        inheritable.addAll(providedByTrait(s, provided, new HashSet<FType>(), false));
                    }
                }
                catch (FortressException ex) {
                    inheritable.clear();
                }
            }
            Map<MethodClosure, MethodClosure> typed = typedFromImplemented(own, inheritable);
            for (int i = 0; i < own.size(); i++) {
                MethodClosure k = typed.get(own.get(i));
                if (k != null) own.set(i, k);
            }
            OverloadedFunction.refuseOverInstances(own, t.getWithin());
        }
    }

    /**
     * Refuses a declaration of own, declared by the type owner, with the
     * modifier override that overrides none of inheritable, the declarations
     * that owner's immediate supertraits provide: none of its name and self
     * parameter position has a parameter type, the self parameter's not
     * counted, that is a strict subtype of its own, a subtype
     * (overriddenBy) and not equal (sameParameterTypes): "It is a
     * static error if a declaration with the modifier override does not
     * override any inherited declaration."  Refuses one whose return type is
     * no subtype of that of a declaration it overrides too
     * (checkOverridingReturnType).  A generic declaration of own is
     * not checked, nor is one that an inheritable declaration of its name and
     * self parameter position, generic or with parameter types walk cannot
     * read, may be overridden by.  When owner is an instance of a declaration
     * with static parameters, equal parameter types count as overridden: the
     * declaration is checked at its static parameters
     * (BuildEnvironments.checkGenericOverrides), and an instance can make
     * equal two parameter types that the declaration does not.  Where
     * owner's static parameters may have bounds walk does not read
     * (boundsUnread), an inheritable declaration whose parameter types
     * mention one of them and are not equal to its own may be overridden.
     */
    private static void checkOverrides(FTraitOrObject owner, List<MethodClosure> own,
                                       List<MethodClosure> inheritable) {
        boolean instance = owner instanceof GenericTypeInstance;
        boolean boundsUnread = boundsUnread(owner.getDecl());
        for (MethodClosure o : own) {
            if (!o.isOverride() || o instanceof GenericMethod) continue;
            boolean overrides = false;
            for (MethodClosure m : inheritable) {
                if (m.selfParameterIndex != o.selfParameterIndex || !m.asMethodName().equals(o.asMethodName())) continue;
                if (m instanceof GenericMethod || unreadable(m) || unreadable(o)) overrides = true;
                else if (overriddenBy(m, Collections.singletonList(o)) && (instance || !sameParameterTypes(m, o))) {
                    overrides = true;
                    checkOverridingReturnType(owner, o, m, boundsUnread);
                } else if (boundsUnread && symbolicDomain(m) && !sameParameterTypes(m, o)) overrides = true;
            }
            if (!overrides) error(o.getAt(), errorMsg("Invalid override of ",
                                                      o.asMethodName(),
                                                      " in ",
                                                      owner.getName(),
                                                      ": ",
                                                      o,
                                                      " has the modifier override and does not override any inherited declaration"));
        }
    }

    /**
     * Refuses the declaration o of owner, which overrides m, where its return
     * type is no subtype of m's: "The return type of the overriding
     * declaration must be subtype of that of the overridden declaration to
     * preserve type safety."  Not read where either writes no return type, its
     * body having no type here, nor where one mentions a static parameter of
     * owner and owner's may have bounds that walk does not read (boundsUnread).
     */
    private static void checkOverridingReturnType(FTraitOrObject owner, MethodClosure o, MethodClosure m,
                                                  boolean boundsUnread) {
        if (!OverloadedFunction.writesReturnType(o) || !OverloadedFunction.writesReturnType(m)) return;
        FType ro = o.getRange();
        FType rm = m.getRange();
        if (ro.subtypeOf(rm) || boundsUnread && (ro.isSymbolic() || rm.isSymbolic())) return;
        error(o.getAt(), errorMsg("Invalid override of ",
                                  o.asMethodName(),
                                  " in ",
                                  owner.getName(),
                                  ": the return type of the overriding declaration ",
                                  o,
                                  " should be a subtype of the return type of the declaration it overrides ",
                                  m));
    }

    /**
     * The parameter types of m and o, the self parameter's not counted, are
     * equal at each number of arguments that m takes: each is a subtype of
     * the other's (MethodClosure.getNormalizedDomain, expandedTo).
     */
    private static boolean sameParameterTypes(MethodClosure m, MethodClosure o) {
        try {
            List<FType> dm = m.getNormalizedDomain();
            List<FType> dov = o.getNormalizedDomain();
            for (int n = fewest(dm); n <= dm.size(); n++) {
                List<FType> at = OverloadedFunction.expandedTo(dov, n);
                if (at == null || !sameTypes(OverloadedFunction.expandedTo(dm, n), at)) return false;
            }
            return true;
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /**
     * The fewest arguments that a declaration of the parameter types d takes.
     * A varargs one is read at these and at one more, its expansion there
     * (OverloadedFunction.expandedTo) standing for every larger number.
     */
    private static int fewest(List<FType> d) {
        return OverloadedFunction.hasRest(d) ? d.size() - 1 : d.size();
    }

    /**
     * At each number of arguments that m takes, its parameter types, the self
     * parameter's not counted, lie below o's: each below o's there, or, for
     * two dotted methods, the tuple of them, () where there are none, below
     * the type of o's one parameter, as (ZZ32, ZZ32) lies below Any.
     */
    private static boolean parameterTypesBelow(MethodClosure m, MethodClosure o) {
        List<FType> dm = m.getNormalizedDomain();
        List<FType> dov = o.getNormalizedDomain();
        for (int n = fewest(dm); n <= dm.size(); n++) {
            List<FType> below = OverloadedFunction.expandedTo(dm, n);
            List<FType> at = OverloadedFunction.expandedTo(dov, n);
            boolean holds = at != null;
            for (int k = 0; holds && k < n; k++) holds = below.get(k).subtypeOf(at.get(k));
            if (holds) continue;
            if (at != null || !Overload.MethodOverload.dotted(m) || dov.size() != 1 ||
                setterBesideGetter(o, m) ||
                !FTypeTuple.make(below).subtypeOf(dov.get(0))) return false;
        }
        return true;
    }

    /**
     * o, of one parameter, no varargs one, may be a setter and m, of none,
     * the getter of its name, which a setter does not override and a field
     * access runs.  The desugarer makes both methods, so walk tells them by
     * what they answer: a setter (), which the desugarer writes where the
     * setter does not (DesugaringVisitor.forFnDecl), and a getter the field's
     * value (Specification/basic/traits.tex, section "Method Declarations").
     * An m that writes no return type may be a getter.
     */
    static boolean setterBesideGetter(MethodClosure o, MethodClosure m) {
        List<FType> d = o.getNormalizedDomain();
        return m.getNormalizedDomain().isEmpty() && d.size() == 1 && !OverloadedFunction.hasRest(d) &&
               o.getRange() == FTypeVoid.ONLY && m.getRange() != FTypeVoid.ONLY;
    }

    /**
     * The static parameters of the declaration d may have bounds that walk
     * does not read: d is an object expression, whose static parameters
     * walk's rewrite takes from the declarations around it without their
     * where clauses, or d extends a type under a where clause, which walk
     * reads as extended without it.
     */
    private static boolean boundsUnread(AbstractNode d) {
        if (d instanceof _RewriteObjectExpr) return true;
        if (d instanceof TraitObjectDecl) {
            for (TraitTypeWhere tw : NodeUtil.getExtendsClause((TraitObjectDecl) d)) {
                if (tw.getWhereClause().isNone()) continue;
                WhereClause where = tw.getWhereClause().unwrap();
                if (!where.getBindings().isEmpty()) return true;
                for (WhereConstraint w : where.getConstraints())
                    if (!(w instanceof WhereTypeAlias)) return true; // an alias is expanded where it is used
            }
        }
        return false;
    }

    /**
     * A parameter type of m, the self parameter's not counted, is or
     * mentions a static parameter (a symbolic type).
     */
    private static boolean symbolicDomain(MethodClosure m) {
        try {
            for (FType t : m.getDomain()) {
                if (t.isSymbolic()) return true;
            }
            return false;
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /** The parameter types of m cannot be read. */
    private static boolean unreadable(MethodClosure m) {
        try {
            m.getDomain();
            return false;
        }
        catch (FortressException ex) {
            return true;
        }
    }

    /** The non-generic method declarations that the trait t declares. */
    private static List<MethodClosure> declaredBy(FTypeTrait t) {
        return declaredIn(t.getMembers());
    }

    /** The method declarations bound in the youngest frame of e, less those whose condition fails there. */
    private static List<MethodClosure> declaredIn(Environment e) {
        List<MethodClosure> res = new ArrayList<MethodClosure>();
        for (String s : e.youngestFrame()) {
            FValue fv = e.getLeafValue(s);
            if (fv instanceof OverloadedFunction) {
                for (Overload ov : ((OverloadedFunction) fv).getOverloads()) {
                    if (ov.getFn() instanceof MethodClosure && !FunctionClosure.isUnmet(ov.getFn())) res.add((MethodClosure) ov.getFn());
                }
            } else if (fv instanceof MethodClosure && !FunctionClosure.isUnmet((MethodClosure) fv)) {
                res.add((MethodClosure) fv);
            }
        }
        return res;
    }

    /**
     * m is overridden by a declaration of own with the modifier override: one
     * of the same name and self parameter position whose parameter types, the
     * self parameter's not counted, hold m's (parameterTypesBelow); for one
     * with static parameters of its own, whose declared domain holds m's
     * parameter types: an instance of it does
     * (OverloadedFunction.instanceHolding).
     */
    private static boolean overriddenBy(MethodClosure m, List<MethodClosure> own) {
        for (MethodClosure o : own) {
            if (!o.isOverride() || o.selfParameterIndex != m.selfParameterIndex ||
                !o.asMethodName().equals(m.asMethodName())) continue;
            try {
                if (o instanceof GenericMethod) {
                    if (OverloadedFunction.instanceHolding(o, m.getDomain(), false) != null) return true;
                    continue;
                }
                if (parameterTypesBelow(m, o)) return true;
            }
            catch (FortressException ex) {
                // not known to be overridden
            }
        }
        return false;
    }

    /**
     * Iterates over the youngest (innermost) scope of e to determine
     * what things are defined there, and record the relationship
     * from signature to containing trait, and from trait to names
     * referenced.  A declaration in notInherited, one that an override of
     * the object or of a trait between overrides (overriddenInTraits,
     * overriddenBy), is left out; every other declaration of its name is
     * gathered.
     *
     * @param signaturesToTraitsContainingMethods
     *
     * @param genericArgs
     * @param ft
     * @param e
     */
    private void accumulateEnvMethods(Set<Applicable> notInherited,
                                      GHashMap<SingleFcn, FTraitOrObject> signaturesToTraitsContainingMethods,
                                      MultiMap<String, GenericMethod> generics,
                                      Map<String, List<FType>> genericArgs,
                                      FTraitOrObject ft,
                                      Environment e) {
        for (String s : e.youngestFrame()) {
            FValue fv = e.getLeafValue(s);

            // This has got to be wrong...
            if (fv instanceof OverloadedFunction) {
                // Treat the overloaded function as a bag of separate
                // definitions.
                List<Overload> overloads = ((OverloadedFunction) fv).getOverloadsAndPending();
                for (Overload ov : overloads) {
                    SingleFcn sfcn = ov.getFn();
                    if (notInherited != null && sfcn instanceof FunctionClosure &&
                        notInherited.contains(((FunctionClosure) sfcn).getDef())) continue;
                    if (sfcn instanceof GenericMethod) {
                        GenericMethod g = (GenericMethod) sfcn;
                        sfcn = g.make(genericArgs.get(genericKey(s, g)), g.getAt());
                    }
                    // extract below as method, call it here.
                    signaturesToTraitsContainingMethods.putIfAbsent(sfcn, ft);
                }
            } else if (fv instanceof GenericMethod) {
                GenericMethod gfv = (GenericMethod) fv;
                if (notInherited == null || !notInherited.contains(gfv.getDef())) {
                    MethodClosure sfcn = gfv.make(genericArgs.get(genericKey(s, gfv)), gfv.getAt());

                    signaturesToTraitsContainingMethods.putIfAbsent(sfcn, ft);
                }

            } else if (fv instanceof MethodClosure) {
                MethodClosure mc = (MethodClosure) fv;
                if (notInherited == null || !notInherited.contains(mc.getDef())) {
                    signaturesToTraitsContainingMethods.putIfAbsent(mc, ft);
                }
            } else {
                bug(errorMsg("Don't handle ", fv, " yet"));
            }
            // Record the name to ensure that it is defined somewhere.
            // The name of the overloaded function goes wrong, if it is a functional method.
            traitsToNamesReferenced.putItem(ft, s);// ((Fcn)fv).asMethodName());
        }
    }

    private void accumulateGenericMethods(MultiMap<String, GenericMethod> generics, FTraitOrObject ft, Environment e) {
        for (String s : e.youngestFrame()) {
            FValue fv = e.getLeafValue(s);
            if (fv instanceof GenericMethod) {
                // TODO This is VERY approximate
                generics.putItem(genericKey(s, (GenericMethod) fv), (GenericMethod) fv);
            } else if (fv instanceof OverloadedFunction) {
                // Several generic methods of one name that one trait or
                // object declares, held in an overloaded function that is
                // not finished, since their parameter types name their own
                // static parameters (BuildTraitEnvironment.forFnDecl3).
                for (Overload ov : ((OverloadedFunction) fv).getOverloadsAndPending()) {
                    if (ov.getFn() instanceof GenericMethod) {
                        generics.putItem(genericKey(s, (GenericMethod) ov.getFn()), (GenericMethod) ov.getFn());
                    }
                }
            }
        }
    }

    /**
     * The key of the generic method g named s among the generic methods of a
     * trait or object: its name and, for each of its static parameters, its
     * kind and its bounds, written with the static parameters of g renamed by
     * their positions; a bound of Any is no bound.  The methods of one key
     * share one symbolic instantiation, so that one that redeclares another,
     * as Indexed's map[\R\] does Generator's map[\G\], has the other's
     * symbolic instance's signature, and hides it; two that differ in their
     * bounds have instances of their own, which a call chooses among.
     */
    private static String genericKey(String s, GenericMethod g) {
        List<StaticParam> sps = NodeUtil.getStaticParams(g.getDef());
        Map<String, Integer> positions = new HashMap<String, Integer>();
        for (int i = 0; i < sps.size(); i++) positions.put(NodeUtil.getName(sps.get(i)), i);
        StringBuilder k = new StringBuilder(s).append('[');
        for (StaticParam p : sps) {
            k.append(p.getKind().getClass().getSimpleName());
            List<String> bounds = new ArrayList<String>();
            for (BaseType b : p.getExtendsClause()) {
                if (b instanceof AnyType) continue;
                StringBuilder w = new StringBuilder();
                b.accept(new BoundWriter(w, positions));
                bounds.add(w.toString());
            }
            Collections.sort(bounds);
            for (String b : bounds) k.append(' ').append(b);
            k.append(',');
        }
        return k.append(']').toString();
    }

    /**
     * Writes a bound into w as the classes and names of its nodes, each
     * nested in parentheses, and each reference to a static parameter that
     * positions holds as its position: a key of the bound's form, and not of
     * the names that a declaration gives its own static parameters.
     */
    private static final class BoundWriter extends NodeDepthFirstVisitor_void {
        private final StringBuilder w;
        private final Map<String, Integer> positions;

        BoundWriter(StringBuilder w, Map<String, Integer> positions) {
            this.w = w;
            this.positions = positions;
        }

        private boolean atPosition(Id name) {
            Integer i = name.getApiName().isNone() ? positions.get(name.getText()) : null;
            if (i != null) w.append("(#").append(i).append(')');
            return i != null;
        }

        @Override public void defaultDoFirst(Node that) { w.append('(').append(that.getClass().getSimpleName()); }
        @Override public void defaultCase(Node that) { w.append(')'); }
        @Override public void forIdDoFirst(Id that) { super.forIdDoFirst(that); w.append(' ').append(that.getText()); }
        @Override public void forVarType(VarType that) { if (!atPosition(that.getName())) super.forVarType(that); }
        @Override public void forIntRef(IntRef that) { if (!atPosition(that.getName())) super.forIntRef(that); }
        @Override public void forBoolRef(BoolRef that) { if (!atPosition(that.getName())) super.forBoolRef(that); }
        // A name is written with its api, so that a component's own type and an
        // api's type of the same simple name are written apart.
        @Override public void forAPIName(APIName that) { w.append(' ').append(that.getText()); }
        // A node's information, its span among it, is not its form.
        @Override public void forSpanInfo(SpanInfo that) {}
        @Override public void forExprInfo(ExprInfo that) {}
        @Override public void forTypeInfo(TypeInfo that) {}
        @Override public void forMethodInfo(MethodInfo that) {}
    }

    public String getString() {
        return cfn.stringName();
    }

    public String toString() {
        //String name = getFnName().toString();
        List<FType> l = null;
        try {
            l = getDomain();
        }
        catch (Throwable th) {
            ; /* do nothing */
        }
        return (s(selfType)) + (l == null ? "(DOMAIN_ERROR null)" : Useful.listInParens(l)) + cfn.at();
    }

    public IdOrOpOrAnonymousName getFnName() {
        return cfn;
    }

    @Override
    public FValue applyInnerPossiblyGeneric(List<FValue> args) {
        return applyConstructor(args);
    }

    /**
     * Apply a constructor.  This method allows separate specification
     * of the lexical environment; this is done to simplify implementation
     * of object expressions.
     */
    public FValue applyConstructor(List<FValue> args) {
        // Problem -- we need to detach self-env from other env.
        if (methodsEnv == null) bug("Null methods env for " + this);

        Environment self_env = buildEnvFromEnvAndParams(methodsEnv, args);

        Environment lex_env = getWithin();
        FObject theObject = makeAnObject(lex_env, self_env);

        self_env.putValueRaw(WellKnownNames.secretSelfName, theObject);

        // TODO this is WRONG.  The vars need to be inserted into self, but
        // get evaluated against the larger (lexical) environment.  Arrrrrrrggggggh.

        self_env.bless(); // HACK we add to this later.
        // This should go wrong if one of the vars has closure value
        // or objectExpr value.

        if (defs.size() > 0) {
            // Minor optimization, avoid this if no defs to eval.
            EvalVarsEnvironment eve = new EvalVarsEnvironment(lex_env.extend(self_env), self_env);
            visitDefs(eve); // HACK here's where we add to self_env.
        }

        return stripTransient(theObject);
    }

    private FObject stripTransient(FObject original) {
        Environment selfEnv = original.getSelfEnv();
        return makeAnObject(original.getLexicalEnv(), selfEnv);
    }

    public FValue applyOEConstructor(HasAt loc, Environment lex_env) {
        // Problem -- we need to detach self-env from other env.
        Environment self_env = methodsEnv.extendAt(loc);

        // TODO This is a problem -- the level is not determined
        FValue surroundSelf = lex_env.getLeafValueNull(WellKnownNames.secretSelfName);
        if (surroundSelf != null) self_env.putValueRaw(WellKnownNames.secretParentName, surroundSelf);

        FObject theObject = makeAnObject(lex_env, self_env);

        self_env.putValueRaw(WellKnownNames.secretSelfName, theObject);

        // TODO this is WRONG.  The vars need to be inserted into self, but
        // get evaluated against the larger (lexical) environment.  Arrrrrrrggggggh.

        self_env.bless(); // HACK we add to this later.
        // This should go wrong if one of the vars has closure value
        // or objectExpr value.

        if (defs.size() > 0) {
            // Minor optimization, avoid this if no defs to eval.
            EvalVarsEnvironment eve = new EvalVarsEnvironment(lex_env.extend(self_env), self_env);
            visitDefs(eve); // HACK here's where we add to self_env.
        }

        return theObject;
    }

    private void addMethodsToEnv(Environment self_env) {
        OverloadedMethod[] overloads = new OverloadedMethod[overloadCount + 1];

        // First initialize an array of environments.
        //        for (int i = 1; i < trait_envs.length; i++) {
        //            trait_envs[i] = new ImmutableSpineEnv(traitArray[i].getEnv(), loc);
        //        }

        // For each method, attach the appropriate environment from the array
        for (int i = 1; i < methodsArray.length; i++) {
            // Closure cl = methodsArray[i].completeClosure(trait_envs[traitIndexForMethod[i]]);
            FunctionClosure cl =
                    closuresArray[i]; // methodsArray[i].completeClosure(traitArray[traitIndexForMethod[i]].getEnv());
            int j = overloadMembership[i];
            // Check to see if the new closure should be bound now or
            // placed in an overload.
            if (j != 0) {
                OverloadedMethod of = overloads[j];
                if (of == null) {
                    // Overload in self_env
                    of = new OverloadedMethod(cl.asMethodName(), self_env);
                    self_env.putValue(cl.asMethodName(), of);
                    overloads[j] = of;
                }
                of.addOverload(cl);
            } else {
                // Assertion -- by construction, illegal shadowing won't occur,
                // because it is processed/detected in the overloading code.
                self_env.putValueRaw(cl.asMethodName(), cl);
            }
        }

        // By construction, all the overloads are already ok.
        // Bless them to avoid the overhad of checking what we
        // "know" to be true.
        for (int i = 1; i < overloads.length; i++) {
            overloads[i].bless();
        }
    }

    protected FObject makeAnObject(Environment lex_env, Environment self_env) {
        return new FOrdinaryObject(selfType, lex_env, self_env);
    }

    /**
     * @param be
     */
    protected void visitDefs(BuildEnvironments be) {
        be.doDefs1234(defs);
        //        be.secondPass();
        //
        //        be.doDefs(defs);
        //        be.getBindingEnv().bless();
        //
        //        be.thirdPass();
        //        be.doDefs(defs);
        //
        //        be.fourthPass();
        //        be.doDefs(defs);

    }

    @Override
    protected void setValueType() {
        // TODO Constructors aren't exposed, do they have a type?
        // yes, they are exposed, and they do.
        setFtype(FTypeArrow.make(getDomain(), selfType));
    }

    @Override
    boolean getFinished() {
        // TODO Auto-generated method stub
        return finished;
    }

}
