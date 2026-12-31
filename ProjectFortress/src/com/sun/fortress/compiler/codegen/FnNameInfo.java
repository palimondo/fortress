/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.codegen;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.index.Constructor;
import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.compiler.index.HasSelfType;
import com.sun.fortress.compiler.index.HasTraitStaticParameters;
import com.sun.fortress.compiler.index.Method;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.ArrowType;
import com.sun.fortress.nodes.BaseType;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.KeywordType;
import com.sun.fortress.nodes.KindType;
import com.sun.fortress.nodes.ObjectDecl;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TraitObjectDecl;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.scala_src.overloading.Signature;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.ConcatenatedList;
import com.sun.fortress.useful.DeletedList;
import com.sun.fortress.useful.Fn;
import com.sun.fortress.useful.InsertedList;
import com.sun.fortress.useful.Useful;

import edu.rice.cs.plt.tuple.Option;

/**
 * What an entry (Entry) reads of a declaration, taken out of the tree or out of an index: its
 * name, its parameters and result, the place of self, its own static parameters and those of the
 * type that declares it, that type, and the api or component whose names its types use.
 */
public class FnNameInfo {
    final List<StaticParam> static_params;
    private final List<StaticParam> trait_static_params;
    private final Type returnType;
    private final Type paramType;
    final APIName ifNone;
    private final IdOrOp name;
    final Span span;
    /** The place of self among the parameters, or Naming.NO_SELF. */
    final int self;
    /** The number of parameters: paramType is one type for all of them. */
    final int parameterCount;
    /** The type that declares it, at its own static parameters; null at the top level. */
    final TraitType type;
    final boolean typeIsObject;

    private FnNameInfo(List<StaticParam> static_params, List<StaticParam> trait_static_params,
                       Type returnType, Type paramType, int parameterCount, int self,
                       TraitType type, boolean typeIsObject, APIName ifNone, IdOrOp name, Span span) {
        this.static_params = static_params;
        this.trait_static_params = trait_static_params;
        this.returnType = returnType;
        this.paramType = paramType;
        this.parameterCount = parameterCount;
        this.self = self;
        this.type = type;
        this.typeIsObject = typeIsObject;
        this.ifNone = ifNone;
        this.name = name;
        this.span = span;
    }

    public FnNameInfo(List<StaticParam> static_params,
            List<StaticParam> trait_static_params, Type returnType,
            Type paramType, APIName ifNone, IdOrOp name, Span span) {
        this(static_params, trait_static_params, returnType, paramType,
             paramType instanceof TupleType ? ((TupleType) paramType).getElements().size() : 1,
             Naming.NO_SELF, null, false, ifNone, name, span);
    }

    /** A function expression or a local function. */
    public FnNameInfo(List<Param> params, Type returnType, APIName ifNone, Span span) {
        this(Collections.<StaticParam>emptyList(), Collections.<StaticParam>emptyList(), returnType,
             NodeUtil.getParamType(params, span), params.size(), Naming.NO_SELF, null, false, ifNone, null, span);
    }

    /** A declaration in the tree: of the type declarer, or at the top level, where declarer is null. */
    public FnNameInfo(FnDecl x, TraitObjectDecl declarer, APIName ifNone) {
        this(Signature.bounded(x.getHeader().getStaticParams(), x.getHeader().getWhereClause()), staticParamsOf(declarer),
             x.getHeader().getReturnType().unwrap(),
             NodeUtil.getParamType(x), x.getHeader().getParams().size(),
             NodeUtil.selfParameterIndex(x.getHeader().getParams()),
             declarer == null ? null : STypesUtil.declToTraitType(declarer), declarer instanceof ObjectDecl,
             ifNone, (IdOrOp) x.getHeader().getName(), NodeUtil.getSpan(x));
    }

    /** The function that makes an object: a constructor's parameters, and the object's type as the result. */
    public FnNameInfo(ObjectDecl x, APIName ifNone) {
        this(x, NodeUtil.getParams(x).unwrap(Collections.<Param>emptyList()), STypesUtil.declToTraitType(x), ifNone);
    }

    private FnNameInfo(ObjectDecl x, List<Param> params, TraitType made, APIName ifNone) {
        this(Collections.<StaticParam>emptyList(), x.getHeader().getStaticParams(), made,
             NodeUtil.getParamType(params, NodeUtil.getSpan(x)), params.size(), Naming.NO_SELF, made, true,
             ifNone, (IdOrOp) x.getHeader().getName(), NodeUtil.getSpan(x));
    }

    /**
     * A declaration in an index.  A method in an api's index stands in that api, whichever
     * component ifNone asks: its type has the api's name.  The plain names in its parameters
     * and its result are ifNone's all the same: a type that ifNone declares can take the place
     * of a static parameter of the trait from which the method is inherited.
     */
    public FnNameInfo(Functional x, APIName ifNone) {
        this(x, x instanceof HasTraitStaticParameters ? ((HasTraitStaticParameters) x).traitStaticParameters()
                 : Collections.<StaticParam>emptyList(),
             x instanceof HasSelfType ? NodeFactory.makeTraitType(declaringTrait((HasSelfType) x),
                     STypesUtil.staticParamsToArgs(((HasSelfType) x).traitStaticParameters())) : null,
             x instanceof HasSelfType && ((HasSelfType) x).declarerIsObject(), ifNone);
    }

