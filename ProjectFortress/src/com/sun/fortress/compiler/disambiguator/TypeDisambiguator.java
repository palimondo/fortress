/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.disambiguator;

import com.sun.fortress.compiler.Types;
import com.sun.fortress.compiler.index.GrammarIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.ExprFactory;
import com.sun.fortress.nodes_util.Modifiers;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.useful.HasAt;
import edu.rice.cs.plt.iter.IterUtil;
import edu.rice.cs.plt.lambda.Lambda;
import edu.rice.cs.plt.lambda.LambdaUtil;
import edu.rice.cs.plt.lambda.Thunk;
import edu.rice.cs.plt.tuple.Option;
import edu.rice.cs.plt.tuple.Pair;

import java.util.*;

/**
 * <p>Eliminates ambiguities in types:
 * <ul>
 * <li>VarTypes (and 0-ary TraitTypes, if they exist) referencing type Any are
 * replaced by AnyTypes.</li>
 * <li>Type names referring to APIs are made fully qualified.</li>
 * <li>VarTypes referring to traits, objects, and aliases become TraitTypes
 * (with 0 arguments).</li>
 * <li>TypeArgs wrapping VarTypes corresponding to other kinds of parameters (like UnitParams)
 * are converted to the corresponding kind of arg (like UnitArg).</li>
 * <li>TODO: UnitArgs corresponding to DimParams are converted to DimArgs.</li>
 * <li>TODO: TaggedUnitTypes for types that absorb dimensions become TaggedDimTypes.</li>
 * </ul>
 * (TODO: Verify that the parser prefers producing units over dimensions in ambiguous cases.)
 * </p>
 * <p>All name references in resolved types that are undefined or used incorrectly are
 * treated as static errors.  Similarly, incorrect arity or kinds of static arguments
 * are treated as errors.  Malformed types (currently, just Domains that don't appear
 * as an arrow's domain) also cause errors.</p>
 */
public class TypeDisambiguator extends NodeUpdateVisitor {

    private final TypeNameEnv _env;
    private final Set<IdOrOpOrAnonymousName> _onDemandImports;
    private final List<StaticError> _errors;
    /**
     * The declarations of the type namespace that reach here, by the name of each here: the type and dimension
     * declarations that reach the whole unit (declareTypes), and the variables of the where clauses around
     * (declareWhereVariables).
     */
    private final Map<String, ASTNode> _declared;

    public TypeDisambiguator(TypeNameEnv env, Set<IdOrOpOrAnonymousName> onDemandImports, List<StaticError> errors) {
        this(env, onDemandImports, errors, new HashMap<String, ASTNode>());
    }

    private TypeDisambiguator(TypeNameEnv env, Set<IdOrOpOrAnonymousName> onDemandImports, List<StaticError> errors,
                              Map<String, ASTNode> declared) {
        _env = env;
        _onDemandImports = onDemandImports;
        _errors = errors;
        _declared = declared;
    }

    private void error(String msg, HasAt loc) {
        _errors.add(StaticError.make(msg, loc));
    }

    /**
     * Return a new TypeDisambiguator
     * that includes the given type variables in its environment.
     */
    private TypeDisambiguator extend(List<StaticParam> typeVars) {
        List<IdOrOp> names = new ArrayList<IdOrOp>();
        for (StaticParam p : typeVars) names.add(p.getName());
        refuseDeclaredInReach(names);
        return withParams(typeVars);
    }

    /** Return a TypeDisambiguator whose environment also holds the given type variables. */
    private TypeDisambiguator withParams(List<StaticParam> typeVars) {
        return new TypeDisambiguator(new LocalStaticParamEnv(_env, typeVars), _onDemandImports, _errors, _declared);
    }

    /**
     * Refuses each of the given names of one declaration's static parameters, its
     * where clause's variables or its where clause's type aliases, that a
     * declaration of overlapping reach declares in the type namespace: an earlier
     * one of the names, one that reaches the unit (declareTypes), or a static
     * parameter or a where clause's variable or alias around the declaration.
     * Two declarations of one name in one namespace whose reaches overlap are a
     * static error unless one shadows the other, and no type declaration shadows
     * another (declarations.tex, "Reach and Scope of Declarations"); every
     * static-variable declaration declares its name in the type namespace (ibid.,
     * "Namespaces").
     */
    private void refuseDeclaredInReach(List<? extends IdOrOp> names) {
        Set<String> earlier = new HashSet<String>();
        for (IdOrOp name : names)
            if (!earlier.add(name.getText()) || _declared.containsKey(name.getText()) || _env.hasTypeParam(name).isSome()
                || (name instanceof Id && _env.typeConsIndex((Id) name) != null))
                refuseDeclared(name);
    }

