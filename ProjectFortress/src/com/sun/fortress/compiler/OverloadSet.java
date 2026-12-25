/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Label;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.OverloadSet.TaggedFunctionName;
import com.sun.fortress.compiler.codegen.ClassNameBundle;
import com.sun.fortress.compiler.codegen.ClassPlan;
import com.sun.fortress.compiler.codegen.CodeGen;
import com.sun.fortress.compiler.codegen.CodeGenClassWriter;
import com.sun.fortress.compiler.codegen.Entry;
import com.sun.fortress.compiler.codegen.FnNameInfo;
import com.sun.fortress.compiler.index.Constructor;
import com.sun.fortress.compiler.index.DeclaredFunction;
import com.sun.fortress.compiler.index.DeclaredMethod;
import com.sun.fortress.compiler.index.FieldGetterOrSetterMethod;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.FunctionalMethod;
import com.sun.fortress.compiler.index.HasTraitStaticParameters;
import com.sun.fortress.compiler.index.Method;
import com.sun.fortress.compiler.phases.CodeGenerationPhase;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.exceptions.CompilerBug;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AbbreviatedType;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.BaseType;
import com.sun.fortress.nodes.BottomType;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.IntArg;
import com.sun.fortress.nodes.IntBase;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.IntersectionType;
import com.sun.fortress.nodes.KindType;
import com.sun.fortress.nodes.KindInt;
import com.sun.fortress.nodes.KindOp;
import com.sun.fortress.nodes.KindNat;
import com.sun.fortress.nodes.NamedType;
import com.sun.fortress.nodes.Op;
import com.sun.fortress.nodes.OpArg;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TraitSelfType;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.TypeArg;
import com.sun.fortress.nodes.TypeOrPattern;
import com.sun.fortress.nodes.UnionType;
import com.sun.fortress.nodes.VarType;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.InitializedStaticField;
import com.sun.fortress.runtimeSystem.CompiledName;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.MethodInstantiater;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.MemberOracle;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.CycleInRelation;
import com.sun.fortress.useful.DefaultComparator;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.MagicNumbers;
import com.sun.fortress.useful.MultiMap;
import com.sun.fortress.useful.TopSort;
import com.sun.fortress.useful.TopSortItemImpl;
import com.sun.fortress.useful.Useful;

abstract public class OverloadSet implements Comparable<OverloadSet> {
    
    //partial order Type
    static class POType extends TopSortItemImpl<Type> {
        public POType(Type x) {
            super(x);
        }
    }

    //partial order tagged function
    static class POTFN extends TopSortItemImpl<TaggedFunctionName> {
        public POTFN(TaggedFunctionName x) {
            super(x);
        }
    }

    public static class TaggedFunctionName implements Comparable<TaggedFunctionName> {
        final private APIName tagA;
        final private Functional tagF;

        public TaggedFunctionName(APIName a, Functional f) {
            this.tagF = f;
            this.tagA = a;
        }

        public Functional getF() {
            return tagF;
        }

        public APIName getA() {
            return tagA;
        }
        
        public List<Param> getParameters() {
            return tagF.parameters();
        }

        public Type getReturnType() {
            return tagF.getReturnType().unwrap();
        }

        public int hashCode() {
            return tagF.hashCode() + MagicNumbers.a * tagA.hashCode();
        }

        public boolean equals(Object o) {
            if (o instanceof TaggedFunctionName) {
                TaggedFunctionName tfn = (TaggedFunctionName) o;
                return tagF.equals(tfn.tagF) && tagA.equals(tfn.tagA);
            }
            return false;
        }

        public List<Type> getThrownTypes() {
            return tagF.thrownTypes();
        }

        public String toString() {
            return tagA.toString() + ".." + tagF.toString();
        }

        @Override
        public int compareTo(TaggedFunctionName o) {
            int i = tagF.toUndecoratedName().toString().compareTo(o.tagF.toUndecoratedName().toString());
            if (i != 0) return i;
            i = tagA.toString().compareTo(o.tagA.toString());
            if (i != 0) return i;
            List<Param> p = getParameters();
            List<Param> q = o.getParameters();
            if (p.size() < q.size()) return -1;
            if (p.size() > q.size()) return 1;
            for (int j = 0; j < p.size(); j++) {
                Param pp = p.get(j);
                Param qq = q.get(j);
                if (! (pp.getIdType().unwrap() instanceof Type &&
                       qq.getIdType().unwrap() instanceof Type) )
                    throw new CompilerError("Types are expected.");
                Type tp = (Type)pp.getIdType().unwrap();
                Type tq = (Type)qq.getIdType().unwrap();
                Class cp = tp.getClass();
                Class cq = tq.getClass();
                if (cp.equals(cq)) {
                    i = tp.toString().compareTo(tq.toString());
                } else {
                    i = cp.getName().compareTo(cq.getName());
                }
                if (i != 0)
                    return i;
            }
            return 0;
        }
    }

    /**
     * A top-level function with a varargs parameter, read at one number of
     * arguments as the expansion rule reads it (overloading.tex, section
     * "Applicability for Functionals with Varargs and Keyword Parameters"): its
     * plain parameters, then one parameter of the varargs type for each further
     * argument.  The dispatch method of that many parameters holds it as a
     * member; its branch makes the varargs array of the further arguments and
     * calls the declaration itself (armCallsVarargsDeclaration).
     */
    public static class VarargsExpansion extends DeclaredFunction {
        private final DeclaredFunction declared;

        public VarargsExpansion(DeclaredFunction declared, int arity) {
            super(expandedAt(declared.ast(), arity));
            this.declared = declared;
            if (_thunk.isNone())
                _thunk = edu.rice.cs.plt.tuple.Option.<edu.rice.cs.plt.lambda.Thunk<edu.rice.cs.plt.tuple.Option<Type>>>some(
                    edu.rice.cs.plt.lambda.SimpleBox.make(declared.getReturnType()));
        }

        /** The declaration, with its varargs parameter. */
        public DeclaredFunction declared() { return declared; }

        /** The number of its plain parameters. */
        public int plainCount() { return declared.parameters().size() - 1; }

        /** The type of each argument that its varargs parameter takes. */
        public Type elementType() {
            List<Param> ps = declared.parameters();
            return ps.get(ps.size() - 1).getVarargsType().unwrap();
        }

        /** Whether f is a top-level function without static parameters whose last
         *  parameter is a varargs parameter.  A call of a generic one calls it
         *  itself (CodeGen.varargsCallDispatches). */
        public static boolean expands(Functional f) {
            if (!(f instanceof DeclaredFunction) || f instanceof VarargsExpansion) return false;
            if (!f.staticParameters().isEmpty()) return false;
            List<Param> ps = f.parameters();
            return !ps.isEmpty() && NodeUtil.isVarargsParam(ps.get(ps.size() - 1));
        }

        private static FnDecl expandedAt(FnDecl d, int arity) {
            com.sun.fortress.nodes.FnHeader h = d.getHeader();
            List<Param> ps = h.getParams();
            Param va = ps.get(ps.size() - 1);
            List<Param> out = new ArrayList<Param>(ps.subList(0, ps.size() - 1));
            Span span = NodeUtil.getSpan(va);
            for (int i = out.size(); i < arity; i++)
                out.add(NodeFactory.makeParam(NodeFactory.makeId(span, va.getName().getText() + "$" + i),
                                              va.getVarargsType().unwrap()));
            com.sun.fortress.nodes.FnHeader nh = new com.sun.fortress.nodes.FnHeader(
                h.getStaticParams(), h.getMods(), h.getName(), h.getWhereClause(), h.getThrowsClause(),
                h.getContract(), out, h.getReturnType());
            return new FnDecl(d.getInfo(), nh, d.getUnambiguousName(), d.getBody(), d.getImplementsUnambiguousName());
        }
    }


    /**
     * The set of functions that are less-specific-than-or-equal to the
     * parameters seen so far, so the parameter seen so far would be legal
     * for any of them.  The goal is to thin this set as more parameters
     * are found, and ultimately to choose the most specific one that
     * remains.
     */
    final Set<TaggedFunctionName> lessSpecificThanSoFar;
    final IdOrOpOrAnonymousName name;
    
    /**
     * The functions, ordered from most to least specific order.
     * This is used to obtain a dispatch order in the presence
     * of generics (it also works when there are no generics).
     */
    TaggedFunctionName[] specificDispatchOrder;
    
    /**
     * This overloaded function may have a member whose signature matches
     * the overloaded function's signature.  If so, the principalMember is not
     * null.
     */
    TaggedFunctionName principalMember;

    /**
     * Every function in the set of overloads is a principal member of a smaller
     * (possibly singleton) overload set.  Overloaded functions need to be
     * compiled for the non-singleton subsets if the overloaded function is
     * exported (i.e., is not specific to a use site in a component).
     * 
     * Note that if the entire set has a principal member, then it also appears
     * in this subset, because that indicates that the principal member
     * (a single function that may be dispatched to) needs a local-mangled name.
     * 
     * Thus, when iterating over the values in this set to generate code,
     * it is necessary to guard against generating code for the outermost
     * overloaded set.
     * 
     * Uses a comparator that takes parameter lists into account.
     */
    private BATree<String, OverloadSet> overloadSubsets =
        new BATree<String, OverloadSet>(DefaultComparator.<String>normal());

    /*
     * The names that the dispatch methods and classes of this set's scope take, which every
     * set of the scope and each of its subsets share (takeNamesIn), keyed as
     * NamingCzar.OverloadNames keys them: each subset's name at its principal member's
     * instance, and the template class names of generic ones (addExtraKeys).  An arm asks it
     * whether its member's own method carries the pawn (NamingCzar.ownName).
     */
    protected NamingCzar.OverloadNames overloadNames = new NamingCzar.OverloadNames();

    /** Makes this set, before it splits, take its names in scope, its scope's other sets' names. */
    public void takeNamesIn(NamingCzar.OverloadNames scope) {
        overloadNames = scope;
    }
    
    /**
     * Used to answer subtype questions.
     */
    final TypeAnalyzer ta;
    final OverloadingOracle oa;

    /**
     * Assuming we have a parent (are not the root of a tree of OverloadSets),
     * what is that parent.
     */
    final OverloadSet parent;
 
    final int paramCount;

    final APIName ifNone;
    final String packageAndClassName;

    /**
     * Which parameter is used to split this set into subsets?
     */
    OverloadSet[] children;
    boolean splitDone;
    
    /* in the event that the overloaded function is generic, these will be non-null after "split" */
    // String PCN = null;

    protected OverloadSet(APIName ifNone, IdOrOpOrAnonymousName name, TypeAnalyzer ta, OverloadingOracle oa,
                          Set<OverloadSet.TaggedFunctionName> lessSpecificThanSoFar,
                          OverloadSet parent, int paramCount) {
        this.ifNone = ifNone;
        this.packageAndClassName = NamingCzar.javaPackageClassForApi(ifNone);
        this.name = name;
        this.ta = ta;
        this.oa = oa;
        this.lessSpecificThanSoFar = lessSpecificThanSoFar;
        this.parent = parent;
        this.paramCount = paramCount;
    }

    

    protected OverloadSet(IdOrOpOrAnonymousName name, TypeAnalyzer ta, OverloadingOracle oa,
                          Set<OverloadSet.TaggedFunctionName> lessSpecificThanSoFar,
                          int paramCount, APIName ifNone) {
        this(ifNone, name, ta, oa, lessSpecificThanSoFar, 
                null, paramCount);
    }

    protected OverloadSet(final APIName apiname, IdOrOpOrAnonymousName name, TypeAnalyzer ta, OverloadingOracle oa, Set<Functional> defs, int n) {

        this(name, ta, oa, Useful.applyToAll(defs, new F<Functional, TaggedFunctionName>() {

            @Override
            public TaggedFunctionName apply(Functional f) {
                return new TaggedFunctionName(apiname, f);
            }
        }), n, apiname);

        // Ensure that they are all the same size.
        for (TaggedFunctionName f : lessSpecificThanSoFar) {
            if (CodeGenerationPhase.debugOverloading >= 2)
                System.err.println("Overload: " + f);
            List<Param> parameters = f.getParameters();
            int this_size = parameters.size();
            if (this_size != paramCount)
                throw new CompilerError("Need to handle variable arg dispatch elsewhere " + name);

        }
    }

    /** Writes the call of f, a member of this set, with the arguments on the stack. */
    protected void invokeParticularMethod(MethodVisitor mv, TaggedFunctionName f) {
        entry(f, null).call(mv);
    }

    /**
     * Creates a subset overload set; one that can be named independently as an overloaded function.
     *
     * @param childLSTSF - "less specific than so far"
     * @param parent TODO
     * @param principalMember
     * @return
     */
    abstract protected OverloadSet makeSubset(Set<TaggedFunctionName> childLSTSF, TaggedFunctionName _principalMember, OverloadSet parent);