    /** A method in an index, of the trait or object declarer, as ifNone names it. */
    public FnNameInfo(Functional x, Id declarer, APIName ifNone) {
        this(x, ((HasSelfType) x).traitStaticParameters(),
             NodeFactory.makeTraitType(declarer, STypesUtil.staticParamsToArgs(((HasSelfType) x).traitStaticParameters())),
             ((HasSelfType) x).declarerIsObject(), ifNone);
    }

    private static Id declaringTrait(HasSelfType x) {
        Id trait = x.declaringTrait();
        return x instanceof Method && trait.getApiName().isNone() ? NodeFactory.makeId(((Method) x).declaringApi(), trait) : trait;
    }

    /** A declaration in an index, as a method of the type in, which declares or inherits it. */
    public FnNameInfo(Functional x, TraitObjectDecl in, APIName ifNone) {
        this(x, staticParamsOf(in), STypesUtil.declToTraitType(in), in instanceof ObjectDecl, ifNone);
    }

    private FnNameInfo(Functional x, List<StaticParam> trait_static_params, TraitType type, boolean typeIsObject,
                       APIName ifNone) {
        this(x instanceof Constructor ? Collections.<StaticParam>emptyList() : Signature.boundedParameters(x),
             x instanceof Constructor ? x.staticParameters() : trait_static_params,
             x.getReturnType().unwrap(), fndeclToType(x, Naming.NO_SELF).getDomain(), x.parameters().size(),
             x instanceof HasSelfType ? ((HasSelfType) x).selfPosition() : Naming.NO_SELF,
             type, typeIsObject, ifNone, x.name(), x.getSpan());
    }

    private static List<StaticParam> staticParamsOf(TraitObjectDecl d) {
        return d == null ? Collections.<StaticParam>emptyList() : d.getHeader().getStaticParams();
    }

    /** Where the declaration stands in its file, after the type that has it, if one does. */
    String place() {
        return (type == null ? "" : type.getName().getText() + "-") + span.begin.getLine() + "-" + span.begin.column();
    }

    /**
     * The static parameters of the entry at the place, in the order in which its class or its
     * type lists them: a method's closure's begin with the type of the receiver at the call.
     */
    public List<StaticParam> statics(Entry.Place place) {
        switch (place) {
        case FUNCTION:
            return Useful.concat(trait_static_params, static_params);
        case BODY:
            return static_params.isEmpty() ? trait_static_params : closureStaticParams();
        default:
            return trait_static_params;
        }
    }

    private List<StaticParam> closureStaticParams() {
        return new ConcatenatedList<StaticParam>(
            new InsertedList<StaticParam>(static_params, 0, NodeFactory.makeTypeParam(span, Naming.UP_INDEX)),
            trait_static_params);
    }

    /**
     * The function that a method with static parameters is the closure of: self is its first
     * parameter, at the type that the call gives it, its first static parameter, and a varargs
     * parameter its last, at the type of the array that it takes.
     */
    FnNameInfo convertGenericMethodToClosureDecl() {
<<<<<<< HEAD
        boolean varargs = paramType instanceof TupleType && ((TupleType) paramType).getVarargs().isSome();
        List<Type> param_types = parameterCount == 1 && !varargs ? Useful.list(paramType)
            : NodeUtil.isVoidType(paramType) ? Collections.<Type>emptyList() : ((TupleType) paramType).getElements();
=======
        Type taken = paramType instanceof TupleType && ((TupleType) paramType).getVarargs().isSome()
            ? NamingCzar.varargsDomainAsArray((TupleType) paramType) : paramType;
        List<Type> param_types = parameterCount == 1 ? Useful.list(taken)
            : NodeUtil.isVoidType(taken) ? Collections.<Type>emptyList() : ((TupleType) taken).getElements();
>>>>>>> origin/probe/dispatch
        if (self != Naming.NO_SELF)
            param_types = new DeletedList<Type>(param_types, self);
        param_types = new InsertedList<Type>(param_types, 0,
                NodeFactory.makeVarType(span, NodeFactory.makeId(span, Naming.UP_INDEX)));
        Type new_param_type = param_types.size() == 1 && !varargs ? param_types.get(0)
            : NodeFactory.makeTupleType(span, false, param_types,
                                        varargs ? ((TupleType) paramType).getVarargs() : Option.<Type>none(),
                                        Collections.<KeywordType>emptyList());
        return new FnNameInfo(closureStaticParams(), Collections.<StaticParam>emptyList(), returnType, new_param_type,
                              param_types.size() + (varargs ? 1 : 0), Naming.NO_SELF, null, false, ifNone, name, span);
    }