    private void refuseDeclared(IdOrOp name) {
        error("Type " + name.getText() + " is already declared.", name);
    }

    /**
     * Gathers the type and dimension declarations that reach the whole unit, those
     * that an explicit import statement names and its own, and refuses a second one of
     * a name (declarations.tex, "Reach and Scope of Declarations";
     * components/source-code.tex, "Import Statements").  A name that only an on-demand
     * import offers is none of them: it is imported only where the unit declares it
     * nowhere (ibid.), and TypeNameEnv.explicitTypeConsNames holds it all the same.
     * A trait or an object beside another is refused by the expression pass, with its
     * other errors (ExprDisambiguator), as an error here keeps the unit from that pass;
     * one beside an import is refused by its self type, which names both.  A compound api
     * holds a constituent's declaration once for each way that it comprises it, at one place.
     */
    private void declareTypes(List<Import> imports, List<Decl> decls) {
        for (Import i : imports) {
            if (!(i instanceof ImportNames)) continue;
            for (AliasedSimpleName n : ((ImportNames) i).getAliasedNames()) {
                if (!(n.getName() instanceof Id)) continue;
                Id imported = NodeFactory.makeId(((ImportNames) i).getApiName(), (Id) n.getName());
                TypeConsIndex t = _env.hasQualifiedTypeCons(imported) ? _env.typeConsIndex(imported) : null;
                if (t != null) declareType((Id) n.getAlias().unwrap(n.getName()), (ASTNode) t.ast(), true);
            }
        }
        for (Decl d : decls) {
            if (d instanceof TypeAlias) declareType(((TypeAlias) d).getName(), d, true);
            else if (d instanceof TraitObjectDecl) declareType(NodeUtil.getName((TraitObjectDecl) d), d, false);
            else if (d instanceof DimDecl) declareType(((DimDecl) d).getDimId(), d, false);
        }
    }

    /** Declares a type of the unit; refuses one beside an alias, and any where the last argument says so. */
    private void declareType(Id name, ASTNode d, boolean refuse) {
        ASTNode earlier = _declared.get(name.getText());
        if (earlier == null) _declared.put(name.getText(), d);
        else if ((refuse || earlier instanceof TypeAlias) && !NodeUtil.getSpan(earlier).equals(NodeUtil.getSpan(d)))
            refuseDeclared(name);
    }

    @Override
    public Node forComponent(Component that) {
        declareTypes(that.getImports(), that.getDecls());
        return super.forComponent(that);
    }

    @Override
    public Node forApi(Api that) {
        declareTypes(that.getImports(), that.getDecls());
        return super.forApi(that);
    }

    /**
     * Refuses the covariant and contravariant modifiers on the static parameters of
     * a declaration that is no trait's: they relate the instances of a trait
     * (Documentation/Specification/Prose/Language/types.tick, on a covariant
     * parameter of a trait declaration; Papers/Variance/lang.tex, "Syntax").
     */
    private void refuseVariance(List<StaticParam> params, String whose, String why) {
        for (StaticParam p : params)
            if (p.getVariance() != 0)
                error("Type error: static parameter " + p.getName().getText() + " of the " + whose +
                      " is declared to be " + (p.getVariance() == 1 ? "covariant" : "contravariant") +
                      ", but " + why, p);
    }

    private static final String ONLY_A_TRAITS =
        "only a trait's static parameters can be: write it without the modifier";

    /**
     * Return a TypeDisambiguator for the reach of the variables that the given
     * where clause binds, of every kind: refuses each that is declared there
     * already, and holds their names against the declarations inside.  It puts
     * none in the environment, in which a name stands for a type.
     */
    private TypeDisambiguator declareWhereVariables(Option<WhereClause> where) {
        if (where.isNone() || where.unwrap().getBindings().isEmpty()) return this;
        List<IdOrOp> names = new ArrayList<IdOrOp>();
        Map<String, ASTNode> declared = new HashMap<String, ASTNode>(_declared);
        for (WhereBinding b : where.unwrap().getBindings()) {
            names.add(b.getName());
            declared.put(b.getName().getText(), b);
        }
        refuseDeclaredInReach(names);
        return new TypeDisambiguator(_env, _onDemandImports, _errors, declared);
    }

