package com.sun.fortress.compiler;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.sun.fortress.compiler.index.CompilationUnitIndex;
import com.sun.fortress.compiler.index.TypeAliasIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import edu.rice.cs.plt.tuple.Option;
import com.sun.fortress.scala_src.typechecker.ExportChecker;

/**
 * Expands every use of a type alias into the type it stands for, before type
 * checking ("All uses of type aliases are expanded before type checking. Type
 * aliases do not define new types nor nominal equivalence relations among
 * types", Specification/basic/types-vals-vars.tex, "Type Aliases").  Runs after
 * the disambiguator, which binds an alias's name as a type constructor
 * (a TraitType), so both walk and the compiled path see only expanded types.
 * A recursive alias, directly or through other aliases, is a static error.
 * An alias declared in a where clause is expanded where its declaration is,
 * and dropped from the clause, but for the own where clause of a trait or an
 * object, which keeps it, expanded, for the export check of the header
 * (ExportChecker.equalTraitTypeHeaders).  An alias declaration itself stays as written.  An api keeps its alias
 * declarations, which its importers' disambiguation and expansion read.  A
 * component's are compared with those of each api that it exports, as written,
 * as the export rule asks (ExportChecker.checkTypeAliases), and then dropped,
 * so that no later phase meets one.
 */
public class TypeAliasExpander extends NodeUpdateVisitor {
    private final GlobalEnvironment env;
    private final CompilationUnitIndex current;
    private final List<StaticError> errors;
    private final List<TypeAliasIndex> expanding = new ArrayList<TypeAliasIndex>();
    /** The type aliases that the where clauses of the declarations around the node declare, by name, innermost last. */
    private final List<Map<String, TypeAliasIndex>> whereAliases = new ArrayList<Map<String, TypeAliasIndex>>();

    public TypeAliasExpander(GlobalEnvironment env, CompilationUnitIndex current, List<StaticError> errors) {
        this.env = env;
        this.current = current;
        this.errors = errors;
    }

    /** The alias that a disambiguated type constructor name denotes, else null. */
    private TypeAliasIndex alias(Id name) {
        if (name.getApiName().isNone())
            for (int i = whereAliases.size() - 1; i >= 0; i--) {
                TypeAliasIndex a = whereAliases.get(i).get(name.getText());
                if (a != null) return a;
            }
        Id plain = NodeFactory.makeId(NodeUtil.getSpan(name), name.getText());
        CompilationUnit ast = current.ast();
        Map<Id, TypeConsIndex> typeConses = null;
        if (name.getApiName().isNone()
            || ast.getName().equals(name.getApiName().unwrap())
            || (ast instanceof Component && ((Component) ast).getExports().contains(name.getApiName().unwrap()))) {
            typeConses = current.typeConses();
        } else if (env.definesApi(name.getApiName().unwrap())) {
            typeConses = env.api(name.getApiName().unwrap()).typeConses();
        }
        if (typeConses == null) return null;
        TypeConsIndex t = typeConses.get(plain);
        return (t instanceof TypeAliasIndex) ? (TypeAliasIndex) t : null;
    }

    @Override
    public Node forTraitType(TraitType that) {
        TraitType t = (TraitType) super.forTraitType(that);
        TypeAliasIndex a = alias(t.getName());
        if (a == null) return t;
        if (expanding.contains(a)) {
            errors.add(StaticError.make("Recursive type alias: " + NodeUtil.nameString(t.getName()), that));
            return t;
        }
        Type def = instance(a, t.getArgs());
        if (def == null) {
            errors.add(StaticError.make("Incorrect number of static arguments for type alias "
                                        + NodeUtil.nameString(t.getName()), that));
            return t;
        }
        expanding.add(a);
        try {
            return def.accept(this);
        } finally {
            expanding.remove(expanding.size() - 1);
        }
    }

    /**
     * The type that an alias stands for at a use's static arguments, or null where
     * their number is not that of its static parameters.  The expansion above calls
     * it, and so does the disambiguator's gathering of inherited methods, which runs
     * before the expansion (STypesUtil.uberInheritedMethods).
     */
    public static Type instance(TypeAliasIndex a, List<StaticArg> args) {
        List<StaticParam> params = a.staticParameters();
        if (params.size() != args.size()) return null;
        return params.isEmpty() ? a.type() : new StaticTypeReplacer(params, args).replaceIn(a.type());
    }

    /**
     * An alias declaration stays as written: an exported alias is satisfied only by a
     * declaration that is the same, compared by its text (components/source-code.tex,
     * "Export Statements", its footnote).  The aliases that it names are expanded all
     * the same, for the errors that the expansion finds, a recursive alias among them.
     */
    @Override
    public Node forTypeAlias(TypeAlias that) {
        expandedDeclaration(that);
        return that;
    }

    private TypeAlias expandedDeclaration(TypeAlias that) {
        return (TypeAlias) super.forTypeAlias(that);
    }

