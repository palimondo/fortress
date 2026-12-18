package com.sun.fortress.compiler;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.index.CompilationUnitIndex;
import com.sun.fortress.compiler.index.TypeAliasIndex;
import com.sun.fortress.compiler.index.TypeConsIndex;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.scala_src.typechecker.ExportChecker;

/**
 * Expands every use of a type alias into the type it stands for, before type
 * checking ("All uses of type aliases are expanded before type checking. Type
 * aliases do not define new types nor nominal equivalence relations among
 * types", Specification/basic/types-vals-vars.tex, "Type Aliases").  Runs after
 * the disambiguator, which binds an alias's name as a type constructor
 * (a TraitType), so both walk and the compiled path see only expanded types.
 * A recursive alias, directly or through other aliases, is a static error.
 * An api keeps its alias declarations, expanded, which its importers'
 * disambiguation and expansion read.  A component's are compared with the
 * aliases of each api that it exports, as the export rule asks
 * (ExportChecker.checkTypeAliases), and then dropped, so that no later phase
 * meets one.
 */
public class TypeAliasExpander extends NodeUpdateVisitor {
    private final GlobalEnvironment env;
    private final CompilationUnitIndex current;
    private final List<StaticError> errors;
    private final List<TypeAliasIndex> expanding = new ArrayList<TypeAliasIndex>();

    public TypeAliasExpander(GlobalEnvironment env, CompilationUnitIndex current, List<StaticError> errors) {
        this.env = env;
        this.current = current;
        this.errors = errors;
    }

    /** The alias that a disambiguated type constructor name denotes, else null. */
    private TypeAliasIndex alias(Id name) {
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
     * Expands the aliases in a component, checks its alias declarations against
     * those of the apis that it exports, and drops them.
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
            ApiIndex api = env.api(exported);
            List<TypeAlias> inApi = new ArrayList<TypeAlias>();
            for (TypeConsIndex t : api.typeConses().values())
                if (t instanceof TypeAliasIndex) inApi.add(expandedIn(api, ((TypeAliasIndex) t).ast()));
            if (!inApi.isEmpty())
                errors.addAll(ExportChecker.checkTypeAliases(e.getName(), aliases, exported, inApi));
        }
        if (aliases.isEmpty()) return e;
        return new Component(e.getInfo(), e.getName(), e.getImports(), decls,
                             e.getComprises(), e.is_native(), e.getExports());
    }

    /** An api's alias declaration with the uses of the api's aliases in it expanded. */
    private TypeAlias expandedIn(ApiIndex api, TypeAlias a) {
        return (TypeAlias) a.accept(new TypeAliasExpander(env, api, new ArrayList<StaticError>()));
    }

    /** Expands the aliases in an api; its alias declarations stay, expanded. */
    public Api expand(Api a) {
        return (Api) a.accept(this);
    }
}