    /**
     * Return a TypeDisambiguator whose environment also holds the type aliases
     * that the given where clause declares, which name types where the clause's
     * declaration is (declarations.tex, "type aliases in where clauses"); the
     * expander expands them there (TypeAliasExpander).
     */
    private TypeDisambiguator extendWhereAliases(Option<WhereClause> where) {
        if (where.isNone()) return this;
        List<TypeAlias> aliases = new ArrayList<TypeAlias>();
        for (WhereConstraint c : where.unwrap().getConstraints())
            if (c instanceof WhereTypeAlias) aliases.add(((WhereTypeAlias) c).getAlias());
        if (aliases.isEmpty()) return this;
        List<IdOrOp> names = new ArrayList<IdOrOp>();
        for (TypeAlias a : aliases) names.add(a.getName());
        refuseDeclaredInReach(names);
        return new TypeDisambiguator(new LocalTypeAliasEnv(_env, aliases), _onDemandImports, _errors, _declared);
    }

    /**
     * When recurring on a TraitDecl, we first need to extend the
     * environment with all the newly bound static parameters.
     */
    @Override
    public Node forTraitDecl(final TraitDecl that) {
        TypeDisambiguator v = this.extend(NodeUtil.getStaticParams(that));
        // The type variables that the trait's where clause binds are in scope in
        // the trait, but for its extends clause (trait-parameters.tex, "Where
        // Clauses"), as in comprises { List[\E\] } where [\E\]; the self type and
        // the self parameters name the comprised types.
        List<StaticParam> whereTypeVars = new ArrayList<StaticParam>();
        Option<WhereClause> traitWhere = NodeUtil.getWhereClause(that);
        if (traitWhere.isSome())
            for (WhereBinding b : traitWhere.unwrap().getBindings())
                if (b.getKind() instanceof KindType)
                    whereTypeVars.add(NodeFactory.makeTypeParam(NodeUtil.getSpan(b), b.getName(),
                                                                b.getSupers(), Option.<Type>none(), false));
        // So are the type aliases that it declares, which also name the where
        // clause's type variables.
        TypeDisambiguator vw = v.declareWhereVariables(traitWhere).withParams(whereTypeVars)
                                .extendWhereAliases(traitWhere);
        List<TraitTypeWhere> before = NodeUtil.getExtendsClause(that);
        List<TraitTypeWhere> after = v.recurOnListOfTraitTypeWhere(before);
// 	System.out.print(">>>  [ ");
//         for (TraitTypeWhere x : before) System.out.print(x.getBaseType().toStringReadable().replace('\n', '#') + " ");
// 	System.out.print("] => [ ");
//         for (TraitTypeWhere x : after) System.out.print(x.getBaseType().toStringReadable().replace('\n', '#') + " ");
// 	System.out.println("] @ " + that.at());
        TraitTypeHeader header =
                (TraitTypeHeader) forTraitTypeHeaderOnly(that.getHeader(),
                                                         v.recurOnListOfStaticParam(NodeUtil.getStaticParams(that)),
                                                         (Id) NodeUtil.getName(that).accept(v),
                                                         vw.recurOnOptionOfWhereClause(NodeUtil.getWhereClause(that)),
                                                         Option.<List<Type>>none(),
                                                         Option.<Contract>none(),
                                                         after,
                                                         vw.recurOnOptionOfListOfParam(NodeUtil.getParams(that)),
                                                         vw.recurOnListOfDecl(NodeUtil.getDecls(that)));
        return forTraitDeclOnly(that,
                                that.getInfo(),
                                header,
                                vw.recurOnOptionOfSelfType(that.getSelfType()),
                                v.recurOnListOfBaseType(NodeUtil.getExcludesClause(that)),
                                vw.recurOnOptionOfListOfNamedType(NodeUtil.getComprisesClause(that)));
    }

    /**
     * When recurring on an ObjectDecl, we first need to extend the
     * environment with all the newly bound static parameters.
     */
    @Override
    public Node forObjectDecl(final ObjectDecl that) {
        // An object type has no strict subtype but the bottom type.
        refuseVariance(NodeUtil.getStaticParams(that), "object " + NodeUtil.getName(that),
                       "an object's static parameters are always invariant");
        TypeDisambiguator v = this.extend(NodeUtil.getStaticParams(that));
        // The type aliases that its where clause declares are in scope in the
        // object, but for its extends clause, as a trait's are.
        TypeDisambiguator vw = v.declareWhereVariables(NodeUtil.getWhereClause(that))
                                .extendWhereAliases(NodeUtil.getWhereClause(that));
        TraitTypeHeader header =
                (TraitTypeHeader) forTraitTypeHeaderOnly(that.getHeader(),
                                                         v.recurOnListOfStaticParam(NodeUtil.getStaticParams(that)),
                                                         (Id) NodeUtil.getName(that).accept(v),
                                                         vw.recurOnOptionOfWhereClause(NodeUtil.getWhereClause(that)),
                                                         Option.<List<Type>>none(),
                                                         Option.<Contract>none(),
                                                         v.recurOnListOfTraitTypeWhere(NodeUtil.getExtendsClause(that)),
                                                         vw.recurOnOptionOfListOfParam(NodeUtil.getParams(that)),
                                                         vw.recurOnListOfDecl(NodeUtil.getDecls(that)));

        return forObjectDeclOnly(that,
                                 that.getInfo(),
                                 header,
                                 vw.recurOnOptionOfSelfType(that.getSelfType()));
    }

