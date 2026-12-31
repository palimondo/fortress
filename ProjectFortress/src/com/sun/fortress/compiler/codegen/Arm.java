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
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.OverloadSet.SelfTypeStructure;
import com.sun.fortress.compiler.OverloadSet.SizeLiteralStructure;
import com.sun.fortress.compiler.OverloadSet.TypeStructure;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.Method;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.AbbreviatedType;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.BaseType;
import com.sun.fortress.nodes.BottomType;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.IntArg;
import com.sun.fortress.nodes.IntBase;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.KindInt;
import com.sun.fortress.nodes.KindNat;
import com.sun.fortress.nodes.NamedType;
import com.sun.fortress.nodes.OpArg;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TraitSelfType;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.TypeArg;
import com.sun.fortress.nodes.VarType;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.OverloadingOracle;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.MultiMap;
import com.sun.fortress.useful.Useful;

/**
 * Whether one declaration runs with the values that a dispatch method takes, and at which static
 * arguments: what the method tests of each value, what fixes each static argument, and how the
 * values go to the declaration.  It is made at compile time and writes nothing; the dispatch
 * method writes its branch from it (OverloadSet.generateCall).
 */
public final class Arm {

    /** What is tested of each value that the dispatch method takes, in the declaration's order; null at self, which needs no test. */
    public final TypeStructure[] tests;

    /** The type of the declaration's one parameter, a tuple type or (), where the dispatch method takes a value of it as one value; else null. */
    public final TupleType whole;

    /** Whether the dispatch method takes the elements of the declaration's one parameter, of a tuple type. */
    public final boolean elements;

    /** The declaration's static parameters whose arguments the values give, in the order in which they are found; empty where they give none. */
    public final List<Unknown> unknowns;

    /** The structure of the result type.  Nothing reads it yet. */
    final TypeStructure result;

    /**
     * A static parameter of the declaration, and what fixes its argument.  A place is the local
     * that holds the type, or the size, that a test found in a value where the parameter stands.
     */
    public static final class Unknown {
        public final StaticParam parameter;
        /** The local that takes the argument. */
        public final int local;
        /** The places that the argument equals, lies above, and lies below. */
        public final List<Integer> exact = new ArrayList<Integer>(), below = new ArrayList<Integer>(), above = new ArrayList<Integer>();
        /** The parameters that this one bounds: its argument lies above each one's. */
        public final List<Unknown> bounded = new ArrayList<Unknown>();
        /** The parameter's own bounds that name no static parameter. */
        public final List<Type> bounds = new ArrayList<Type>();
        /** What its bounds that name a static parameter ask of its argument. */
        public final List<TypeStructure> openBounds = new ArrayList<TypeStructure>();
        /** The argument that the call gives, where no value tells one; else null. */
        public StaticArg called;

        private Unknown(StaticParam parameter, int local) {
            this.parameter = parameter;
            this.local = local;
        }

        /** Whether a value, the call or another parameter gives the argument. */
        public boolean isFixed() {
            return !exact.isEmpty() || !below.isEmpty() || called != null || !bounded.isEmpty();
        }
    }

    /** Names the type of self in the closure of a generic method, at its declaring type's static parameters. */
    public interface SelfTypes {
        TraitType selfType(Method closure);
    }

    /* The component or api that writes the dispatch method. */
    private final APIName in;
    private final SelfTypes selfTypes;

    /**
     * What the declaration f asks in a dispatch method of the component in, which takes the number
     * taken of values.  statics are f's static parameters with their bounds, null where it has
     * none.  Where at is not null, the arm runs at the static arguments that it puts in for them.
     * self is the place of self among f's parameters where the method takes it as its receiver.
     * called gives a parameter the argument that the call has at its place.
     */
    public Arm(APIName in, OverloadingOracle types, Functional f, List<StaticParam> statics, StaticTypeReplacer at,
               int taken, int self, SelfTypes selfTypes, F<StaticParam, StaticArg> called) {
        this.in = in;
        this.selfTypes = selfTypes;
        if (at != null) statics = null;
        int parameters = f.parameters().size();
        MultiMap<String, TypeStructure> places = new MultiMap<String, TypeStructure>();

        Type range = types.getRangeType(f);
        if (at != null) range = at.replaceIn(range);
        // A union or an intersection has no structure.
        result = STypesUtil.holdsJoinOrMeet(range) ? null : makeTypeStructure(range, null, 1, 0, statics, f);

        Type domain = types.getDomainType(f);
        boolean lone = parameters == 1;
        if (lone && taken == 1 && (NamingCzar.spreadsTuple(domain, Flatten.Role.PARAMETERS) || NodeUtil.isVoidType(domain))) {
            /* The member's one parameter is a tuple, or ().  Its own method takes
             * the tuple's elements, one JVM parameter each, and none for (), but
             * the dispatch method takes one value: the arm tests that value as
             * the tuple, or as (), and its call passes the elements
             * (CodeGen.pushTupleElements), or nothing. */
            whole = (TupleType) (at == null ? domain : at.replaceIn(domain));
            elements = false;
            tests = new TypeStructure[] { makeTypeStructure(whole, places, 1, parameters, statics, f) };
        } else if (lone && domain instanceof TupleType) {
            /* The dispatch method takes the tuple's elements: the arm tests
             * each at its argument's local, as its call loads it.  A lone
             * varargs parameter, which no role spreads, comes here too, and a lone
             * () where the dispatch method takes no argument. */
            whole = null;
            elements = true;
            List<Type> tl = ((TupleType) domain).getElements();
            tests = new TypeStructure[tl.size()];
            int next = tl.size();
            for (int j = 0; j < tl.size(); j++) {
                Type t = STypesUtil.insertStaticParams(tl.get(j), domain.getInfo().getStaticParams());
                tests[j] = makeTypeStructure(at == null ? t : at.replaceIn(t), places, 1, next, statics, f);
                next = tests[j].successorIndex;
            }
        } else {
            whole = null;
            elements = false;
            tests = new TypeStructure[parameters];
            int next = parameters;
            for (int j = 0; j < parameters; j++) {
                if (j == self) continue;
                Type t = types.getParamType(f, j);
                tests[j] = makeTypeStructure(at == null ? t : at.replaceIn(t), places, 1, next, statics, f);
                next = tests[j].successorIndex;
            }
        }
        unknowns = isInferred() ? unknowns(statics, places, tests[tests.length - 1].successorIndex, called)
                                : Collections.<Unknown>emptyList();
    }