    /**
     * An api's alias declaration with the aliases that it names expanded, as the
     * checker checks the type that it stands for (TypeWellFormedChecker); the
     * expansion's errors are those that the api's own expansion found.
     */
    public static TypeAlias expanded(GlobalEnvironment env, CompilationUnitIndex unit, TypeAlias a) {
        return new TypeAliasExpander(env, unit, new ArrayList<StaticError>()).expandedDeclaration(a);
    }

    /**
     * The type aliases that a where clause declares (declarations.tex, "type aliases in
     * where clauses"), by name.  The disambiguator binds them where the clause's
     * declaration is (TypeDisambiguator.extendWhereAliases), and they are expanded
     * there, the same scope.
     */
    private static Map<String, TypeAliasIndex> whereAliasesOf(Option<WhereClause> where) {
        Map<String, TypeAliasIndex> aliases = new HashMap<String, TypeAliasIndex>();
        if (where.isSome())
            for (WhereConstraint c : where.unwrap().getConstraints())
                if (c instanceof WhereTypeAlias) {
                    TypeAlias a = ((WhereTypeAlias) c).getAlias();
                    aliases.put(a.getName().getText(), new TypeAliasIndex(a));
                }
        return aliases;
    }

    /** A function's or method's where clause's aliases are in scope in the whole declaration. */
    @Override
    public Node forFnDecl(FnDecl that) {
        Map<String, TypeAliasIndex> own = whereAliasesOf(NodeUtil.getWhereClause(that));
        if (own.isEmpty()) return super.forFnDecl(that);
        whereAliases.add(own);
        try {
            return super.forFnDecl(that);
        } finally {
            whereAliases.remove(whereAliases.size() - 1);
        }
    }

    /**
     * A trait's where clause's aliases are in scope in it but for its static parameters
     * and its extends and excludes clauses, as the disambiguator binds them.
     */
    @Override
    public Node forTraitDecl(TraitDecl that) {
        Map<String, TypeAliasIndex> own = whereAliasesOf(NodeUtil.getWhereClause(that));
        if (own.isEmpty()) return super.forTraitDecl(that);
        TraitTypeHeader h = that.getHeader();
        List<StaticParam> sparams = recurOnListOfStaticParam(h.getStaticParams());
        List<TraitTypeWhere> extendsClause = recurOnListOfTraitTypeWhere(h.getExtendsClause());
        List<BaseType> excludesClause = recurOnListOfBaseType(that.getExcludesClause());
        whereAliases.add(own);
        try {
            return forTraitDeclOnly(that, that.getInfo(), headerInWhere(h, sparams, extendsClause),
                                    recurOnOptionOfSelfType(that.getSelfType()), excludesClause,
                                    recurOnOptionOfListOfNamedType(that.getComprisesClause()));
        } finally {
            whereAliases.remove(whereAliases.size() - 1);
        }
    }

    /** An object's, as a trait's, but for its static parameters and its extends clause. */
    @Override
    public Node forObjectDecl(ObjectDecl that) {
        Map<String, TypeAliasIndex> own = whereAliasesOf(NodeUtil.getWhereClause(that));
        if (own.isEmpty()) return super.forObjectDecl(that);
        TraitTypeHeader h = that.getHeader();
        List<StaticParam> sparams = recurOnListOfStaticParam(h.getStaticParams());
        List<TraitTypeWhere> extendsClause = recurOnListOfTraitTypeWhere(h.getExtendsClause());
        whereAliases.add(own);
        try {
            return forObjectDeclOnly(that, that.getInfo(), headerInWhere(h, sparams, extendsClause),
                                     recurOnOptionOfSelfType(that.getSelfType()));
        } finally {
            whereAliases.remove(whereAliases.size() - 1);
        }
    }

    /** A trait's or object's header, its static parameters and extends clause expanded already. */
    private TraitTypeHeader headerInWhere(TraitTypeHeader h, List<StaticParam> sparams,
                                          List<TraitTypeWhere> extendsClause) {
        return (TraitTypeHeader) forTraitTypeHeaderOnly(h, sparams, h.getName(),
                                                        headerWhereClause(h.getWhereClause()),
                                                        recurOnOptionOfListOfType(h.getThrowsClause()),
                                                        recurOnOptionOfContract(h.getContract()),
                                                        extendsClause,
                                                        recurOnOptionOfListOfParam(h.getParams()),
                                                        recurOnListOfDecl(h.getDecls()));
    }