    /**
     * A type alias's static parameters are in scope in the type that it
     * stands for (types-vals-vars.tex, "Type Aliases").
     */
    @Override
    public Node forTypeAlias(final TypeAlias that) {
        refuseVariance(that.getStaticParams(), "type alias " + that.getName(), ONLY_A_TRAITS);
        TypeDisambiguator v = this.extend(that.getStaticParams());
        return forTypeAliasOnly(that,
                                that.getInfo(),
                                that.getName(),
                                v.recurOnListOfStaticParam(that.getStaticParams()),
                                (Type) that.getTypeDef().accept(v));
    }

    /**
     * When recurring on a FnDecl, we first need to extend the
     * environment with all the newly bound static parameters.
     */
    @Override
    public Node forFnDecl(final FnDecl that) {
        refuseVariance(NodeUtil.getStaticParams(that), "function or method " + NodeUtil.getName(that), ONLY_A_TRAITS);
        // The type aliases that its where clause declares are in scope in it.
        TypeDisambiguator v = this.extend(NodeUtil.getStaticParams(that))
                                  .declareWhereVariables(NodeUtil.getWhereClause(that))
                                  .extendWhereAliases(NodeUtil.getWhereClause(that));

        FnHeader header = (FnHeader) forFnHeaderOnly(that.getHeader(),
                                                     v.recurOnListOfStaticParam(NodeUtil.getStaticParams(that)),
                                                     (IdOrOpOrAnonymousName) NodeUtil.getName(that).accept(v),
                                                     v.recurOnOptionOfWhereClause(NodeUtil.getWhereClause(that)),
                                                     v.recurOnOptionOfListOfType(NodeUtil.getThrowsClause(that)),
                                                     v.recurOnOptionOfContract(NodeUtil.getContract(that)),
                                                     v.recurOnListOfParam(NodeUtil.getParams(that)),
                                                     v.recurOnOptionOfType(NodeUtil.getReturnType(that)));

        return forFnDeclOnly(that,
                             that.getInfo(),
                             header,
                             that.getUnambiguousName(),
                             v.recurOnOptionOfExpr(NodeUtil.getBody(that)),
                             that.getImplementsUnambiguousName());
    }

    @Override
    public Node forArrowType(final ArrowType that) {
        Type domain = that.getDomain();
        Type domainResult;
        if (domain instanceof TupleType) domainResult = (Type) super.forTupleType((TupleType) domain);
        else domainResult = (Type) domain.accept(this);
        Type rangeResult = (Type) that.getRange().accept(this);
        Effect effectResult = (Effect) that.getEffect().accept(this);
        Option<MethodInfo> methodInfo = that.getMethodInfo();
        TypeInfo infoResult = NodeFactory.makeTypeInfo(NodeUtil.getSpan(that),
                                                       NodeUtil.isParenthesized(that),
                                                       NodeUtil.getStaticParams(that),
                                                       NodeUtil.getWhereClause(that));
        return forArrowTypeOnly(that, infoResult, domainResult, rangeResult, effectResult, methodInfo);
    }

    @Override
    public Node forVarType(final VarType that) {
        Thunk<Type> varHandler = LambdaUtil.<Type>valueLambda(that);
        Lambda<Id, Type> typeConsHandler = new Lambda<Id, Type>() {
            public Type value(Id n) {
                if (n.equals(Types.ANY_NAME)) {
                    return NodeFactory.makeAnyType(NodeUtil.getSpan(that));
                } else {
                    TypeConsIndex typeCons = _env.typeConsIndex(n);
                    if (typeCons == null) {
                        error("Undefined type: " + NodeUtil.nameString(n), that);
                        return that;
                    }
                    if (!typeCons.staticParameters().isEmpty()) {
                        error("Type requires static arguments: " + NodeUtil.nameString(n), that);
                        return that;
                    }
                    return NodeFactory.makeTraitType(NodeUtil.getSpan(that), false, n);
                }
            }
        };
        return handleTypeName(that, that.getName(), varHandler, typeConsHandler);
    }

    /** A typecase clause's types are read as every other type: each element of a tuple of
     *  names too names a type, and one that names no type is undefined. */
    @Override
    public Node forTypecaseClause(final TypecaseClause that) {
        TypeOrPattern matchType_result = (TypeOrPattern) recur(that.getMatchType());
        Block body_result = (Block) recur(that.getBody());
        return forTypecaseClauseOnly(that, that.getInfo(), that.getName(), matchType_result, body_result);
    }