    /** Whether the values give the declaration's static arguments: where a type tested names one of its static parameters. */
    public boolean isInferred() {
        for (TypeStructure t : tests)
            if (t != null && t.containsTypeVariables) return true;
        return false;
    }

    /** What fixes the argument of the static parameter sp. */
    public Unknown unknown(StaticParam sp) {
        for (Unknown u : unknowns)
            if (u.parameter == sp) return u;
        throw new CompilerError("No static parameter of this arm: " + sp);
    }

    /* What fixes each of statics, the last first, since a bound names the parameters before its
       own: the places where the tests find it, and the bounds.  local is the first free local. */
    private List<Unknown> unknowns(List<StaticParam> statics, MultiMap<String, TypeStructure> places, int local,
                                   F<StaticParam, StaticArg> called) {
        List<Unknown> all = new ArrayList<Unknown>();
        for (StaticParam sp : statics) all.add(new Unknown(sp, local++));
        MultiMap<Unknown, StaticParam> bounded = new MultiMap<Unknown, StaticParam>();
        MultiMap<Unknown, Type> bounds = new MultiMap<Unknown, Type>(), openBounds = new MultiMap<Unknown, Type>();
        for (int outer = 0; outer < statics.size(); outer++) {
            Unknown u = all.get(outer);
            // a size has no bound its descriptor could meet, so its extends clause is skipped
            if (u.parameter.getKind() instanceof KindNat || u.parameter.getKind() instanceof KindInt) continue;
            for (BaseType b : u.parameter.getExtendsClause()) {
                if (b instanceof VarType) {
                    String name = ((VarType) b).getName().getText();
                    Unknown bound = null;
                    for (int inner = 0; inner < outer && bound == null; inner++)
                        if (name.equals(statics.get(inner).getName().getText())) bound = all.get(inner);
                    if (bound == null)
                        throw new CompilerError("Bad Scoping of static parameters found during runtime inference codegen:" +
                                                name + " not declared before used in a bound");
                    bounded.putItem(bound, u.parameter);
                } else if (b instanceof NamedType && !(b instanceof AnyType)) {
                    (isGeneric(b) ? openBounds : bounds).putItem(u, b);
                }
            }
        }
        Collections.reverse(all);
        for (Unknown u : all) {
            Set<TypeStructure> found = places.get(u.parameter.getName().getText());
            if (found != null) for (TypeStructure t : found)
                (t.variance == TypeStructure.INVARIANT ? u.exact : t.variance == TypeStructure.COVARIANT ? u.below : u.above).add(t.localIndex);
            /* The places in the parameters' order, by their locals: found is a set
             * that iterates in the order of the TypeStructures' identity hashes, so that
             * two compiles chose another first place and compared the others in another
             * order (R-996). */
            Collections.sort(u.exact);
            Collections.sort(u.below);
            Collections.sort(u.above);
            if (u.exact.isEmpty() && !u.above.isEmpty())
                throw new CompilerError("non-invariant inference with contravariance not implemented");
            if (found == null || found.isEmpty()) u.called = called.apply(u.parameter);
            if (bounded.containsKey(u)) for (StaticParam sp : bounded.get(u)) u.bounded.add(all.get(statics.size() - 1 - statics.indexOf(sp)));
            if (bounds.containsKey(u)) u.bounds.addAll(bounds.get(u));
            /* An argument that nothing fixes is tested against no bound. */
            if (openBounds.containsKey(u) && u.isFixed())
                for (Type b : openBounds.get(u)) {
                    TypeStructure t = makeTypeStructure(b, places, TypeStructure.COVARIANT, local, statics, null);
                    local = t.successorIndex;
                    u.openBounds.add(t);
                }
        }
        return all;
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
            rttiStem = CodeGen.stemFromId(tt_id, NamingCzar.javaPackageClassForApi(in));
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
            return new TypeStructure(fullname, rttiStem, parameters, storeAtIndex, storeAtIndex+1, variance, hasTypeVariables, isObject);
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

    //checks if a type is generic by looking for VarTypes in the type
    private static boolean isGeneric(Type t) {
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
}