    /**
     * Returns the ArrowType of a method where the self parameter (if any)
     * has been removed from the domain.  This is used to create signatures
     * for the method part of a functional method.
     * 
     * @param x
     * @param selfIndex
     * @return
     */
    static ArrowType fndeclToType(Functional x, int selfIndex) {
        Type rt = x.getReturnType().unwrap();
        List<Param> lp = x.parameters();
        if (selfIndex != Naming.NO_SELF)
            lp = new DeletedList<Param>(lp, selfIndex);
        return typeAndParamsToArrow(x.getSpan(), rt, lp);
    }

    /**
     * @param x
     * @param rt
     * @param lp
     * @return
     */
    static ArrowType typeAndParamsToArrow(Span span, Type rt, List<Param> lp) {
        Type dt = null;
        for (Param p : lp)
            if (NodeUtil.isVarargsParam(p))
                return NodeFactory.makeArrowType(span, NodeUtil.getParamType(lp, span), rt);
        switch (lp.size()) {
        case 0:
            dt = NodeFactory.makeVoidType(span);
            break;
        case 1:
            dt = (Type)lp.get(0).getIdType().unwrap(); // TODO varargs
            break;
        default:
            dt = NodeFactory.makeTupleType(Useful.applyToAll(lp, new Fn<Param,Type>() {
                @Override
                public Type apply(Param x) {
                    return (Type)x.getIdType().unwrap(); // TODO varargs
                }}));
            break;
        }
        return NodeFactory.makeArrowType(NodeFactory.makeSpan(dt,rt), dt, rt);
    }
    
    public StaticArg boundsFor(StaticParam sp) {
        // A size, a boolean and an operator have no bound to erase to; each stands for itself.
        if (!(sp.getKind() instanceof KindType)) {
            return STypesUtil.staticParamToArg(sp);
        }
        List<BaseType> tl = sp.getExtendsClause();
        if (tl.size() == 0) {
            return NodeFactory.makeTypeArg(NodeFactory.makeTraitType(
                    NodeFactory.makeId(sp.getInfo().getSpan(),
                            Option.<APIName>some(NamingCzar.fortressLibrary()), "Object")));
        } else if (tl.size() == 1) {
            return NodeFactory.makeTypeArg(tl.get(0));
        } else {
            // The bounds stand in the method's name, which a client reads in the API and
            // the component in its own text, where their order may differ (ExportChecker.
            // equalClauseTypes): so in the order of their text, not in the written one.
            List<BaseType> sorted = new ArrayList<BaseType>(tl);
            Collections.sort(sorted, Comparator.comparing(BaseType::toString));
            return NodeFactory.makeTypeArg(NodeFactory.makeIntersectionType(sorted));
        }
    }
    
    public ArrowType normalizedSchema(Type at) {
        // make list of params by concatenating trait and method params
        // make list of synthesized args in form "1t", "2t", ..., "1m", "2m", ..
        // use STR to normalize the return type.
        List<StaticParam> lsp = new ArrayList<StaticParam>();
        List<StaticArg> lsa = new ArrayList<StaticArg>();
        int i = 1;
        for (StaticParam sp : trait_static_params) {
            lsp.add(sp);
            lsa.add(boundsFor(sp));
            // lsa.add(NodeFactory.makeTypeArg(NodeFactory.makeVarType(sp.getInfo().getSpan(), i + "t")));
            i++;
        }
        i = 1;
        for (StaticParam sp : static_params) {
            lsp.add(sp);
            lsa.add(boundsFor(sp));
            // lsa.add(NodeFactory.makeTypeArg(NodeFactory.makeVarType(sp.getInfo().getSpan(), i + "m")));
            i++;
        }
        StaticTypeReplacer str = new StaticTypeReplacer(lsp, lsa);
        ArrowType new_at =  (ArrowType) (str.replaceIn(at));
        return  new_at;
    }

    /**
     * Returns the ArrowType of a method where the self parameter (if any)
     * has been removed from the domain.  This is used to create signatures
     * for the method part of a functional method.
     * 
     * @param x
     * @param selfIndex
     * @return
     */
    static ArrowType methodArrowType(FnNameInfo x, int selfIndex) {
        Type rt = x.returnType;
        Type dt = x.paramType;
        if (selfIndex != Naming.NO_SELF) {
            if (dt instanceof TupleType) {
                List<Type> types = ((TupleType) dt).getElements();
                types = new DeletedList<Type>(types, selfIndex);
                dt = types.size() == 1 ?
                        types.get(0) :
                        NodeFactory.makeTupleType(NodeUtil.getSpan(dt), types);
            } else {
               dt = NodeFactory.makeVoidType(x.span);
            }
        }
        return NodeFactory.makeArrowType(NodeFactory.makeSpan(dt,rt), dt, rt);
    }
    
    public ArrowType methodArrowType(int selfIndex) {
        return normalizedSchema(methodArrowType(this, selfIndex));
    }

    public ArrowType functionArrowType() {
        return methodArrowType(this, Naming.NO_SELF);
    }

    Type returnType() {
        return returnType;
    }

    Type paramType() {
        return paramType;
    }

    public IdOrOp getName() {
        return name;
    }
    
    public List<StaticParam> getTrait_static_params() {
        return trait_static_params;
    }
    public List<StaticParam> getStatic_params() {
        return static_params;
    }
}
