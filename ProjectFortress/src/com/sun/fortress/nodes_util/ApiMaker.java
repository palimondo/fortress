/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/
package com.sun.fortress.nodes_util;

import java.io.BufferedWriter;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import com.sun.fortress.compiler.GlobalEnvironment;
import com.sun.fortress.compiler.Parser;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.nodes.*;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.scala_src.typechecker.ExportChecker;
import com.sun.fortress.useful.Path;
import com.sun.fortress.useful.Useful;
import edu.rice.cs.plt.tuple.Option;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.InterpreterBug.bug;

/**
 * A visitor that makes an api from a component.  The api declares what no other
 * api that the component exports declares, since one definition must not
 * satisfy declarations of two exported apis (source-code.tex, "Export
 * Statements").
 */
public final class ApiMaker extends NodeDepthFirstVisitor<Option<Node>> {
    private boolean inTrait = false;
    private boolean inObject = false;
    private BufferedWriter writer;
    private HashSet<String> privates = new HashSet<String>();

    /* What the component's other exported apis declare: the types, the
       variables and the functions, and the names of each api's declarations. */
    private final Set<String> typesElsewhere = new HashSet<String>();
    private final Map<String, LValue> variablesElsewhere = new HashMap<String, LValue>();
    private final List<FnHeader> functionsElsewhere = new ArrayList<FnHeader>();
    private final Map<APIName, Map<String, IdOrOpOrAnonymousName>> namesElsewhere =
        new LinkedHashMap<APIName, Map<String, IdOrOpOrAnonymousName>>();

    /* The component's type aliases, by name. */
    private final Map<String, TypeAlias> aliases = new HashMap<String, TypeAlias>();
    private final OneName oneName;

    public ApiMaker( String file, Component component, Path path ) throws FileNotFoundException {
        namesElsewhere.put(component.getName(), new LinkedHashMap<String, IdOrOpOrAnonymousName>());
        oneName = new OneName(component.getImports());
        for ( Decl d : component.getDecls() )
            if ( d instanceof TypeAlias ) aliases.put(((TypeAlias)d).getName().getText(), (TypeAlias)d);
        for ( APIName exported : component.getExports() ) readElsewhere(exported, path);
        try {
            writer = Useful.filenameToBufferedWriter( file );
        } catch (IOException error) {
            error("Creating a log file for the api tool failed!");
        }
    }

    /* An api is exported with the apis that it comprises. */
    private void readElsewhere(APIName name, Path path) throws FileNotFoundException {
        if ( namesElsewhere.containsKey(name) ) return;
        Api api;
        try {
            api = (Api)Parser.parseFileConvertExn(path.findFile(name.getText().replace('.', '/') + "." +
                                                                ProjectProperties.API_SOURCE_SUFFIX));
        } catch (FileNotFoundException e) {
            throw new FileNotFoundException(NodeUtil.getSpan(name) + ":\n    The api tool cannot tell what the exported api " +
                                            name + " declares.\n    " + e.getMessage());
        }
        Map<String, IdOrOpOrAnonymousName> names = new LinkedHashMap<String, IdOrOpOrAnonymousName>();
        namesElsewhere.put(name, names);
        OneName oneNameThere = new OneName(api.getImports());
        for ( Decl d : api.getDecls() ) {
            if ( d instanceof TraitObjectDecl ) {
                Id type = NodeUtil.getName((TraitObjectDecl)d);
                typesElsewhere.add(type.getText());
                names.put(type.getText(), type);
                // A functional method is imported by its own name.
                for ( Decl m : NodeUtil.getDecls((TraitObjectDecl)d) )
                    if ( m instanceof FnDecl && NodeUtil.isFunctionalMethod((FnDecl)m) ) addName(names, (FnDecl)m);
            } else if ( d instanceof TypeAlias ) {
                typesElsewhere.add(((TypeAlias)d).getName().getText());
                names.put(((TypeAlias)d).getName().getText(), ((TypeAlias)d).getName());
            } else if ( d instanceof VarDecl ) {
                for ( LValue lv : ((VarDecl)d).getLhs() ) {
                    variablesElsewhere.put(lv.getName().getText(), (LValue)lv.accept(oneNameThere));
                    names.put(lv.getName().getText(), lv.getName());
                }
            } else if ( d instanceof FnDecl ) {
                functionsElsewhere.add((FnHeader)((FnDecl)d).getHeader().accept(oneNameThere));
                addName(names, (FnDecl)d);
            }
        }
        for ( APIName part : api.getComprises() ) readElsewhere(part, path);
    }

