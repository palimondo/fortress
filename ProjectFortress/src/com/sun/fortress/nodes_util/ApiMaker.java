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
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import com.sun.fortress.compiler.Parser;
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

    /* What the component's other exported apis declare: each type and each
       variable by its name, a type with the api that declares it. */
    private final Set<APIName> read = new HashSet<APIName>();
    private final Map<String, APIName> typesElsewhere = new LinkedHashMap<String, APIName>();
    private final Map<String, LValue> variablesElsewhere = new LinkedHashMap<String, LValue>();
    private final List<FnDecl> functionsElsewhere = new ArrayList<FnDecl>();

    public ApiMaker( String file, Component component, Path path ) throws FileNotFoundException {
        read.add(component.getName());
        for ( APIName exported : component.getExports() ) readElsewhere(exported, path);
        try {
            writer = Useful.filenameToBufferedWriter( file );
        } catch (IOException error) {
            error("Creating a log file for the api tool failed!");
        }
    }

    /* An api is exported with the apis that it comprises. */
    private void readElsewhere(APIName name, Path path) throws FileNotFoundException {
        if ( ! read.add(name) ) return;
        Api api;
        try {
            api = (Api)Parser.parseFileConvertExn(path.findFile(name.getText().replace('.', '/') + "." +
                                                                ProjectProperties.API_SOURCE_SUFFIX));
        } catch (FileNotFoundException e) {
            throw new FileNotFoundException(NodeUtil.getSpan(name) + ":\n    The api tool cannot tell what the exported api " +
                                            name + " declares.\n    " + e.getMessage());
        }
        for ( Decl d : api.getDecls() ) {
            if ( d instanceof TraitObjectDecl )
                typesElsewhere.put(NodeUtil.getName((TraitObjectDecl)d).getText(), name);
            else if ( d instanceof TypeAlias )
                typesElsewhere.put(((TypeAlias)d).getName().getText(), name);
            else if ( d instanceof VarDecl )
                for ( LValue lv : ((VarDecl)d).getLhs() ) variablesElsewhere.put(lv.getName().getText(), lv);
            else if ( d instanceof FnDecl )
                functionsElsewhere.add((FnDecl)d);
        }
        for ( APIName part : api.getComprises() ) readElsewhere(part, path);
    }

    private boolean isElsewhere(TraitObjectDecl that) {
        return typesElsewhere.containsKey(NodeUtil.getName(that).getText());
    }

    private boolean isElsewhere(LValue that) {
        return ! inTrait && ! inObject && variablesElsewhere.containsKey(that.getName().getText());
    }

    /* A function's overloads are told apart by their parameter types, as the
       export check compares them.  A variable of an arrow type also declares a
       function (source-code.tex, "Export Statements"). */
    private boolean isElsewhere(FnDecl that) {
        if ( inTrait || inObject ) return false;
        for ( FnDecl f : functionsElsewhere ) {
            if ( NodeUtil.getName(f).equals(NodeUtil.getName(that)) &&
                 NodeUtil.getStaticParams(f).equals(NodeUtil.getStaticParams(that)) &&
                 sameParams(NodeUtil.getParams(f), NodeUtil.getParams(that)) ) return true;
        }
        LValue lv = NodeUtil.getName(that) instanceof Id ? variablesElsewhere.get(((Id)NodeUtil.getName(that)).getText()) : null;
        if ( lv == null || lv.getIdType().isNone() || ! (lv.getIdType().unwrap() instanceof ArrowType) ) return false;
        for ( Param p : NodeUtil.getParams(that) ) if ( typeOf(p).isNone() ) return false;
        return ExportChecker.equalTypes(((ArrowType)lv.getIdType().unwrap()).getDomain(), NodeUtil.getParamType(that));
    }

    private static boolean sameParams(List<Param> inApi, List<Param> inComponent) {
        if ( inApi.size() != inComponent.size() ) return false;
        for ( int i = 0; i < inApi.size(); i++ ) {
            Param p = inComponent.get(i);
            Option<Type> a = typeOf(inApi.get(i)), c = typeOf(p);
            // A parameter without a type takes that of the exported declaration.
            if ( c.isNone() ? p.getIdType().isSome() || NodeUtil.isVarargsParam(inApi.get(i))
                            : a.isNone() || ! ExportChecker.equalTypes(a.unwrap(), c.unwrap()) ) return false;
        }
        return true;
    }

    /* The parameter's type; none if it has none, or a pattern. */
    private static Option<Type> typeOf(Param p) {
        if ( NodeUtil.isVarargsParam(p) || p.getIdType().isSome() && p.getIdType().unwrap() instanceof Type )
            return Option.<Type>some(NodeUtil.getParamType(p));
        return Option.<Type>none();
    }

    /* The imports of the types that the declarations name and that another
       exported api declares. */
    private List<Import> importsFromElsewhere(Api that) {
        final Set<String> named = new HashSet<String>();
        that.accept(new NodeDepthFirstVisitor_void() {
                @Override
                public void forNamedTypeOnly(NamedType t) { named.add(t.getName().getText()); }
            });
        Map<APIName, List<AliasedSimpleName>> names = new LinkedHashMap<APIName, List<AliasedSimpleName>>();
        for ( Map.Entry<String, APIName> type : typesElsewhere.entrySet() ) {
            if ( named.contains(type.getKey()) )
                names.computeIfAbsent(type.getValue(), api -> new ArrayList<AliasedSimpleName>()).
                    add(NodeFactory.makeAliasedSimpleName(NodeFactory.makeId(NodeUtil.getSpan(that), type.getKey())));
        }
        List<Import> imports = new ArrayList<Import>();
        for ( Map.Entry<APIName, List<AliasedSimpleName>> api : names.entrySet() )
            imports.add(NodeFactory.makeImportNames(NodeUtil.getSpan(that), Option.<String>none(), api.getKey(), api.getValue()));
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
        if ( typesElsewhere.containsKey(that.getName().getText()) ) return Option.<Node>none();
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