    /*
     * The order in which a dispatch method tests arms that no edge orders, as arms whose
     * parameter types exclude each other, so that every compile of one source writes one
     * order: TaggedFunctionName.compareTo, which reads the name, the api and the parameter
     * types as they print; where it finds two arms alike, as two generic declarations that
     * differ only in their static parameters' bounds, their static parameters with their
     * bounds, their return types, then their declarations' places (Span.comparePlaces).  It
     * reads no identity hash and no absolute path.  It must tell every two arms apart, since
     * TopSort.prioritized keeps the waiting arms in a set ordered by it, which holds one of
     * two items that compare alike.
     */
    private static final Comparator<TopSortItemImpl<TaggedFunctionName>> ARM_ORDER =
        new Comparator<TopSortItemImpl<TaggedFunctionName>>() {
            public int compare(TopSortItemImpl<TaggedFunctionName> ia, TopSortItemImpl<TaggedFunctionName> ib) {
                if (ia == ib) return 0;
                TaggedFunctionName a = ia.x;
                TaggedFunctionName b = ib.x;
                int c = a.compareTo(b);
                if (c != 0) return c;
                c = a.tagF.staticParameters().toString().compareTo(b.tagF.staticParameters().toString());
                if (c != 0) return c;
                c = String.valueOf(a.tagF.getReturnType()).compareTo(String.valueOf(b.tagF.getReturnType()));
                if (c != 0) return c;
                c = Span.comparePlaces(a.tagF.getSpan(), b.tagF.getSpan());
                if (c != 0) return c;
                throw new CompilerError("Two arms of a dispatch method that their order cannot tell apart: " + a + " and " + b);
            }
        };

    public void split(boolean computeSubsets) {
        /* First determine if there are any overload subsets.
           This matters because it may affect naming
           of the leaf (single) functions.
         */
        if (CodeGenerationPhase.debugOverloading >= 1)
            System.err.println(
                    Useful.listInDelimiters("Split [" , lessSpecificThanSoFar, "]", "\n      "));


        TopSortItemImpl<TaggedFunctionName>[] pofuns =
            new OverloadSet.POTFN[lessSpecificThanSoFar.size()];
        /* Convert set of dispatch types into something that can be
         * (topologically) sorted. */
        {
            int i = 0;   

            for (TaggedFunctionName f : lessSpecificThanSoFar ) {
                pofuns[i] = new POTFN(f);
                i++;
            }
        }

        Map<TopSortItemImpl<TaggedFunctionName>, Integer> atOrBelow =
            new java.util.IdentityHashMap<TopSortItemImpl<TaggedFunctionName>, Integer>();
        for (int fi = 0; fi < pofuns.length; fi++) {
            TaggedFunctionName f = pofuns[fi].x;
            int i = 1; // for self
            /* Count the number of functions in LSTSF that are more
             * specific than or equal to f.
             * Also record any more-specific-than relationship encountered.
             */
            for (int gi = 0; gi < pofuns.length; gi++) {
                TaggedFunctionName g = pofuns[gi].x;
                if (!(f == g)) {
                    if (fLessSpecThanG(f, g)) {
                        if (CodeGenerationPhase.debugOverloading >= 3)
                            System.err.println(g.toString() + " is <= " + f.toString());
                        i++;
                        pofuns[gi].edgeTo(pofuns[fi]);
                    }
                }
            }
            atOrBelow.put(pofuns[fi], i);
        }

        List<TopSortItemImpl<TaggedFunctionName>> specificFirst;
        try {
            specificFirst = TopSort.prioritized(Arrays.asList(pofuns), ARM_ORDER);
        } catch (CycleInRelation ex) {

            // By their names: the set's own order is by identity hashes, which depend on all that the JVM did.
            List<String> members = new ArrayList<String>();
            for (TopSortItemImpl<TaggedFunctionName> f : pofuns) members.add(f.x.toString());
            Collections.sort(members);
            for (String member : members) System.out.println("# " + member);
            throw new CompilerBug(
"Likely bug in static analysis, apparently malformed overload set not rejected for\n" +
members.get(0) + "\n" +
"Probable cause is a functional method and top level function with same signature.", ex);
        }

        /*
         * The subsets, keyed by their principal members' signatures, made in the dispatch
         * order, from the most specific member to the least.  Where two members have one
         * signature, as a type's declaration and the declaration at that instance of a trait
         * above it, more specific by self alone (FullRange2D's narrowToRange at
         * Range[\(ZZ32,ZZ32)\] and FullRange's), the later subset replaces the earlier: the
         * members at or below the less specific one, which hold those at or below the other;
         * where neither is below the other, the later by ARM_ORDER.  Taken in the order of
         * the members' set, which followed the identity hashes, two compiles of one source
         * keyed either subset (R-1484).
         */
        for (TopSortItemImpl<TaggedFunctionName> item : specificFirst) {
            TaggedFunctionName f = item.x;
            int i = atOrBelow.get(item);
            if (computeSubsets) {

                if (i > 1) {
                    /* There's at least one function more specific than f. */
                    if (i == lessSpecificThanSoFar.size()) {
                        /*
                         * If f is more specific than or equal to every member
                         * of LSTSF, then it is the principal member.
                         */
                        principalMember = f;
                    } else {
                        /* 
                         * There are SOME members of the subset that are more
                         * specific than f; identify those, and create that
                         * subset.  f will be the principal member of the
                         * overloaded function that results.  External (through
                         * API) references to f, must invoke the overloaded
                         * function.
                         */
                        HashSet<TaggedFunctionName> subLSTSF =
                            new HashSet<TaggedFunctionName>();
                        subLSTSF.add(f);
                        for (TaggedFunctionName g : lessSpecificThanSoFar) {
                            if (!(f == g)) {
                                if (fLessSpecThanG(f, g)) {
                                    subLSTSF.add(g);
                                }
                            }
                        }
                        OverloadSet subset = makeSubset(subLSTSF, f, this);
                        subset.overloadSubsets = overloadSubsets;
                        subset.takeItsName();
                    }
                }
            }
        }

        if (computeSubsets) {
            /*
             * After identifying all the subsets (which have principal
             * members), generate their structure.
             */
            for (OverloadSet subset : overloadSubsets.values()) {
                subset.splitInternal(specificFirst);
            }
        }

        if (principalMember != null)
            takeItsName();

        /* Split set into dispatch tree. */
        splitInternal(specificFirst);

    }


    /* Lists this set, which has a principal member, among its scope's under its name at its
       instance, which its dispatch method or class takes. */
    private void takeItsName() {
        String taken = entry(null).nameAtInstance();
        OverloadSet narrower = overloadSubsets.put(taken, this);
        if (narrower != null && lessSpecificThanSoFar.contains(narrower.principalMember)) {
            dispatchedToo.addAll(narrower.dispatchedToo);
            dispatchedToo.add(narrower.principalMember);
        }
        overloadNames.take(taken);
    }

    /* The principal members of the sets below this one whose name this one took.  The members of
       each are among this one's, so this one's dispatch chooses for a call of them too. */
    protected final List<TaggedFunctionName> dispatchedToo = new ArrayList<TaggedFunctionName>();

    private void splitInternal(List<TopSortItemImpl<TaggedFunctionName>> funsInSpecificOrder) {
        if (splitDone)
            return;

        int l = lessSpecificThanSoFar.size();
        
        specificDispatchOrder = new TaggedFunctionName[l];
        {
            int i = 0;

            for (TopSortItemImpl<TaggedFunctionName> tsii_f : funsInSpecificOrder) {
                TaggedFunctionName f = tsii_f.x;
                if (lessSpecificThanSoFar.contains(f))
                    specificDispatchOrder[i++] = f;
            }
        }
        
        if (l == 1) {
            splitDone = true;
            return;
            // If there are no other alternatives, then we are done.
        }
        
        splitDone = true;
    }

    /**
     * Returns true if the parameter list of g is more specific than or equal
     * to the parameter list of f.  If any of g's parameters fails to be more
     * specific than the corresponding parameter of f (using the
     * "tweakedSubtypeTest"), then returns false.
     * 
     * @param f
     * @param g
     * @return
     */
    private boolean fLessSpecThanG(TaggedFunctionName f, TaggedFunctionName g) {
        List<Param> msf_parameters = f.getParameters();
        List<Param> cand_parameters = g.getParameters();
        if (msf_parameters.size() != cand_parameters.size()) {
            throw new CompilerError("Diff length parameter lists, should not be possible");
        }

	//	System.err.println("Is " + g + " more specific than " + f + "?  (Comparing " + g.tagF + " and " + f.tagF + ")");
        boolean result =  oa.lteq(g.tagF, f.tagF);
	//	System.err.println("Answer to: Is " + g + " more specific than " + f + "? " + result);
        return result;
    }

    @Override
    public int compareTo(OverloadSet o) {
        return name.stringName().compareTo(o.name.stringName());
    }

    public IdOrOpOrAnonymousName getName() {
        return name;
    }

    public int getParamCount() {
        return paramCount;
    }

    /**
     * returns the code generation signature for the overloaded function.
     * (separation of concerns problem here -- taking joins of types,
     * and returning a target-platform (i.e., Java) signature).
     *
     * @return
     */
    public String getSignature() {
        return getSignature(-1);
    }
    protected int selfIndex() {
        return -1;
    }

    public String getSignature(int param_to_skip) {
        if (principalMember != null)
            return entry(null).signature();
        return overloadedDomainSig(param_to_skip) + NamingCzar.jvmTypeDesc(getRange(), ifNone, Flatten.Role.RESULT);
    }

    public Type getRange() {
        if (principalMember != null) {
            TaggedFunctionName f = principalMember;
            return STypesUtil.insertStaticParams(normalizeSelfType(f.getReturnType()), f.tagF.staticParameters());
        } else {
        List<Type> typesToJoin = new ArrayList(lessSpecificThanSoFar.size());
        for (TaggedFunctionName f : lessSpecificThanSoFar) {
            List<StaticParam> sparams = f.tagF.staticParameters();
            typesToJoin.add(STypesUtil.insertStaticParams(normalizeSelfType(f.getReturnType()), sparams));
        }
        return join(ta,typesToJoin);
        }
    }

    /**
     * Type-level join that erases to Any if it obtains a Union type.
     *
     * TODO: should really erase to concrete least upper bound in type hierarchy,
     * but that requires extending TypeAnalyzer.
     */
    private static Type join(TypeAnalyzer ta, List<Type> tys) {
        TypeSchemaAnalyzer tsa = new TypeSchemaAnalyzer(ta);

        int l = tys.size();
        Type r = tys.get(0);
        if (l > 1) 
         for (Type rr : tys.subList(1, l)) {
             r = tsa.joinED(r, rr);
         }
            
        //    ta.join(JavaConversions.asIterable(tys));
        if (r instanceof UnionType) {
            r = NodeFactory.makeAnyType(r.getInfo().getSpan());
        }
        return r;
    }

    /**
     * @param ti
     * @return
     */
    private static Type normalizeSelfType(Type ti) {
        if (ti instanceof TraitSelfType)
            ti = ((TraitSelfType)ti).getNamed();
        return ti;
    }

    private static boolean tweakedSubtypeTest(TypeAnalyzer ta, Type sub_type, Type super_type ) {
        sub_type = normalizeSelfType(sub_type);
        super_type = normalizeSelfType(super_type);
        TypeSchemaAnalyzer tsa = new TypeSchemaAnalyzer(ta);
        return tsa.subtypeED(sub_type, super_type);
    }

    private String overloadedDomainSig(int param_to_skip) {
        StringBuilder buf = new StringBuilder();
        buf.append("(");
        int i = 0;
        for (Type t : overloadedDomain()) {
            if (i != param_to_skip)
                buf.append(NamingCzar.jvmTypeDesc(t, ifNone, Flatten.Role.PARAMETERS));
            i++;
        }
        buf.append(")");
        return buf.toString();
   }

    protected List<Type> overloadedDomain() {
        List<Type> res = new ArrayList<Type>(paramCount);
        if (principalMember != null) {
            List<Param> params = principalMember.getParameters();
            List<StaticParam> sparams = principalMember.tagF.staticParameters();
            for (int i = 0; i < paramCount; i++) {
                Param p = params.get(i);
                res.add(sParamTaggedTypeFromParam(p, sparams));
                
            }
        } else  for (int i = 0; i < paramCount; i++) {      
            res.add(overloadedParamType(i));
        }
        return res;
    }

    /**
     * @param p
     * @param sparams
     * @return
     */
    public Type sParamTaggedTypeFromParam(Param p, List<StaticParam> sparams) {
        return STypesUtil.insertStaticParams(
                normalizeSelfType((Type)p.getIdType().unwrap()),
                sparams);
    }

    private Type overloadedParamType(int param) {
        List<Type> typesToJoin = new ArrayList<Type>(lessSpecificThanSoFar.size());
        for (TaggedFunctionName f : lessSpecificThanSoFar) {
            List<Param> params = f.getParameters();
            List<StaticParam> sparams = f.tagF.staticParameters();
            Param p = params.get(param);
            if (! (p.getIdType().unwrap() instanceof Type))
                throw new CompilerError("Type is expected: " + p.getIdType().unwrap());
            typesToJoin.add(
                    sParamTaggedTypeFromParam(p, sparams));
        }
        return join(ta,typesToJoin);
    }

    /**
     * If there is a principal member (occurs in exported overloaded functions,
     * for example) then this could return more exceptions than necessary, for
     * example { IOException, FileNotFoundException }.
     * 
     * For local overloads, principal members need not exist, hence we need the
     * union for the general case.
     * @return
     */
    public String[] getExceptions() {
        HashSet<Type> exceptions = new HashSet<Type>();
        for (TaggedFunctionName f : lessSpecificThanSoFar) {
            List<Type> f_exceptions = f.getThrownTypes();
            exceptions.addAll(f_exceptions);
        }
        String[] string_exceptions = new String[exceptions.size()];
        int i = 0;
        for (Type e : exceptions) {
            string_exceptions[i++] = NamingCzar.jvmTypeDesc(e, ifNone, Flatten.Role.CLASS);
        }
        return string_exceptions;
    }
    