    @Override
    public Node forPlainPattern(final PlainPattern that) {
        Id id = that.getName();
        Boolean isTypeName = true;
        if (id.getApiName().isSome()) {
            APIName originalApi = id.getApiName().unwrap();
            Option<APIName> realApiOpt = _env.apiName(originalApi);
            if (realApiOpt.isNone()) isTypeName = false;
            else {
                APIName realApi = realApiOpt.unwrap();
                Id newN;
                if (originalApi == realApi)
                    newN = id;
                else newN = NodeFactory.makeId(realApi, id);
                if (!_env.hasQualifiedTypeCons(newN))
                    isTypeName = false;
            }
        } else if (_env.hasTypeParam(id).isNone()) {
            Set<Id> typeConses = _env.explicitTypeConsNames(id);
            if (typeConses.isEmpty()) {
                typeConses = _env.onDemandTypeConsNames(id);
                _onDemandImports.add(id);
            }
            if (typeConses.isEmpty()) isTypeName = false;
            else if (typeConses.size() > 1) isTypeName = false;
        }
        final Span span = NodeUtil.getSpan(that);
        // if it is a type name, replace PlainPattern with TypePattern
        if (that.getIdType().isNone() && isTypeName)
            return super.forTypePattern(NodeFactory.makeTypePattern(span, NodeFactory.makeVarType(span, id)));
        else
            return super.forPlainPattern(that);
    }

    @Override
    public Node forTraitType(final TraitType that) {
        Thunk<Type> varHandler = new Thunk<Type>() {
            public Type value() {
                error("Type parameter cannot be parameterized: " + NodeUtil.nameString(that.getName()), that);
                return that;
            }
        };
        Lambda<Id, Type> typeConsHandler = new Lambda<Id, Type>() {
            public Type value(Id n) {
                List<StaticArg> args = that.getArgs();
                if (n.equals(Types.ANY_NAME) && args.isEmpty()) {
                    return NodeFactory.makeAnyType(NodeUtil.getSpan(that));
                } else {
                    TypeConsIndex typeCons = _env.typeConsIndex(n);
                    List<StaticParam> params = typeCons.staticParameters();
                    if (params.size() != args.size()) {
                        error("Incorrect number of static arguments for type '" + NodeUtil.nameString(n) +
                              "': provided " + args.size() + ", expected " + params.size(), that);
                        return that;
                    }
                    boolean changed = !n.equals(that.getName());
                    List<StaticArg> newArgs = new ArrayList<StaticArg>(args.size());
                    for (Pair<StaticParam, StaticArg> pair : IterUtil.zip(params, args)) {
                        StaticArg updated = updateStaticArg(pair.second(), pair.first());
                        if (updated != pair.second()) {
                            changed = true;
                        }
                        newArgs.add(updated);
                    }
                    return changed ? NodeFactory.makeTraitType(NodeUtil.getSpan(that), n, newArgs) : that;
                }
            }
        };
        return handleTypeName(that, that.getName(), varHandler, typeConsHandler);
    }

    /**
     * Generalization of name handling in {@code forVarType} and
     * {@code forTraitType}.  Disambiguate the given type name,
     * determine whether it is a variable or a type constructor, and delegate to the
     * appropriate handler.
     *
     * @param that            The type that is being translated (used as a result when errors
     *                        occur).
     * @param n               The type name to be resolved (provided by {@code that}).
     * @param variableHandler Produces the appropriate result where {@code n} represents
     *                        a type variable.  May assume that {@code n} has no
     *                        API and was not changed.
     * @param typeConsHandler Produce the appropriate result where {@code n} represents
     *                        a type constructor (trait, object, or type alias) name.
     *                        An updated, potentially-qualified version of {@code n} is
     *                        provided.  May assume that the named type constructor
     *                        exists.
     */
    private Type handleTypeName(Type that, Id n, Thunk<Type> variableHandler, Lambda<Id, Type> typeConsHandler) {
        if (n.getApiName().isSome()) {
            APIName originalApi = n.getApiName().unwrap();
            Option<APIName> realApiOpt = _env.apiName(originalApi);
            if (realApiOpt.isNone()) {
                // retry for debugging purposes
                //realApiOpt = _env.apiName(originalApi);
                error("Undefined API: " + NodeUtil.nameString(originalApi), originalApi);
                return that;
            }
            APIName realApi = realApiOpt.unwrap();
            Id newN;
            //System.err.println("original " + originalApi);
            //System.err.println("realApi: " + realApi);
            if (originalApi == realApi) {
                newN = n;
            } else {
                newN = NodeFactory.makeId(realApi, n);
            }

            if (!_env.hasQualifiedTypeCons(newN)) {
                error(NodeUtil.nameString(newN) + " is undefined.", newN);
                return that;
            }
            return typeConsHandler.value(newN);
        } else {
            Option<StaticParam> param = _env.hasTypeParam(n);
            if (param.isSome()) {
                if (refuseOtherKind(n, param.unwrap())) return that;
                return variableHandler.value();
            } else {
                Set<Id> typeConses = _env.explicitTypeConsNames(n);
                if (typeConses.isEmpty()) {
                    typeConses = _env.onDemandTypeConsNames(n);
                    _onDemandImports.add(n);
                }
                if (typeConses.isEmpty()) {
                    // A name that names no type is undefined, in a typecase clause's type too.
                    error(NodeUtil.nameString(n) + " is undefined.", n);
                    return that;
                }
                if (typeConses.size() > 1) {
                    error("Type name may refer to: " + NodeUtil.namesString(typeConses), n);
                    return that;
                }
                Id qname = IterUtil.first(typeConses);
                Type result = typeConsHandler.value(qname);
                //System.err.println("result type: " + result);
                return result;
            }
        }
    }