    private static void addName(Map<String, IdOrOpOrAnonymousName> names, FnDecl f) {
        names.put(((IdOrOp)NodeUtil.getName(f)).getText(), NodeUtil.getName(f));
    }

    /* A declaration with each type under one name, as the export check compares
       types: an alias of the component, which an exported api can only repeat
       (source-code.tex, "Export Statements"), gives way to the type that it
       stands for, and the name that an import gives a type to the type's own. */
    private final class OneName extends NodeUpdateVisitor {
        private final Map<String, Id> imported = new HashMap<String, Id>();
        private final Set<String> expanding = new HashSet<String>();

        OneName(List<Import> imports) {
            for ( Import i : imports )
                if ( i instanceof ImportNames )
                    for ( AliasedSimpleName n : ((ImportNames)i).getAliasedNames() )
                        if ( n.getName() instanceof Id && n.getAlias().isSome() )
                            imported.put(((Id)n.getAlias().unwrap()).getText(), (Id)n.getName());
        }

        @Override
        public Node forVarType(VarType that) {
            return named(that, that.getName(), new ArrayList<StaticArg>());
        }

        @Override
        public Node forTraitType(TraitType that) {
            TraitType t = (TraitType)super.forTraitType(that);
            return named(t, t.getName(), t.getArgs());
        }

        /* A bound's alias that stands for no trait type stays: the checker refuses it. */
        @Override
        public List<BaseType> recurOnListOfBaseType(List<BaseType> that) {
            List<BaseType> result = new ArrayList<BaseType>();
            for ( BaseType t : that ) {
                Node n = recur(t);
                result.add(n instanceof BaseType ? (BaseType)n : t);
            }
            return result;
        }

        @Override
        public Node forContract(Contract that) { return that; }

        private Type named(Type that, Id name, List<StaticArg> args) {
            Id own = imported.getOrDefault(name.getText(), name);
            TypeAlias a = aliases.get(own.getText());
            boolean ofTypes = a != null && a.getStaticParams().size() == args.size();
            for ( StaticArg arg : args ) ofTypes &= arg instanceof TypeArg;
            if ( ofTypes && expanding.add(own.getText()) ) {
                Type t = (Type)new StaticTypeReplacer(a.getStaticParams(), args).replaceIn(a.getTypeDef()).accept(this);
                expanding.remove(own.getText());
                return t;
            }
            return own == name ? that : args.isEmpty() ? NodeFactory.makeVarType(NodeUtil.getSpan(that), own)
                                                       : NodeFactory.makeTraitType(NodeUtil.getSpan(that), own, args);
        }
    }

    private boolean isElsewhere(TraitObjectDecl that) {
        return typesElsewhere.contains(NodeUtil.getName(that).getText());
    }

    private boolean isElsewhere(LValue that) {
        return ! inTrait && ! inObject && variablesElsewhere.containsKey(that.getName().getText());
    }