    protected String generateClosureTableName(TaggedFunctionName f) {
        //throw new CompilerError("need to determine naming scheme for function instantiated closure tables");
        return Naming.cacheTableName(f.tagF.unambiguousName().getText());
    }
    
    protected String generateClosureTableOwner(TaggedFunctionName f) {
        //throw new CompilerError("need to determine naming scheme for function instantiated closure tables");
        return NamingCzar.javaPackageClassForApi(f.tagA);
    }
    
    protected TaggedFunctionName getFunctionToCall(TaggedFunctionName f) {
        return f;
    }
    
    
    
    /**
     * Provides information about the static type and structure of the static 
     * type of a parameter to a function in an overload.
     * 
     * @author dr2chase, kbn
     */
    static class TypeStructure {
        /** If not generic, this is the Java type (boxed)
         * that the actual parameter must satisfy,
         * according to the variance.
         */
        final String fullname;
        
        /**
         * If generic, this is the stem; the stem must match, and then
         * the parameters must match appropriately.
         */
        final String rttiStem;
        
        /** static type parameters.
         *  IF NULL, this is a VarType node, to be stored in local localIndex
         *  when evaluated at runtime during dispatch.
         */
        final TypeStructure[] staticParameters;
        
        /** index of local to store corresponding type (VarType or generic)*/
        final int localIndex;
        
        /** next index after this node and all of its descendants. */
        final int successorIndex;
        
        /** What variance applies to this node?
         *  1 = co, 0 = in, -1 = contra
         */
        final int variance;
        public static final int COVARIANT = 1;
        public static final int INVARIANT = 0;
        public static final int CONTRAVARIANT = -1;
        
        /** flag indicating whether this type structure
         *  represents a type variable, or there exists
         *  a type variable nested inside this type structure
         *  Used to determine if inference is needed
         */
        final boolean containsTypeVariables;
        
        /**
         * If true, then the type in question is an object, and a faster type
         * check is possible.  This is NYI plumbing for an obvious and probably
         * helpful optimization.
         */
        final boolean isObject;
        