    /**
     * Refuses the name of a static parameter where a type stands, unless the
     * parameter is a type parameter: any other names a value of its kind
     * (trait-parameters.tex, "Nat and Int Parameters", "Bool Parameters",
     * "Dimension and Unit Parameters").  True where it refuses.
     */
    private boolean refuseOtherKind(Id n, StaticParam param) {
        if (NodeUtil.isTypeParam(param)) return false;
        String kind = param.getKind().accept(new NodeAbstractVisitor<String>() {
            @Override
            public String forKindBool(KindBool k) {
                return "a bool";
            }

            @Override
            public String forKindDim(KindDim k) {
                return "a dim";
            }

            @Override
            public String forKindInt(KindInt k) {
                return "an int";
            }

            @Override
            public String forKindNat(KindNat k) {
                return "a nat";
            }

            @Override
            public String forKindUnit(KindUnit k) {
                return "a unit";
            }

            @Override
            public String forKindOp(KindOp k) {
                return "an opr";
            }
        });
        error(n.getText() + " is undefined here: it is " + kind + " parameter, and only a type or a type parameter" +
              " can stand here.", n);
        return true;
    }

    /**
     * A static argument that is the name of a static parameter of another kind
     * than a type is an argument of that kind (forTypeArgOnly), so the name is
     * not read as a type's.
     */
    @Override
    public Node forTypeArg(TypeArg that) {
        if (that.getTypeArg() instanceof VarType) {
            Option<StaticParam> param = _env.hasTypeParam(((VarType) that.getTypeArg()).getName());
            if (param.isSome() && !NodeUtil.isTypeParam(param.unwrap()))
                return forTypeArgOnly(that, that.getInfo(), that.getTypeArg());
        }
        return super.forTypeArg(that);
    }