    /* A function's overloads are told apart by their parameter types, as the
       export check compares them.  A variable of an arrow type also declares a
       function (source-code.tex, "Export Statements"). */
    private boolean isElsewhere(FnDecl that) {
        if ( inTrait || inObject ) return false;
        FnHeader h = (FnHeader)that.getHeader().accept(oneName);
        for ( FnHeader f : functionsElsewhere ) {
            if ( f.getName().equals(h.getName()) && f.getStaticParams().equals(h.getStaticParams()) &&
                 sameParams(f.getParams(), h.getParams()) ) return true;
        }
        LValue lv = h.getName() instanceof Id ? variablesElsewhere.get(((Id)h.getName()).getText()) : null;
        if ( lv == null || lv.getIdType().isNone() || ! (lv.getIdType().unwrap() instanceof ArrowType) ) return false;
        return isDomain(((ArrowType)lv.getIdType().unwrap()).getDomain(), h.getParams(), NodeUtil.getSpan(that));
    }

    /* A parameter without a type takes the domain's at its place. */
    private static boolean isDomain(Type domain, List<Param> params, Span span) {
        List<Param> typed = new ArrayList<Param>();
        for ( int i = 0; i < params.size(); i++ ) {
            Param p = params.get(i);
            if ( typeOf(p).isNone() ) {
                List<Type> elements = domain instanceof TupleType ? ((TupleType)domain).getElements() : Useful.list(domain);
                if ( p.getIdType().isSome() || elements.size() != params.size() ) return false;
                p = NodeFactory.makeParam(p, elements.get(i));
            }
            typed.add(p);
        }
        return sameType(domain, NodeUtil.getParamType(typed, span));
    }

    /* The export check's comparison of two types.  The tool only parses, so
       a type's name holds no api but one that is written, and the check has
       no api to look a declaration up in. */
    private static boolean sameType(Type inApi, Type inComponent) {
        return ExportChecker.equalTypes(inApi, inComponent,
                                        new GlobalEnvironment.FromMap(Collections.<APIName, ApiIndex>emptyMap()));
    }

    private static boolean sameParams(List<Param> inApi, List<Param> inComponent) {
        if ( inApi.size() != inComponent.size() ) return false;
        for ( int i = 0; i < inApi.size(); i++ ) {
            Param p = inComponent.get(i);
            Option<Type> a = typeOf(inApi.get(i)), c = typeOf(p);
            // A parameter without a type takes that of the exported declaration.
            if ( c.isNone() ? p.getIdType().isSome() || NodeUtil.isVarargsParam(inApi.get(i))
                            : a.isNone() || ! sameType(a.unwrap(), c.unwrap()) ) return false;
        }
        return true;
    }

    /* The parameter's type; none if it has none, or a pattern. */
    private static Option<Type> typeOf(Param p) {
        if ( NodeUtil.isVarargsParam(p) || p.getIdType().isSome() && p.getIdType().unwrap() instanceof Type )
            return Option.<Type>some(NodeUtil.getParamType(p));
        return Option.<Type>none();
    }

    /* The imports of what the declarations name and another exported api
       declares: a type, or a name in a contract. */
    private List<Import> importsFromElsewhere(Api that) {
        final Set<String> named = new HashSet<String>();
        that.accept(new NodeDepthFirstVisitor_void() {
                @Override
                public void forNamedTypeOnly(NamedType t) { named.add(t.getName().getText()); }
                @Override
                public void forVarRefOnly(VarRef v) { named.add(v.getVarId().getText()); }
                @Override
                public void forOpRefOnly(OpRef o) { named.add(o.getOriginalName().getText()); }
            });
        List<Import> imports = new ArrayList<Import>();
        for ( Map.Entry<APIName, Map<String, IdOrOpOrAnonymousName>> api : namesElsewhere.entrySet() ) {
            List<AliasedSimpleName> names = new ArrayList<AliasedSimpleName>();
            for ( Map.Entry<String, IdOrOpOrAnonymousName> name : api.getValue().entrySet() )
                if ( named.contains(name.getKey()) ) names.add(NodeFactory.makeAliasedSimpleName(name.getValue()));
            if ( ! names.isEmpty() )
                imports.add(NodeFactory.makeImportNames(NodeUtil.getSpan(that), Option.<String>none(), api.getKey(), names));
        }
        return imports;
    }