    /**
     * A trait's or object's own where clause, each alias that it declares kept as the
     * expansion of its declaration, at the declaration's place: an exported trait or
     * object is satisfied only by one with the same header (components/source-code.tex,
     * "Export Statements"), its where clause too, whose aliases the export check
     * compares by their text, which the place gives (ExportChecker.equalTraitTypeHeaders).
     * Walk and the checker read no alias of a where clause; each use is expanded.
     */
    private Option<WhereClause> headerWhereClause(Option<WhereClause> that) {
        if (that.isNone()) return that;
        WhereClause w = that.unwrap();
        List<WhereConstraint> constraints = new ArrayList<WhereConstraint>();
        for (WhereConstraint c : w.getConstraints())
            constraints.add(c instanceof WhereTypeAlias
                            ? new WhereTypeAlias(c.getInfo(), expandedDeclaration(((WhereTypeAlias) c).getAlias()))
                            : (WhereConstraint) recur(c));
        return Option.some(new WhereClause(w.getInfo(), recurOnListOfWhereBinding(w.getBindings()), constraints));
    }

    /**
     * A where clause, its aliases dropped once their uses are expanded: but for a
     * trait's or object's own (headerWhereClause), a where clause declares no type
     * alias after this phase.  The aliases are expanded all the same,
     * for the errors that the expansion finds; a clause left empty goes.
     */
    @Override
    public Option<WhereClause> recurOnOptionOfWhereClause(Option<WhereClause> that) {
        if (that.isNone()) return that;
        WhereClause w = (WhereClause) recur(that.unwrap());
        List<WhereConstraint> kept = new ArrayList<WhereConstraint>();
        for (WhereConstraint c : w.getConstraints())
            if (!(c instanceof WhereTypeAlias)) kept.add(c);
        if (kept.size() == w.getConstraints().size()) return (w == that.unwrap()) ? that : Option.some(w);
        if (kept.isEmpty() && w.getBindings().isEmpty()) return Option.<WhereClause>none();
        return Option.some(new WhereClause(w.getInfo(), w.getBindings(), kept));
    }

    /**
     * A type where only a trait type may stand, expanded (traits.tex, "Trait
     * Declarations"): an alias there that stands for another kind of type is
     * refused, and kept as written.
     */
    private <T extends Type> T expandedAs(Class<T> kind, T that) {
        Node e = recur(that);
        if (kind.isInstance(e)) return kind.cast(e);
        errors.add(StaticError.make("Type alias " + NodeUtil.nameString(((NamedType) that).getName())
                                    + " stands for " + e + ", which is not a trait type.", that));
        return that;
    }

    /** An extends clause's trait type. */
    @Override
    public Node forTraitTypeWhere(TraitTypeWhere that) {
        return forTraitTypeWhereOnly(that, (ASTNodeInfo) recur(that.getInfo()),
                                     expandedAs(BaseType.class, that.getBaseType()),
                                     recurOnOptionOfWhereClause(that.getWhereClause()));
    }

    /** A catch clause's exception type. */
    @Override
    public Node forCatchClause(CatchClause that) {
        return forCatchClauseOnly(that, (ASTNodeInfo) recur(that.getInfo()),
                                  expandedAs(BaseType.class, that.getMatchType()),
                                  (Block) recur(that.getBody()));
    }

    /** The types of an excludes clause, a bound or a where clause's extends constraint. */
    @Override
    public List<BaseType> recurOnListOfBaseType(List<BaseType> that) {
        List<BaseType> result = new ArrayList<BaseType>();
        boolean unchanged = true;
        for (BaseType t : that) {
            BaseType e = expandedAs(BaseType.class, t);
            unchanged &= (e == t);
            result.add(e);
        }
        return unchanged ? that : result;
    }

    /** The types of a comprises clause. */
    @Override
    public List<NamedType> recurOnListOfNamedType(List<NamedType> that) {
        List<NamedType> result = new ArrayList<NamedType>();
        boolean unchanged = true;
        for (NamedType t : that) {
            NamedType e = expandedAs(NamedType.class, t);
            unchanged &= (e == t);
            result.add(e);
        }
        return unchanged ? that : result;
    }

    /**
     * Expands the aliases in a component, checks its alias declarations, as written,
     * against those of the apis that it exports, and drops them.
     */
    public Component expand(Component c) {
        Component e = (Component) c.accept(this);
        List<Decl> decls = new ArrayList<Decl>();
        List<TypeAlias> aliases = new ArrayList<TypeAlias>();
        for (Decl d : e.getDecls()) {
            if (d instanceof TypeAlias) aliases.add((TypeAlias) d);
            else decls.add(d);
        }
        for (APIName exported : e.getExports()) {
            if (!env.definesApi(exported)) continue;
            List<TypeAlias> inApi = new ArrayList<TypeAlias>();
            for (TypeConsIndex t : env.api(exported).typeConses().values())
                if (t instanceof TypeAliasIndex) inApi.add(((TypeAliasIndex) t).ast());
            if (!inApi.isEmpty())
                errors.addAll(ExportChecker.checkTypeAliases(e.getName(), aliases, exported, inApi));
        }
        if (aliases.isEmpty()) return e;
        return new Component(e.getInfo(), e.getName(), e.getImports(), decls,
                             e.getComprises(), e.is_native(), e.getExports());
    }

    /** Expands the aliases in an api; its alias declarations stay, as written. */
    public Api expand(Api a) {
        return (Api) a.accept(this);
    }
}