        public TypeStructure(String fullname, String stem, TypeStructure[] parameters,
                int localIndex, int successorIndex, int variance,
                boolean containsTypeVariables, boolean isObject) {
            super();
            this.fullname = fullname;
            this.rttiStem = stem;
            this.staticParameters = parameters;
            this.localIndex = localIndex;
            this.successorIndex = successorIndex;
            this.variance = variance;
            this.containsTypeVariables = containsTypeVariables;
            this.isObject = isObject;
        }
        void emitInstanceOf(MethodVisitor mv, Label if_fail, boolean value_cast)  {            
            
            if ( !containsTypeVariables ) {
                /* easy case, no type variables = no inference */
                emitInstanceOfNG(mv, if_fail, value_cast); // helpful for debugging

            } else { // has generic type variable
                
                boolean elementsTested = value_cast && emitPlainElementsInstanceOf(mv, if_fail);
                if (value_cast) {
                    // convert value to its type.
                    // invokeinterface Any.getRTTI()
                    mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, Naming.ANY_TYPE_CLASS, Naming.RTTI_GETTER, Naming.STATIC_PARAMETER_GETTER_SIG);
                }
                
                if (staticParameters == null) {
                    // VarType case -- leaf occurrence of static parameter
                    // TODO need to check bound on type against generic decl.
                    mv.visitVarInsn(Opcodes.ASTORE, localIndex);

                } else {
                    //RTTI on the top of the stack
                    String RTTIinterface = Naming.stemInterfaceToRTTIinterface(this.rttiStem); //might actually be a class in cases of Arrow and Tuple RTTIs
                    Label ahead = new Label();
                    
                    //DUP RTTI
                    mv.visitInsn(Opcodes.DUP);
                    
                    //check that the RTTI matches what we're looking for
                    mv.visitTypeInsn(Opcodes.INSTANCEOF, RTTIinterface);
                    
                    //if not, pop and try the next match
                    mv.visitJumpInsn(Opcodes.IFNE, ahead);
                    mv.visitInsn(Opcodes.POP);
                    mv.visitJumpInsn(Opcodes.GOTO, if_fail);
                    
                    //if so, store the RTTI for possible inferences
                    mv.visitLabel(ahead);
                    mv.visitTypeInsn(Opcodes.CHECKCAST, RTTIinterface);
                    mv.visitVarInsn(Opcodes.ASTORE, localIndex);
                    
                    //recursive check on static parameters
                    int i = Naming.STATIC_PARAMETER_ORIGIN;
                    for (TypeStructure p : staticParameters) {
                        if (elementsTested && !p.containsTypeVariables) {
                            i++;
                            continue;
                        }
                        mv.visitVarInsn(Opcodes.ALOAD, localIndex);
                        String method_name =
                            Naming.staticParameterGetterName(rttiStem, i);
                        if (RTTIinterface.endsWith(Naming.RTTI_INTERFACE_SUFFIX))
                            mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, RTTIinterface, method_name, Naming.STATIC_PARAMETER_GETTER_SIG);
                        else // ends in RTTI_CLASS_SUFFIX - invoke virtual
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, RTTIinterface, method_name, Naming.STATIC_PARAMETER_GETTER_SIG);
                        // get parameter
                        p.emitInstanceOf(mv, if_fail, false); //, top_level_invariants);
                        i++;
                    }
                }
            }
        }

        /*
         * Where this is a tuple type with elements that name no type variable, tests each of
         * them on the element of the value on the stack, which it leaves there.  The tuple's
         * class, which tells the other elements' types, names the types at which the tuple was
         * made, and an element's run-time type can lie below.  False where it tests nothing.
         */
        private boolean emitPlainElementsInstanceOf(MethodVisitor mv, Label if_fail) {
            boolean plain = false;
            if (fullname.startsWith(Naming.TUPLE_OX))
                for (TypeStructure p : staticParameters) plain = plain || !p.containsTypeVariables;
            if (!plain) return false;
            String tuple = InstantiatingClassloader.anyTupleName(staticParameters.length);
            mv.visitVarInsn(Opcodes.ASTORE, localIndex);
            mv.visitVarInsn(Opcodes.ALOAD, localIndex);
            mv.visitTypeInsn(Opcodes.INSTANCEOF, tuple);
            mv.visitJumpInsn(Opcodes.IFEQ, if_fail);
            for (int i = 0; i < staticParameters.length; i++) {
                if (staticParameters[i].containsTypeVariables) continue;
                mv.visitVarInsn(Opcodes.ALOAD, localIndex);
                mv.visitTypeInsn(Opcodes.CHECKCAST, tuple);
                mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, tuple, InstantiatingClassloader.TUPLE_OBJECT_ELT_PFX + (Naming.TUPLE_ORIGIN + i),
                                   "()" + Naming.internalToDesc(Naming.ANY_TYPE_CLASS));
                staticParameters[i].emitInstanceOf(mv, if_fail, true);
            }
            mv.visitVarInsn(Opcodes.ALOAD, localIndex);
            return true;
        }

        /**
         * @param mv
         * @param if_fail
         * @param value_cast
         */
        public void emitInstanceOfNG(MethodVisitor mv, Label if_fail,
                boolean value_cast) {
            if (value_cast) {
                InstantiatingClassloader.generalizedInstanceOf(mv, fullname);
                // Branch ahead if failure
            } else {
                
                // TOS is a Fortress RTTI
                // must check if the type extends the target type.
                // tricky cases are Arrow and Tuple.
                // getstatic fullname.RTTI
                // swap
                // invokevirtual RTTI.runtimeSupertypeOf
                // A payload object's RTTI is a static field of the object's class; descriptors name its payload class.
                String rttiOwner = NamingCzar.payloadObjectClassOfPayload(fullname);
                mv.visitFieldInsn(Opcodes.GETSTATIC, rttiOwner != null ? rttiOwner : fullname, Naming.RTTI_FIELD, Naming.RTTI_CONTAINER_DESC);
                mv.visitInsn(Opcodes.SWAP);
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
            }
            mv.visitJumpInsn(Opcodes.IFEQ, if_fail);
        }
    }
    
    /**
     * A literal size inside a parameter type.  TOS is the size descriptor the
     * enclosing getter returned; the arm applies only if it is this literal's.
     */
    static class SizeLiteralStructure extends TypeStructure {
        SizeLiteralStructure(String literal, int localIndex, int variance) {
            super(literal, literal, null, localIndex, localIndex + 1, variance, false, false);
        }
        void emitInstanceOf(MethodVisitor mv, Label if_fail, boolean value_cast) {
            MethodInstantiater.sizeReference(mv, fullname);
            mv.visitInsn(Opcodes.SWAP);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE,
                    Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
            mv.visitJumpInsn(Opcodes.IFEQ, if_fail);
        }
    }

    static class SelfTypeStructure extends TypeStructure {
        final TypeStructure chainee; 
        public SelfTypeStructure(String fullname, String stem,
                TypeStructure[] parameters, int localIndex, int successorIndex,
                int variance, boolean containsTypeVariables, boolean isObject,
                TypeStructure chained) {
            super(fullname, stem, parameters, localIndex, successorIndex, variance,
                    containsTypeVariables, isObject);
            chainee = chained;
        }
        void emitInstanceOf(MethodVisitor mv, Label if_fail, boolean value_cast)  {
            Label pop_then_fail = new Label();
            Label second_arm = new Label();
            mv.visitInsn(Opcodes.DUP);
            chainee.emitInstanceOf(mv, pop_then_fail, value_cast);
            mv.visitJumpInsn(Opcodes.GOTO, second_arm);
            mv.visitLabel(pop_then_fail);
            mv.visitInsn(Opcodes.POP);
            mv.visitJumpInsn(Opcodes.GOTO, if_fail);
            mv.visitLabel(second_arm);
            super.emitInstanceOf(mv, if_fail, value_cast);
            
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
    TypeStructure makeTypeStructure(Type t, MultiMap<String, TypeStructure> spmap,
            int variance, int storeAtIndex,
            List<StaticParam> staticParams,
            Functional eff) {
        String fullname = NamingCzar.jvmTypeDesc(t, ifNone, Flatten.Role.CAST_TARGET);
        String rttiStem = null;
        TypeStructure[] parameters = null;
        int[] variances = null;
        List<Type> type_elements = null;
        Map<Integer, String> size_literals = new HashMap<Integer, String>();
        boolean hasTypeVariables = false;
        boolean isVarType = false;
        boolean isObject = false;
        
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
            variances = arrayOfInt(l, ProjectProperties.DISABLE_CONTRAVARIANCE ? 0 : -variance);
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
            for (StaticArg sta : tt_sa) {
                if (sta instanceof OpArg) {
                    tt_sa_oprs.add(((OpArg) sta).getId().getText());
                } else {
                    tt_sa_no_oprs.add(sta);
                }
            }
            rttiStem = CodeGen.stemFromId(tt_id,packageAndClassName);
            rttiStem = Naming.oprArgAnnotatedRTTI(rttiStem, tt_sa_oprs);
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
                    } else if (sta instanceof IntArg && ((IntArg) sta).getIntVal() instanceof IntBase) {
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
            
            return new TypeStructure(fullname, rttiStem, parameters, storeAtIndex, next_index, variance, hasTypeVariables, isObject);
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
                    TraitType tt = atItsOperators(dm, NodeFactory.makeTraitTypeFromParams(declaringTrait(dm), dm.traitStaticParameters()));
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
            return new TypeStructure(fullname, rttiStem, parameters, storeAtIndex, storeAtIndex+1, variance, hasTypeVariables, isObject);
        }        
    }
    
    public static TypeStructure makeParamTypeStructure(StaticParam sp, int index, int variance) {
        String name = sp.getName().getText();
        //type structures representing static type parameters always have type variables in them
        return new TypeStructure(name, name, null, index, index+1, variance, true, false);
    }

    /**
     * @param size
     * @param initial
     */
    private int[] arrayOfInt(int size, int initial) {
        int[] variances = new int[size];
        Arrays.fill(variances, initial);
        return variances;
    }
    
    protected List<StaticParam> templateStaticParams() {
        return principalMember == null ? null : staticParametersOf(principalMember.tagF);
    }

    protected StaticTypeReplacer atTemplateParams(TaggedFunctionName f) {
        List<StaticParam> tsp = templateStaticParams();
        List<StaticParam> fsp = staticParametersOf(f.getF());
        if (tsp == null || fsp == null || tsp.size() != fsp.size()
            || !callersPrincipal(f) &&
               (!(f.getF() instanceof DeclaredFunction) || !(principalMember.getF() instanceof DeclaredFunction)))
            return null;
        List<StaticArg> args = new ArrayList<StaticArg>();
        for (StaticParam sp : tsp) {
            if (!(sp.getKind() instanceof KindType) && !callersPrincipal(f)) return null;
            args.add(STypesUtil.staticParamToArg(sp));
        }
        StaticTypeReplacer atT = new StaticTypeReplacer(fsp, args);
        return f.equals(principalMember) || boundsHold(fsp, atT, args) ? atT : null;
    }

    /* Whether the template's static parameters, args, meet the bounds of the arm's, fsp:
       where one does not, the arm runs at the values' types, and its bounds are tested. */
    private boolean boundsHold(List<StaticParam> fsp, StaticTypeReplacer atT, List<StaticArg> args) {
        TypeAnalyzer inTemplate = ta.extendJ(templateStaticParams(),
                edu.rice.cs.plt.tuple.Option.<com.sun.fortress.nodes.WhereClause>none());
        for (int i = 0; i < fsp.size(); i++)
            for (BaseType b : fsp.get(i).getExtendsClause())
                if (!(args.get(i) instanceof TypeArg)
                    || !inTemplate.lteq(((TypeArg) args.get(i)).getTypeArg(), atT.replaceIn(b)))
                    return false;
        return true;
    }

    /*
     * Whether f is the principal member of a caller's overload set, the declaration that the
     * checker chose.  It runs at the call's static arguments, those of the template, whatever
     * their kinds; and where another component declares it, this one can name no table of its
     * instances.
     */
    protected boolean callersPrincipal(TaggedFunctionName f) {
        return false;
    }

    /**
     * What an arm of this set calls for its member f: f's own method, at the static arguments
     * at, or at its own static parameters, where at is null.
     */
    protected Entry entry(TaggedFunctionName f, List<StaticArg> at) {
        return Entry.of(new FnNameInfo(f.tagF, f.tagA), Entry.Place.FUNCTION, at).own(overloadNames);
    }

    /*
     * The static argument that a call of this set's template gives the static parameter sp of
     * the arm f, the one at its place, where f has as many static parameters of its own as the
     * principal member; else null.  An arm takes it where none of its parameters' types names
     * sp, so that no argument tells it.
     */
    protected StaticArg calledWith(TaggedFunctionName f, StaticParam sp) {
        List<StaticParam> called = templateStaticParams();
        int own = ownStaticParams(f), place = f.tagF.staticParameters().indexOf(sp) - firstOwnStaticParam();
        return called != null && called.size() == own && 0 <= place && place < own && sp.getKind().equals(called.get(place).getKind())
            ? STypesUtil.staticParamToArg(called.get(place)) : null;
    }

    /* How many of the static parameters of the closure f, from firstOwnStaticParam on, its declaration has. */
    protected int ownStaticParams(TaggedFunctionName f) {
        return f.tagF.staticParameters().size();
    }
    protected int firstOwnStaticParam() {
        return 0;
    }

    /* The name of the type that declares the generic method whose closure f is, as this component names it. */
    protected Id declaringTrait(Method f) {
        return NodeFactory.makeId(f.declaringApi(), f.declaringTrait());
    }

    /* The type tt, which declares the generic method whose closure f is, with its operator arguments as this component's type has them. */
    protected TraitType atItsOperators(Method f, TraitType tt) {
        return tt;
    }

    public boolean hasPrincipalMember() {
        return principalMember != null;
    }

    /**
     * The entry of the dispatch method that members, some of this set's, have as one function: the
     * one that this set, or a subset of it, has at the member that is less specific than each
     * other one.  It dispatches among whatever else of this set is more specific than that member
     * too, as a call of the member does.  Null where there is no such member, or nothing below it.
     */
    public Entry entryAmong(java.util.Collection<TaggedFunctionName> members, List<StaticArg> at) {
        for (OverloadSet s : getOverloadSubsets().values())
            if (s.principalMember != null && members.contains(s.principalMember)
                && s.lessSpecificThanSoFar.containsAll(members))
                return s.entry(at);
        return null;
    }

    /**
     * The entry of this set, which has a principal member: its dispatch method takes the
     * place of the principal member's, under the set's name, in the component that writes it.
     */
    public Entry entry(List<StaticArg> at) {
        return Entry.of(new FnNameInfo(principalMember.tagF, principalMember.tagA), Entry.Place.FUNCTION, at)
            .named(NamingCzar.javaPackageClassForApi(ifNone), name.stringName());
    }

    public void generateCall(MethodVisitor mv, int firstArgIndex, int one_if_method_closure) {
        if (!splitDone) {
            throw new CompilerError("Must split overload set before generating call(s)");
        }
        int l = specificDispatchOrder.length;

        TaggedFunctionName[] functionsToCall = new TaggedFunctionName[l];
        for(int i = 0; i < l; i++) {
            functionsToCall[i] = getFunctionToCall(specificDispatchOrder[i]);
        }
        
        //  create type structures for parameter types.
        TypeStructure[][] type_structures = new TypeStructure[l][];
        MultiMap[] spmaps = new MultiMap[l];
        TypeStructure[] return_type_structures = new TypeStructure[l];
        TupleType[] tuple_arms = new TupleType[l];
        boolean[] element_arms = new boolean[l];
        /* The number of JVM parameters of this dispatch method.  A member's parameter of a
         * tuple type is its elements, one JVM parameter each, so a dispatch method whose
         * descriptor is such a member's takes the elements; one whose members' parameter
         * types join to another type takes the tuple as one value. */
        int dispatchArgCount = Flatten.parameterCount(getSignature(selfIndex()));

        for (int i = 0; i < l; i++) {
            TaggedFunctionName f = functionsToCall[i];
            Functional eff = f.getF();
            List<Param> parameters = f.getParameters();
            MultiMap<String, TypeStructure> spmap = new MultiMap<String, TypeStructure>();
            spmaps[i] = spmap;
            List<StaticParam> staticParams = staticParametersOf(f.getF());
            StaticTypeReplacer atT = atTemplateParams(f);
            if (atT != null) staticParams = null;

            Type rt = oa.getRangeType(eff);
            if (atT != null) rt = atT.replaceIn(rt);
            // Nothing reads a result's structure yet, and a union or an intersection has none.
            if (!STypesUtil.holdsJoinOrMeet(rt))
                return_type_structures[i] = makeTypeStructure(rt,null, 1, 0, staticParams, eff);

            // skip parameters -- no 'this' for ordinary functions

            Type domain = oa.getDomainType(eff);
            if (parameters.size() == 1 && dispatchArgCount == 1 &&
                    (NamingCzar.spreadsTuple(domain, Flatten.Role.PARAMETERS) || NodeUtil.isVoidType(domain))) {
                /* The member's one parameter is a tuple, or ().  Its own method takes
                 * the tuple's elements, one JVM parameter each, and none for (), but
                 * this dispatch method takes one value: the arm tests that value as
                 * the tuple, or as (), and the call below passes its elements
                 * (CodeGen.pushTupleElements), or nothing. */
                TupleType tt = (TupleType) domain;
                if (atT != null) tt = (TupleType) atT.replaceIn(tt);
                tuple_arms[i] = tt;
                type_structures[i] = new TypeStructure[] {
                    makeTypeStructure(tt, spmap, 1, parameters.size(), staticParams, eff) };
            } else if (parameters.size() == 1 && domain instanceof TupleType) {
                /* This dispatch method takes the tuple's elements: the arm tests
                 * each at its argument's local, as the call below loads it.  A lone
                 * varargs parameter, which no role spreads, comes here too, and a lone
                 * () where this dispatch method takes no argument. */
                element_arms[i] = true;
                TupleType tt = (TupleType) oa.getDomainType(eff);
                List<Type> tl = tt.getElements();
                int storeAtIndex = tl.size() ; // DRC back this out + firstArgIndex;
                // little dubious here, not sure we are getting the
                // right type structures for generic methods.  what about 'self'
                TypeStructure[] f_type_structures = new TypeStructure[tl.size()];
                type_structures[i] = f_type_structures;
                
                for (int j = 0; j < tl.size(); j++) {
                    Type t = STypesUtil.insertStaticParams(tl.get(j), tt.getInfo().getStaticParams());
                    if (atT != null) t = atT.replaceIn(t);
                    TypeStructure type_structure = makeTypeStructure(t, spmap, 1, storeAtIndex, staticParams, eff);
                    f_type_structures[j] = type_structure;
                    storeAtIndex = type_structure.successorIndex;
                }
                
            } else {
            
                int storeAtIndex = parameters.size() ; // DRC back this out + firstArgIndex;
                TypeStructure[] f_type_structures = new TypeStructure[parameters.size()];
                type_structures[i] = f_type_structures;
    
                int self = f != specificDispatchOrder[i] ? Naming.NO_SELF : selfIndex();
                for (int j = 0; j < parameters.size(); j++) {
                    if (j != self) {
                        Type t = oa.getParamType(eff,j);
                        if (atT != null) t = atT.replaceIn(t);
                        TypeStructure type_structure = makeTypeStructure(t, spmap, 1, storeAtIndex, staticParams, eff);
                        f_type_structures[j] = type_structure;
                        storeAtIndex = type_structure.successorIndex;
                    }
                }
            }
        }

        
        
        for (int i = 0; i < l; i++) {
            TaggedFunctionName f = functionsToCall[i];
            TypeStructure[] f_type_structures = type_structures[i];                
            Label lookahead = null;
            boolean infer = false;

            List<StaticParam> staticParams = staticParametersOf(f.getF());
            boolean last_case = i == l-1;


            /* Trust the static checker; no need to verify
             * applicability of the last one.
             * Also, static parameters will be provided by static checker for the last one
             */
            // Will need lookahead for the next one.
            lookahead = new Label();

            // if this was a generic method that needs inference, we need to include the receiver argument
            // in the inference even if the firstArgIndex is 1 so that we can include it in inference
            // and dispatch
            //KBN-WIP is there a cleaner way to do this?
            /* A generic method's closure takes self first and then the other arguments, wherever its declaration has self. */
            boolean closure = f != specificDispatchOrder[i];
            int self = closure ? Naming.NO_SELF : selfIndex();
            int offset = (element_arms[i] || !closure) ? firstArgIndex : 0; 

            for (int j = 0; j < f_type_structures.length; j++) {
                if (j != self) {
                    //inference needed if the type structure contains generics TODO: do generics not appearing in the parameters make sense?  probably not, but might need to deal with them.
                    if (f_type_structures[j].containsTypeVariables)
                        infer = true;
                }
            }

            if (infer || !last_case)
                for (int j = 0; j < f_type_structures.length; j++) {
                    // Load actual parameter
                    if (j != self) {
                        mv.visitVarInsn(Opcodes.ALOAD, closure ? j : argumentLocal(j, offset));
                        f_type_structures[j].emitInstanceOf(mv, lookahead, true);
                    }
                }

            
            //Runtime inference for some cases
            if (infer) {
                @SuppressWarnings("unchecked")
                MultiMap<String,TypeStructure> staticTss = spmaps[i];
                
                int localCount = f_type_structures[f_type_structures.length-1].successorIndex; //counter for use storing stuff such as lower bounds
                
                //create type structures for lower bounds
                Map<StaticParam,TypeStructure> lowerBounds = new HashMap<StaticParam,TypeStructure>(); 
                for (StaticParam sp : staticParams) lowerBounds.put(sp,makeParamTypeStructure(sp,localCount++,TypeStructure.COVARIANT));
                
                //gather different types of bounds into Multimaps for use later
                MultiMap<StaticParam,StaticParam> relativeLowerBounds = new MultiMap<StaticParam,StaticParam>();  //form X :> Y
                MultiMap<StaticParam,Type> genericUpperBounds = new MultiMap<StaticParam,Type>(); //form X <: GenericStem[\ ... \] where Y appears in ...
                MultiMap<StaticParam,Type> concreteUpperBounds = new MultiMap<StaticParam,Type>(); //form X <: T where T contains no type variables
                for (int outer = 0; outer < staticParams.size(); outer++) {
                    StaticParam outerSP = staticParams.get(outer);
                    // a size has no bound its descriptor could meet, so its extends clause is skipped
                    if (outerSP.getKind() instanceof KindNat || outerSP.getKind() instanceof KindInt) continue;
                    for (BaseType bt : outerSP.getExtendsClause()) {
                        if (bt instanceof VarType) {  // outerSP <: bt so outerSP will provide a lower bound on BT
                            String varName = ((VarType) bt).getName().getText();
                            boolean found = false;
                            for (int inner = 0; inner < outer && !found; inner++) {
                                StaticParam innerSP = staticParams.get(inner);
                                if (varName.equals(innerSP.getName().getText())) {
                                    relativeLowerBounds.putItem(innerSP, outerSP); // outerSP provides a lower bound on innerSP
                                    found = true;
                                }
                            }
                            if (!found) throw new CompilerError("Bad Scoping of static parameters found during runtime inference codegen:" + 
                                                                            varName + " not declared before used in a bound");
                        } else if (bt instanceof AnyType) { //figure out if concrete or generic
                            //do nothing - no need to add meaningless upper bound
                        } else if (bt instanceof NamedType) {
                            if (isGeneric(bt)) 
                                genericUpperBounds.putItem(outerSP, bt);
                            else
                                concreteUpperBounds.putItem(outerSP, bt);
                        }
                    }
                }
                
                
                //infer and load RTTIs
                for (int j = 0; j < staticParams.size(); j++) {  
                    StaticParam sp = staticParams.get(staticParams.size() - 1 - j);  //reverse order due to left to right scoping
                    Set<TypeStructure> instances = staticTss.get(sp.getName().getText());                    
                    

                    
                    //sort static parameters by their variance and put into
                    //arrays using their local variable number
                    List<Integer> invariantInstances = new ArrayList<Integer>();
                    List<Integer> covariantInstances = new ArrayList<Integer>();
                    List<Integer> contravariantInstances = new ArrayList<Integer>();
                    if (instances != null) for (TypeStructure ts: instances) {
                        switch (ts.variance) {
                        case TypeStructure.INVARIANT:
                              invariantInstances.add(ts.localIndex);
                              break;
                        case TypeStructure.CONTRAVARIANT:
                              contravariantInstances.add(ts.localIndex);
                              break;
                        case TypeStructure.COVARIANT:
                              covariantInstances.add(ts.localIndex);
                              break;
                        default:
                            throw new CompilerError("Unexpected Variance on TypeStructure during " +
                            		"generic instantiation analysis for overload dispatch");
                        }
                    }
                    /* The places in the parameters' order, by their locals: instances is a set
                     * that iterates in the order of the TypeStructures' identity hashes, so that
                     * two compiles chose another first place and compared the others in another
                     * order (R-996). */
                    Collections.sort(invariantInstances);
                    Collections.sort(covariantInstances);
                    Collections.sort(contravariantInstances);
                    
                    // if any invariant instances, we must use that RTTI and check that 
                    //1) any other invariant instances are the same type (each subtypes the other)
                    //2) any covariant instances are subtypes of the invariant instance
                    //3) any contravariant instances are supertypes of the invariant instance
                    if (invariantInstances.size() > 0) {
                        
                        //a valid instantiation must use the runtime type
                        //of all invariant instances (which must all be the same)
                        //thus, wlog, we can use the first invariant instance
                        int RTTItoUse = invariantInstances.get(0); 
                        
                        //1) for each other invariant instance, they must be the same
                        //which we test by checking that each subtypes the other
                        for (int k = 1; k < invariantInstances.size(); k++) {
                            int RTTIcompare = invariantInstances.get(k);
                            //RTTItoUse.runtimeSupertypeOf(RTTIcompare)
                            mv.visitVarInsn(Opcodes.ALOAD,RTTItoUse);
                            mv.visitVarInsn(Opcodes.ALOAD, RTTIcompare);
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                            mv.visitJumpInsn(Opcodes.IFEQ, lookahead);  //if false fail
                            //RTTIcompare.runtimeSupertypeOf(RTTItoUse)
                            mv.visitVarInsn(Opcodes.ALOAD, RTTIcompare);
                            mv.visitVarInsn(Opcodes.ALOAD, RTTItoUse);
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                            mv.visitJumpInsn(Opcodes.IFEQ, lookahead);  //if false fail
                        }
                        
                        //2) for each covariant instance, the runtime type (RTTIcompare) must be a
                        // subtype of the instantiated type (RTTItoUse)
                        for (int RTTIcompare : covariantInstances) {
                            //RTTItoUse.runtimeSupertypeOf(RTTIcompare)
                            mv.visitVarInsn(Opcodes.ALOAD,RTTItoUse);
                            mv.visitVarInsn(Opcodes.ALOAD, RTTIcompare);
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                            mv.visitJumpInsn(Opcodes.IFEQ, lookahead); //if false fail
                        }
                        
                        //3) for each contravariant instance, the instantiated type (RTTItoUse) must be a 
                        // subtype of the runtime type (RTTIcompare)
                        for (int RTTIcompare : contravariantInstances) {
                            //RTTIcompare.runtimeSupertypeOf(RTTItoUse)
                            mv.visitVarInsn(Opcodes.ALOAD, RTTIcompare);
                            mv.visitVarInsn(Opcodes.ALOAD,RTTItoUse);
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                            mv.visitJumpInsn(Opcodes.IFEQ, lookahead); //if false fail
                        }
                        
                        //check lower bounds given by other variables
                        Set<StaticParam> relativeLB = relativeLowerBounds.get(sp);
                        if (relativeLB != null) for (StaticParam lb : relativeLB) {
                            //RTTItoUse.runtimeSupertypeOf(otherLB)
                            int otherOffset = lowerBounds.get(lb).localIndex;
                            mv.visitVarInsn(Opcodes.ALOAD,RTTItoUse);
                            mv.visitVarInsn(Opcodes.ALOAD, otherOffset);
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                            mv.visitJumpInsn(Opcodes.IFEQ, lookahead); //if false fail
                        }
                        
                        //verify meets upper bounds
                        Set<Type> concreteUB = concreteUpperBounds.get(sp);
                        if (concreteUB != null) for (Type cub : concreteUB) {
                            //transform into RTTI
                            generateRTTIfromStaticType(mv, cub);
                            mv.visitVarInsn(Opcodes.ALOAD,RTTItoUse);
                            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                            mv.visitJumpInsn(Opcodes.IFEQ, lookahead); //if false fail
                        }
                        
                        //generate more bounds for generic upper bounds
                        Set<Type> genericUB = genericUpperBounds.get(sp);
                        if (genericUB != null) for( Type gub : genericUB) {
                            TypeStructure newTS = makeTypeStructure(gub,staticTss,TypeStructure.COVARIANT,localCount,staticParams, null);
                            localCount = newTS.successorIndex;
                            mv.visitVarInsn(Opcodes.ALOAD, RTTItoUse);
                            newTS.emitInstanceOf(mv, lookahead, false); //fail if RTTItoUse doesn't have this structure
                        }
                        
                        
                        //checks out, so store the RTTI we will use into the lower bound for this parameter
                        mv.visitVarInsn(Opcodes.ALOAD,RTTItoUse);
                        int index = lowerBounds.get(sp).localIndex;
                        mv.visitVarInsn(Opcodes.ASTORE, index);
                        
                    } else if (contravariantInstances.size() == 0) { //we can do inference for covariant-only occurrences
                         
                        boolean started = false;
                        StaticArg called = instances == null || instances.isEmpty() ? calledWith(functionsToCall[i], sp) : null;
                        if (called != null) {
                            started = true;
                            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.magicInterpClass,
                                    Naming.opForString(MethodInstantiater.RTTI_METHOD, NamingCzar.instantiatedGenericDecoration(Useful.list(called), ifNone)),
                                    "()" + Naming.RTTI_CONTAINER_DESC);
                        } else if (covariantInstances.size() > 0) {
                            started = true;
                            mv.visitVarInsn(Opcodes.ALOAD, covariantInstances.get(0));
                           
                            for (int k = 1; k < covariantInstances.size(); k++ ) {
                                mv.visitVarInsn(Opcodes.ALOAD, covariantInstances.get(k));
                                //TODO: allow unions
                                joinStackNoUnion(mv,lookahead); //fails if cannot join w/o union
                            }
                        } 
                        
                        //incorporate lower bounds 
                        Set<StaticParam> relativeLB = relativeLowerBounds.get(sp);
                        if (relativeLB != null) for (StaticParam lb : relativeLB) {
                            mv.visitVarInsn(Opcodes.ALOAD, lowerBounds.get(lb).localIndex);
                            if (started) { //join it in
                                //TODO: allow unions
                                joinStackNoUnion(mv,lookahead);
                           } else { //start with this lower bound
                               started = true;
                           }
                        }
                        
                        if (started) { 
                            
                            //verify meets upper bounds
                            Set<Type> concreteUB = concreteUpperBounds.get(sp);
                            if (concreteUB != null) for (Type cub : concreteUB) {
                                Label cleanup = new Label();
                                Label next = new Label();
                                
                                mv.visitInsn(Opcodes.DUP);
                                generateRTTIfromStaticType(mv, cub);  //transform concrete bound into RTTI
                                mv.visitInsn(Opcodes.SWAP);  // LB <: CUB
                                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                                mv.visitJumpInsn(Opcodes.IFEQ, cleanup);
                                mv.visitJumpInsn(Opcodes.GOTO, next);
                                mv.visitLabel(cleanup);
                                mv.visitInsn(Opcodes.POP);
                                mv.visitJumpInsn(Opcodes.GOTO, lookahead);
                                mv.visitLabel(next);
                            }
                            
                            //checks out, so store to lower bound of sp
                            int index = lowerBounds.get(sp).localIndex;
                            mv.visitVarInsn(Opcodes.ASTORE, index);
                            
                            //generate more bounds for generic upper bounds
                            Set<Type> genericUB = genericUpperBounds.get(sp);
                            if (genericUB != null) for( Type gub : genericUB) {
                                TypeStructure newTS = makeTypeStructure(gub,staticTss,TypeStructure.COVARIANT,localCount,staticParams, null);
                                localCount = newTS.successorIndex;
                                mv.visitVarInsn(Opcodes.ALOAD, index);
                                newTS.emitInstanceOf(mv, lookahead, false); //fail if candidate doesn't have this structure
                            }
                            
                        } else {
                            //Bottom is ok - no need to check upper bounds
                            //or generate lower bounds
                            mv.visitFieldInsn(Opcodes.GETSTATIC, Naming.RT_VALUES_PKG + "VoidRTTI", Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
                            int index = lowerBounds.get(sp).localIndex;
                            mv.visitVarInsn(Opcodes.ASTORE, index);
                        
                        }
    
                    } else { //otherwise, we might need to do inference which is not implemented yet
                        throw new CompilerError("non-invariant inference with contravariance not implemented");
                    }
                }
                
                //load instance cache table to avoid classloader when possible
                String tableName = this.generateClosureTableName(specificDispatchOrder[i]); //use original function for table name
                String tableOwner = this.generateClosureTableOwner(specificDispatchOrder[i]);
                mv.visitFieldInsn(Opcodes.GETSTATIC, tableOwner, tableName, Naming.CACHE_TABLE_DESC);
                
                //load template class name
                mv.visitLdcInsn(entry(specificDispatchOrder[i], null).templateClass());
                
                String ic_sig;
                if (staticParams.size() > 6) { //use an array
                   //load the function: RThelpers.loadClosureClass:(BAlongTree,String,RTTI[])
                   String paramList = Naming.CACHE_TABLE_DESC + NamingCzar.descString + Naming.RTTI_CONTAINER_ARRAY_DESC;
                   ic_sig = Naming.makeMethodDesc(paramList, Naming.internalToDesc(NamingCzar.internalObject));
                   
                   mv.visitLdcInsn(staticParams.size());
                   mv.visitTypeInsn(Opcodes.ANEWARRAY, Naming.RTTI_CONTAINER_TYPE);
                   
                   //dup array enough times to store RTTIs into it  //know need at least 6 more
                   mv.visitInsn(Opcodes.DUP);  //first one to get arrays as top two elts on stack
                   
                   for (int numDups = staticParams.size()-1; numDups > 0; numDups = numDups/2) mv.visitInsn(Opcodes.DUP2);
                   if (staticParams.size() % 2 == 0) mv.visitInsn(Opcodes.DUP);  //if even, started halving with an odd number, so needs one last
                   
                   //store parameters into array
                   for(int k = 0; k < staticParams.size(); k++) {
                       int index = lowerBounds.get(staticParams.get(k)).localIndex;
                       mv.visitLdcInsn(k); //index is the static param number
                       mv.visitVarInsn(Opcodes.ALOAD, index);
                       mv.visitInsn(Opcodes.AASTORE);                       
                   }
                   
                   //array left on stack
                   
                } else {
                    //load the function: RTHelpers.loadClosureClass:(BAlongTree,(String,RTTI)^n)Object
                    ic_sig = InstantiatingClassloader.jvmSignatureForOnePlusNTypes(Naming.CACHE_TABLE_TYPE + ";L" + NamingCzar.internalString, staticParams.size(), 
                        Naming.RTTI_CONTAINER_TYPE, 
                        Naming.internalToDesc(NamingCzar.internalObject));
                    
                    //load parameter RTTIs
                    for(int k = 0; k < staticParams.size(); k++) {
                        int index = lowerBounds.get(staticParams.get(k)).localIndex;
                        mv.visitVarInsn(Opcodes.ALOAD, index);                      
                    }
                    
                }
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "loadClosureClass", ic_sig);
                
                //cast to object arrow
                /* A member whose one parameter is a tuple takes the tuple's elements, one
                 * parameter each, as its closure's apply does: the arm passes the elements, of
                 * the tuple that this dispatch method takes as one value (tuple_arms), or as it
                 * takes them (element_arms), as the plain arm below does. */
                int numParams = f.getParameters().size();
                if (tuple_arms[i] != null)
                    numParams = tuple_arms[i].getElements().size();
                else if (element_arms[i])
                    numParams = f_type_structures.length;
                String objectAbstractArrow = NamingCzar.objectAbstractArrowTypeForNParams(numParams);
                InstantiatingClassloader.generalizedCastTo(mv, objectAbstractArrow);
                
                //if a method parameters converted
                //loadThisForMethods(mv);
                
                //load parameters
                for (int j = 0; j < f_type_structures.length; j++) {
                    // Load actual parameter
                    if (j != self) {
                        mv.visitVarInsn(Opcodes.ALOAD, j ); // DRC back this out+ one_if_method_closure); // + firstArgIndex); KBN if a method, parameters already converted
                        //no cast needed here - done by apply method
                        if (tuple_arms[i] != null)
                            pushUntypedTupleElements(mv, numParams);
                    }
                }
                
                //call apply method
                String objectArrow = NamingCzar.objectArrowTypeForNParams(numParams);
                String applySig = InstantiatingClassloader.jvmSignatureForNTypes(numParams, NamingCzar.internalObject, Naming.internalToDesc(NamingCzar.internalObject));
                mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, objectArrow, Naming.APPLY_METHOD, applySig);
                
                //cast to correct return type
                Type f_return = f.getReturnType();
                if (f_return instanceof BottomType) {
                    CodeGen.castToBottom(mv);
                } else if (!armResultIsCastToRange(f)) {
                    // otherwise the cast to this dispatcher's range, below, serves: the
                    // arm's declared return type names the arm's own static parameters
                    String returnType = NamingCzar.makeBoxedTypeName(f_return,f.tagA);
                    InstantiatingClassloader.generalizedCastTo(mv, returnType);
                }
            } else {
            
                //no inferences needed
                loadThisForMethods(mv);
    
                int loaded = f.tagF instanceof VarargsExpansion ?
                    ((VarargsExpansion) f.tagF).plainCount() :
                    tuple_arms[i] != null && tuple_arms[i].getElements().isEmpty() ? 0 : f_type_structures.length;
                for (int j = 0; j < loaded; j++) {
                    // Load actual parameter
                    if (j != self) {
                        mv.visitVarInsn(Opcodes.ALOAD, argumentLocal(j, firstArgIndex));
                        InstantiatingClassloader.generalizedCastTo(mv, f_type_structures[j].fullname);
                        if (tuple_arms[i] != null)
                            CodeGen.pushTupleElements(mv, f_type_structures[j].fullname);
                    }
                }
           
                StaticTypeReplacer atT = atTemplateParams(f);
                if (f.tagF instanceof VarargsExpansion)
                    armCallsVarargsDeclaration(mv, f, firstArgIndex);
                else if (atT != null)
                    entry(f, STypesUtil.staticParamsToArgs(templateStaticParams())).call(mv);
                else
                    invokeParticularMethod(mv, f);
                Type f_return = f.getReturnType();
                if (f_return instanceof BottomType) {
                    CodeGen.castToBottom(mv);
                }
            }
            
            castArmResultToRange(mv, f);
            mv.visitInsn(Opcodes.ARETURN);

            if (lookahead != null)
                mv.visitLabel(lookahead);
        }
    }

    /* The n elements of the tuple on the stack, each as an Object, through its AnyTuple
     * interface, in place of the tuple: for a generic arm, whose closure's apply takes Objects. */
    private static void pushUntypedTupleElements(MethodVisitor mv, int n) {
        String owner = InstantiatingClassloader.anyTupleName(n);
        InstantiatingClassloader.generalizedCastTo(mv, owner);
        for (int k = 0; k < n; k++) {
            String m = InstantiatingClassloader.TUPLE_OBJECT_ELT_PFX + (k + Naming.TUPLE_ORIGIN);
            if (k < n-1) mv.visitInsn(Opcodes.DUP);
            mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, owner, m, "()" + Naming.internalToDesc(Naming.ANY_TYPE_CLASS));
            if (k < n-1) mv.visitInsn(Opcodes.SWAP);
        }
    }

    //Generates an RTTI from a Type by recursing through the structure
    //grabbing singleton RTTIs or invoking factory methods.
    private void generateRTTIfromStaticType(MethodVisitor mv, Type t) {
        if (t instanceof TraitType) {
            List<StaticArg> args = ((TraitType) t).getArgs();
            if (args != null && args.size() > 0) {
                //recurse
                for (StaticArg sa : args) {
                    if (sa instanceof TypeArg) {
                        generateRTTIfromStaticType(mv, ((TypeArg) sa).getTypeArg());
                    } else if (sa instanceof IntArg && ((IntArg) sa).getIntVal() instanceof IntBase) {
                        MethodInstantiater.sizeReference(mv, sa.accept(NamingCzar.spkTagger(null)).getB());
                    } else {
                        throw new CompilerError("Expected TypeArg for RTTI generation");
                    }
                }
                //find component for type and call factory
                String typeName = CodeGen.stemFromId(((TraitType) t).getName(), packageAndClassName);
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.stemClassToRTTIclass(typeName),Naming.RTTI_FACTORY, Naming.rttiFactorySig(args.size()));
            } else {
                //find component for type and grab singleton RTTI
                String typeName = NamingCzar.jvmTypeDesc(t, this.ifNone, Flatten.Role.CLASS);
                mv.visitFieldInsn(Opcodes.GETSTATIC, typeName + Naming.RTTI_CLASS_SUFFIX, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
            }
        } else {
            throw new CompilerError("Expected Trait Type for RTTI generation");
        }
    }
    
    //checks if a type is generic by looking for VarTypes in the type
    private boolean isGeneric(Type t) {
        if (t instanceof VarType) {
            return true;
        } else if (t instanceof TraitType) {
            List<StaticArg> args = ((TraitType) t).getArgs();
            if (args != null && args.size() > 0) {
                for (StaticArg arg : args) {
                    if (arg instanceof TypeArg) {
                        if (isGeneric(((TypeArg) arg).getTypeArg())) return true;
                    } else if (arg instanceof IntArg) {
                        if (((IntArg) arg).getIntVal() instanceof IntRef) return true;
                    } else {
                        throw new CompilerError("Expecting a TypeArg when checking genericity");
                    }
                }
                return false; //no parts were generic
            } else 
                return false;
        } else 
            return false;
    }
    
    //checks that the two RTTI on the top of the stack are in a subtyping
    //relationship.  If they are, it leave the more general one on
    //the stack.  If they aren't it removes both and continues execution
    //at the lookahead label.
    private void joinStackNoUnion(MethodVisitor mv, Label lookahead) {
        Label try2 = new Label();
        Label next = new Label();
        Label cleanup = new Label();
        
        mv.visitInsn(Opcodes.DUP2);  //#2 <: #1
        mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
        mv.visitJumpInsn(Opcodes.IFEQ, try2);  //if no, try opposite
        mv.visitInsn(Opcodes.POP); // want #1 (lower on the stack)
        mv.visitJumpInsn(Opcodes.GOTO, next);  //done
        mv.visitLabel(try2);
        mv.visitInsn(Opcodes.SWAP);
        mv.visitInsn(Opcodes.DUP2); // #1 <: #2
        mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
        mv.visitJumpInsn(Opcodes.IFEQ, cleanup);  //if no, fail dispatch
        mv.visitInsn(Opcodes.POP); // want #2 (now lower on the stack)
        mv.visitJumpInsn(Opcodes.GOTO, next);  //done
        mv.visitLabel(cleanup);
        mv.visitInsn(Opcodes.POP2);
        mv.visitJumpInsn(Opcodes.GOTO, lookahead);
        mv.visitLabel(next);
    }
    
        protected void loadThisForMethods(MethodVisitor mv) {
            // default does nothing
        }
    
    

    /**
     * Invoke f (it's a forwarding call) with casts inserted as necessary.
     * 
     * @param mv
     * @param firstArgIndex
     * @param f
     */
    private void generateLeafCall(MethodVisitor mv, int firstArgIndex,
            TaggedFunctionName f) {
        int i = firstArgIndex;
        List<Param> params = f.getParameters();
        if (f.tagF instanceof VarargsExpansion)
            params = params.subList(0, ((VarargsExpansion) f.tagF).plainCount());
        
        for (Param p : params) {
            mv.visitVarInsn(Opcodes.ALOAD, i);

            TypeOrPattern ty = p.getIdType().unwrap();
            if (! (ty instanceof Type))
                throw new CompilerError("Type is expected: " + ty);
            InstantiatingClassloader.generalizedCastTo(mv,  NamingCzar.jvmTypeDesc((Type)ty, ifNone, Flatten.Role.CAST_TARGET));
            // mv.visitTypeInsn(Opcodes.CHECKCAST, NamingCzar.jvmBoxedTypeDesc((Type)ty, ifNone));
            i++;
        }
        if (CodeGenerationPhase.debugOverloading >= 3)
            System.err.println("Emitting call " + f.tagF + " " + entry(f, null));

        if (f.tagF instanceof VarargsExpansion)
            armCallsVarargsDeclaration(mv, f, firstArgIndex);
        else
            invokeParticularMethod(mv, f);
        castArmResultToRange(mv, f);
        mv.visitInsn(Opcodes.ARETURN);
    }

    /*
     * The branch of a varargs declaration, its plain arguments on the stack: the
     * further arguments, this dispatch method's parameters after the plain ones,
     * become the declaration's varargs array, in order, and the declaration is
     * called at its own signature (functions.tex, section "Function Applications").
     */
    private void armCallsVarargsDeclaration(MethodVisitor mv, TaggedFunctionName f, int firstArgIndex) {
        VarargsExpansion ve = (VarargsExpansion) f.tagF;
        int p = ve.plainCount();
        int[] slots = new int[paramCount - p];
        for (int j = 0; j < slots.length; j++)
            slots[j] = firstArgIndex + p + j;
        CodeGen.emitVarargsArray(mv, ve.elementType(), slots, f.tagA);
        invokeParticularMethod(mv, new TaggedFunctionName(f.tagA, ve.declared()));
    }

    /**
     * Where this dispatcher's declared range is one of its static parameters and the
     * arm f declares another return type, or where f's declared return type names f's
     * own static parameters or, for a functional method, those of its trait, which no
     * class of this dispatcher names, casts the arm's
     * result to the range.  So it does where the range is an arrow or a tuple type and the
     * arm declares another: a function and a tuple implement the interface of their own
     * type alone.  The Return Type Rule makes the result a value of the range
     * at every instance at which the arm is reached; the JVM's verifier, which reads
     * the arm's declared return type, is told so.
     */
    private void castArmResultToRange(MethodVisitor mv, TaggedFunctionName f) {
        if (armResultIsCastToRange(f))
            InstantiatingClassloader.generalizedCastTo(mv,
                    NamingCzar.jvmTypeDesc(principalMember.getReturnType(), principalMember.tagA, Flatten.Role.CAST_TARGET));
    }

    private boolean armResultIsCastToRange(TaggedFunctionName f) {
        if (principalMember == null || f == principalMember) return false;
        Type range = principalMember.getReturnType();
        Type f_return = f.getReturnType();
        if (f_return instanceof BottomType) return false;
        if (!(range instanceof VarType))
            return CodeGen.needsCastTo(range, principalMember.tagA, f_return, f.tagA) ||
                   namesStaticParameter(f_return, armStaticParameters(f.getF()));
        return !(f_return instanceof VarType
                 && ((VarType) f_return).getName().getText().equals(((VarType) range).getName().getText()));
    }

    /* The static parameters that the arm's declared return type can name: its own and,
       for a functional method, its trait's, as MappedGenerator[\E,F\]'s
       seq(self): SimpleMappedSeqGenerator[\E,F\] names E and F. */
    private static List<StaticParam> armStaticParameters(Functional fu) {
        if (fu instanceof FunctionalMethod)
            return Useful.concat(((FunctionalMethod) fu).traitStaticParameters(), fu.staticParameters());
        return fu.staticParameters();
    }

    /** Whether the type t names one of the static parameters sps, as a type or as a size. */
    private static boolean namesStaticParameter(Type t, List<StaticParam> sps) {
        if (sps == null || sps.isEmpty()) return false;
        final Set<String> names = new HashSet<String>();
        for (StaticParam sp : sps) names.add(sp.getName().getText());
        final boolean[] found = { false };
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forVarType(VarType v) {
                if (names.contains(v.getName().getText())) found[0] = true;
            }
            @Override public void forIntRef(IntRef r) {
                if (names.contains(r.getName().getText())) found[0] = true;
            }
        });
        return found[0];
    }

    /**
     * @param fu
     * @return
     */
    protected List<StaticParam> staticParametersOf(Functional fu) {
        List<StaticParam> params = null;
        if (fu instanceof FunctionalMethod || fu instanceof DeclaredFunction) {
            /* a functional method's trait's first; each of its own also with the bounds that
               its where clause gives it, which an arm tests as it does a bound of the header */
            List<StaticParam> lsp =
                com.sun.fortress.scala_src.typechecker.OverloadingChecker$.MODULE$.boundedStaticParameters(fu, true);
            if (lsp.size() > 0)
                params = lsp;
        } else if (fu instanceof DeclaredMethod) {
            List<StaticParam> lsp = fu.staticParameters();
            if (lsp.size() > 0)
                params = lsp;
        } else if (fu instanceof FieldGetterOrSetterMethod) {
            List<StaticParam> lsp = fu.staticParameters();
            if (lsp.size() > 0)
                params = lsp;
        } else if (fu instanceof Constructor) {
            throw new CompilerError("Unimplemented arm of jvm signature " + fu);
        } else {
            throw new CompilerError("Unexpected subtype of FunctionalMethod " + fu);
        }
        return params;
    }


    public String toString() {
        if (lessSpecificThanSoFar.size() == 1) {
            return lessSpecificThanSoFar.iterator().next().toString();
        }
        if (splitDone) {
            return toStringR("");
        } else {
            return lessSpecificThanSoFar.toString();
        }
    }

    private String toStringR(String indent) {
        {
            String s = indent;
            int l = specificDispatchOrder.length;
            for (int i = 0; i < l; i++) {
                TaggedFunctionName f = specificDispatchOrder[i];
                s += f.toString() + "\n";
            }
            return s;
        }
    }

    /** Writes the dispatch methods of this set and of each of its subsets that has a principal member. */
    public void generateAnOverloadDefinition(CodeGenClassWriter cv) {
        // System.err.println("Generating "+ name + "\n" +
        //                    "    principalMember "+ principalMember + "\n" + this.toStringR("   "));
        generateAnOverloadDefinitionInner(cv);

        for (OverloadSet sos : getOverloadSubsets().values())
            if (sos != this)
                sos.generateAnOverloadDefinitionInner(cv);
    }

    /**
     * Writes the method by which a caller reaches the declaration asked, which is none of this
     * set's members, and which chooses among them as a dispatch method does.
     */
    public void generateDefinitionFor(Functional asked, CodeGenClassWriter cv) {
        split(false);
        principalMember = new TaggedFunctionName(ifNone, asked);
        generateAnOverloadDefinitionInner(cv);
    }

    protected void generateAnOverloadDefinitionInner(CodeGenClassWriter cv) {
        if (principalMember != null)
            writeDispatch(entry(null), cv);
    }

    /* Writes the static method entry, which dispatches among the members, in cv, or in a class
       of its own beside cv's, where the principal member has static parameters. */
    private void writeDispatch(Entry entry, CodeGenClassWriter cv) {
        // Right now we extract any necessary static arguments from
        // the principalMember.  This may turn out to be wrong, but it
        // ought to be the case that principalMember is always set to
        // the statically most applicable method for the given set of
        // overloadings under consideration.  [At present this does
        // not always appear to be the case in practice.]
        /* Some overloads have static args, but even if they are supplied,
         * runtime inference is still necessary (so I think) -- drc 2010-02-24
         * 
         * Not quite so -- if each static parameter is mentioned in any
         * invariant occurrence, then the supplied type is exact.
         * Runtime inference is only necessary when the occurrences are
         * ALL in variant context.  Static analysis can also supply 
         * no-more-precise-than information that it learns from context.
         * If no-less and no-more precise information are equal, then
         * again, dynamic inference is not needed.
         */
        if (CodeGenerationPhase.debugOverloading >= 2)
            System.err.println("Emitting overload " + entry);

        ArrayList<InitializedStaticField> isf_list = new ArrayList<InitializedStaticField>();
        
        if (entry.isTemplate()) {
            for (TaggedFunctionName f : lessSpecificThanSoFar) {
                List<Param> ps = f.getParameters();
                if (!ps.isEmpty() && NodeUtil.isVarargsParam(ps.get(ps.size() - 1)))
                    throw new CompilerError(f.getF().getSpan(), "Can't compile a varargs declaration with static parameters yet " +
                                            "beside another declaration of its name of as many parameters");
            }
            // If we have static arguments, then our caller must be
            // invoking us by instantiating a closure class and then
            // calling its apply method.  Thus we need to make sure
            // that we generate the expected closure class rather than
            // a top-level method.
            cv = new CodeGenClassWriter(ClassWriter.COMPUTE_FRAMES, cv);
            InstantiatingClassloader.closureClassPrefix(entry.owner, cv, entry.owner, entry.closureSignature(), null, isf_list);
        }
        MethodVisitor mv = cv.visitMethod(Opcodes.ACC_PUBLIC
                    + Opcodes.ACC_STATIC, // access,
                    entry.name,
                    entry.signature(), // sp.getFortressifiedSignature(),
                    null, // signature, // depends on generics, I think
                    getExceptions()); // exceptions);
        
        generateBody(mv, 0);
        
        if (entry.isTemplate()) {
            InstantiatingClassloader.optionalStaticsAndClassInitForTO(isf_list, cv);
            cv.dumpClass(entry.templateClass(), entry.templateData());
        }
    }

    protected void generateBody(MethodVisitor mv, int one_if_method_closure) {
        mv.visitCode();
     //   Label fail = new Label();

        generateCall(mv, firstArg(), one_if_method_closure); // Guts of overloaded method

        // Emit failure case
//        mv.visitLabel(fail);
//        // Boilerplate for throwing an error.
//        // mv.visitFrame(Opcodes.F_SAME, 0, null, 0, null);
        
        mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                           NamingCzar.miscCodegen, NamingCzar.matchFailure, NamingCzar.errorReturn);
        mv.visitInsn(Opcodes.ATHROW);

        mv.visitMaxs(getParamCount(), getParamCount()); // autocomputed
        mv.visitEnd();
    }


    public BATree<String, OverloadSet> getOverloadSubsets() {
        return overloadSubsets;
    }
    

    /** The member of this set whose JVM signature is sig, or null where none is. */
    public TaggedFunctionName memberWithSignature(String sig) {
        for (TaggedFunctionName f : lessSpecificThanSoFar)
            if (entry(f, null).signature().equals(sig)) return f;
        return null;
    }

    /** The members of this set at least as specific as f, f among them. */
    public Set<TaggedFunctionName> membersAtOrBelow(TaggedFunctionName f) {
        Set<TaggedFunctionName> result = new HashSet<TaggedFunctionName>();
        result.add(f);
        for (TaggedFunctionName g : lessSpecificThanSoFar)
            if (g != f && fLessSpecThanG(f, g)) result.add(g);
        return result;
    }

    /** The one of members, some of this set's, that is at least as specific as each; null where none is. */
    public TaggedFunctionName mostSpecific(java.util.Collection<TaggedFunctionName> members) {
        for (TaggedFunctionName f : members) {
            boolean below = true;
            for (TaggedFunctionName g : members)
                below = below && (g == f || fLessSpecThanG(g, f));
            if (below) return f;
        }
        return null;
    }

    /**
     * The members that a call reaches whose argument at each position j where
     * assumed.get(j) is not null is a type assumption at that type, and whose
     * argument at each other position has the static type others.get(j), null
     * where it is not known.  The assumption gives the call around it both the
     * static and the dynamic type that it names (type-annotation.tex, section
     * "Type Assumption"); the other arguments dispatch on their own run-time
     * types.  principal is the member that the checker resolved at those
     * static types, so every member that a run of the call can choose is at or
     * below it: these are the members at or below principal whose parameter at
     * each assumed position takes the assumed type, and whose parameter at each
     * other position the static type does not exclude, principal among them.
     * Answers null where a member below principal has static parameters, whose
     * instances this does not read.
     */
    public Set<TaggedFunctionName> membersUnderAssumptions(TaggedFunctionName principal,
                                                            List<Type> assumed, List<Type> others) {
        Set<TaggedFunctionName> result = new HashSet<TaggedFunctionName>();
        for (TaggedFunctionName g : membersAtOrBelow(principal)) {
            if (g != principal && staticParametersOf(g.tagF) != null) return null;
            boolean takes = true;
            for (int j = 0; takes && j < paramCount; j++) {
                Type p = oa.getParamType(g.tagF, j);
                if (assumed.get(j) != null)
                    takes = ta.lteq(assumed.get(j), p);
                else if (others.get(j) != null)
                    takes = !ta.definitelyExcludes(others.get(j), p);
            }
            if (takes || g == principal) result.add(g);
        }
        return result;
    }

    /**
     * Emits into cv a public static method named methodName, at principal's
     * signature, that dispatches among members alone as this set's own dispatch
     * methods do: by the run-time types of the arguments, the most specific
     * member first, principal last, each arm calling its member's own body.
     * members are members of this set, which split has split, at or below
     * principal, and principal among them.
     */
    public void generateDispatchAmong(Set<TaggedFunctionName> members, TaggedFunctionName principal,
                                      String methodName, CodeGenClassWriter cv) {
        OverloadSet among = makeSubset(new HashSet<TaggedFunctionName>(members), principal, this);
        among.overloadSubsets = overloadSubsets;
        /* The whole set's order, as split gives its subsets. */
        List<TopSortItemImpl<TaggedFunctionName>> order = new ArrayList<TopSortItemImpl<TaggedFunctionName>>();
        for (TaggedFunctionName f : specificDispatchOrder)
            order.add(new POTFN(f));
        among.splitInternal(order);
        Entry entry = among.entry(null);
        among.writeDispatch(entry.named(entry.owner, methodName), cv);
    }

    protected int firstArg() {
        return 0;
    }

    /**
     * The local of a dispatch method that holds the argument at place j of a
     * member's parameters, where the argument at place 0 is in the local first.
     */
    protected int argumentLocal(int j, int first) {
        return j + first;
    }

    static public class Local extends AmongApis {
        public Local(final APIName apiname, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<Functional> defs, int n) {
            super(apiname, name, ta, Useful.applyToAll(defs, new F<Functional, TaggedFunctionName>() {

                @Override
                public TaggedFunctionName apply(Functional f) {
                    return new TaggedFunctionName(apiname, f);
                }
            }), n);
        }

    }

    static public abstract class Factory {
        abstract public OverloadSet make(final APIName apiname, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<Functional> defs, int n);
    }
    
    static public final Factory localFactory = new Factory() {

        @Override
        public OverloadSet make(APIName apiname, IdOrOpOrAnonymousName name,
                TypeAnalyzer ta, Set<Functional> defs, int n) {
            return new Local(apiname, name, ta, defs, n);
        }
        
    };
    
    static public class  TraitOrObjectFactory extends Factory {
        
        final Entry.Call call;
        final ClassNameBundle cnb;
        final CodeGen cg;
        
        public TraitOrObjectFactory(Entry.Call call, ClassNameBundle cnb, CodeGen cg) {
            this.call = call;
            this.cnb = cnb;
            this.cg = cg;
        }

        /*
         * The order by which make takes the member that names the set and places self: by the
         * declaration's place (Span.comparePlaces), then by the declaration as it prints at its
         * instance, then by the api.  It reads no identity hash and no absolute path, and,
         * unlike ARM_ORDER, no parameter's type, so that it stops at no member.
         */
        private static final Comparator<TaggedFunctionName> MEMBER_ORDER = new Comparator<TaggedFunctionName>() {
            public int compare(TaggedFunctionName a, TaggedFunctionName b) {
                int c = Span.comparePlaces(a.tagF.getSpan(), b.tagF.getSpan());
                if (c == 0) c = a.tagF.toString().compareTo(b.tagF.toString());
                if (c == 0) c = a.tagA.toString().compareTo(b.tagA.toString());
                return c;
            }
        };

        @Override
        public OverloadSet make(APIName apiname, IdOrOpOrAnonymousName name,
                TypeAnalyzer ta, Set<Functional> defs, int n) {
            
            /* The member that names the set and places self: the first in MEMBER_ORDER.  The
             * first of defs, which iterates in the order of the identity hashes, named a trait's
             * set of opr *(self, s) and opr *(s, self) *?0 in one compile and *?1 in another. */
            Functional one_func = null;
            for (Functional f : defs)
                if (one_func == null ||
                    MEMBER_ORDER.compare(new TaggedFunctionName(apiname, f), new TaggedFunctionName(apiname, one_func)) < 0)
                    one_func = f;
            int self_index = Naming.NO_SELF;
            if (one_func instanceof FunctionalMethod) {
                self_index = ((FunctionalMethod) one_func).selfPosition();
                String new_name = Naming.fmDottedName(NodeUtil.nameSuffixString(name), self_index);
                if (name instanceof Id)
                    name = NodeFactory.makeId((Id)name, new_name);
                else if (name instanceof Op)
                    name = NodeFactory.makeOp((Op)name, new_name);
                else 
                    throw new CompilerError("Was not expecting an overloaded anonymous name.");

            }
            
            return new ForTraitOrObject(apiname, name, ta, defs, null, n, self_index, cnb, call, cg);
        }
        
    };
    
    // TODO if it is a functional method, need to whack the name, too.
    static public class ForTraitOrObject extends AmongApis {
        /**
         * Indicates, in the Functional representation of the methods,
         * which parameter will not be present.
         */
        final int selfIndex;
        final Entry.Call call;
        final ClassNameBundle cnb;
        final CodeGen cg;
        /* The inherited methods that generateCall calls as closures (getFunctionToCall). */
        private final Map<Functional, ClassPlan.Member> inheritedClosures = new java.util.IdentityHashMap<Functional, ClassPlan.Member>();
        
        ForTraitOrObject(
                final APIName apiname, IdOrOpOrAnonymousName name,
                TypeAnalyzer ta, Set<Functional> defs, OverloadSet parent, int n,
                int self_index, ClassNameBundle cnb, Entry.Call call, CodeGen cg) {
            super(apiname, name, ta, new MemberOracle(cg.amongMembers()), Useful.applyToAll(defs, new F<Functional, TaggedFunctionName>() {

                @Override
                public TaggedFunctionName apply(Functional f) {
                    return new TaggedFunctionName(apiname, f);
                }
            }), null, n);
            
            selfIndex = self_index;
            this.cnb = cnb;
            this.call = call;
            this.cg = cg;
        }
        
        ForTraitOrObject(APIName ifNone,
                IdOrOpOrAnonymousName name,
                TypeAnalyzer ta,
                Set<TaggedFunctionName> childLSTSF,
                OverloadSet parent, int paramCount,
                boolean this_disambiguates_the_erasure,
                int self_index, ClassNameBundle cnb, Entry.Call call, CodeGen cg) {
            super(ifNone, name, ta, new MemberOracle(cg.amongMembers()), childLSTSF, null, paramCount);
            selfIndex = self_index;
            this.cnb = cnb;
            this.call = call;
            this.cg = cg;
        }

        protected OverloadSet makeSubset(Set<TaggedFunctionName> childLSTSF, TaggedFunctionName _principalMember, OverloadSet parent) {
            OverloadSet subset = new ForTraitOrObject(ifNone, name, ta, childLSTSF, parent, paramCount, true, selfIndex, cnb, call, cg);
            subset.principalMember = _principalMember;
            subset.overloadNames = parent.overloadNames;
            return subset;
        }

        /**
         * Only load if this is not a functional method
         * (selfIndex is not NO_SELF)
         */
        protected void loadThisForMethods(MethodVisitor mv) {
            //if (selfIndex == Naming.NO_SELF)
                mv.visitVarInsn(Opcodes.ALOAD, 0);
        }

        protected int firstArg() {
            return selfIndex() == Naming.NO_SELF ? 1 : 0;
        }
        
        /**
         * The dispatch method of a functional method is a method of the
         * receiver's class: self is the receiver, in local 0, and the other
         * arguments follow in their order, without self, as a functional
         * method's own body takes them.  So an argument before self's place is
         * in the local after its place, and one after self's place in the
         * local at its place.
         */
        @Override
        protected int argumentLocal(int j, int first) {
            if (selfIndex != Naming.NO_SELF && j < selfIndex)
                return j + 1;
            return j + first;
        }
        
        @Override
        protected int selfIndex() {
            return this.selfIndex;
        }

        private FnNameInfo info(Functional f) {
            return new FnNameInfo(f, cg.thisApi());
        }

        /** A method of this set's class, or the method that holds the body of one with static parameters. */
        @Override
        protected Entry entry(TaggedFunctionName f, List<StaticArg> at) {
            return f.tagF.staticParameters().isEmpty()
                ? Entry.of(info(f.tagF), Entry.Place.METHOD, at).on(cnb.className, call).own(overloadNames)
                : entry(f.tagF, Entry.Place.BODY);
        }

        /** The entry of the generic method f in the type that declares it, an inherited one's as the class plan has it. */
        private Entry entry(Functional f, Entry.Place place) {
            ClassPlan.Member inherited = cg.inheritedMember(f);
            return inherited == null ? Entry.of(info(f), place, null) : inherited.entry(place);
        }

        @Override
        public Entry entry(List<StaticArg> at) {
            Functional f = principalMember.tagF;
            return f.staticParameters().isEmpty()
                ? Entry.of(info(f), Entry.Place.METHOD, at).on(cnb.className, call)
                : Entry.of(new FnNameInfo(f, cg.currentTraitObjectDecl, cg.thisApi()), Entry.Place.BODY, at)
                    .named(NamingCzar.javaPackageClassForApi(ifNone),
                           cnb.stemClassName + Naming.UP_INDEX + NodeUtil.nameSuffixString(name));
        }

        /** The name of the finder of the generic method f in this trait or object. */
        private String slot(TaggedFunctionName f) {
            ClassPlan.Member inherited = cg.inheritedMember(f.tagF);
            return inherited == null ? entry(f.tagF, Entry.Place.METHOD).name : inherited.methodName();
        }

        /** A dispatch method for a set without a principal member too, at the join of its members' signatures. */
        @Override
        protected void generateAnOverloadDefinitionInner(CodeGenClassWriter cv) {
            if (principalMember != null && !principalMember.tagF.staticParameters().isEmpty()) {
                CodeGen.GenericMethodBodyMaker gmbm = new CodeGen.GenericMethodBodyMaker () {
                    @Override
                    public void generateGenericMethodBody(CodeGen cg, String name, String sig) {
                        MethodVisitor mv = cg.getCw().visitCGMethod(Opcodes.ACC_PUBLIC + Opcodes.ACC_STATIC, name, sig, null, null);
                        generateBody(mv, 1);
                    }
                };
                boolean in_a_trait = call == Entry.Call.INTERFACE;
                /* Two whose bounds alone differ have one template's name, and each a finder of its own. */
                List<TaggedFunctionName> found = new ArrayList<TaggedFunctionName>(dispatchedToo);
                found.add(principalMember);
                /* The class beside a trait's interface holds the finders, and the interface none. */
                boolean planned = !in_a_trait;
                for (TaggedFunctionName f : found)
                    planned |= cg.dispatchesAt(slot(f) + Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT, Entry.FINDER_SIGNATURE);
                if (!planned) return;
                String template = cg.generateGenericFunctionClass(entry(null), gmbm, cg.traitOrObjectName);
                for (TaggedFunctionName f : found) {
                    overloadNames.take(entry(f.tagF, Entry.Place.METHOD).nameAtInstance());
                    cg.generateGenericMethodClosureFinder(slot(f), Naming.cacheTableName(slot(f)), template,
                            in_a_trait ? cg.traitOrObjectName + NamingCzar.springBoard : cg.traitOrObjectName, in_a_trait);
                }
            } else if (cg.dispatchesAt(NodeUtil.nameSuffixString(name), getSignature(selfIndex))) {
                /* Not a subset whose declarations no slot has together, nor one whose method the superclass has. */
                MethodVisitor mv = cv.visitMethod(Opcodes.ACC_PUBLIC, // access,
                        NodeUtil.nameSuffixString(name), // name,
                        getSignature(selfIndex), // sp.getFortressifiedSignature(),
                        null, // signature, // depends on generics, I think
                        getExceptions()); // exceptions);

                generateBody(mv, 0);
            }
        }
        
        /**
         * @param fu
         * @return
         */
        protected List<StaticParam> staticParametersOf(Functional fu) {
            // unlike top-level functional methods only "have" their own 
            // static parameters (i.e., trait static parameters are ignored).
            List<StaticParam> params = fu.staticParameters();
            if (params.size() == 0)
                params = null;
//            List<StaticParam> params = null;
//            if (fu instanceof FunctionalMethod) {
//                params = ((FunctionalMethod) fu).staticParameters();
//                if (params.size() == 0)
//                    params = null;
//            } else {
//                params = super.staticParametersOf(fu);
//            }
            return params;
        }
        
        /**
         * table name for a generic method of a trait is the unmangled generic method name
         * with a table suffix
         */
        @Override
        protected String generateClosureTableName(TaggedFunctionName f) {
            return Naming.cacheTableName(entry(f.tagF, Entry.Place.METHOD).name);
        }
        
        
        /**
         * Table owner is the springboard (DefaultTraitMethods) for the declaring trait or object
         * of the functional in provided TaggedFunctionName
         */
        @Override
        protected String generateClosureTableOwner(TaggedFunctionName f) {
            Entry finder = entry(f.tagF, Entry.Place.METHOD);
            return finder.call == Entry.Call.CLASS ? finder.owner : finder.owner + NamingCzar.springBoard;
        }
        
        /* A method's closure has the static parameter of self before its own, and the trait's or object's after them. */
        @Override
        protected int ownStaticParams(TaggedFunctionName f) {
            return f.tagF.staticParameters().size() - 1 - ((HasTraitStaticParameters) f.tagF).traitStaticParameters().size();
        }
        @Override
        protected int firstOwnStaticParam() {
            return 1;
        }

        @Override
        protected Id declaringTrait(Method f) {
            return inheritedClosures.containsKey(f) ? inheritedClosures.get(f).declaringTrait() : super.declaringTrait(f);
        }

        /*
         * The operator that the declaring type's parameter sp is in this trait or object, else
         * null.  No run-time descriptor of the receiver holds it, but the class knows it.
         */
        private StaticArg operator(Functional closure, StaticParam sp) {
            int place = ((HasTraitStaticParameters) closure).traitStaticParameters().indexOf(sp);
            if (place < 0 || !(sp.getKind() instanceof KindOp)) return null;
            ClassPlan.Member inherited = inheritedClosures.get(closure);
            return inherited == null ? STypesUtil.staticParamToArg(sp) : inherited.declaringArgs().get(place);
        }

        @Override
        protected StaticArg calledWith(TaggedFunctionName f, StaticParam sp) {
            StaticArg operator = operator(f.tagF, sp);
            return operator != null ? operator : super.calledWith(f, sp);
        }

        @Override
        protected TraitType atItsOperators(Method f, TraitType tt) {
            List<StaticArg> args = new ArrayList<StaticArg>();
            for (StaticParam sp : f.traitStaticParameters()) {
                StaticArg operator = operator(f, sp);
                args.add(operator != null ? operator : tt.getArgs().get(args.size()));
            }
            return NodeFactory.makeTraitType(tt.getName(), args);
        }

        /**
         * if the function is generic, then
         * converts into a top-level function with self as the first
         * parameter
         * 
         * @param f
         * @return
         */
        @Override
        protected TaggedFunctionName getFunctionToCall(TaggedFunctionName f) {
            if (f.tagF.staticParameters().size() > 0) {
                /* An inherited one as its own trait declares it: its template is over the trait's static
                 * parameters, whose arguments the receiver's run-time type gives. */
                ClassPlan.Member inherited = cg.inheritedMember(f.tagF);
                Functional declared = inherited == null ? f.tagF : inherited.functional();
                FnDecl d = CodeGen.convertGenericMethodToClosureDecl(
                    declared instanceof FunctionalMethod ? ((FunctionalMethod) declared).ast() : (FnDecl) ((DeclaredMethod) declared).ast(),
                    selfIndex, declared.getSpan(), inherited == null ? cg.currentTraitObjectDecl.getHeader().getStaticParams()
                                                                     : ((HasTraitStaticParameters) declared).traitStaticParameters());
                Functional closure = declared instanceof FunctionalMethod ? new DeclaredMethod(d, (FunctionalMethod) declared)
                                                                          : new DeclaredMethod(d, (DeclaredMethod) declared);
                if (inherited == null) return new TaggedFunctionName(f.tagA, closure);
                inheritedClosures.put(closure, inherited);
                return new TaggedFunctionName(inherited.declaringApi(), closure);
            } else
                return f;
        }
    }

    /**
     * For a caller's overload method: where the arm f names an api declaration that the api's
     * cover drops, the entry of the api's uncovered declaration above it, which the arm calls;
     * else null.
     */
    public interface CallTargets {
        Entry above(TaggedFunctionName f);
    }

    static public class AmongApis extends OverloadSet {

        /* Set by the code generator for a caller's overload method; each subset shares it. */
        protected CallTargets callTargets;

        public void setCallTargets(CallTargets targets) {
            callTargets = targets;
        }

        @Override
        protected boolean callersPrincipal(TaggedFunctionName f) {
            return callTargets != null && f.equals(principalMember);
        }

        /* A caller's overload set runs its principal member alone at the template's static
           arguments, the call's: each other generic member's come from the values. */
        @Override
        protected StaticTypeReplacer atTemplateParams(TaggedFunctionName f) {
            return callTargets != null && !f.equals(principalMember) ? null : super.atTemplateParams(f);
        }

        /*
         * Whether f is a generic declaration of an api in a caller's overload set.  Its
         * component's table of instances has a name that the api does not give, so the arm
         * keeps its instances in a table of the caller's (callersTables).
         */
        private boolean tabledByCaller(TaggedFunctionName f) {
            return callTargets != null && !f.tagA.equals(ifNone) && staticParametersOf(f.tagF) != null;
        }

        @Override
        protected String generateClosureTableName(TaggedFunctionName f) {
            return tabledByCaller(f) ?
                Naming.cacheTableName(f.tagA.getText() + "." + f.tagF.unambiguousName().getText()) :
                super.generateClosureTableName(f);
        }

        @Override
        protected String generateClosureTableOwner(TaggedFunctionName f) {
            return tabledByCaller(f) ? packageAndClassName : super.generateClosureTableOwner(f);
        }

        /** The names of the tables that the arms of this caller's overload set read in the caller's
            class, an api's generic declarations' and its own's. */
        public Set<String> callersTables() {
            Set<String> names = new java.util.TreeSet<String>();
            for (TaggedFunctionName f : lessSpecificThanSoFar)
                if (staticParametersOf(f.tagF) != null && !f.equals(principalMember))
                    names.add(generateClosureTableName(f));
            return names;
        }

        /*
         * A component's own overload set takes the member's name at the member's signature for
         * its dispatch method, so the arm calls the member's own method (Entry.own).  A caller's
         * overload set has a name of its own, and each arm calls the member's plain method: its
         * component's dispatch method there, or its one body.
         */
        @Override
        protected void invokeParticularMethod(MethodVisitor mv, TaggedFunctionName f) {
            Entry entry = entry(f, null);
            Entry above = callTargets == null ? null : callTargets.above(f);
            if (above == null) {
                entry.call(mv);
            } else {
                above.call(mv);
                if (!entry.result.desc.equals(above.result.desc))
                    InstantiatingClassloader.generalizedCastTo(mv,
                            NamingCzar.jvmTypeDesc(f.getReturnType(), f.tagA, Flatten.Role.CAST_TARGET));
            }
        }

        /* Boilerplate follows, because this is a subtype. */

        protected AmongApis(APIName ifNone, IdOrOpOrAnonymousName name, TypeAnalyzer ta, OverloadingOracle oa, 
                            Set<TaggedFunctionName> lessSpecificThanSoFar,
                            OverloadSet parent, int paramCount) {
            super(ifNone, name, ta, oa, lessSpecificThanSoFar, parent, paramCount);
        }

        public AmongApis(APIName ifNone, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<TaggedFunctionName> defs, int n) {
            super(name, ta, new OverloadingOracle(ta), defs, n, ifNone);
        }
        
        protected AmongApis(APIName ifNone, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<TaggedFunctionName> defs, OverloadSet parent, int n) {
            super(ifNone, name, ta, new OverloadingOracle(ta), defs, parent, n);
        }

		protected OverloadSet makeSubset(Set<TaggedFunctionName> childLSTSF, TaggedFunctionName _principalMember, OverloadSet parent) {
            AmongApis subset = new AmongApis(ifNone, name, ta, new OverloadingOracle(ta), childLSTSF, parent, paramCount);
            subset.principalMember = _principalMember;
            subset.overloadNames = parent.overloadNames;
            if (parent instanceof AmongApis)
                subset.callTargets = ((AmongApis) parent).callTargets;
            return subset;
        }

        public int hashCode() {
            return super.hashCode();
        }

        public boolean equals(Object o) {
            if (o == null) return false;
            if ((o.getClass() != this.getClass()) || (o.hashCode() != this.hashCode())) {
                return false;
            }
            else {
                return super.equals(o);
            }
        }

   }

    public boolean notGeneric() {
        for (TaggedFunctionName tfn: lessSpecificThanSoFar) {
            Functional f = tfn.getF();
            List<StaticParam> lsp = staticParametersOf(f);
            if (lsp.size() > 0)
                return false;
            
        }
        return true;
    }

}