    private Option<Node> log(Node that, String message) {
        try {
            if ( ! ( that instanceof ASTNode ) )
                bug(that, "Only ASTNodes are supported.");
            writer.write( NodeUtil.getSpan((ASTNode)that) + " : " + message + "\n" );
        } catch (IOException error) {
            error("Writing to a log file for the api tool failed!");
        }
        return Option.<Node>none();
    }

    private Boolean isPrivate(Decl decl) {
        if (decl instanceof TraitObjectDecl) {
            boolean result = ((TraitObjectDecl)decl).getHeader().getMods().isPrivate();
            if ( result ) privates.add(NodeUtil.getName((TraitObjectDecl)decl).getText());
            return result;
        } else if (decl instanceof VarDecl) {
            List<LValue> lhs = ((VarDecl)decl).getLhs();
            for (LValue lv : lhs) {
                if (lv.getMods().isPrivate()) return true;
            }
        } else if (decl instanceof FnDecl) {
            return ((FnDecl)decl).getHeader().getMods().isPrivate();
        }
        return false;
    }

    private List<Decl> declsToDecls(final List<Decl> that) {
        boolean changed = false;
        List<Decl> result = new java.util.ArrayList<Decl>(0);
        for (Decl elt : that) {
            Option<Node> elt_result = elt.accept(this);
            if ( elt_result.isSome() )
                result.add((Decl)elt_result.unwrap());
        }
        return result;
    }

    public Option<Node> forComponent(Component that) {
        Node result = NodeFactory.makeApi(NodeUtil.getSpan(that),
                                          that.getName(),
                                          that.getImports(),
                                          declsToDecls(that.getDecls()));
        result = result.accept(new NodeAbstractVisitor<Node>() {
                @Override
                public Node defaultCase(Node x) { return x; }
                @Override
                public Node forApi(Api that) {
                    List<Decl> decls = new ArrayList<Decl>(that.getDecls().size());
                    for ( Decl d : that.getDecls() ) decls.add((Decl)d.accept(this));
                    List<Import> imports = new ArrayList<Import>(that.getImports());
                    imports.addAll(importsFromElsewhere(that));
                    return NodeFactory.makeApi(NodeUtil.getSpan(that), that.getName(),
                                               imports, decls);
                }
                @Override
                public Node forTraitDecl(TraitDecl that) {
                    Option<List<NamedType>> comprisesClause = that.getComprisesClause();
                    boolean comprisesEllipses = that.isComprisesEllipses();
                    if ( comprisesClause.isSome() ) {
                        List<NamedType> comprises = new ArrayList<NamedType>();
                        for ( NamedType t : comprisesClause.unwrap() ) {
                            if ( t instanceof NamedType ) {
                                if ( privates.contains( ((NamedType)t).getName().getText() ) )
                                    comprisesEllipses = true;
                                else comprises.add(t);
                            }
                        }
                        comprisesClause = Option.wrap(comprises);
                    }
                    return NodeFactory.makeTraitDecl(that.getInfo(),
                                                     that.getHeader(),
                                                     that.getExcludesClause(),
                                                     comprisesClause,
                                                     comprisesEllipses,
                                                     that.getSelfType());
                }
            });
        try {
            writer.close();
        } catch (IOException error) {
            error("Creating a log file for the api tool failed!");
        }
        return Option.<Node>some(result);
    }

    public Option<Node> forTraitDecl(TraitDecl that) {
        if ( ! isPrivate(that) && ! isElsewhere(that) ) {
            inTrait = true;
            List<Decl> absDecls = declsToDecls(NodeUtil.getDecls(that));
            inTrait = false;
            return Option.<Node>some(
                          NodeFactory.makeTraitDecl(NodeUtil.getSpan(that),
                                                    NodeUtil.getMods(that),
                                                    NodeUtil.getName(that),
                                                    NodeUtil.getStaticParams(that),
                                                    NodeUtil.getParams(that),
                                                    NodeUtil.getExtendsClause(that),
                                                    NodeUtil.getWhereClause(that),
                                                    absDecls,
                                                    NodeUtil.getExcludesClause(that),
                                                    NodeUtil.getComprisesClause(that),
                                                    NodeUtil.isComprisesEllipses(that),
                                                    that.getSelfType()));
        } else return Option.<Node>none();
    }