    /**
     * Prevent recursion on function static args -- delayed until the function references
     * can be resolved.
     */
    //    @Override public Node forFnRef(FnRef that) {
    //        return that;
    //    }
    private StaticArg updateStaticArg(final StaticArg arg, final StaticParam param) {
        // return a;
        /* Commented out due to assumptions in the interpreter that this *isn't* implemented: */
        StaticArg fixed = arg.accept(new NodeAbstractVisitor<StaticArg>() {

            @Override
            public StaticArg forTypeArg(final TypeArg a) {
                final Type t = a.getTypeArg();
                if (t instanceof VarType) {
                    final Span s = NodeUtil.getSpan(a);
                    final Id name = ((VarType) t).getName();
                    return param.getKind().accept(new NodeAbstractVisitor<StaticArg>() {
                        @Override
                        public StaticArg forKindBool(KindBool k) {
                            return NodeFactory.makeBoolArg(s, NodeFactory.makeBoolRef(s, name));
                        }

                        @Override
                        public StaticArg forKindDim(KindDim p) {
                            return NodeFactory.makeDimArg(s, NodeFactory.makeDimRef(s, name));
                        }

                        @Override
                        public StaticArg forKindInt(KindInt p) {
                            return NodeFactory.makeIntArg(s, NodeFactory.makeIntRef(s, name));
                        }

                        @Override
                        public StaticArg forKindNat(KindNat p) {
                            return NodeFactory.makeIntArg(s, NodeFactory.makeIntRef(s, name));
                            // TODO: shouldn't there be a NatArg class?
                        }

                        @Override
                        public StaticArg forKindType(KindType p) {
                            Option<StaticParam> named = _env.hasTypeParam(name);
                            if (named.isSome()) refuseOtherKind(name, named.unwrap());
                            return a;
                        }

                        @Override
                        public StaticArg forKindUnit(KindUnit p) {
                            return NodeFactory.makeUnitArg(s, NodeFactory.makeUnitRef(s, false, name));
                        }

                        @Override
                        public StaticArg forKindOp(KindOp p) {
                            mismatch("an identifier");
                            return a;
                        }
                    });
                } else {
                    if (!NodeUtil.isTypeParam(param)) {
                        mismatch("a type");
                    }
                    return a;
                }
            }

            @Override
            public StaticArg forIntArg(IntArg a) {
                if (!NodeUtil.isIntParam(param)) {
                    mismatch("an int expression");
                }
                return a;
            }

            @Override
            public StaticArg forBoolArg(BoolArg a) {
                if (!NodeUtil.isBoolParam(param)) {
                    mismatch("a bool expression");
                }
                return a;
            }

            @Override
            public StaticArg forOpArg(OpArg a) {
                if (!NodeUtil.isOpParam(param)) {
                    mismatch("an operator");
                }
                return a;
            }

            @Override
            public StaticArg forDimArg(DimArg a) {
                if (!NodeUtil.isDimParam(param)) {
                    mismatch("a dimension");
                }
                return a;
            }

            @Override
            public StaticArg forUnitArg(UnitArg a) {
                // TODO: convert units to dimensions
                if (!NodeUtil.isUnitParam(param)) {
                    mismatch("a unit");
                }
                return a;
            }

            private void mismatch(String given) {
                String expected = param.getKind().accept(new NodeAbstractVisitor<String>() {
                    @Override
                    public String forKindBool(KindBool k) {
                        return "a bool expression";
                    }

                    @Override
                    public String forKindDim(KindDim k) {
                        return "a dimension";
                    }

                    @Override
                    public String forKindInt(KindInt k) {
                        return "an int expression";
                    }

                    @Override
                    public String forKindNat(KindNat k) {
                        return "a nat expression";
                    }

                    @Override
                    public String forKindType(KindType k) {
                        return "a type";
                    }

                    @Override
                    public String forKindUnit(KindUnit k) {
                        return "a unit";
                    }

                    @Override
                    public String forKindOp(KindOp k) {
                        return "an operator";
                    }
                });
                error("Type parameter mismatch: given " + given + ", expected " + expected, arg);
            }

        });
        return (StaticArg) fixed.accept(this);

    }

    private Pair<List<Id>, Collection<GrammarIndex>> getExtendedGrammarIndecies(GrammarDecl that) {
        List<Id> ls = new LinkedList<Id>();
        Collection<GrammarIndex> gs = new LinkedList<GrammarIndex>();
        for (Id name : that.getExtendsClause()) {
            Id nname = handleGrammarName(name);
            ls.add(nname);
            Option<GrammarIndex> gi = this._env.grammarIndex(nname);
            if (gi.isSome()) {
                gs.add(gi.unwrap());
            } else {
                error("Undefined grammar: " + NodeUtil.nameString(nname), name);
            }
        }
        return new Pair<List<Id>, Collection<GrammarIndex>>(ls, gs);
    }

    @Override
    public Node forSuperSyntaxDefOnly(SuperSyntaxDef that, ASTNodeInfo info, Id nonterminal_result, Id grammar_result) {
        Id disambiguatedGrammar = handleGrammarName(grammar_result);
        return new SuperSyntaxDef(info, that.getModifier(), nonterminal_result, disambiguatedGrammar);
    }

    @Override
    public Node forGrammarDeclOnly(GrammarDecl that,
                                   ASTNodeInfo info,
                                   Id name_result,
                                   List<Id> extends_result,
                                   List<GrammarMemberDecl> members_result,
                                   List<TransformerDecl> transformers) {

        Pair<List<Id>, Collection<GrammarIndex>> p = getExtendedGrammarIndecies(that);

        Id name = handleGrammarName(name_result);

        GrammarDecl disambiguatedGrammar = new GrammarDecl(info,
                                                           name,
                                                           p.first(),
                                                           members_result,
                                                           transformers,
                                                           that.isNativeDef());

        List<StaticError> newErrs = new ArrayList<StaticError>();

        if (!newErrs.isEmpty()) {
            this._errors.addAll(newErrs);
        }

        return disambiguatedGrammar;
    }

