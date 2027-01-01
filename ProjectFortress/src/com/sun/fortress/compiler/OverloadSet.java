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
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Consumer;

import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Label;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.OverloadSet.TaggedFunctionName;
import com.sun.fortress.compiler.codegen.Arm;
import com.sun.fortress.compiler.codegen.ClassNameBundle;
import com.sun.fortress.compiler.codegen.ClassPlan;
import com.sun.fortress.compiler.codegen.CodeGen;
import com.sun.fortress.compiler.codegen.CodeGenClassWriter;
import com.sun.fortress.compiler.codegen.Conversion;
import com.sun.fortress.compiler.codegen.Entry;
import com.sun.fortress.compiler.codegen.FnNameInfo;
import com.sun.fortress.compiler.codegen.Left;
import com.sun.fortress.compiler.codegen.Wanted;
import com.sun.fortress.compiler.index.Constructor;
import com.sun.fortress.compiler.index.DeclaredFunction;
import com.sun.fortress.compiler.index.DeclaredMethod;
import com.sun.fortress.compiler.index.FieldGetterOrSetterMethod;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.FunctionalMethod;
import com.sun.fortress.compiler.index.HasSelfType;
import com.sun.fortress.compiler.index.HasTraitStaticParameters;
import com.sun.fortress.compiler.index.Method;
import com.sun.fortress.compiler.phases.CodeGenerationPhase;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.exceptions.CompilerBug;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.BoolArg;
import com.sun.fortress.nodes.BoolBase;
import com.sun.fortress.nodes.BoolBinaryOp;
import com.sun.fortress.nodes.BoolConstraintExpr;
import com.sun.fortress.nodes.BoolExpr;
import com.sun.fortress.nodes.BoolRef;
import com.sun.fortress.nodes.BoolUnaryOp;
import com.sun.fortress.nodes.BottomType;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.IntArg;
import com.sun.fortress.nodes.IntBase;
import com.sun.fortress.nodes.IntBinaryOp;
import com.sun.fortress.nodes.IntConstraint;
import com.sun.fortress.nodes.IntExpr;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.KindOp;
import com.sun.fortress.nodes.KindType;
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
import com.sun.fortress.nodes.WhereConstraint;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.runtimeSystem.InitializedStaticField;
import com.sun.fortress.runtimeSystem.CompiledName;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.MethodInstantiater;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.Condition;
import com.sun.fortress.scala_src.overloading.ExtendsCondition;
import com.sun.fortress.scala_src.overloading.MemberOracle;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.overloading.Reading;
import com.sun.fortress.scala_src.overloading.Signature;
import com.sun.fortress.scala_src.overloading.SizeCondition;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.CycleInRelation;
import com.sun.fortress.useful.DefaultComparator;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.MagicNumbers;
import com.sun.fortress.useful.Pair;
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
                boolean varargs = pp.getVarargsType().isSome();
                if (varargs != qq.getVarargsType().isSome())
                    return varargs ? 1 : -1;
                if (!varargs && ! (pp.getIdType().unwrap() instanceof Type &&
                                   qq.getIdType().unwrap() instanceof Type) )
                    throw new CompilerError("Types are expected.");
                Type tp = varargs ? pp.getVarargsType().unwrap() : (Type)pp.getIdType().unwrap();
                Type tq = varargs ? qq.getVarargsType().unwrap() : (Type)qq.getIdType().unwrap();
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
    
    /** Tells the scope the templates of this set's generic declarations, before their names are asked for. */
    public void declareTemplates() {
        for (TaggedFunctionName f : lessSpecificThanSoFar)
            if (staticParametersOf(f.tagF) != null)
                Entry.of(new FnNameInfo(f.tagF, f.tagA), Entry.Place.FUNCTION, null).declareIn(overloadNames);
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
                          OverloadSet parent) {
        this.ifNone = ifNone;
        this.packageAndClassName = NamingCzar.javaPackageClassForApi(ifNone);
        this.name = name;
        this.ta = ta;
        this.oa = oa;
        this.lessSpecificThanSoFar = lessSpecificThanSoFar;
        this.parent = parent;
    }

    

    protected OverloadSet(IdOrOpOrAnonymousName name, TypeAnalyzer ta, OverloadingOracle oa,
                          Set<OverloadSet.TaggedFunctionName> lessSpecificThanSoFar,
                          APIName ifNone) {
        this(ifNone, name, ta, oa, lessSpecificThanSoFar, null);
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
            boolean twoWays = Signature.of(f.tagF).get().takesTogether();
            int i = 1; // for self
            /* Count the number of functions in LSTSF that are more
             * specific than or equal to f, or come between f's two ways
             * of taking the values.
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
                    } else if (twoWays && canRunFor(f, g) && !fLessSpecThanG(g, f))
                        i++;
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

                if (i > 1 || Signature.of(f.tagF).get().takesTogether()) {
                    /* There's at least one function more specific than f, or one can be where f takes all the values as one tuple. */
                    if (i > 1 && i == lessSpecificThanSoFar.size()) {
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
                                if (canRunFor(f, g)) {
                                    subLSTSF.add(g);
                                }
                            }
                        }
                        if (subLSTSF.size() == 1) continue;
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
        for (TaggedFunctionName f : lessSpecificThanSoFar) overloadNames.choosesAmong(f.tagF);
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
     * Whether g comes before f in a dispatch method that has both (OverloadingOracle.before):
     * without a varargs parameter in either, where g's parameter list is more specific than or
     * equal to f's.
     */
    boolean fLessSpecThanG(TaggedFunctionName f, TaggedFunctionName g) {
	//	System.err.println("Is " + g + " more specific than " + f + "?  (Comparing " + g.tagF + " and " + f.tagF + ")");
        boolean result =  oa.before(g.tagF, f.tagF);
	//	System.err.println("Answer to: Is " + g + " more specific than " + f + "? " + result);
        return result;
    }

    /** Whether a call that f takes can run g in its place (OverloadingOracle.replaces). */
    private boolean canRunFor(TaggedFunctionName f, TaggedFunctionName g) {
        return fLessSpecThanG(f, g) || oa.beforeTogether(g.tagF, false, f.tagF);
    }

    @Override
    public int compareTo(OverloadSet o) {
        return name.stringName().compareTo(o.name.stringName());
    }

    public IdOrOpOrAnonymousName getName() {
        return name;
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

    /*
     * The type of each value that this set's dispatch method takes, self among them: the
     * principal member's parameters, a tuple type's elements where it has that one parameter,
     * and the array of a varargs one.  Without a principal member, the joins of the members'.
     */
    protected List<Type> overloadedDomain() {
        TaggedFunctionName f = principalMember != null ? principalMember : lessSpecificThanSoFar.iterator().next();
        List<Param> params = f.getParameters();
        List<StaticParam> sparams = f.tagF.staticParameters();
        List<Type> res = new ArrayList<Type>(params.size());
        for (int i = 0; i < params.size(); i++) {
            if (principalMember == null) res.add(overloadedParamType(i));
            else if (NodeUtil.isVarargsParam(params.get(i))) res.add(NamingCzar.varargsParamType(params.get(i).getVarargsType().unwrap()));
            else res.add(sParamTaggedTypeFromParam(params.get(i), sparams));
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
    public static class TypeStructure {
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
        public final int localIndex;
        
        /** next index after this node and all of its descendants. */
        public final int successorIndex;
        
        /** What variance applies to this node?
         *  1 = co, 0 = in, -1 = contra
         */
        public final int variance;
        public static final int COVARIANT = 1;
        public static final int INVARIANT = 0;
        public static final int CONTRAVARIANT = -1;
        
        /** flag indicating whether this type structure
         *  represents a type variable, or there exists
         *  a type variable nested inside this type structure
         *  Used to determine if inference is needed
         */
        public final boolean containsTypeVariables;
        
        /**
         * If true, then the type in question is an object, and a faster type
         * check is possible.  This is NYI plumbing for an obvious and probably
         * helpful optimization.
         */
        final boolean isObject;

        /** Pushes the type's descriptor where the class that fullname names does not hold it, else null. */
        private final Consumer<MethodVisitor> descriptor;
        
        public TypeStructure(String fullname, String stem, TypeStructure[] parameters,
                int localIndex, int successorIndex, int variance,
                boolean containsTypeVariables, boolean isObject) {
            this(fullname, stem, parameters, localIndex, successorIndex, variance, containsTypeVariables, isObject, null);
        }
        public TypeStructure(String fullname, String stem, TypeStructure[] parameters,
                int localIndex, int successorIndex, int variance,
                boolean containsTypeVariables, boolean isObject, Consumer<MethodVisitor> descriptor) {
            super();
            this.fullname = fullname;
            this.rttiStem = stem;
            this.staticParameters = parameters;
            this.localIndex = localIndex;
            this.successorIndex = successorIndex;
            this.variance = variance;
            this.containsTypeVariables = containsTypeVariables;
            this.isObject = isObject;
            this.descriptor = descriptor;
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
                if (variance == INVARIANT) {
                    // the two are equal where each lies below the other
                    mv.visitInsn(Opcodes.DUP);
                    mv.visitVarInsn(Opcodes.ASTORE, localIndex);
                }
                emitDescriptor(mv);
                if (variance != CONTRAVARIANT) mv.visitInsn(Opcodes.SWAP);
                mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                if (variance == INVARIANT) {
                    mv.visitJumpInsn(Opcodes.IFEQ, if_fail);
                    mv.visitVarInsn(Opcodes.ALOAD, localIndex);
                    emitDescriptor(mv);
                    mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
                }
            }
            mv.visitJumpInsn(Opcodes.IFEQ, if_fail);
        }

        private void emitDescriptor(MethodVisitor mv) {
            // A payload object's RTTI is a static field of the object's class; descriptors name its payload class.
            String rttiOwner = NamingCzar.payloadObjectClassOfPayload(fullname);
            if (descriptor != null) descriptor.accept(mv);
            else mv.visitFieldInsn(Opcodes.GETSTATIC, rttiOwner == null ? fullname : rttiOwner, Naming.RTTI_FIELD, Naming.RTTI_CONTAINER_DESC);
        }
    }
    
    /**
     * A literal size inside a parameter type.  TOS is the size descriptor the
     * enclosing getter returned; the arm applies only if it is this literal's.
     */
    public static class SizeLiteralStructure extends TypeStructure {
        public SizeLiteralStructure(String literal, int localIndex, int variance) {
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

    /**
     * A type with an operator argument that the value tells.  The names of a type's descriptors
     * hold its operators, so the run time finds the type's static arguments by its name.
     */
    public static class OperatorStructure extends TypeStructure {
        private final String places;
        public OperatorStructure(String fullname, String stem, String places, TypeStructure[] parameters,
                                 int localIndex, int successorIndex, int variance) {
            super(fullname, stem, parameters, localIndex, successorIndex, variance, true, false);
            this.places = places;
        }
        void emitInstanceOf(MethodVisitor mv, Label if_fail, boolean value_cast) {
            if (value_cast)
                mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, Naming.ANY_TYPE_CLASS, Naming.RTTI_GETTER, Naming.STATIC_PARAMETER_GETTER_SIG);
            mv.visitLdcInsn(rttiStem);
            mv.visitLdcInsn(places);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "argumentsOf",
                               Naming.makeMethodDesc(Naming.RTTI_CONTAINER_DESC + NamingCzar.descString + NamingCzar.descString, Naming.RTTI_CONTAINER_ARRAY_DESC));
            mv.visitInsn(Opcodes.DUP);
            mv.visitVarInsn(Opcodes.ASTORE, localIndex);
            mv.visitJumpInsn(Opcodes.IFNULL, if_fail);
            for (int i = 0; i < staticParameters.length; i++) {
                mv.visitVarInsn(Opcodes.ALOAD, localIndex);
                mv.visitLdcInsn(i);
                mv.visitInsn(Opcodes.AALOAD);
                staticParameters[i].emitInstanceOf(mv, if_fail, false);
            }
        }
    }

    /** The parameter type of an arrow type, below which the arm's own type lies: kept, and held against that once its static arguments are known (Arm.Cap). */
    public static class CapStructure extends TypeStructure {
        public CapStructure(String fullname, int localIndex) {
            super(fullname, null, null, localIndex, localIndex + 1, CONTRAVARIANT, true, false);
        }
        void emitInstanceOf(MethodVisitor mv, Label if_fail, boolean value_cast) {
            mv.visitVarInsn(Opcodes.ASTORE, localIndex);
        }
    }

    public static class SelfTypeStructure extends TypeStructure {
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
    
    /** The static parameters of the principal member, at which this set's template is written; null without one. */
    public List<StaticParam> templateStaticParams() {
        return principalMember == null ? null : staticParametersOf(principalMember.tagF);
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
     * principal member; else null.
     */
    protected StaticArg calledWith(TaggedFunctionName f, StaticParam sp) {
        List<StaticParam> called = argumentsWritten ? writtenParameters() : templateStaticParams();
        int own = ownStaticParams(f), place = -firstOwnStaticParam();
        for (StaticParam p : f.tagF.staticParameters()) {
            if (p.getName().getText().equals(sp.getName().getText())) break;
            place++;
        }
        return called != null && called.size() == own && 0 <= place && place < own && sp.getKind().equals(called.get(place).getKind())
            ? STypesUtil.staticParamToArg(called.get(place)) : null;
    }

    /* The static parameters that the principal member declares itself, after its trait's, to which a call can write arguments. */
    private List<StaticParam> writtenParameters() {
        List<StaticParam> all = templateStaticParams();
        return all.subList(all.size() - principalMember.tagF.staticParameters().size(), all.size());
    }

    /** Whether the calls of this set's dispatch method write the static arguments. */
    protected boolean argumentsWritten;
    private OverloadSet writtenSet;

    /**
     * The set that chooses, for the calls that write the static arguments of this one's generic
     * principal member, among the declarations that take them, at them: those with static
     * parameters of the same number and kinds.
     */
    protected OverloadSet writtenSet() {
        if (writtenSet == null) {
            List<StaticParam> written = writtenParameters();
            Set<TaggedFunctionName> members = new HashSet<TaggedFunctionName>();
            for (TaggedFunctionName f : lessSpecificThanSoFar) {
                List<StaticParam> own = f.tagF.staticParameters();
                boolean takes = own.size() == written.size();
                for (int i = 0; takes && i < own.size(); i++) takes = own.get(i).getKind().equals(written.get(i).getKind());
                if (takes) members.add(f);
            }
            writtenSet = among(members, principalMember);
            writtenSet.argumentsWritten = true;
        }
        return writtenSet;
    }

    /**
     * What a call that writes the static arguments of this set's generic principal member
     * reaches, at them.  The first that asks writes its class, beside cv's.
     */
    public Entry writtenEntry(List<StaticArg> at, CodeGenClassWriter cv) {
        if (!writtenSet().isWritten) {
            writtenSet().isWritten = true;
            writtenSet().generateAnOverloadDefinitionInner(cv);
        }
        return writtenSet().entry(at);
    }
    private boolean isWritten;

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

    /**
     * The entry of the dispatch method that members, some of this set's, have as one function: the
     * one that this set, or a subset of it, has at the member that is less specific than each
     * other one.  It dispatches among whatever else of this set is more specific than that member
     * too, as a call of the member does.  Null where there is no such member, or nothing below it.
     * Where the static arguments at are written, it is writtenEntry's, beside cv's class; else cv is null.
     */
    public Entry entryAmong(java.util.Collection<TaggedFunctionName> members, List<StaticArg> at, CodeGenClassWriter cv) {
        OverloadSet s = setAmong(members);
        return s == null ? null : cv == null ? s.entry(at) : s.writtenEntry(at, cv);
    }

    /** The set that has that dispatch method, or null. */
    public OverloadSet setAmong(java.util.Collection<TaggedFunctionName> members) {
        for (OverloadSet s : getOverloadSubsets().values())
            if (s.principalMember != null && members.contains(s.principalMember)
                && s.lessSpecificThanSoFar.containsAll(members)) return s;
        return null;
    }

    /**
     * The entry of this set, which has a principal member: its dispatch method takes the
     * place of the principal member's, under the set's name, in the component that writes it.
     */
    public Entry entry(List<StaticArg> at) {
        Entry entry = Entry.of(new FnNameInfo(principalMember.tagF, principalMember.tagA), Entry.Place.FUNCTION, at)
            .named(NamingCzar.javaPackageClassForApi(ifNone), name.stringName());
        return argumentsWritten ? entry.written() : entry;
    }

    private void generateCall(MethodVisitor mv) {
        if (!splitDone) {
            throw new CompilerError("Must split overload set before generating call(s)");
        }
        List<StaticParam> template = templateStaticParams();
        Arm.Call dispatched = new Arm.Call(ifNone, oa,
                template == null ? ta : ta.extendJ(template, edu.rice.cs.plt.tuple.Option.<com.sun.fortress.nodes.WhereClause>none()),
                getRange());
        ArmCalls calls = new ArmCalls(mv);
        List<Arm> arms = new ArrayList<Arm>();
        List<TaggedFunctionName> declarations = new ArrayList<TaggedFunctionName>(), functionsToCall = new ArrayList<TaggedFunctionName>();
        for (Turn turn : calls.turns) {
            TaggedFunctionName run = getFunctionToCall(turn.f);
            for (Arm arm : calls.arms(run, turn, dispatched)) {
                arms.add(arm);
                declarations.add(turn.f);
                functionsToCall.add(run);
            }
        }
        boolean lists = false;
        for (Arm arm : arms) lists |= arm.listed != null && !arm.never;
        if (lists) calls.emitList();

        for (int i = 0; i < arms.size(); i++) {
            Arm arm = arms.get(i);
            if (arm.never) continue;

            /* Trust the static checker; no need to verify
             * applicability of the last one.
             * Also, static parameters will be provided by static checker for the last one
             */
            boolean last_case = i == arms.size() - 1 && !calls.callsPrincipal;
            calls.emitArm(arm, functionsToCall.get(i), declarations.get(i), last_case);
        }
        if (calls.callsPrincipal) calls.emitPrincipal();
    }

    /* A member as a dispatch method tries it: as it takes the values one by one, or all as one tuple. */
    private static final class Turn {
        final TaggedFunctionName f;
        final boolean together;

        Turn(TaggedFunctionName f, boolean together) {
            this.f = f;
            this.together = together;
        }
    }

    /*
     * Writes the arms of this set's dispatch method: where it has the values of a call, how each
     * arm tests them, and how it hands them to its declaration.
     */
    private final class ArmCalls {
        private final MethodVisitor mv;
        /* The local of the first value beside the receiver, and the number of them, each a JVM parameter. */
        private final int first, count;
        /* The type of each value, a functional method's self among them. */
        private final List<Type> taken;
        /* The place of the principal member's varargs array among the count parameters; -1 where it has none. */
        final int array;
        /* What it tries, in the order in which it does. */
        final List<Turn> turns;
        /* Whether the first value, where a call gives no other, can be a tuple or (): it hands over its elements, and () none. */
        private final boolean oneIsMore;
        /* Whether the method ends with the call of that member, which takes what the method took. */
        final boolean callsPrincipal;
        /* Locals: the values as one array, where their number is only known at a run, a counter, and the first free one. */
        private final int list, counter, free;

        ArmCalls(MethodVisitor mv) {
            this.mv = mv;
            first = firstArg();
            int parameters = Flatten.parameterCount(getSignature(selfIndex()));
            count = parameters - (firstOwnStaticParam() == 1 && templateStaticParams() != null ? 1 : 0);
            List<Type> domain = overloadedDomain();
            Type only = domain.size() == 1 ? domain.get(0) : null;
            if (only instanceof TupleType && count != 1) {
                /* A member's parameter of a tuple type is its elements, one JVM parameter each. */
                taken = new ArrayList<Type>();
                for (Type e : ((TupleType) only).getElements())
                    taken.add(STypesUtil.insertStaticParams(e, only.getInfo().getStaticParams()));
            } else
                taken = domain;
            array = principalMember != null && varargsOf(principalMember.tagF) != null ? count - 1 : -1;
            /* Beside self a value is one of two, and hands over itself. */
            oneIsMore = (array == 0 || array == 1) && selfIndex() == Naming.NO_SELF &&
                Signature.canHoldTuple(array == 1 ? taken.get(0) : varargsOf(principalMember.tagF));
            callsPrincipal = array >= 0 && lessSpecificThanSoFar.contains(principalMember);
            list = parameters + 1;
            counter = list + 1;
            turns = turns();
            boolean lists = array >= 0;
            for (Turn turn : turns) lists |= turn.together || !takesAsGiven(getFunctionToCall(turn.f), turn.f);
            free = lists ? counter + 1 : first + count + assumed.size();
        }

        /*
         * What this method tries, one after the other: each member, and one that can take all the
         * values as one tuple as well once more for that, after those that are more specific than
         * it is there.  The principal member takes each call.  Where this method calls it in the
         * end with the values as they are, all as one tuple too, it has a turn only before others.
         * What would come after it is left out.
         */
        private List<Turn> turns() {
            List<Turn> turns = new ArrayList<Turn>();
            List<TaggedFunctionName> order = Arrays.asList(specificDispatchOrder), waiting = new ArrayList<TaggedFunctionName>();
            for (int i = 0; i < order.size(); i++) {
                TaggedFunctionName f = order.get(i);
                List<TaggedFunctionName> later = order.subList(i + 1, order.size());
                boolean principal = f.equals(principalMember);
                if (principal && callsPrincipal) {
                    if (!later.isEmpty() || !waiting.isEmpty()) turns.add(new Turn(f, false));
                } else {
                    turns.add(new Turn(f, false));
                    if (principal && later.isEmpty()) break;
                    if (takesTogether(getFunctionToCall(f), f) && !(callsPrincipal && oa.beforeTogether(principalMember.tagF, true, f.tagF))) waiting.add(f);
                }
                for (TaggedFunctionName g = ready(waiting, later); g != null; g = ready(waiting, later)) {
                    waiting.remove(g);
                    turns.add(new Turn(g, true));
                }
            }
            return turns;
        }

        /* The first of waiting, as it takes all the values as one tuple, that none of later and none of waiting precedes; null where there is none. */
        private TaggedFunctionName ready(List<TaggedFunctionName> waiting, List<TaggedFunctionName> later) {
            for (TaggedFunctionName g : waiting) {
                boolean ready = true;
                for (TaggedFunctionName f : later) ready = ready && !oa.beforeTogether(f.tagF, false, g.tagF);
                for (TaggedFunctionName f : waiting) ready = ready && (f == g || !oa.beforeTogether(f.tagF, true, g.tagF));
                if (ready) return g;
            }
            return null;
        }

        /* The place of self in what run takes, which is f or the closure that a call of f reaches; NO_SELF where it takes none. */
        private int receiver(boolean closure) {
            return closure ? 0 : selfIndex();
        }

        /*
         * The arms for the turn's member f, one for each way in which this method can have the
         * values that f takes; run is f, or the closure that they call for a generic method.
         */
        List<Arm> arms(TaggedFunctionName run, Turn turn, Arm.Call dispatched) {
            TaggedFunctionName f = turn.f;
            Signature signature = signature(run, f);
            List<Arm> arms = new ArrayList<Arm>();
            if (turn.together || array < 0 && takesAsGiven(run, f)) {
                add(arms, run, f, signature, dispatched, turn.together ? Arm.Listed.together() : null);
                return arms;
            }
            Type varargs = signature.varargsType().unwrap(null);
            List<Type> asked = ownTypes(run, f, signature);
            int least = asked.size();
            Type only = varargs == null && least == 1 ? asked.get(0) : null;
            /* The values stand in a list: those of a varargs array, or of one value that can be a tuple. */
            if (varargs == null) {
                /* Beside self a tuple is one value of two. */
                int n = only instanceof TupleType && selfIndex() == Naming.NO_SELF ? ((TupleType) only).getElements().size() : least;
                /* One that answers a declaration which it overrides takes each call of it, and one parameter that holds a tuple takes any number of values, and none. */
                boolean overrides = !lessSpecificThanSoFar.contains(principalMember) && (array >= 0 || count != 1);
                if ((overrides || selfIndex() == Naming.NO_SELF) && only != null && !(only instanceof TupleType) && Signature.canHoldTuple(only))
                    add(arms, run, f, signature, dispatched, Arm.Listed.together());
                else if (n >= array || oneIsMore)
                    add(arms, run, f, signature, dispatched, new Arm.Listed(n, false));
                return arms;
            }
            /* Of the further values each finds the static arguments that the first one has found. */
            int n = Math.max(oneIsMore ? 0 : array, least);
            boolean generic = staticParametersOf(run.tagF) != null;
            for (int more = 0; more < (generic ? 2 : 1); more++)
                add(arms, run, f, signature, dispatched, new Arm.Listed(n + more, false));
            add(arms, run, f, signature, dispatched, new Arm.Listed(n + (generic ? 2 : 1), true));
            return arms;
        }

        /* Whether f, a varargs declaration that run is of, can take all the values beside a method's receiver as one tuple too, beside taking them one by one. */
        private boolean takesTogether(TaggedFunctionName run, TaggedFunctionName f) {
            boolean takesOneAsGiven = array < 0 && count == 1 && takesAsGiven(run, f);
            return selfIndex() == Naming.NO_SELF && count != 0 && !takesOneAsGiven && signature(f, f).takesTogether();
        }

        /* Adds the arms for one way of having the values, those after the first where they can apply to a call. */
        private void add(List<Arm> arms, TaggedFunctionName run, TaggedFunctionName f, Signature signature, Arm.Call dispatched, Arm.Listed listed) {
            Arm arm = arm(run, f, signature, dispatched, listed, Collections.<Integer>emptyList());
            arms.add(arm);
            while (arm.nextWays != null) {
                arm = arm(run, f, signature, dispatched, listed, arm.nextWays);
                if (!arm.never) arms.add(arm);
            }
        }

        /* The types of the parameters of run beside its receiver. */
        private List<Type> ownTypes(TaggedFunctionName run, TaggedFunctionName f, Signature signature) {
            List<Type> types = new ArrayList<Type>(signature.parameterTypes());
            int receiver = receiver(run != f);
            if (receiver != Naming.NO_SELF) types.remove(receiver);
            return types;
        }

        /* Whether run takes the values as this method has them, where none of them is a varargs array. */
        private boolean takesAsGiven(TaggedFunctionName run, TaggedFunctionName f) {
            Signature signature = signature(run, f);
            if (signature.varargsType().isSome()) return !oneCanBeMore();
            List<Type> own = ownTypes(run, f, signature);
            /* A closure takes self beside the others, so it takes no value as the tuple of them. */
            return run == f || own.size() == count || own.size() == 1 && own.get(0) instanceof TupleType;
        }

        /* Whether this method takes one value that can be a tuple, or (). */
        private boolean oneCanBeMore() {
            return count == 1 && taken.size() == 1 && Signature.canHoldTuple(taken.get(0));
        }

        /* What the member f of this set asks of a call. */
        private Arm arm(final TaggedFunctionName run, final TaggedFunctionName f, Signature signature, Arm.Call dispatched, Arm.Listed listed, List<Integer> ways) {
            boolean closure = run != f;
            List<Type> values = new ArrayList<Type>(taken);
            if (selfIndex() != Naming.NO_SELF) values.remove(selfIndex());
            if (listed != null) {
                List<Type> each = new ArrayList<Type>();
                for (int i = 0; i < listed.count; i++)
                    each.add(array < 0 || oneIsMore || listed.together ? null : i < array ? values.get(i) : varargsOf(principalMember.tagF));
                values = each;
            }
            // the type of a closure's self is the value's to tell
            if (receiver(closure) != Naming.NO_SELF) values.add(receiver(closure), closure || listed != null ? null : taken.get(selfIndex()));
            /* The declaration that the static call chose runs at the checker's instance, also where overloading.tex gives a type parameter its bound (R-538). */
            List<StaticArg> at = closure || templateStaticParams() == null || !f.equals(principalMember)
                ? null : STypesUtil.staticParamsToArgs(templateStaticParams());
            return new Arm(dispatched, run.getF(), signature, staticParametersOf(run.getF()), values, at, closure ? Naming.NO_SELF : selfIndex(),
                           new Arm.SelfTypes() {
                               public TraitType selfType(Method closure) {
                                   return atItsOperators(closure, NodeFactory.makeTraitTypeFromParams(declaringTrait(closure),
                                                                                                      closure.traitStaticParameters()));
                               }
                           },
                           new F<StaticParam, StaticArg>() {
                               public StaticArg apply(StaticParam sp) {
                                   /* A type that a call does not write is an argument of the declaration that the static call chose (R-538), and of no other. */
                                   boolean leftOpen = !argumentsWritten && !f.equals(principalMember) && sp.getKind() instanceof KindType;
                                   return leftOpen ? null : calledWith(run, sp);
                               }
                           }, argumentsWritten, listed, free, ways);
        }

        /*
         * Makes the array of the values from the varargs array and the values before it, from the one value, or from each.
         * One value that is a tuple gives its elements (overloading.tex, section "Applicability to Named Functional Calls").
         */
        void emitList() {
            if (array < 0 && count != 1) {
                mv.visitLdcInsn(count);
                mv.visitTypeInsn(Opcodes.ANEWARRAY, NamingCzar.internalObject);
                for (int j = 0; j < count; j++) {
                    mv.visitInsn(Opcodes.DUP);
                    mv.visitLdcInsn(j);
                    mv.visitVarInsn(Opcodes.ALOAD, first + j);
                    mv.visitInsn(Opcodes.AASTORE);
                }
                mv.visitVarInsn(Opcodes.ASTORE, list);
            } else if (array < 0) {
                mv.visitVarInsn(Opcodes.ALOAD, first);
                emitValuesOfOne();
            } else {
                CodeGen.emitValuesOfArray(mv, varargsOf(principalMember.tagF), first, array, list, counter, principalMember.tagA);
                if (oneIsMore) {
                    Label several = new Label();
                    mv.visitVarInsn(Opcodes.ALOAD, list);
                    mv.visitInsn(Opcodes.ARRAYLENGTH);
                    mv.visitInsn(Opcodes.ICONST_1);
                    mv.visitJumpInsn(Opcodes.IF_ICMPNE, several);
                    mv.visitVarInsn(Opcodes.ALOAD, list);
                    mv.visitInsn(Opcodes.ICONST_0);
                    mv.visitInsn(Opcodes.AALOAD);
                    emitValuesOfOne();
                    mv.visitLabel(several);
                }
            }
        }

        /* Puts the values that the one on the stack hands over into the list. */
        private void emitValuesOfOne() {
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "values", "(" + Naming.internalToDesc(NamingCzar.internalObject) + ")" + LIST_DESC);
            mv.visitVarInsn(Opcodes.ASTORE, list);
        }

        /* The local of the value that the arm's test j is of. */
        private int local(Arm arm, int j, boolean closure) {
            int self = receiver(closure);
            return j == self ? 0 : (arm.listed != null ? free : first) + (self != Naming.NO_SELF && j > self ? j - 1 : j);
        }

        private void loadFromList(int index, int local) {
            mv.visitVarInsn(Opcodes.ALOAD, list);
            if (index < 0) mv.visitVarInsn(Opcodes.ILOAD, counter); else mv.visitLdcInsn(index);
            mv.visitInsn(Opcodes.AALOAD);
            mv.visitTypeInsn(Opcodes.CHECKCAST, Naming.ANY_TYPE_CLASS);
            mv.visitVarInsn(Opcodes.ASTORE, local);
        }

        /* Replaces an array of values on the stack by the one value that they are together. */
        private void emitTuple() {
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "tuple", "(" + LIST_DESC + ")" + Naming.internalToDesc(NamingCzar.internalObject));
        }

        void emitArm(Arm arm, TaggedFunctionName f, TaggedFunctionName declaration, boolean last_case) {
            // Will need lookahead for the next one.
            Label lookahead = new Label(), again = new Label();

            // if this was a generic method that needs inference, we need to include the receiver argument
            // in the inference even if the firstArgIndex is 1 so that we can include it in inference
            // and dispatch
            //KBN-WIP is there a cleaner way to do this?
            /* A generic method's closure takes self first and then the other arguments, wherever its declaration has self. */
            boolean closure = f != declaration;
            int self = closure ? Naming.NO_SELF : selfIndex();
            Arm.Listed listed = arm.listed;

            if (listed != null && listed.together) {
                mv.visitVarInsn(Opcodes.ALOAD, list);
                emitTuple();
                mv.visitTypeInsn(Opcodes.CHECKCAST, Naming.ANY_TYPE_CLASS);
                mv.visitVarInsn(Opcodes.ASTORE, free);
            } else if (listed != null) {
                mv.visitVarInsn(Opcodes.ALOAD, list);
                mv.visitInsn(Opcodes.ARRAYLENGTH);
                mv.visitLdcInsn(listed.count);
                mv.visitJumpInsn(listed.open ? Opcodes.IF_ICMPLT : Opcodes.IF_ICMPNE, lookahead);
                for (int j = 0; j < listed.count - (listed.open ? 1 : 0); j++) loadFromList(j, free + j);
                if (listed.open) {
                    for (Arm.Unknown u : arm.chosen)
                        if (u.leastOfAll != 0) {
                            mv.visitInsn(Opcodes.ACONST_NULL);
                            mv.visitVarInsn(Opcodes.ASTORE, u.leastOfAll);
                            mv.visitInsn(Opcodes.ACONST_NULL);
                            mv.visitVarInsn(Opcodes.ASTORE, u.joinOfAll);
                        }
                    mv.visitLdcInsn(listed.count - 1);
                    mv.visitVarInsn(Opcodes.ISTORE, counter);
                    mv.visitLabel(again);
                    loadFromList(-1, free + listed.count - 1);
                }
            }

            if (arm.isInferred() || !last_case)
                for (int j = 0; j < arm.tests.length; j++) {
                    // Load actual parameter
                    if (j != self) {
                        int descriptor = assumed.indexOf(j);
                        mv.visitVarInsn(Opcodes.ALOAD, descriptor < 0 ? local(arm, j, closure) : first + count + descriptor);
                        arm.tests[j].emitInstanceOf(mv, lookahead, descriptor < 0);
                    }
                }

            if (arm.isInferred()) emitStaticArguments(mv, arm, lookahead);

            if (listed != null && listed.open) {
                mv.visitIincInsn(counter, 1);
                mv.visitVarInsn(Opcodes.ILOAD, counter);
                mv.visitVarInsn(Opcodes.ALOAD, list);
                mv.visitInsn(Opcodes.ARRAYLENGTH);
                mv.visitJumpInsn(Opcodes.IF_ICMPLT, again);
                for (Arm.Unknown u : arm.chosen)
                    if (u.leastOfAll != 0) emitNotEmpty(mv, u, lookahead);
            }
            if (arm.isInferred() || !last_case) emitConditions(mv, arm, lookahead);

            if (arm.missing != null) {
                mv.visitLdcInsn(NodeUtil.nameString(declaration.tagF.name()));
                mv.visitLdcInsn(declaration.tagA + ", " + declaration.tagF.getSpan().toStringWithoutFiles());
                mv.visitLdcInsn(arm.missing.getName().getText());
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, NamingCzar.miscCodegen, NamingCzar.missingStaticArgument,
                                   Naming.makeMethodDesc(NamingCzar.descString + NamingCzar.descString + NamingCzar.descString, Naming.internalToDesc("java/lang/Error")));
                mv.visitInsn(Opcodes.ATHROW);
                mv.visitLabel(lookahead);
                return;
            }

            //Runtime inference for some cases
            List<StaticParam> staticParams = arm.isInferred() ? staticParametersOf(f.getF()) : null;
            if (staticParams != null) {
                emitClosure(arm, declaration, staticParams);

                //cast to object arrow
                /* A member whose one parameter is a tuple takes the tuple's elements, one
                 * parameter each, as its closure's apply does: the arm passes the elements, of
                 * the tuple that this dispatch method takes as one value (Arm.whole), or as it
                 * takes them (Arm.elements), as the plain arm below does. */
                boolean together = closure && arm.elements;
                int numParams = arm.whole != null ? arm.whole.getElements().size() : together ? 2 : arm.varargs != null ? arm.plain + 1 : arm.tests.length;
                InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.objectAbstractArrowTypeForNParams(numParams));

                //load parameters
                for (int j = 0; j < (together ? 1 : arm.plain); j++) {
                    // Load actual parameter
                    if (j != self && numParams > 0) {
                        mv.visitVarInsn(Opcodes.ALOAD, local(arm, j, closure));
                        //no cast needed here - done by apply method
                        if (arm.whole != null)
                            pushUntypedTupleElements(mv, numParams);
                    }
                }
                if (together) {
                    emitValues(arm, 1, closure);
                    emitTuple();
                }
                if (arm.varargs != null) emitVarargs(arm, f, closure);

                //call apply method
                String objectArrow = NamingCzar.objectArrowTypeForNParams(numParams);
                String applySig = InstantiatingClassloader.jvmSignatureForNTypes(numParams, NamingCzar.internalObject, Naming.internalToDesc(NamingCzar.internalObject));
                mv.visitMethodInsn(Opcodes.INVOKEINTERFACE, objectArrow, Naming.APPLY_METHOD, applySig);

                armAnswers(mv, f, null);
            } else {

                //no inferences needed
                loadThisForMethods(mv);

                int loaded = arm.whole != null && arm.whole.getElements().isEmpty() ? 0 : arm.plain;
                for (int j = 0; j < loaded; j++) {
                    // Load actual parameter
                    if (j != self) {
                        mv.visitVarInsn(Opcodes.ALOAD, local(arm, j, closure));
                        InstantiatingClassloader.generalizedCastTo(mv, arm.tests[j].fullname);
                        if (arm.whole != null)
                            CodeGen.pushTupleElements(mv, arm.tests[j].fullname);
                    }
                }
                if (arm.varargs != null) emitVarargs(arm, f, closure);

                if (arm.instance != null)
                    entry(f, arm.instance).call(mv);
                else
                    invokeParticularMethod(mv, f);
                armAnswers(mv, f, armResult(f, arm.instance));
            }

            mv.visitLabel(lookahead);
        }

        /* Pushes the closure of the arm's generic declaration at the static arguments found. */
        private void emitClosure(Arm arm, TaggedFunctionName declaration, List<StaticParam> staticParams) {
            //load instance cache table to avoid classloader when possible
            String tableName = generateClosureTableName(declaration); //use original function for table name
            String tableOwner = generateClosureTableOwner(declaration);
            mv.visitFieldInsn(Opcodes.GETSTATIC, tableOwner, tableName, Naming.CACHE_TABLE_DESC);

            //load template class name
            mv.visitLdcInsn(entry(declaration, null).templateClass());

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
                   int index = arm.argument(k);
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
                    int index = arm.argument(k);
                    mv.visitVarInsn(Opcodes.ALOAD, index);
                }

            }
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "loadClosureClass", ic_sig);
        }

        /*
         * Pushes the array of the arm's varargs parameter, of the values after its plain ones, in
         * order (functions.tex, section "Function Applications").
         */
        private void emitVarargs(Arm arm, TaggedFunctionName f, boolean closure) {
            int more = arm.tests.length - arm.plain;
            boolean open = arm.listed != null && arm.listed.open;
            if (!open && !arm.names(arm.varargs)) {
                int[] slots = new int[more];
                for (int j = 0; j < more; j++) slots[j] = local(arm, arm.plain + j, closure);
                CodeGen.emitVarargsArray(mv, arm.varargs, slots, f.tagA);
                return;
            }
            mv.visitLdcInsn(CodeGen.varargsFactory(f.tagA, arm.varargs));
            emitDescriptor(mv, arm.varargs, arm);
            if (arm.listed != null && !arm.listed.together) {
                mv.visitVarInsn(Opcodes.ALOAD, list);
                mv.visitLdcInsn(arm.plain - (receiver(closure) != Naming.NO_SELF ? 1 : 0));
            } else {
                emitValues(arm, arm.plain, closure);
                mv.visitLdcInsn(0);
            }
            CodeGen.emitArrayOfList(mv);
            if (!arm.isInferred())
                InstantiatingClassloader.generalizedCastTo(mv, NamingCzar.jvmTypeDesc(NamingCzar.varargsParamType(arm.varargs), ifNone, Flatten.Role.CAST_TARGET));
        }

        /* Pushes the array of the arm's values from the one at place from. */
        private void emitValues(Arm arm, int from, boolean closure) {
            mv.visitLdcInsn(arm.tests.length - from);
            mv.visitTypeInsn(Opcodes.ANEWARRAY, NamingCzar.internalObject);
            for (int j = from; j < arm.tests.length; j++) {
                mv.visitInsn(Opcodes.DUP);
                mv.visitLdcInsn(j - from);
                mv.visitVarInsn(Opcodes.ALOAD, local(arm, j, closure));
                mv.visitInsn(Opcodes.AASTORE);
            }
        }

        /* The call of the principal member, which takes what the method took. */
        void emitPrincipal() {
            TaggedFunctionName f = principalMember;
            List<StaticArg> at = templateStaticParams() == null ? null : STypesUtil.staticParamsToArgs(templateStaticParams());
            loadThisForMethods(mv);
            for (int j = 0; j < count; j++) mv.visitVarInsn(Opcodes.ALOAD, first + j);
            if (at != null) entry(f, at).call(mv); else invokeParticularMethod(mv, f);
            armAnswers(mv, f, armResult(f, at));
        }
    }

    /** The JVM type of a list of values whose number only a run tells. */
    public static final String LIST_DESC = "[Ljava/lang/Object;";

    /* The type of the elements of f's varargs parameter, null where it has none. */
    private static Type varargsOf(Functional f) {
        List<Param> ps = f.parameters();
        return ps.isEmpty() || !NodeUtil.isVarargsParam(ps.get(ps.size() - 1)) ? null : ps.get(ps.size() - 1).getVarargsType().unwrap();
    }

    /** What the member f of this set takes, over the static parameters of run, which is f, or the closure of a generic method. */
    protected Signature signature(TaggedFunctionName run, TaggedFunctionName f) {
        return Signature.of(run.tagF).get();
    }

    /* Goes to otherwise where a condition of the arm's where clause does not hold at the static arguments found. */
    private void emitConditions(MethodVisitor mv, Arm arm, Label otherwise) {
        for (Condition c : arm.conditions) emitCondition(mv, c, arm, ifNone, operatorParameters(), otherwise);
    }

    /**
     * Goes to otherwise where the condition c does not hold at the static arguments that the
     * code has where it runs: those that arm found, where it is not null, and those of the code
     * around, as emitDescriptor reads them.
     */
    public static void emitCondition(MethodVisitor mv, Condition c, Arm arm, APIName ifNone, Set<String> operatorsAround, Label otherwise) {
        if (c instanceof ExtendsCondition) {
            emitDescriptor(mv, ((ExtendsCondition) c).bound(), arm, ifNone, operatorsAround);
            emitDescriptor(mv, ((ExtendsCondition) c).tested(), arm, ifNone, operatorsAround);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
        } else {
            WhereConstraint asked = ((SizeCondition) c).constraint();
            if (asked instanceof IntConstraint) {
                IntConstraint ic = (IntConstraint) asked;
                emitSize(mv, ic.getLeft(), arm, ifNone, operatorsAround);
                emitSize(mv, ic.getRight(), arm, ifNone, operatorsAround);
                mv.visitLdcInsn(ic.getOp().getText());
                mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "sizesHold", "(" + SIZE_DESC + SIZE_DESC + NamingCzar.descString + ")Z");
            } else {
                emitTruth(mv, ((BoolConstraintExpr) asked).getConstraint(), arm, ifNone, operatorsAround);
            }
        }
        mv.visitJumpInsn(Opcodes.IFEQ, otherwise);
    }

    private static final String SIZE_DESC = "Ljava/math/BigInteger;";

    /* Pushes the number that the size is, null where an operation of it is not computed. */
    private static void emitSize(MethodVisitor mv, IntExpr size, Arm arm, APIName ifNone, Set<String> operatorsAround) {
        if (size instanceof IntBinaryOp) {
            emitSize(mv, ((IntBinaryOp) size).getLeft(), arm, ifNone, operatorsAround);
            emitSize(mv, ((IntBinaryOp) size).getRight(), arm, ifNone, operatorsAround);
            mv.visitLdcInsn(((IntBinaryOp) size).getOp().getText());
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "size", "(" + SIZE_DESC + SIZE_DESC + NamingCzar.descString + ")" + SIZE_DESC);
        } else {
            emitDescriptor(mv, NodeFactory.makeIntArg(NodeUtil.getSpan(size), size), arm, ifNone, operatorsAround);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "size", "(" + Naming.RTTI_CONTAINER_DESC + ")" + SIZE_DESC);
        }
    }

    /* Pushes 1 where the boolean static expression holds, else 0. */
    private static void emitTruth(MethodVisitor mv, BoolExpr e, Arm arm, APIName ifNone, Set<String> operatorsAround) {
        if (e instanceof BoolBase) {
            mv.visitInsn(((BoolBase) e).isBoolVal() ? Opcodes.ICONST_1 : Opcodes.ICONST_0);
        } else if (e instanceof BoolUnaryOp) {
            emitTruth(mv, ((BoolUnaryOp) e).getBoolVal(), arm, ifNone, operatorsAround);
            emitNot(mv);
        } else if (e instanceof BoolBinaryOp) {
            String op = ((BoolBinaryOp) e).getOp().getText();
            emitTruth(mv, ((BoolBinaryOp) e).getLeft(), arm, ifNone, operatorsAround);
            if (op.equals("->") || op.equals("=")) emitNot(mv); // -> is IMPLIES
            emitTruth(mv, ((BoolBinaryOp) e).getRight(), arm, ifNone, operatorsAround);
            mv.visitInsn(op.equals("AND") ? Opcodes.IAND : op.equals("=") ? Opcodes.IXOR : Opcodes.IOR);
        } else {
            emitDescriptor(mv, NodeFactory.makeBoolArg(NodeUtil.getSpan(e), e), arm, ifNone, operatorsAround);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "isTrue", "(" + Naming.RTTI_CONTAINER_DESC + ")Z");
        }
    }

    private static void emitNot(MethodVisitor mv) {
        mv.visitInsn(Opcodes.ICONST_1);
        mv.visitInsn(Opcodes.IXOR);
    }

    /*
     * Finds the arm's static arguments in the types that its tests have found, and leaves the
     * descriptor of each in its local; goes to otherwise where the values are of the
     * declaration's types at none.
     */
    private void emitStaticArguments(MethodVisitor mv, Arm arm, Label otherwise) {
        for (Arm.Unknown u : arm.unknowns)
            if (u.written != null) {
                emitDescriptor(mv, u.written, null);
                mv.visitVarInsn(Opcodes.ASTORE, u.writtenAt);
            }
        for (Arm.Step step : arm.steps) {
            Arm.Unknown u = step.of;
            if (step.fixed) {
                /* The first place is the argument, and each other one is the same type: each lies below the other. */
                int argument = u.exact.get(0);
                for (int place : u.exact.subList(1, u.exact.size())) emitSame(mv, argument, place, otherwise);
                for (int place : u.below) emitBelow(mv, place, argument, otherwise);
                for (int place : u.above) emitBelow(mv, argument, place, otherwise);
                for (Arm.Unknown b : u.bounded) emitBelow(mv, b.local, argument, otherwise);
                emitWithinBounds(mv, u, argument, otherwise);
            } else {
                for (int place : u.lowers()) {
                    for (int cap : u.above) emitBelow(mv, place, cap, otherwise);
                    emitWithinBounds(mv, u, place, otherwise);
                }
            }
            for (Arm.Match m : step.matches) {
                mv.visitVarInsn(Opcodes.ALOAD, m.place);
                m.bound.emitInstanceOf(mv, otherwise, false);
                for (Pair<Arm.Unknown, Integer> again : m.again)
                    emitSame(mv, again.first().exact.get(0), again.second(), otherwise);
            }
            if (step.fixed) {
                mv.visitVarInsn(Opcodes.ALOAD, u.exact.get(0));
                mv.visitVarInsn(Opcodes.ASTORE, u.local);
            }
        }
        if (arm.missing == null)
            for (Arm.Unknown u : arm.chosen) {
                if (u.leastOfAll != 0) emitOfAll(mv, u, otherwise);
                emitChosen(mv, u, arm);
                mv.visitVarInsn(Opcodes.ASTORE, u.local);
                if (u.leastOfAll == 0) emitNotEmpty(mv, u, otherwise);
            }
        for (Arm.Cap cap : arm.caps) {
            mv.visitVarInsn(Opcodes.ALOAD, cap.place);
            mv.visitTypeInsn(Opcodes.CHECKCAST, Naming.RTTI_CONTAINER_TYPE); // the local can hold it at its descriptor's interface
            emitDescriptor(mv, cap.type, arm);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
            mv.visitJumpInsn(Opcodes.IFEQ, otherwise);
        }
    }

    /* Goes to otherwise unless the type in the local below lies below the one in the local above. */
    private static void emitBelow(MethodVisitor mv, int below, int above, Label otherwise) {
        mv.visitVarInsn(Opcodes.ALOAD, above);
        mv.visitVarInsn(Opcodes.ALOAD, below);
        mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
        mv.visitJumpInsn(Opcodes.IFEQ, otherwise);
    }

    private static void emitSame(MethodVisitor mv, int one, int other, Label otherwise) {
        emitBelow(mv, other, one, otherwise);
        emitBelow(mv, one, other, otherwise);
    }

    /* Goes to otherwise unless the type in the local place lies below each bound of u that names no static parameter. */
    private void emitWithinBounds(MethodVisitor mv, Arm.Unknown u, int place, Label otherwise) {
        for (Type b : u.bounds) {
            emitDescriptor(mv, b, null);
            mv.visitVarInsn(Opcodes.ALOAD, place);
            mv.visitMethodInsn(Opcodes.INVOKEVIRTUAL, Naming.RTTI_CONTAINER_TYPE, Naming.RTTI_SUBTYPE_METHOD_NAME, Naming.RTTI_SUBTYPE_METHOD_SIG);
            mv.visitJumpInsn(Opcodes.IFEQ, otherwise);
        }
    }

    /* Has the types of one more value say what they say of the argument of u; goes to otherwise where one below it does not lie below each one above it. */
    private static void emitOfAll(MethodVisitor mv, Arm.Unknown u, Label otherwise) {
        emitFold(mv, u.leastOfAll, u.above, "least");
        emitFold(mv, u.joinOfAll, u.lowers(), "join");
        if (!u.above.isEmpty() && !u.lowers().isEmpty()) emitBelow(mv, u.joinOfAll, u.leastOfAll, otherwise);
    }

    private static void emitFold(MethodVisitor mv, int into, List<Integer> places, String helper) {
        for (int place : places) {
            mv.visitVarInsn(Opcodes.ALOAD, into);
            mv.visitVarInsn(Opcodes.ALOAD, place);
            emitOneOf(mv, helper);
            mv.visitVarInsn(Opcodes.ASTORE, into);
        }
    }

    /*
     * Pushes the argument of u, which no value fixes: the one that the call tells, or the
     * greatest type below its upper bounds.  Where that is an intersection, the join of the
     * types below it stands in for it, if it is one of them (RTHelpers.argument).
     */
    private void emitChosen(MethodVisitor mv, Arm.Unknown u, Arm arm) {
        if (u.given != null) {
            emitDescriptor(mv, u.given, null);
            return;
        }
        boolean ofAll = u.leastOfAll != 0;
        int n = 0;
        for (int place : ofAll && !u.above.isEmpty() ? Useful.list(u.leastOfAll) : u.above) {
            mv.visitVarInsn(Opcodes.ALOAD, place);
            if (n++ > 0) emitOneOf(mv, "least");
        }
        for (Type t : u.openUpper) {
            emitDescriptor(mv, t, arm);
            if (n++ > 0) emitOneOf(mv, "least");
        }
        for (Type t : u.upper) {
            emitDescriptor(mv, t, null);
            if (n++ > 0) emitOneOf(mv, "least");
        }
        List<Integer> lowers = u.lowers();
        if (lowers.isEmpty() || n == 1 && !ofAll) return;
        int k = 0;
        for (int place : ofAll ? Useful.list(u.joinOfAll) : lowers) {
            mv.visitVarInsn(Opcodes.ALOAD, place);
            if (k++ > 0) emitOneOf(mv, "join");
        }
        emitOneOf(mv, "argument");
    }

    /*
     * Goes to otherwise where the argument of u is the intersection of types that values place
     * above it, and no value shows a type below: they can exclude each other, and no static
     * argument is BottomType (overloading.tex, section "Overloading Resolution").
     */
    private static void emitNotEmpty(MethodVisitor mv, Arm.Unknown u, Label otherwise) {
        if (u.given != null || u.above.isEmpty() || !u.lowers().isEmpty()) return;
        mv.visitVarInsn(Opcodes.ALOAD, u.local);
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "isIntersection", "(" + Naming.RTTI_CONTAINER_DESC + ")Z");
        mv.visitJumpInsn(Opcodes.IFNE, otherwise);
    }

    private static void emitOneOf(MethodVisitor mv, String helper) {
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, helper,
                           Naming.makeMethodDesc(Naming.RTTI_CONTAINER_DESC + Naming.RTTI_CONTAINER_DESC, Naming.RTTI_CONTAINER_DESC));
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

    private void emitDescriptor(MethodVisitor mv, Type t, Arm arm) {
        emitDescriptor(mv, t, arm, ifNone, operatorParameters());
    }

    private void emitDescriptor(MethodVisitor mv, StaticArg sa, Arm arm) {
        emitDescriptor(mv, sa, arm, ifNone, operatorParameters());
    }

    /* The operator parameters of the code that holds this dispatch method. */
    private Set<String> operatorParameters() {
        Set<String> operators = new HashSet<String>();
        if (templateStaticParams() != null)
            for (StaticParam sp : templateStaticParams())
                if (sp.getKind() instanceof KindOp) operators.add(sp.getName().getText());
        return operators;
    }

    /**
     * Pushes the descriptor of the type t, by recursing through the structure, grabbing
     * singletons or invoking factory methods.  The argument of a static parameter of arm, where
     * that is not null, stands in its local; where t names no such one but one of the code
     * around, the class loader writes the descriptor (MethodInstantiater.RTTI_METHOD).  Of the
     * operators in t, operatorsAround are static parameters of that code.
     */
    public static void emitDescriptor(MethodVisitor mv, Type t, Arm arm, APIName ifNone, Set<String> operatorsAround) {
        if (t instanceof TraitSelfType) t = ((TraitSelfType) t).getNamed();
        boolean open = arm != null && arm.names(t);
        if (t instanceof UnionType) {
            List<Type> es = ((UnionType) t).getElements();
            mv.visitLdcInsn(es.size());
            mv.visitTypeInsn(Opcodes.ANEWARRAY, Naming.RTTI_CONTAINER_TYPE);
            for (int i = 0; i < es.size(); i++) {
                mv.visitInsn(Opcodes.DUP);
                mv.visitLdcInsn(i);
                emitDescriptor(mv, es.get(i), arm, ifNone, operatorsAround);
                mv.visitInsn(Opcodes.AASTORE);
            }
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.RT_HELPERS, "union", Naming.makeMethodDesc(Naming.RTTI_CONTAINER_ARRAY_DESC, Naming.RTTI_CONTAINER_DESC));
        } else if (!open && namesStaticParameterAround(t, operatorsAround)) {
            emitLoadersDescriptor(mv, NodeFactory.makeTypeArg(t), ifNone);
        } else if (t instanceof VarType) {
            mv.visitVarInsn(Opcodes.ALOAD, arm.local(((VarType) t).getName()));
        } else if (t instanceof TraitType) {
            List<StaticArg> args = ((TraitType) t).getArgs();
            if (args != null && args.size() > 0) {
                //recurse
                List<String> operators = new ArrayList<String>();
                for (StaticArg sa : args)
                    if (sa instanceof OpArg) operators.add(((OpArg) sa).getId().getText());
                    else emitDescriptor(mv, sa, arm, ifNone, operatorsAround);
                //find component for type and call factory
                String typeName = Naming.oprArgAnnotatedRTTI(CodeGen.stemFromId(((TraitType) t).getName(), NamingCzar.javaPackageClassForApi(ifNone)), operators);
                int n = args.size() - operators.size();
                if (n == 0)
                    mv.visitFieldInsn(Opcodes.GETSTATIC, Naming.stemClassToRTTIclass(typeName), Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
                else
                    mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.stemClassToRTTIclass(typeName),Naming.RTTI_FACTORY, Naming.rttiFactorySig(n));
            } else {
                //find component for type and grab singleton RTTI
                String typeName = NamingCzar.jvmTypeDesc(t, ifNone, Flatten.Role.CLASS);
                mv.visitFieldInsn(Opcodes.GETSTATIC, typeName + Naming.RTTI_CLASS_SUFFIX, Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
            }
        } else if (t instanceof TupleType && !((TupleType) t).getElements().isEmpty()) {
            List<Type> es = ((TupleType) t).getElements();
            for (Type e : es) emitDescriptor(mv, e, arm, ifNone, operatorsAround);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.stemClassToRTTIclass(Naming.tupleRTTIclass(es.size())), Naming.RTTI_FACTORY, Naming.rttiFactorySig(es.size()));
        } else if (t instanceof ArrowType) {
            emitDescriptor(mv, ((ArrowType) t).getDomain(), arm, ifNone, operatorsAround);
            emitDescriptor(mv, ((ArrowType) t).getRange(), arm, ifNone, operatorsAround);
            mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.stemClassToRTTIclass(Naming.arrowRTTIclass(2)), Naming.RTTI_FACTORY, Naming.rttiFactorySig(2));
        } else if (open) {
            throw new CompilerError("No descriptor of the type " + t);
        } else if (t instanceof AnyType || t instanceof TupleType) { // that is (); the run time's own classes
            mv.visitFieldInsn(Opcodes.GETSTATIC, Naming.stemClassToRTTIclass(NamingCzar.jvmTypeDesc(t, ifNone, Flatten.Role.CAST_TARGET)),
                              Naming.RTTI_SINGLETON, Naming.RTTI_CONTAINER_DESC);
        } else {
            mv.visitFieldInsn(Opcodes.GETSTATIC, NamingCzar.jvmTypeDesc(t, ifNone, Flatten.Role.CAST_TARGET), Naming.RTTI_FIELD, Naming.RTTI_CONTAINER_DESC);
        }
    }

    /** The operators in the type t that are static parameters in scope. */
    public static Set<String> operatorsAround(Type t, final TypeAnalyzer scope) {
        final Set<String> operators = new HashSet<String>();
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forOpArg(OpArg a) {
                if (scope.env().staticParam(a.getId()).isDefined()) operators.add(a.getId().getText());
            }
        });
        return operators;
    }


    private static void emitDescriptor(MethodVisitor mv, StaticArg sa, Arm arm, APIName ifNone, Set<String> operatorsAround) {
        if (sa instanceof TypeArg) {
            emitDescriptor(mv, ((TypeArg) sa).getTypeArg(), arm, ifNone, operatorsAround);
            return;
        }
        IdOrOp name = Arm.nameOf(sa);
        if (name != null && arm != null && arm.isOwn(name))
            mv.visitVarInsn(Opcodes.ALOAD, arm.local(name));
        else if (sa instanceof IntArg && ((IntArg) sa).getIntVal() instanceof IntBase || sa instanceof BoolArg && ((BoolArg) sa).getBoolArg() instanceof BoolBase)
            MethodInstantiater.sizeReference(mv, sa.accept(NamingCzar.spkTagger(null)).getB());
        else
            emitLoadersDescriptor(mv, sa, ifNone);
    }

    /* Whether the type t names a static parameter of the code around, whose operator parameters are operators. */
    private static boolean namesStaticParameterAround(Type t, final Set<String> operators) {
        final boolean[] found = { false };
        t.accept(new com.sun.fortress.nodes.NodeDepthFirstVisitor_void() {
            @Override public void forVarType(VarType v) { found[0] = true; }
            @Override public void forIntRef(IntRef r) { found[0] = true; }
            @Override public void forBoolRef(BoolRef r) { found[0] = true; }
            @Override public void forOpArg(OpArg a) { found[0] |= operators.contains(a.getId().getText()); }
        });
        return found[0];
    }

    private static void emitLoadersDescriptor(MethodVisitor mv, StaticArg sa, APIName ifNone) {
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.magicInterpClass,
                Naming.opForString(MethodInstantiater.RTTI_METHOD, NamingCzar.instantiatedGenericDecoration(Useful.list(sa), ifNone)),
                "()" + Naming.RTTI_CONTAINER_DESC);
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

        invokeParticularMethod(mv, f);
        armAnswers(mv, f, armResult(f, null));
    }

    /*
     * The end of the arm f, whose call has left its value on the stack at the type held, null
     * where nothing is known of it: this dispatch method answers it at its own range.  The
     * Return Type Rule makes it a value of the range at every instance at which the arm is
     * reached.
     */
    private void armAnswers(MethodVisitor mv, TaggedFunctionName f, Type held) {
        if (f.getReturnType() instanceof BottomType)
            CodeGen.castToBottom(mv);
        else
            Conversion.convert(mv, ta, principalMember == null ? ifNone : principalMember.tagA, Left.at(held),
                               Wanted.at(principalMember == null ? getRange() : principalMember.getReturnType()));
        mv.visitInsn(Opcodes.ARETURN);
    }

    /*
     * The type at which the method that the arm f calls answers, at the static arguments at.
     * Null where at is and the type names static parameters of f, which no class of this
     * dispatch method names.
     */
    private Type armResult(TaggedFunctionName f, List<StaticArg> at) {
        Type declared = f.getReturnType();
        if (at != null) return new StaticTypeReplacer(staticParametersOf(f.getF()), at).replaceIn(declared);
        return f != principalMember && namesStaticParameter(declared, armStaticParameters(f.getF())) ? null : declared;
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
        } else if (fu instanceof DeclaredMethod || fu instanceof Constructor) {
            List<StaticParam> lsp = Signature.boundedParameters(fu);
            if (lsp.size() > 0)
                params = lsp;
        } else if (fu instanceof FieldGetterOrSetterMethod) {
            List<StaticParam> lsp = fu.staticParameters();
            if (lsp.size() > 0)
                params = lsp;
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
        if (principalMember != null) {
            writeDispatch(entry(null), cv);
            if (choosesAmongWritten()) writtenEntry(null, cv);
        }
    }

    /*
     * Whether this set, a component's own, writes a class beside its dispatch method's for the
     * calls that write the static arguments: several of its declarations take them.  Else such a
     * call reaches the one that does (Naming.WRITTEN_TAG).
     */
    protected boolean choosesAmongWritten() {
        return !argumentsWritten && !principalMember.tagF.staticParameters().isEmpty() && writtenSet().lessSpecificThanSoFar.size() > 1;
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
                    dispatchSignature(entry),
                    null, // signature, // depends on generics, I think
                    getExceptions()); // exceptions);
        
        generateBody(mv);
        
        if (entry.isTemplate()) {
            InstantiatingClassloader.optionalStaticsAndClassInitForTO(isf_list, cv);
            cv.dumpClass(entry.templateClass(), entry.templateData());
        }
    }

    protected void generateBody(MethodVisitor mv) {
        mv.visitCode();
     //   Label fail = new Label();

        generateCall(mv); // Guts of overloaded method

        // Emit failure case
//        mv.visitLabel(fail);
//        // Boilerplate for throwing an error.
//        // mv.visitFrame(Opcodes.F_SAME, 0, null, 0, null);
        
        mv.visitMethodInsn(Opcodes.INVOKESTATIC,
                           NamingCzar.miscCodegen, NamingCzar.matchFailure, NamingCzar.errorReturn);
        mv.visitInsn(Opcodes.ATHROW);

        mv.visitMaxs(Naming.ignoredMaxsParameter, Naming.ignoredMaxsParameter); // autocomputed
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

    /** The members of this set that a call which f takes can run, f among them. */
    public Set<TaggedFunctionName> membersAtOrBelow(TaggedFunctionName f) {
        Set<TaggedFunctionName> result = new HashSet<TaggedFunctionName>();
        result.add(f);
        for (TaggedFunctionName g : lessSpecificThanSoFar)
            if (g != f && canRunFor(f, g)) result.add(g);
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
     * One argument can be the tuple of the parameters that a member below takes.
     * A member with static parameters, or whose parameter takes an assumed type at some
     * instances alone of the static parameters around the call, goes to tested too: a
     * descriptor of the assumed type tells where the call runs (generateDispatchAmong).
     * Answers null where such a test is not made: for a varargs parameter, and for
     * one that takes the arguments as one tuple, or a tuple's elements.
     */
    public Set<TaggedFunctionName> membersUnderAssumptions(TaggedFunctionName principal, List<Type> assumed, List<Type> others,
                                                            Set<TaggedFunctionName> tested) {
        Set<TaggedFunctionName> result = new HashSet<TaggedFunctionName>();
        boolean oneEach = true;
        for (TaggedFunctionName g : membersAtOrBelow(principal)) {
            Signature signature = signature(g, g).apartFrom(ta);
            boolean generic = !signature.staticParameters().isEmpty();
            TypeAnalyzer inside = !generic ? ta : ta.extendJ(signature.staticParameters(), edu.rice.cs.plt.tuple.Option.<com.sun.fortress.nodes.WhereClause>none());
            List<Reading> readings = signature.readingsOf(assumed.size());
            boolean oneByOne = !readings.isEmpty() && !readings.get(0).whole();
            boolean takes = oneByOne || assumed.size() == 1, open = generic;
            for (int j = 0; takes && j < assumed.size(); j++) {
                Type p = oneByOne ? readings.get(0).typeList().get(j) : signature.domain();
                Type a = assumed.get(j);
                if (a == null)
                    takes = others.get(j) == null || !inside.definitelyExcludes(others.get(j), p);
                else if (generic)
                    takes = !inside.definitelyExcludes(a, p);
                else if (!ta.lteq(a, p)) {
                    takes = namesStaticParameterAround(a, Collections.<String>emptySet()) && !ta.definitelyExcludes(a, p);
                    open = true;
                }
            }
            if (!takes && g != principal) continue;
            result.add(g);
            if (open && g != principal) tested.add(g);
            oneEach &= oneByOne && !readings.get(0).elements() && signature.varargsType().isNone();
        }
        return tested.isEmpty() || oneEach ? result : null;
    }

    /**
     * Emits into cv a public static method named methodName, at principal's
     * signature, that dispatches among members alone as this set's own dispatch
     * methods do: by the run-time types of the arguments, the most specific
     * member first, principal last, each arm calling its member's own body.
     * members are members of this set, which split has split, at or below
     * principal, and principal among them.  Of an argument whose place assumed has, the method
     * takes a descriptor too, after all arguments, and tests that type in the place of the value's.
     * Answers the method's signature.
     */
    public String generateDispatchAmong(Set<TaggedFunctionName> members, TaggedFunctionName principal,
                                        String methodName, List<Integer> assumed, CodeGenClassWriter cv) {
        OverloadSet among = among(members, principal);
        among.assumed = assumed;
        Entry entry = among.entry(null);
        among.writeDispatch(entry.named(entry.owner, methodName), cv);
        return among.dispatchSignature(entry);
    }

    /* The places of the arguments whose type this set's dispatch method takes as a descriptor. */
    private List<Integer> assumed = Collections.emptyList();

    private String dispatchSignature(Entry entry) {
        String signature = entry.signature();
        int end = signature.lastIndexOf(')');
        return signature.substring(0, end) + Naming.RTTI_CONTAINER_DESC.repeat(assumed.size()) + signature.substring(end);
    }

    /* The set of members, some of this set's, below principal, in the whole set's order, as split gives its subsets. */
    private OverloadSet among(Set<TaggedFunctionName> members, TaggedFunctionName principal) {
        OverloadSet among = makeSubset(new HashSet<TaggedFunctionName>(members), principal, this);
        among.overloadSubsets = overloadSubsets;
        List<TopSortItemImpl<TaggedFunctionName>> order = new ArrayList<TopSortItemImpl<TaggedFunctionName>>();
        for (TaggedFunctionName f : specificDispatchOrder)
            order.add(new POTFN(f));
        among.splitInternal(order);
        return among;
    }

    /** The local of a dispatch method that holds the first value beside the receiver. */
    protected int firstArg() {
        return 0;
    }

    static public class Local extends AmongApis {
        public Local(final APIName apiname, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<Functional> defs) {
            super(apiname, name, ta, Useful.applyToAll(defs, new F<Functional, TaggedFunctionName>() {

                @Override
                public TaggedFunctionName apply(Functional f) {
                    return new TaggedFunctionName(apiname, f);
                }
            }));
        }

    }

    static public abstract class Factory {
        abstract public OverloadSet make(final APIName apiname, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<Functional> defs);
    }
    
    static public final Factory localFactory = new Factory() {

        @Override
        public OverloadSet make(APIName apiname, IdOrOpOrAnonymousName name,
                TypeAnalyzer ta, Set<Functional> defs) {
            return new Local(apiname, name, ta, defs);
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
                TypeAnalyzer ta, Set<Functional> defs) {
            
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
            
            return new ForTraitOrObject(apiname, name, ta, defs, null, self_index, cnb, call, cg);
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
                TypeAnalyzer ta, Set<Functional> defs, OverloadSet parent,
                int self_index, ClassNameBundle cnb, Entry.Call call, CodeGen cg) {
            super(apiname, name, ta, new MemberOracle(cg.amongMembers()), Useful.applyToAll(defs, new F<Functional, TaggedFunctionName>() {

                @Override
                public TaggedFunctionName apply(Functional f) {
                    return new TaggedFunctionName(apiname, f);
                }
            }), null);
            
            selfIndex = self_index;
            this.cnb = cnb;
            this.call = call;
            this.cg = cg;
        }
        
        ForTraitOrObject(APIName ifNone,
                IdOrOpOrAnonymousName name,
                TypeAnalyzer ta,
                Set<TaggedFunctionName> childLSTSF,
                OverloadSet parent,
                boolean this_disambiguates_the_erasure,
                int self_index, ClassNameBundle cnb, Entry.Call call, CodeGen cg) {
            super(ifNone, name, ta, new MemberOracle(cg.amongMembers()), childLSTSF, null);
            selfIndex = self_index;
            this.cnb = cnb;
            this.call = call;
            this.cg = cg;
        }

        protected OverloadSet makeSubset(Set<TaggedFunctionName> childLSTSF, TaggedFunctionName _principalMember, OverloadSet parent) {
            OverloadSet subset = new ForTraitOrObject(ifNone, name, ta, childLSTSF, parent, true, selfIndex, cnb, call, cg);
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

        /**
         * The dispatch method of a functional method is a method of the
         * receiver's class: self is the receiver, in local 0, and the other
         * arguments follow in their order, without self, as a functional
         * method's own body takes them.
         */
        @Override
        protected int firstArg() {
            return 1;
        }
        
        @Override
        protected int selfIndex() {
            return this.selfIndex;
        }

        private FnNameInfo info(Functional f) {
            return new FnNameInfo(f, cg.thisApi());
        }

        /** One that stands in another's place where its where clause holds is tested before that one, and tests the clause. */
        @Override
        boolean fLessSpecThanG(TaggedFunctionName f, TaggedFunctionName g) {
            return cg.replacesAtSome(g.tagF, f.tagF) || super.fLessSpecThanG(f, g);
        }

        /**
         * A method of this set's class, or the method that holds the body of one with static
         * parameters, or of one whose slot is another's (ClassPlan.Member.besideItsReplacer).
         */
        @Override
        protected Entry entry(TaggedFunctionName f, List<StaticArg> at) {
            ClassPlan.Member inherited = cg.inheritedMember(f.tagF);
            if (inherited != null && inherited.besideItsReplacer()) return inherited.code();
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
                           cnb.stemClassName + Naming.UP_INDEX + NodeUtil.nameSuffixString(name)
                           + (argumentsWritten ? Naming.WRITTEN_TAG : ""));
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
                boolean in_a_trait = call == Entry.Call.INTERFACE;
                /* Two whose bounds alone differ have one template's name, and each a finder of its own. */
                List<TaggedFunctionName> found = new ArrayList<TaggedFunctionName>(dispatchedToo);
                found.add(principalMember);
                /* The class beside a trait's interface holds the finders, and the interface none. */
                boolean planned = !in_a_trait;
                for (TaggedFunctionName f : found)
                    planned |= cg.dispatchesAt(slot(f) + Naming.GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT, Entry.FINDER_SIGNATURE);
                if (!planned) return;
                String template = writeTemplate(this);
                writeTemplate(writtenSet());
                for (TaggedFunctionName f : found) {
                    overloadNames.take(entry(f.tagF, Entry.Place.METHOD).nameAtInstance());
                    cg.generateGenericMethodClosureFinder(slot(f), Naming.cacheTableName(slot(f)), template,
                            in_a_trait ? cg.traitOrObjectName + NamingCzar.springBoard : cg.traitOrObjectName, in_a_trait);
                }
            } else if ((principalMember != null || takeOneNumberOfValues()) &&
                       cg.dispatchesAt(NodeUtil.nameSuffixString(name), getSignature(selfIndex))) {
                /* Not a subset whose declarations no slot has together, nor one whose method the superclass has. */
                MethodVisitor mv = cv.visitMethod(Opcodes.ACC_PUBLIC, // access,
                        NodeUtil.nameSuffixString(name), // name,
                        getSignature(selfIndex), // sp.getFortressifiedSignature(),
                        null, // signature, // depends on generics, I think
                        getExceptions()); // exceptions);

                generateBody(mv);
            }
        }
        
        private boolean takeOneNumberOfValues() {
            Set<Integer> numbers = new HashSet<Integer>();
            for (TaggedFunctionName f : lessSpecificThanSoFar) numbers.add(varargsOf(f.tagF) != null ? -1 : f.getParameters().size());
            return numbers.size() == 1 && !numbers.contains(-1);
        }

        /* Writes the class of the dispatch method of the set s, whose principal member is generic. */
        private String writeTemplate(final OverloadSet s) {
            return cg.generateGenericFunctionClass(s.entry(null), new CodeGen.GenericMethodBodyMaker() {
                @Override
                public void generateGenericMethodBody(CodeGen cg, String name, String sig) {
                    MethodVisitor mv = cg.getCw().visitCGMethod(Opcodes.ACC_PUBLIC + Opcodes.ACC_STATIC, name, sig, null, null);
                    s.generateBody(mv);
                }
            }, cg.traitOrObjectName);
        }

        /* An inherited method at the static arguments of its type, as this set's trait or object has it. */
        @Override
        protected Signature signature(TaggedFunctionName run, TaggedFunctionName f) {
            ClassPlan.Member inherited = run == f ? cg.inheritedMember(f.tagF) : null;
            if (inherited == null) return super.signature(run, f);
            Signature declared = Signature.of(inherited.functional()).get();
            return declared.at(((HasSelfType) inherited.functional()).traitStaticParameters(), inherited.owner().getArgs());
        }

        /**
         * @param fu
         * @return
         */
        protected List<StaticParam> staticParametersOf(Functional fu) {
            // unlike top-level functional methods only "have" their own 
            // static parameters (i.e., trait static parameters are ignored).
            List<StaticParam> params = Signature.boundedParameters(fu);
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
        /** What a call that writes the static arguments of f reaches, at at; at f's own static parameters where at is null. */
        Entry written(TaggedFunctionName f, List<StaticArg> at);
    }

    static public class AmongApis extends OverloadSet {

        /* Set by the code generator for a caller's overload method; each subset shares it. */
        protected CallTargets callTargets;

        public void setCallTargets(CallTargets targets) {
            callTargets = targets;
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
            String name = tabledByCaller(f) ?
                Naming.cacheTableName(f.tagA.getText() + "." + f.tagF.unambiguousName().getText()) :
                super.generateClosureTableName(f);
            return argumentsWritten && (callTargets != null || f.tagF instanceof FunctionalMethod) ? name + Naming.WRITTEN_TAG : name;
        }

        @Override
        protected Entry entry(TaggedFunctionName f, List<StaticArg> at) {
            if (argumentsWritten && callTargets != null) return callTargets.written(f, at);
            Entry own = super.entry(f, at);
            return argumentsWritten && f.tagF instanceof FunctionalMethod ? own.written() : own;
        }

        /* A caller's set writes one where a call names it (writtenEntry). */
        @Override
        protected boolean choosesAmongWritten() {
            return callTargets == null && super.choosesAmongWritten();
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
            if (!argumentsWritten)
                for (OverloadSet s : getOverloadSubsets().values())
                    if (s.writtenSet != null) names.addAll(((AmongApis) s.writtenSet).callersTables());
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
                            OverloadSet parent) {
            super(ifNone, name, ta, oa, lessSpecificThanSoFar, parent);
        }

        public AmongApis(APIName ifNone, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<TaggedFunctionName> defs) {
            super(name, ta, new OverloadingOracle(ta), defs, ifNone);
        }
        
        protected AmongApis(APIName ifNone, IdOrOpOrAnonymousName name, TypeAnalyzer ta, Set<TaggedFunctionName> defs, OverloadSet parent) {
            super(ifNone, name, ta, new OverloadingOracle(ta), defs, parent);
        }

		protected OverloadSet makeSubset(Set<TaggedFunctionName> childLSTSF, TaggedFunctionName _principalMember, OverloadSet parent) {
            AmongApis subset = new AmongApis(ifNone, name, ta, new OverloadingOracle(ta), childLSTSF, parent);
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