    public Option<Node> forObjectDecl(ObjectDecl that) {
        if ( ! isPrivate(that) && ! isElsewhere(that) ) {
            inObject = true;
            List<Decl> absDecls = declsToDecls(NodeUtil.getDecls(that));
            inObject = false;
            return Option.<Node>some(
                          NodeFactory.makeObjectDecl(NodeUtil.getSpan(that),
                                                     NodeUtil.getMods(that),
                                                     NodeUtil.getName(that),
                                                     NodeUtil.getStaticParams(that),
                                                     NodeUtil.getExtendsClause(that),
                                                     NodeUtil.getWhereClause(that),
                                                     absDecls,
                                                     NodeUtil.getParams(that),
                                                     NodeUtil.getThrowsClause(that),
                                                     NodeUtil.getContract(that),
                                                     that.getSelfType()));
        } else return Option.<Node>none();
    }

    public Option<Node> forTypeAlias(TypeAlias that) {
        if ( typesElsewhere.contains(that.getName().getText()) ) return Option.<Node>none();
        return Option.<Node>some(that);
    }

    /* For a field declaration with the "var" modifier in a component,
       the APIMaker leaves the "var" modifier off in the generated API.
     */
    public Option<Node> forVarDecl(VarDecl that) {
        if ( ! isPrivate(that) ) {
            List<LValue> lhs = new ArrayList<LValue>();
            for (LValue lvb : that.getLhs()) {
                if ( isElsewhere(lvb) ) continue;
                if ( lvb.getIdType().isNone() )
                    log(lvb, "The type of " + lvb.getName() + " is required.");
                if ( inObject && lvb.getMods().isVar()) {
                    Modifiers mods = lvb.getMods().remove(Modifiers.Var);
                    lhs.add( NodeFactory.makeLValue(lvb, mods, false) );
                } else
                    lhs.add( lvb );
            }
            if ( lhs.isEmpty() ) return Option.<Node>none();
            return Option.<Node>some(NodeFactory.makeVarDecl(NodeUtil.getSpan(that), lhs, Option.<Expr>none()));
        } else return Option.<Node>none();
    }

    public Option<Node> forFnDecl(FnDecl that) {
        if ( ! isPrivate(that) && ! isElsewhere(that) ) {
            if ( NodeUtil.getReturnType(that).isNone() )
                log(that, "The return type of " + NodeUtil.getName(that) + " is required.");
            for ( Param p : NodeUtil.getParams(that) ) {
                if ( p.getIdType().isNone() &&
                     p.getVarargsType().isNone() &&
                     ! p.getName().getText().equals("self") )
                    log(p, "The type of " + p.getName() + " is required.");
            }
            /* For an abstract method declaration in a component,
               the APIMaker puts the "abstract" modifier in the generated API.
            */
            Modifiers mods = NodeUtil.getMods(that);
            if ( inTrait && NodeUtil.getBody(that).isNone() ) {
                mods = mods.combine(Modifiers.Abstract);
            }
            return Option.<Node>some(
                          NodeFactory.makeFnDecl(NodeUtil.getSpan(that),
                                                 mods,
                                                 NodeUtil.getName(that),
                                                 NodeUtil.getStaticParams(that),
                                                 NodeUtil.getParams(that),
                                                 NodeUtil.getReturnType(that),
                                                 NodeUtil.getThrowsClause(that),
                                                 NodeUtil.getWhereClause(that),
                                                 NodeUtil.getContract(that),
                                                 Option.<Expr>none()));
        } else return Option.<Node>none();
    }
}