    private Id handleGrammarName(Id name) {
        if (name.getApiName().isSome()) {
            APIName originalApi = name.getApiName().unwrap();
            Option<APIName> realApiOpt = _env.apiName(originalApi);
            if (realApiOpt.isNone()) {
                error("Undefined API: " + NodeUtil.nameString(originalApi), originalApi);
                return name;
            }
            APIName realApi = realApiOpt.unwrap();
            Id newN;
            if (originalApi == realApi) {
                newN = name;
            } else {
                newN = NodeFactory.makeId(NodeUtil.getSpan(name), realApi, name);
            }

            if (!_env.hasQualifiedGrammar(newN)) {
                error("Undefined grammar: " + NodeUtil.nameString(newN), newN);
                return name;
            }
            return newN;
        } else {
            String uqname = name.getText();
            if (_env.hasGrammar(uqname)) {
                Set<Id> grammars = _env.explicitGrammarNames(uqname);
                if (grammars.size() > 1) {
                    error("Grammar name may refer to: " + NodeUtil.namesString(grammars), name);
                    return name;
                }
                Id qname = IterUtil.first(grammars);
                return qname;
            } else {
                Set<Id> grammars = _env.explicitGrammarNames(uqname);
                if (grammars.isEmpty()) {
                    grammars = _env.onDemandGrammarNames(uqname);
                    _onDemandImports.add(name);
                }

                if (grammars.isEmpty()) {
                    error("Undefined grammar: " + NodeUtil.nameString(name), name);
                    return name;
                }
                if (grammars.size() > 1) {
                    error("Grammar name may refer to: " + NodeUtil.namesString(grammars), name);
                    return name;
                }
                Id qname = IterUtil.first(grammars);
                return qname;
            }
        }
    }

    @Override
    public Node forNonterminalHeader(NonterminalHeader that) {
        TypeDisambiguator v = this.extend(that.getStaticParams());

        //        System.err.println("T: "+that.getParamType());

        Option<Type> t = v.recurOnOptionOfType(that.getParamType());
        //        System.err.println("t: "+t);
        return forNonterminalHeaderOnly(that,
                                        that.getInfo(),
                                        (Id) that.getName().accept(v),
                                        v.recurOnListOfNonterminalParameter(that.getParams()),
                                        v.recurOnListOfStaticParam(that.getStaticParams()),
                                        t,
                                        v.recurOnOptionOfWhereClause(that.getWhereClause()));
    }

    /**
     * All Args are parsed as TypeArgs
     */
    @Override
    public Node forTypeArgOnly(final TypeArg arg, ASTNodeInfo info, final Type t) {
        if (arg.getTypeArg() instanceof VarType) {
            Id _name = ((VarType) arg.getTypeArg()).getName();
            Option<StaticParam> param = this._env.hasTypeParam(_name);
            if (param.isSome()) {
                final IdOrOp name = param.unwrap().getName();
                NodeAbstractVisitor<StaticArg> v = new NodeAbstractVisitor<StaticArg>() {
                    @Override
                    public StaticArg forKindBool(KindBool k) {
                        return NodeFactory.makeBoolArg(NodeUtil.getSpan(arg), NodeFactory.makeBoolRef(NodeUtil.getSpan(
                                arg), (Id) name));
                    }

                    @Override
                    public StaticArg forKindDim(KindDim k) {
                        return NodeFactory.makeDimArg(NodeUtil.getSpan(arg),
                                                      NodeFactory.makeDimRef(NodeUtil.getSpan(arg), (Id) name));
                    }

                    @Override
                    public StaticArg forKindInt(KindInt k) {
                        return NodeFactory.makeIntArg(NodeUtil.getSpan(arg),
                                                      NodeFactory.makeIntRef(NodeUtil.getSpan(arg), (Id) name));
                    }

                    @Override
                    public StaticArg forKindNat(KindNat k) {
                        return NodeFactory.makeIntArg(NodeUtil.getSpan(arg),
                                                      NodeFactory.makeIntRef(NodeUtil.getSpan(arg), (Id) name));
                    }

                    @Override
                    public StaticArg forKindType(KindType k) {
                        return NodeFactory.makeTypeArg(NodeUtil.getSpan(arg), t);
                    }

                    @Override
                    public StaticArg forKindUnit(KindUnit k) {
                        return NodeFactory.makeUnitArg(NodeUtil.getSpan(arg), NodeFactory.makeUnitRef(NodeUtil.getSpan(
                                arg), false, (Id) name));
                    }

                    @Override
                    public StaticArg forKindOp(KindOp that) {
                        return NodeFactory.makeOpArg(NodeUtil.getSpan(arg), (Op) name);
                    }
                };
                return param.unwrap().getKind().accept(v);
            }
        }
        return NodeFactory.makeTypeArg(NodeUtil.getSpan(arg), t);
    }

}
