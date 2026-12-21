/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator;

import com.sun.fortress.compiler.WellKnownNames;
import com.sun.fortress.exceptions.FortressException;
import static com.sun.fortress.exceptions.InterpreterBug.bug;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.interpreter.env.CUWrapper;
import com.sun.fortress.interpreter.env.LazilyEvaluatedCell;
import com.sun.fortress.interpreter.evaluator.types.*;
import com.sun.fortress.interpreter.evaluator.values.*;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.ExprFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.SizeConditions;
import com.sun.fortress.nodes_util.TypeInstances;
import com.sun.fortress.useful.HasAt;
import com.sun.fortress.useful.Useful;
import edu.rice.cs.plt.tuple.Option;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.IdentityHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;

/**
 * This comment is not yet true; it is a goal.
 * <p/>
 * BuildEnvironments is a multiple-pass visitor pattern.
 * <p/>
 * The first pass, applied to a node that contains things (for example, a
 * component contains top-level declarations, a trait contains method
 * declarations) it creates entries for those things in the bindInto
 * environment.  In the top-level environment, traits and objects export
 * the names and definitions for the functional methods that they contain.
 * <p/>
 * The bindings created are not complete after the first pass.
 * <p/>
 * The second pass completes the type initialization. For contained things that
 * have internal structure (e.g., a trait within a top level list) this may
 * require a recursive visit, but with a newly allocated environment running its
 * first and second passes. This includes singleton object types.
 * <p/>
 * The third pass initializes functions and methods; these may depend on types.
 * The third pass must extract functional methods from traits and objects.
 * <p/>
 * The fourth pass performs value initialization. These may depend on functions.
 * This includes singleton object values.
 * <p/>
 * The evaluation order is slightly relaxed to make the interpreter tractable;
 * value cells (and variable cells?) are initialized with thunks. (How do we
 * thunk a singleton object?)
 * <p/>
 * It may be necessary to thunk the types as well; this is not yet entirely
 * clear because the type system is so complex. Because types already contain
 * references to their defining environment, this may proceed in an ad-hoc
 * fashion with lazy memoization.
 * <p/>
 * Note that not all passes are required in all contexts; only the top level has
 * the combination of types, functions, variables, and unordered access.
 * Different initializations are assigned to different (numbered) passes so that
 * environment building in some contexts can skip passes (for example, skip the
 * type pass in any non-top-level environment).
 */
public class BuildEnvironments extends NodeAbstractVisitor<Boolean> {


    private int pass = 1;

    public void resetPass() {
        setPass(1);
    }

    public void assertPass(int p) {
        if (getPass() != p) bug("Expected pass " + p + " got pass " + getPass());
    }

    public void secondPass() {
        assertPass(1);
        setPass(2);
        // An environment must be blessed before it can be cloned.
        bindInto.bless();
    }

    public void thirdPass() {
        assertPass(2);
        setPass(3);
    }

    public void fourthPass() {
        assertPass(3);
        setPass(4);
    }

    public void visit(CompilationUnit n) {
        n.accept(this);
    }

    Environment containing;

    Environment bindInto;

    /**
     * Creates an environment builder that will inject bindings into 'within'.
     * The visit is suspended at generics (com.sun.fortress.interpreter.nodes
     * with type parameters) until they can be instantiated.
     */
    public BuildEnvironments(Environment within) {
        this.containing = within;
        this.bindInto = within;
    }

    protected BuildEnvironments(Environment within, Environment bind_into) {
        this.containing = within;
        this.bindInto = bind_into;
    }

    private BuildEnvironments(Environment within, int pass) {
        this.containing = within;
        this.bindInto = within;
        this.setPass(pass);
    }

    public Environment getEnvironment() {
        return containing;
    }

    /*
    static FunctionClosure instantiate(FGenericFunction x) {
        return null;
    }

    static Constructor instantiate(GenericConstructor x) {
        return null;
    }

    static FTypeTrait instantiate(TypeGeneric x) {
        return null;
    }
    */

    protected static void doDefs(BuildEnvironments inner, List<Decl> defs) {
        for (Decl def : defs) {
            try {
                def.accept(inner);
            }
            catch (FortressException x) {
                throw x.setWhere(def);
            }
        }
    }

    protected void doDefs(List<Decl> defs) {
        doDefs(this, defs);
    }

    //    /**
    //     * Put the mappings into "into", but create closures against forTraitMethods.
    //     *
    //     * @param into
    //     * @param forTraitMethods
    //     * @param defs
    //     * @param fields
    //     */
    //    private void doTraitMethodDefs(FTypeTrait ftt, Set<String> fields) {
    //        BetterEnv into = ftt.getMembers();
    //        BetterEnv forTraitMethods = ftt.getMethodExecutionEnv();
    //        List<Decl> defs = ftt.getASTmembers();
    //
    //        BuildTraitEnvironment inner = new BuildTraitEnvironment(into,
    //                forTraitMethods, ftt, fields);
    //
    //        inner.doDefs1234(defs);
    //
    //    }

    //
    public void doDefs1234(List<Decl> defs) {
        doDefs(defs);
        doDefs234(defs);
    }

    public void doDefs234(List<Decl> defs) {
        secondPass();
        doDefs(defs);
        thirdPass();
        doDefs(defs);
        fourthPass();
        doDefs(defs);
    }

    protected void guardedPutValue(Environment e, String name, FValue value, HasAt where) {
        guardedPutValue(e, name, value, null, where);

    }

    /**
     * Put a value, perhaps unconditionally depending on subtype's choice
     *
     * @param e
     * @param name
     * @param value
     * @param ft
     */
    protected void putValue(Environment e, String name, FValue value, FType ft) {
        e.putVariable(name, value, ft);
    }

    /**
     * Put a value, perhaps unconditionally depending on subtype's choice
     */
    protected void putValue(Environment e, String name, FValue value) {
        e.putValue(name, value);
    }

    protected void guardedPutValue(Environment e, String name, FValue value, FType ft, HasAt where) {
        try {
            if (ft != null) {
                if (!ft.typeMatch(value)) {
                    error(where, e, errorMsg("Type mismatch binding ",
                                             value,
                                             " (type ",
                                             value.type(),
                                             ") to ",
                                             name,
                                             " (type ",
                                             ft,
                                             ")"));
                }
                putValue(e, name, value, ft);
            } else {
                putValue(e, name, value);
            }
        }
        catch (FortressException pe) {
            throw pe.setContext(where, e);
        }
    }

    protected void guardedPutType(String name, FType type, HasAt where) {
        EvalType.guardedPutType(name, type, where, containing);
    }

    protected FValue newGenericClosure(Environment e, FnDecl x) {
        return new FGenericFunction(e, x);
    }


    private void forFnDecl1(FnDecl x) {
        List<StaticParam> optStaticParams = NodeUtil.getStaticParams(x);
        String fname = NodeUtil.nameAsMethod(x);
        FValue cl;

        if (!optStaticParams.isEmpty()) {
            cl = newGenericClosure(containing, x);
        } else {
            // NOT GENERIC
            cl = newClosure(containing, x);
        }
        // TODO this isn't right if it was a test function.
        // it belongs in a different namespace if it is.
        bindInto.putValue(fname, cl); // was "shadow"
        //LINKER putOrOverloadOrShadowGeneric(x, containing, name, cl);
    }

    private void forFnDecl2(FnDecl x) {
    }

    // Overridden in BuildTraitEnvironment
    protected void forFnDecl3(FnDecl x) {
        //List<StaticParam> optStaticParams = NodeUtil.getStaticParams(x);
        String fname = NodeUtil.nameAsMethod(x);
        Fcn fcn = (Fcn) containing.getLeafValue(fname);
        fcn.finishInitializing();
    }

    private void forFnDecl4(FnDecl x) {
    }

    /*
    * (non-Javadoc)
    *
    * @see com.sun.fortress.interpreter.nodes.NodeVisitor#forFnDecl(com.sun.fortress.interpreter.nodes.FnDecl)
    */
    @Override
    public Boolean forFnDecl(FnDecl x) {
        if (NodeUtil.getBody(x).isNone()) bug("Function definition should have a body expression.");

        switch (getPass()) {
            case 1:
                forFnDecl1(x);
                break;
            case 2:
                forFnDecl2(x);
                break;
            case 3:
                forFnDecl3(x);
                break;
            case 4:
                forFnDecl4(x);
                break;
        }
        return Boolean.valueOf(false);
    }

    //    public void putOrOverloadOrShadow(HasAt x, BetterEnv e, IdOrOpOrAnonymousName name,
    //            Simple_fcn cl) {
    //        Fcn g = (Fcn) e.getValueNull(name.name());
    //        if (g == null) {
    //            putFunction(e, name, cl, x);
    //
    //            // This is delicate temporary code (below), and breaks the
    //            // property that adding another layer of environment is an OK
    //            // thing to do.
    //        } else if (g.getWithin().equals(e)) {
    //            // OVERLOADING
    //            OverloadedFunction og;
    //            if (g instanceof OverloadedFunction) {
    //                og = (OverloadedFunction) g;
    //                og.addOverload(cl);
    //            } else if (g instanceof GenericMethodSet
    //                    || g instanceof GenericMethod) {
    //                error(x, e,
    //                        "Cannot combine generic method and nongeneric method "
    //                                + name.name() + " in an overloading");
    //            } else if (g instanceof GenericFunctionSet
    //                    || g instanceof FGenericFunction) {
    //                error(x, e,
    //                        "Cannot combine generic function and nongeneric function "
    //                                + name.name() + " in an overloading");
    //            } else {
    //                og = new OverloadedFunction(name, e);
    //                og.addOverload(cl);
    //                og.addOverload((Simple_fcn) g);
    //
    //                assignFunction(e, name, og);
    //            }
    //        } else {
    //            // SHADOWING
    //            putFunction(e, name, cl, x);
    //        }
    //    }

    //    /**
    //     * @param x
    //     * @param e
    //     * @param name
    //     * @param cl
    //     */
    //    private void putOrOverloadOrShadowGeneric(HasAt x, BetterEnv e,
    //            IdOrOpOrAnonymousName name, FValue cl) {
    //        FValue fv = e.getValueNull(name.name());
    //        if (fv != null && !(fv instanceof Fcn)) {
    //            error(x, e, "Generic not generic? " + name.name());
    //        }
    //        Fcn g = (Fcn) fv;
    //        // Actually need to test for diff types of g.
    //        if (g == null) {
    //            putFunction(e, name, cl, x);
    //        } else if (g.getWithin().equals(e)) {
    //            // OVERLOADING
    //            if (cl instanceof GenericMethod) {
    //                GenericMethod clg = (GenericMethod) cl;
    //                GenericMethodSet og;
    //                if (g instanceof GenericMethodSet) {
    //                    og = (GenericMethodSet) g;
    //                    og.addOverload(clg);
    //                } else if (g instanceof GenericMethod) {
    //                    og = new GenericMethodSet(name, e);
    //                    og.addOverload(clg);
    //                    og.addOverload((GenericMethod) g);
    //
    //                    assignFunction(e, name, og);
    //                } else {
    //                    error(x, e, "Overload of generic method "
    //                            + cl + " with non-generic/method " + g);
    //                }
    //            } else if (cl instanceof FGenericFunction) {
    //                FGenericFunction clg = (FGenericFunction) cl;
    //                GenericFunctionSet og;
    //                if (g instanceof GenericFunctionSet) {
    //                    og = (GenericFunctionSet) g;
    //                    og.addOverload(clg);
    //                } else if (g instanceof FGenericFunction) {
    //                    og = new GenericFunctionSet(name, e);
    //                    og.addOverload(clg);
    //                    og.addOverload((FGenericFunction) g);
    //
    //                    assignFunction(e, name, og);
    //                } else {
    //                    error(x, e, "Overload of function method "
    //                            + cl + " with non-generic/method " + g);
    //                }
    //            } else {
    //                error(x, e,
    //                        "Overload of generic, but not a method/function" + cl
    //                                + " with generic/method " + g);
    //
    //            }
    //        } else {
    //            // SHADOWING
    //            putFunction(e, name, cl, x);
    //        }
    //    }

    protected Simple_fcn newClosure(Environment e, Applicable x) {
        return new FunctionClosure(e, x);
    }

    private void putFunction(Environment e, IdOrOpOrAnonymousName name, FValue f, HasAt x) {
        String s = NodeUtil.nameString(name);
        guardedPutValue(e, s, f, x);
        e.noteName(s);
    }

    private static void assignFunction(Environment e, IdOrOpOrAnonymousName name, FValue f) {
        e.putValueRaw(NodeUtil.nameString(name), f);
    }

    /*
     * (non-Javadoc)
     *
     * @see com.sun.fortress.interpreter.nodes.NodeVisitor#forObjectDef(com.sun.fortress.interpreter.nodes.ObjectDecl)
     */
    @Override
    public Boolean forObjectDecl(ObjectDecl x) {
        switch (getPass()) {
            case 1:
                forObjectDecl1(x);
                break;
            case 2:
                forObjectDecl2(x);
                break;
            case 3:
                forObjectDecl3(x);
                break;
            case 4:
                forObjectDecl4(x);
                break;
        }
        return Boolean.valueOf(false);
    }

    /**
     * The objects of the component FortressLibrary, which is not native, whose values are native:
     * the number types, each built by the class of its name in the package of walk's native objects,
     * as the objects of a native component are.
     */
    private static final java.util.Set<String> NATIVE_NUMBER_OBJECTS =
            new java.util.HashSet<String>(java.util.Arrays.asList("ZZ32", "ZZ64", "ZZ", "NN64", "RR64"));

    private static final String NATIVE_OBJECTS_PACKAGE = "com.sun.fortress.interpreter.glue.prim";

    /** Is the singleton fname, declared in the environment containing, one of FortressLibrary's native objects? */
    private boolean isNativeNumberObject(String fname) {
        if (!NATIVE_NUMBER_OBJECTS.contains(fname)) return false;
        try {
            HasAt at = containing.getTopLevel().getAt();
            return at instanceof Component &&
                   WellKnownNames.fortressLibrary().equals(NodeUtil.nameString(((Component) at).getName()));
        } catch (RuntimeException ex) {    // an environment with no top level
            return false;
        }
    }

    protected void forObjectDecl1(ObjectDecl x) {
        // List<Modifier> mods;

        Environment e = containing;
        Id name = NodeUtil.getName(x);

        List<StaticParam> staticParams = NodeUtil.getStaticParams(x);
        Option<List<Param>> params = NodeUtil.getParams(x);

        // List<Type> throws_;
        // Contract contract;
        // List<Decl> defs = NodeUtil.getDecls(x);
        String fname = NodeUtil.nameString(name);
        FTraitOrObjectOrGeneric ft;
        ft = staticParams.isEmpty() ?
             new FTypeObject(fname, e, x, params, NodeUtil.getDecls(x), x) :
             new FTypeGeneric(e, x, NodeUtil.getDecls(x), x);

        // Need to check for overloaded constructor.

        guardedPutType(fname, ft, x);

        if (params.isSome()) {
            if (!staticParams.isEmpty()) {
                // A generic, not yet a constructor
                GenericConstructor gen = new GenericConstructor(e, x, name);
                guardedPutValue(containing, fname, gen, x);
            } else {
                // TODO need to deal with constructor overloading.

                // If parameters are present, it is really a constructor
                // BetterEnv interior = new SpineEnv(e, x);
                Constructor cl = new Constructor(containing, (FTypeObject) ft, x);
                guardedPutValue(containing, fname, cl, x);
                // doDefs(interior, defs);
            }

        } else {
            if (!staticParams.isEmpty()) {
                // A parameterized singleton is a sort of generic value.
                // bug(x,"Generic singleton objects not yet implemented");
                makeGenericSingleton(x, e, name, fname, ft);

            } else {
                // It is a singleton; do not expose the constructor, do
                // visit the interior environment.
                // BetterEnv interior = new SpineEnv(e, x);

                // TODO - binding into "containing", or "bindInto"?

                Constructor cl = isNativeNumberObject(fname) ?
                                 BuildNativeEnvironment.nativeConstructorOfClass(containing, (FTypeObject) ft, x,
                                         NATIVE_OBJECTS_PACKAGE + "." + fname) :
                                 new Constructor(containing, (FTypeObject) ft, x);
                guardedPutValue(containing, WellKnownNames.obfuscatedSingletonConstructorName(fname, x), cl, x);
                // A native number's values are made before its singleton is first read, by a top-level
                // variable of the component: the constructor registers itself with its values' class.
                if (cl instanceof NativeConstructor) cl.applyConstructor(Collections.<FValue>emptyList());

                if (isBuiltinNumberType(fname)) {
                    // A number type's name denotes no value.
                    putValue(bindInto, fname, new TypeOfManyValues(fname));
                } else {
                    // Create a little expression to run the constructor.
                    Expr init = ExprFactory.makeTightJuxt(NodeUtil.getSpan(x),
                                                          ExprFactory.makeVarRef(NodeUtil.getSpan(x),
                                                                                 WellKnownNames.obfuscatedSingletonConstructorName(
                                                                                         fname,
                                                                                         x),
                                                                                 0),
                                                          ExprFactory.makeVoidLiteralExpr(NodeUtil.getSpan(x)));
                    FValue init_value = new LazilyEvaluatedCell(init, containing);
                    putValue(bindInto, fname, init_value);
                }

                // doDefs(interior, defs);
            }
        }

        scanForFunctionalMethodNames(ft, NodeUtil.getDecls(x));

    }

    /**
     * What a built-in number type's name is bound to in place of its
     * singleton: a type of many values is no singleton object (objects.tex,
     * "Object Declarations"), so its name denotes no value, and
     * Evaluator.forVarRef refuses a reference to it.  Its constructor is still
     * made, and registers itself with its values' class.
     */
    public static final class TypeOfManyValues extends FValue {
        private final String name;

        TypeOfManyValues(String name) {
            this.name = name;
        }

        public String getString() {
            return name;
        }

        public FType type() {
            return bug(name + " is a type of many values, not a value.");
        }

        public boolean seqv(FValue other) {
            return this == other;
        }

        /** The error of a reference to the name as a value. */
        public String refusal() {
            return name + " is a type of many values, not a value.";
        }
    }

    /** The eleven number types that are objects, declared by FortressLibrary and FortressBuiltin. */
    private static final java.util.Set<String> NUMBER_TYPES = new java.util.HashSet<String>(
            java.util.Arrays.asList("ZZ32", "ZZ64", "ZZ", "NN32", "NN64", "RR32", "RR64", "ZZ8", "ZZ16", "NN8", "NN16"));

    /** Is the singleton fname, declared in the environment containing, one of the built-in number types? */
    protected boolean isBuiltinNumberType(String fname) {
        if (!NUMBER_TYPES.contains(fname)) return false;
        try {
            HasAt at = containing.getTopLevel().getAt();
            if (!(at instanceof Component)) return false;
            String c = NodeUtil.nameString(((Component) at).getName());
            return WellKnownNames.fortressLibrary().equals(c) || WellKnownNames.fortressBuiltin().equals(c);
        } catch (RuntimeException ex) {    // an environment with no top level
            return false;
        }
    }

    private void makeGenericSingleton(ObjectDecl x, Environment e, Id name, String fname, FTraitOrObjectOrGeneric ft) {
        GenericConstructor gen = new GenericConstructor(e, x, name);
        guardedPutValue(containing, WellKnownNames.obfuscatedSingletonConstructorName(fname, x), gen, x);
        guardedPutValue(containing, fname, new GenericSingleton(x, ft, gen), x);
    }

    public void scanForFunctionalMethodNames(FTraitOrObjectOrGeneric x, List<Decl> defs) {
        scanForFunctionalMethodNames(x, defs, false);
    }

    public void scanForFunctionalMethodNames(FTraitOrObjectOrGeneric x, List<Decl> defs, boolean bogus) {
        // This is probably going away.
        Environment topLevel = containing;
        if (getPass() == 1) {
            x.initializeFunctionalMethods();
        } else if (getPass() == 3) {
            x.finishFunctionalMethods();
        }

    }


    private void forObjectDecl2(ObjectDecl x) {

        // Environment e = containing;
        Id name = NodeUtil.getName(x);

        List<StaticParam> staticParams = NodeUtil.getStaticParams(x);
        Option<List<Param>> params = NodeUtil.getParams(x);

        String fname = NodeUtil.nameString(name);

        if (params.isSome()) {
            if (!staticParams.isEmpty()) {
                // Do nothing.
            } else {
                FTypeObject fto = (FTypeObject) containing.getRootType(fname); // top level
                containing.getLeafValue(fname); // Must be done!!!
                //Constructor cl = (Constructor) containing.getValue(fname);
                finishObjectTrait(x, fto);
            }
        } else {
            // If there are no parameters, it is a singleton.
            // Not clear we can evaluate it yet.
            if (!staticParams.isEmpty()) {
                // Do nothing.
            } else {
                FTypeObject fto = (FTypeObject) containing.getRootType(fname); // top level

                finishObjectTrait(x, fto);
            }

        }

    }

    private void forObjectDecl3(ObjectDecl x) {
        // Environment e = containing;
        Id name = NodeUtil.getName(x);

        List<StaticParam> staticParams = NodeUtil.getStaticParams(x);
        Option<List<Param>> params = NodeUtil.getParams(x);

        String fname = NodeUtil.nameString(name);
        FTraitOrObjectOrGeneric ft = (FTraitOrObjectOrGeneric) containing.getRootType(fname); // toplevel
        if (!staticParams.isEmpty()) {
            if (ft instanceof FTypeGeneric) {
                checkGenericOverrides((FTypeGeneric) ft);
                checkGenericDottedMethods((FTypeGeneric) ft);
            }
        } else if (params.isSome()) {
            //FTypeObject fto = (FTypeObject) ft;
            Fcn cl = (Fcn) containing.getLeafValue(fname);
            //                List<Parameter> fparams = EvalType.paramsToParameters(
            //                        containing, params.unwrap());
            //                cl.setParams(fparams);
            cl.finishInitializing();
        } else {
            Constructor cl = (Constructor) containing.getLeafValue(WellKnownNames.obfuscatedSingletonConstructorName(
                    fname,
                    x));
            //  cl.setParams(Collections.<Parameter> emptyList());
            cl.finishInitializing();
        }
        scanForFunctionalMethodNames(ft, NodeUtil.getDecls(x));
    }

    private void forObjectDecl4(ObjectDecl x) {
        //Environment e = containing;
        Id name = NodeUtil.getName(x);
        Option<List<Param>> params = NodeUtil.getParams(x);
        String fname = NodeUtil.nameString(name);

        if (params.isSome()) {

        } else {
            // TODO - Blindly assuming a non-generic singleton.
            // TODO - Need to insert the name much, much, earlier; this is too late.

            bindInto.getLeafValue(fname); // Must be done!!!

            //            Constructor cl = (Constructor) containing
            //                    .getValue(obfuscated(fname));
            //
            //            guardedPutValue(containing, fname, cl.apply(java.util.Collections
            //                    .<FValue> emptyList(), x, e), x);

        }
    }


    private String obfuscatedConstructorName(String fname) {
        // TODO Auto-generated method stub
        return "*1_" + fname;
    }

    /*
     * (non-Javadoc)
     *
     * @see com.sun.fortress.interpreter.nodes.NodeVisitor#forVarDef(com.sun.fortress.interpreter.nodes.VarDecl)
     */
    @Override
    public Boolean forVarDecl(VarDecl x) {
        switch (getPass()) {
            case 1:
                forVarDecl1(x);
                break;
            case 2:
                forVarDecl2(x);
                break;
            case 3:
                forVarDecl3(x);
                break;
            case 4:
                forVarDecl4(x);
                break;
        }
        return Boolean.valueOf(false);
    }

    private void forVarDecl1(VarDecl x) {
        List<LValue> lhs = x.getLhs();

        // List<Modifier> mods;
        // Id name = x.getName();
        // Option<Type> type = x.getType();

        if (x.getInit().isNone()) bug("Variable definition should have an expression.");

        Expr init = x.getInit().unwrap();
        LValue lvb = lhs.get(0);

        //Option<TypeOrPattern> type = lvb.getIdType();
        Id name = lvb.getName();
        String sname = NodeUtil.nameString(name);

        try {
            /* Ignore the type, until later */

            if (lvb.isMutable()) {
                bindInto.putVariablePlaceholder(sname);
            } else {
                TypeOrPattern declared = lvb.getIdType().unwrap(null);
                FValue init_val = declared instanceof Type ?
                                  new LazilyEvaluatedCell(init, containing, (Type) declared) :
                                  new LazilyEvaluatedCell(init, containing);
                putValue(bindInto, sname, init_val);
            }
        }
        catch (FortressException pe) {
            throw pe.setContext(x, bindInto);
        }
    }

    private void forVarDecl2(VarDecl x) {

    }

    private void forVarDecl3(VarDecl x) {
        List<LValue> lhs = x.getLhs();

        Expr init = x.getInit().unwrap();
        LValue lvb = lhs.get(0);

        Option<TypeOrPattern> type = lvb.getIdType();
        Id name = lvb.getName();
        String sname = NodeUtil.nameString(name);

        try {
            if (lvb.isMutable()) {
                /*
                * re-initialize the reference cell of a mutable
                * late in the game (with the now-available type);
                * cannot reallocate, because it may have been exported.
                */
                Type declared = NodeUtil.optTypeOrPatternToType(type).unwrap();
                FType ft = (new EvalType(containing)).evalType(declared);
                // an initializer that reads the variable before its own
                // initialization sees its value at the declared type
                FValue value = new LazilyEvaluatedCell(init, containing, declared);
                bindInto.assignValue(x, sname, value);
                bindInto.storeType(x, sname, ft);
            }
        }
        catch (FortressException pe) {
            throw pe.setContext(x, bindInto);
        }


    }

    private void forVarDecl4(VarDecl x) {

        List<LValue> lhs = x.getLhs();

        // List<Modifier> mods;
        // Id name = x.getName();
        // Option<Type> type = x.getType();
        if (x.getInit().isNone()) bug("Variable definition should have an expression.");

        Expr init = x.getInit().unwrap();
        // int index = 0;
        LValue lvb = lhs.get(0);


        {
            Option<TypeOrPattern> type = lvb.getIdType();
            Id name = lvb.getName();
            String sname = NodeUtil.nameString(name);

            FType ft = type.isSome() ? (new EvalType(containing)).evalType(NodeUtil.optTypeOrPatternToType(type).unwrap()) : null;

            if (lvb.isMutable()) {
                Expr rhs = init;

                // a value at its declared type, a call's static arguments inferred with it
                FValue value = ft != null && !Evaluator.unwrittenAtTail(rhs) ? new Evaluator(containing).evalAt(rhs, ft)
                                                                         : new Evaluator(containing).eval(rhs);

                // TODO When new environment are created, need to insert
                // into containing AND bindInto

                if (ft != null) {
                    if (value instanceof IUOTuple) {
                        // an array literal is the array of its declared type, as in a block
                        value = LHSEvaluator.topLevelArray((IUOTuple) value, ft, x);
                    }
                    if (!ft.typeMatch(value)) {
                        FValue v = Coercions.coerce(ft, value);
                        if (v != null) value = v;
                        else ft = error(x, bindInto, errorMsg("Type mismatch binding ",
                                                         value,
                                                         " (type ",
                                                         value.type(),
                                                         ") to ",
                                                         name,
                                                         " (type ",
                                                         ft,
                                                         ")"));
                    }
                } else {
                    //ft = FTypeTop.ONLY;
                }
                /* Finally, can finish this initialiation. */
                // bindInto.storeType(x, sname, ft);
                bindInto.assignValue(x, sname, value);
            } else {
                // Force evaluation, snap the link, check the type!
                FValue value = bindInto.getLeafValue(sname);
                if (ft != null) {
                    if (!ft.typeMatch(value)) {
                        error(x, bindInto, errorMsg("Type mismatch binding ",
                                                    value,
                                                    " (type ",
                                                    value.type(),
                                                    ") to ",
                                                    name,
                                                    " (type ",
                                                    ft,
                                                    ")"));
                    }
                }
            }
        }

    }

    /*
     * (non-Javadoc)
     *
     * @see com.sun.fortress.interpreter.nodes.NodeVisitor#forTraitDef(com.sun.fortress.interpreter.nodes.TraitDecl)
     */
    @Override
    public Boolean forTraitDecl(TraitDecl x) {
        switch (getPass()) {
            case 1:
                forTraitDecl1(x);
                break;
            case 2:
                forTraitDecl2(x);
                break;
            case 3:
                forTraitDecl3(x);
                break;
            case 4:
                forTraitDecl4(x);
                break;
        }
        return Boolean.valueOf(false);
    }

    private void forTraitDecl1(TraitDecl x) {
        // TODO Auto-generated method stub
        List<StaticParam> staticParams = NodeUtil.getStaticParams(x);
        // List<Modifier> mods;
        Id name = NodeUtil.getName(x);
        // List<Type> excludes;
        // Option<List<Type>> bounds;
        FTraitOrObjectOrGeneric ft;

        String fname = NodeUtil.nameString(name);

        if (!staticParams.isEmpty()) {

            FTypeGeneric ftg = new FTypeGeneric(containing, x, NodeUtil.getDecls(x), x);
            guardedPutType(fname, ftg, x);
            //scanForFunctionalMethodNames(ftg, NodeUtil.getDecls(x), ftg);
            ft = ftg;
        } else {

            Environment interior = containing; // new BetterEnv(containing, x);
            FTypeTrait ftt = new FTypeTrait(fname, interior, x, NodeUtil.getDecls(x), x);
            guardedPutType(fname, ftt, x);
            //scanForFunctionalMethodNames(ftt, NodeUtil.getDecls(x), ftt);
            ft = ftt;
        }

        scanForFunctionalMethodNames(ft, NodeUtil.getDecls(x));
    }

    private void forTraitDecl2(TraitDecl x) {
        // TODO Auto-generated method stub
        List<StaticParam> staticParams = NodeUtil.getStaticParams(x);
        // List<Modifier> mods;
        // List<Type> excludes;
        // Option<List<Type>> bounds;

        if (staticParams.isEmpty()) {
            Id name = NodeUtil.getName(x);
            FTypeTrait ftt = (FTypeTrait) containing.getRootType(NodeUtil.nameString(name)); // toplevel
            Environment interior = ftt.getWithin();
            finishTrait(x, ftt, interior);
        }
    }

    private void forTraitDecl3(TraitDecl x) {
        Id name = NodeUtil.getName(x);
        String fname = NodeUtil.nameString(name);
        FTraitOrObjectOrGeneric ft = (FTraitOrObjectOrGeneric) containing.getRootType(fname); // toplevel
        scanForFunctionalMethodNames(ft, NodeUtil.getDecls(x));
        if (ft instanceof FTypeTrait) {
            if (declaresOverride(NodeUtil.getDecls(x))) Constructor.checkTraitOverrides((FTypeTrait) ft);
            Constructor.checkTraitDottedMethods((FTypeTrait) ft);
        } else if (ft instanceof FTypeGeneric) checkGenericOverrides((FTypeGeneric) ft);
    }

    /** decls declares a method with the modifier override. */
    private static boolean declaresOverride(List<Decl> decls) {
        for (Decl d : decls) {
            if (d instanceof FnDecl && NodeUtil.getMods((FnDecl) d).isOverride()) return true;
        }
        return false;
    }

    /**
     * Refuses a trait, object or object expression with static parameters,
     * declared as g, that declares a method with the modifier override that
     * overrides no inherited declaration: checks it once, at its static
     * parameters, through the type that stands for every instance
     * (symbolicInstance), as a declared trait or object is checked
     * (Constructor.checkTypeOverrides).  Nothing is checked where walk cannot
     * make that type.
     */
    public static void checkGenericOverrides(FTypeGeneric g) {
        if (!declaresOverride(g.getASTmembers())) return;
        FTraitOrObject t = symbolicInstance(g);
        if (t != null) Constructor.checkTypeOverrides(t);
    }

    /**
     * Refuses an object with static parameters, declared as g, whose own
     * dotted methods of one name break the rules for dotted methods read over
     * every instance: checks them once, through the type that stands for
     * every instance (symbolicInstance; Constructor.checkGenericObjectDottedMethods).
     * Nothing is checked where walk cannot make that type.
     */
    public static void checkGenericDottedMethods(FTypeGeneric g) {
        FTraitOrObject t = symbolicInstance(g);
        if (t instanceof FTypeObject) Constructor.checkGenericObjectDottedMethods((FTypeObject) t);
    }

    private void forTraitDecl4(TraitDecl x) {
    }

    /**
     * @param x
     * @param ftt
     * @param interior
     */
    public void finishTrait(TraitDecl x, FTypeTrait ftt, Environment interior) {
        List<BaseType> extends_ = NodeUtil.getTypes(NodeUtil.getExtendsClause(x));
        // TODO What if I don't
        // interior = interior.extendAt(x);

        EvalType et;
        if (NodeUtil.getWhereClause(x).isSome()) et = processWhereClauses(NodeUtil.getWhereClause(x).unwrap(),
                                                                          interior);
        else et = new EvalType(interior);

        List<FType> extl = et.getFTypeListFromList(extends_);
        List<FType> excl = et.getFTypeListFromList(NodeUtil.getExcludesClause(x));
        ftt.setExtendsAndExcludes(extl, excl, interior);
        Option<List<NamedType>> comprs = NodeUtil.getComprisesClause(x);
        if (!comprs.isNone()) {
            List<FType> c = et.getFTypeListFromList(comprs.unwrap());
            ftt.setComprises(Useful.<FType>set(c));
        }
        //List<Decl> fns = NodeUtil.getDecls(x);

        // doTraitMethodDefs(ftt, null); /* NOTICE THE DIFFERENT ENVIRONMENT! */

    }


    /**
     * Processes a where clause,
     * both using and augmenting the environment
     * "interior" passed in as a parameter.
     *
     * @param wheres
     * @param interior
     * @return
     */
    private static EvalType processWhereClauses(WhereClause wheres, Environment interior) {

        if (wheres != null) {
            // A nat or int where-clause variable stands for every size, as a
            // static parameter does in a symbolic instantiation: comprises
            // { N[\n\] } where [\nat n\] lists N at every n.  A type where-clause
            // variable stands for every type, as a type static parameter does
            // (SingleFcn.createSymbolicInstantiation): comprises { List[\E\] }
            // where [\E\] lists List at every E.
            List<WhereBinding> typeBindings = new ArrayList<WhereBinding>();
            for (WhereBinding b : wheres.getBindings()) {
                if (b.getKind() instanceof KindNat || b.getKind() instanceof KindInt) {
                    String string_name = NodeUtil.nameString(b.getName());
                    if (interior.getLeafTypeNull(string_name) == null)
                        interior.putType(string_name, new SymbolicNat(string_name));
                } else if (b.getKind() instanceof KindType) {
                    String string_name = NodeUtil.nameString(b.getName());
                    if (interior.getLeafTypeNull(string_name) == null) {
                        interior.putType(string_name, new SymbolicInstantiatedType(string_name, interior, b));
                        typeBindings.add(b);
                    }
                }
            }
            for (WhereBinding b : typeBindings) {
                SymbolicInstantiatedType st =
                    (SymbolicInstantiatedType) interior.getLeafType(NodeUtil.nameString(b.getName()));
                st.setExtendsAndExcludes(new EvalType(interior).getFTypeListFromList(b.getSupers()), null);
            }
            for (WhereConstraint w : wheres.getConstraints()) {
                if (w instanceof WhereExtends) {
                    WhereExtends we = (WhereExtends) w;
                    Id name = we.getName();
                    String string_name = NodeUtil.nameString(name);
                    // List<Type> types = we.getSupers();
                    FType ft = interior.getLeafTypeNull(string_name); // leaf
                    if (ft == null) {
                        ft = new SymbolicWhereType(string_name, interior, we);
                        interior.putType(string_name, ft);
                    }
                } else if (!SizeConditions.isCondition(w)) {
                    // A size condition is decided at each instance (EvalType.checkConditions).
                    bug(w, errorMsg("Where clause ", w));
                }
            }
        }

        EvalType et = new EvalType(interior);

        if (wheres != null) {
            for (WhereConstraint w : wheres.getConstraints()) {
                if (w instanceof WhereExtends) {
                    WhereExtends we = (WhereExtends) w;
                    Id name = we.getName();
                    String string_name = NodeUtil.nameString(name);
                    List<BaseType> types = we.getSupers();
                    FType ft = interior.getLeafTypeNull(string_name); // leaf
                    for (Type t : types) {
                        FType st = et.evalType(t); // t.visit(et);
                        if (ft instanceof SymbolicType) {
                            // Treat as "extends".
                            ((SymbolicType) ft).addExtend(st);
                        } else if (st instanceof SymbolicWhereType) {
                            // Record subtype ft of st.
                            SymbolicWhereType swt = (SymbolicWhereType) st;
                            swt.addSubtype(ft);
                        } else {
                            ft.mustExtend(st, w);
                            // Check that constraint holds.
                            // NI.nyi("need to verify constraint stated in where clause");
                        }
                    }
                } else if (!SizeConditions.isCondition(w)) {
                    // A size condition is decided at each instance (EvalType.checkConditions).
                    bug(w, errorMsg("Where clause ", w));
                }
            }
        }
        return et;
    }

    public void finishObjectTrait(ObjectDecl x, FTypeObject ftt) {
        List<BaseType> extends_ = NodeUtil.getTypes(NodeUtil.getExtendsClause(x));
        finishObjectTrait(extends_, null, NodeUtil.getWhereClause(x), ftt, containing, x);
    }

    public void finishObjectTrait(_RewriteObjectExpr x, FTypeObject ftt) {
        List<BaseType> extends_ = NodeUtil.getTypes(NodeUtil.getExtendsClause(x));
        // _RewriteObjectExpr has no excludes clause.
        finishObjectTrait(extends_, null, null, ftt, containing, x);
    }

    static public void finishObjectTrait(List<BaseType> extends_,
                                         List<? extends Type> excludes,
                                         Option<WhereClause> wheres,
                                         FTypeObject ftt,
                                         Environment interior,
                                         HasAt x) {
        interior = interior.extendAt(x);
        EvalType et;
        if (wheres != null && wheres.isSome()) et = processWhereClauses(wheres.unwrap(), interior);
        else et = new EvalType(interior);
        ftt.setExtendsAndExcludes(et.getFTypeListFromList(extends_), et.getFTypeListFromList(excludes), interior);
        if (x instanceof _RewriteObjectExpr && NodeUtil.getStaticParams((_RewriteObjectExpr) x).isEmpty()) {
            // An object expression without static parameters provides its functional
            // methods as a declared object does (checkFunctionalMethodMeets).
            new OverloadedFunction.FunctionalMethodMeets().check(ftt, x);
        }
    }

    /**
     * Refuses a trait, object or object expression with static parameters,
     * declared as g, one of whose instances breaks the Meet Rule for
     * Functional Methods whatever its static arguments: checks the type that
     * stands for every instance (symbolicInstance) as a declared type without
     * static parameters is checked (checkFunctionalMethodMeets).  A pair of
     * functional methods whose parameter types mention a static parameter, or
     * that a supertype mentioning one provides, is not read.
     */
    public static void checkGenericFunctionalMethodMeets(FTypeGeneric g, HasAt at) {
        FTraitOrObject t = symbolicInstance(g);
        if (t != null) new OverloadedFunction.FunctionalMethodMeets().check(t, at);
    }

    /**
     * Refuses a trait or object of the component c with an opr static parameter that c makes
     * no instance of (TypeInstances), one of whose operator methods named by an opr parameter
     * breaks the overloading rules beside c's declarations of an operator that c declares:
     * such a method "must satisfy the overloading rules with every operator declaration in
     * the same component" (Specification/basic/trait-parameters.tex, "Operator Parameters"),
     * and with no instance in c to fix the operator it is read at each one, over its type's
     * static parameters.  The method and each of c's declarations of the operator with a body
     * and of the method's fixity, less those that the method's own type declares or inherits
     * from c's types and the other opr-parameter methods, are read as a pair by the load
     * check's pair rules (OverloadedFunction.OverloadComparisonResult), as a set of the
     * operator's overloads reads its pairs.  top is c's top-level environment.  A type that
     * c instantiates is read where walk makes each instance.
     */
    public static void checkOprParameterMethodsUninstantiated(Component c, Environment top) {
        List<TraitObjectDecl> types = new ArrayList<TraitObjectDecl>();
        List<FnDecl> functions = new ArrayList<FnDecl>();
        boolean oprTypes = false;
        for (Decl d : c.getDecls()) {
            if (d instanceof TraitObjectDecl) {
                types.add((TraitObjectDecl) d);
                oprTypes |= !oprParameterTexts((TraitObjectDecl) d).isEmpty();
            } else if (d instanceof FnDecl) functions.add((FnDecl) d);
        }
        if (!oprTypes) return;
        String unit = NodeUtil.nameString(c.getName());
        Set<String> instantiated = new HashSet<String>();
        for (TypeInstances.Made i : TypeInstances.of(c)) {
            Option<APIName> api = i.name.getApiName();
            if (api.isNone() || NodeUtil.nameString(api.unwrap()).equals(unit)) instantiated.add(i.name.getText());
        }
        // the operators that c declares, each with a fixity, as c's declarations name them
        Map<String, Op> operators = new TreeMap<String, Op>();
        for (FnDecl f : functions) {
            if (NodeUtil.getName(f) instanceof Op) operators.put(operatorKey((Op) NodeUtil.getName(f)), (Op) NodeUtil.getName(f));
        }
        for (TraitObjectDecl t : types) {
            for (FnDecl m : functionalOperatorMethods(t)) {
                if (NodeUtil.getBody(m).isSome() && !oprParameterMethod(t, m)) {
                    operators.put(operatorKey((Op) NodeUtil.getName(m)), (Op) NodeUtil.getName(m));
                }
            }
        }
        for (TraitObjectDecl g : types) {
            String gname = NodeUtil.nameString(NodeUtil.getName(g));
            if (oprParameterTexts(g).isEmpty() || instantiated.contains(gname)) continue;
            FType gt = top.getRootTypeNull(gname);
            if (!(gt instanceof FTypeGeneric)) continue;
            Set<FnDecl> own = providedFrom(g, types);
            for (FnDecl m : functionalOperatorMethods(g)) {
                if (NodeUtil.getBody(m).isNone() || !oprParameterMethod(g, m)) continue;
                Overload method = new Overload(new GenericFunctionalMethod(((FTypeGeneric) gt).getWithin(), m,
                                                                           NodeUtil.selfParameterIndex(m),
                                                                           (FTypeGeneric) gt));
                Class<?> fixity = ((Op) NodeUtil.getName(m)).getFixity().getClass();
                for (Op n : operators.values()) {
                    if (n.getFixity().getClass() != fixity) continue;
                    List<Overload> others = new ArrayList<Overload>();
                    for (FnDecl f : functions) {
                        if (declares(f, n)) others.add(new Overload(closure(f, top)));
                    }
                    for (TraitObjectDecl t : types) {
                        for (FnDecl f : functionalOperatorMethods(t)) {
                            if (declares(f, n) && !own.contains(f) && !oprParameterMethod(t, f)) {
                                others.add(new Overload(functionalMethod(t, f, top)));
                            }
                        }
                    }
                    if (others.isEmpty()) continue;
                    List<Overload> all = new ArrayList<Overload>(others);
                    all.add(method);
                    for (Overload o : others) {
                        // the load check reads a pair with the longer parameter list first
                        boolean methodFirst = method.getParams().size() >= o.getParams().size();
                        new OverloadedFunction.OverloadComparisonResult().completeOverloadingCheck(methodFirst ? method : o,
                                                                                                   methodFirst ? o : method,
                                                                                                   all, top);
                    }
                }
            }
        }
    }

    /** The texts of the opr static parameters of the trait or object t. */
    private static Set<String> oprParameterTexts(TraitObjectDecl t) {
        Set<String> texts = new HashSet<String>();
        for (StaticParam sp : NodeUtil.getStaticParams(t)) {
            if (NodeUtil.isOpParam(sp)) texts.add(NodeUtil.nameString(sp.getName()));
        }
        return texts;
    }

    /** The functional operator methods that the trait or object t declares, with a body or without. */
    static List<FnDecl> functionalOperatorMethods(TraitObjectDecl t) {
        List<FnDecl> ms = new ArrayList<FnDecl>();
        for (Decl d : NodeUtil.getDecls(t)) {
            if (d instanceof FnDecl && NodeUtil.selfParameterIndex((FnDecl) d) >= 0 &&
                NodeUtil.getName((FnDecl) d) instanceof Op) {
                ms.add((FnDecl) d);
            }
        }
        return ms;
    }

    /**
     * The functional operator method m of the trait or object t is named by an opr static
     * parameter of t: walk's one reading of such a method, for t of a component or of an api.
     */
    static boolean oprParameterMethod(TraitObjectDecl t, FnDecl m) {
        return oprParameterTexts(t).contains(((Op) NodeUtil.getName(m)).getText());
    }

    private static String operatorKey(Op n) {
        return n.getText() + " " + n.getFixity().getClass().getSimpleName();
    }

    /** f, with a body, declares the operator n at n's fixity. */
    private static boolean declares(FnDecl f, Op n) {
        IdOrOpOrAnonymousName name = NodeUtil.getName(f);
        return name instanceof Op && NodeUtil.getBody(f).isSome() &&
               operatorKey((Op) name).equals(operatorKey(n));
    }

    /**
     * The methods that the trait or object g declares, and those that it inherits from the
     * traits of types that it extends, by name, transitively.
     */
    private static Set<FnDecl> providedFrom(TraitObjectDecl g, List<TraitObjectDecl> types) {
        Set<FnDecl> provided = Collections.newSetFromMap(new IdentityHashMap<FnDecl, Boolean>());
        List<TraitObjectDecl> todo = new ArrayList<TraitObjectDecl>();
        Set<TraitObjectDecl> seen = Collections.newSetFromMap(new IdentityHashMap<TraitObjectDecl, Boolean>());
        todo.add(g);
        while (!todo.isEmpty()) {
            TraitObjectDecl t = todo.remove(todo.size() - 1);
            if (!seen.add(t)) continue;
            for (Decl d : NodeUtil.getDecls(t)) {
                if (d instanceof FnDecl) provided.add((FnDecl) d);
            }
            for (TraitTypeWhere tw : NodeUtil.getExtendsClause(t)) {
                if (!(tw.getBaseType() instanceof TraitType)) continue;
                Id sup = ((TraitType) tw.getBaseType()).getName();
                if (sup.getApiName().isSome()) continue;
                for (TraitObjectDecl u : types) {
                    if (NodeUtil.nameString(NodeUtil.getName(u)).equals(sup.getText())) todo.add(u);
                }
            }
        }
        return provided;
    }

    /** The top-level function f of the environment top, as the load check reads it. */
    private static SingleFcn closure(FnDecl f, Environment top) {
        if (!NodeUtil.getStaticParams(f).isEmpty()) return new FGenericFunction(top, f);
        FunctionClosure cl = new FunctionClosure(top, f);
        cl.finishInitializing();
        return cl;
    }

    /** The functional method f of the trait or object t of the environment top, as the load check reads it. */
    private static SingleFcn functionalMethod(TraitObjectDecl t, FnDecl f, Environment top) {
        FType tt = top.getRootType(NodeUtil.nameString(NodeUtil.getName(t)));
        int spi = NodeUtil.selfParameterIndex(f);
        if (tt instanceof FTypeGeneric) {
            return new GenericFunctionalMethod(((FTypeGeneric) tt).getWithin(), f, spi, (FTypeGeneric) tt);
        }
        FunctionalMethod fm = new FunctionalMethod(((FTraitOrObjectOrGeneric) tt).getWithin(), f, spi,
                                                   (FTraitOrObjectOrGeneric) tt);
        fm.finishInitializing();
        return fm;
    }

    /**
     * The type that stands for every instance of the generic declaration g:
     * a trait or object of g's members whose static parameters are symbolic
     * types (SingleFcn.createSymbolicInstantiation), its extends clause read
     * with them.  It is bound in no environment, is no instance of g, and
     * gives its functional methods to no overloading.  Null for a declaration
     * with an opr parameter, which walk instantiates by rewriting it, and
     * where walk cannot make the type.
     */
    private static FTraitOrObject symbolicInstance(FTypeGeneric g) {
        Generic d = g.getDef();
        TraitTypeHeader h;
        if (d instanceof TraitObjectDecl) h = ((TraitObjectDecl) d).getHeader();
        else if (d instanceof _RewriteObjectExpr) h = ((_RewriteObjectExpr) d).getHeader();
        else return null;
        for (StaticParam sp : h.getStaticParams()) {
            if (NodeUtil.isOpParam(sp)) return null;
        }
        try {
            Environment ge = g.getWithin().extendAt(d);
            SingleFcn.createSymbolicInstantiation(h.getStaticParams(), h.getWhereClause(), ge);
            List<FType> extends_ = new EvalType(ge).getFTypeListFromList(NodeUtil.getTypes(h.getExtendsClause()));
            FTraitOrObject t = d instanceof TraitDecl ?
                               new FTypeTrait(g.getName(), ge, d, h.getDecls(), (AbstractNode) d) :
                               new FTypeObject(g.getName(), ge, d, h.getParams(), h.getDecls(), (AbstractNode) d);
            t.setExtendsAndExcludes(extends_, null);
            return t;
        }
        catch (FortressException ex) {
            return null;
        }
    }

    @Override
    public Boolean forTypeAlias(TypeAlias x) {
        // Id name;
        // List<Id> params;
        // Type type;
        // TODO Auto-generated method stub
        return Boolean.valueOf(false);
    }

    @Override
    public Boolean forDimUnitDecl(DimUnitDecl x) {
        // TODO Auto-generated method stub
        return Boolean.valueOf(false);
    }

    @Override
    public Boolean forDimArg(DimArg x) {
        // TODO Auto-generated method stub
        return Boolean.valueOf(false);
    }

    @Override
    public Boolean forImportApi(ImportApi x) {
        // TODO Auto-generated method stub
        return Boolean.valueOf(false);
    }

    @Override
    public Boolean forImportNames(ImportNames x) {
        // TODO Auto-generated method stub
        return Boolean.valueOf(false);
    }

    @Override
    public Boolean forImportStar(ImportStar x) {
        // TODO Auto-generated method stub
        return Boolean.valueOf(false);
    }

    public Environment getBindingEnv() {
        return bindInto;
    }

    @Override
    public Boolean forGrammarDecl(GrammarDecl that) {
        return Boolean.valueOf(false); // Do nothing
    }

    public void setPass(int pass) {
        this.pass = pass;
    }

    public int getPass() {
        return pass;
    }

    /**
     * Refuses a program whose types break a comprises clause of its main
     * component.  A trait or object of the program that explicitly extends a
     * trait with a comprises clause declared in main must be a subtype of a
     * type the clause lists, or a trait with a comprises clause of its own each
     * of whose listed types meets this requirement, or a trait with static
     * parameters that at least one trait or object of the program extends,
     * each of them a subtype of a listed type.  Types are read from the
     * declarations as written, each name resolved in its declaration's
     * environment and each static parameter replaced by the static argument
     * given it.  Then refuses a program one of whose traits or objects
     * breaks the Meet Rule for Functional Methods
     * (OverloadedFunction.FunctionalMethodMeets), one with static parameters
     * for every instance (checkGenericFunctionalMethodMeets).
     */
    /**
     * Refuses a program that writes a numeral type, NaturalNumeral or
     * RadixPointNumeral, as a type that a trait, an object or an object
     * expression extends, as a type that a trait's comprises clause lists, as
     * a static argument, or in a return type, a variable's or a field's type,
     * an object's value parameters among the fields: a numeral type is written
     * only as a parameter's type (literals.tex, "Literals").  The libraries'
     * own components declare the numeral types and are not read.
     */
    public static void checkNumeralTypesWritten(List<? extends CUWrapper> units) {
        for (CUWrapper u : units) {
            CompilationUnit cu = u.getCompilationUnit();
            if (WellKnownNames.exportsDefaultLibrary(NodeUtil.nameString(cu.getName()))) continue;
            cu.accept(new NodeDepthFirstVisitor_void() {
                @Override
                public void forTraitTypeWhere(TraitTypeWhere that) {
                    refuseNumeralType(that.getBaseType());
                    super.forTraitTypeWhere(that);
                }

                @Override
                public void forTypeArg(TypeArg that) {
                    refuseNumeralType(that.getTypeArg());
                    super.forTypeArg(that);
                }

                @Override
                public void forStaticParam(StaticParam that) {
                    for (BaseType t : that.getExtendsClause()) refuseNumeralTypesIn(t);
                    super.forStaticParam(that);
                }

                @Override
                public void forTypecaseClause(TypecaseClause that) {
                    refuseNumeralTypesIn((Node) that.getMatchType());
                    super.forTypecaseClause(that);
                }

                @Override
                public void forTraitDecl(TraitDecl that) {
                    if (that.getComprisesClause().isSome()) {
                        for (NamedType t : that.getComprisesClause().unwrap()) refuseNumeralType(t);
                    }
                    super.forTraitDecl(that);
                }

                @Override
                public void forFnHeader(FnHeader that) {
                    if (that.getReturnType().isSome()) refuseNumeralTypesIn(that.getReturnType().unwrap());
                    super.forFnHeader(that);
                }

                @Override
                public void forLValue(LValue that) {
                    if (that.getIdType().isSome()) refuseNumeralTypesIn(that.getIdType().unwrap());
                    super.forLValue(that);
                }

                @Override
                public void forObjectDecl(ObjectDecl that) {
                    if (that.getHeader().getParams().isSome()) {
                        for (Param p : that.getHeader().getParams().unwrap()) {
                            if (p.getIdType().isSome()) refuseNumeralTypesIn(p.getIdType().unwrap());
                            if (p.getVarargsType().isSome()) refuseNumeralTypesIn(p.getVarargsType().unwrap());
                        }
                    }
                    super.forObjectDecl(that);
                }
            });
        }
    }

    /** Refuses each numeral type written in the type, or the pattern, n. */
    private static void refuseNumeralTypesIn(Node n) {
        n.accept(new NodeDepthFirstVisitor_void() {
            @Override
            public void forTraitType(TraitType that) {
                refuseNumeralType(that);
                super.forTraitType(that);
            }
        });
    }

    private static void refuseNumeralType(Type t) {
        if (!(t instanceof TraitType)) return;
        Id name = ((TraitType) t).getName();
        String text = name.getText();
        if (!text.equals("NaturalNumeral") && !text.equals("RadixPointNumeral")) return;
        if (name.getApiName().isSome() && !WellKnownNames.exportsDefaultLibrary(name.getApiName().unwrap().getText())) return;
        error(t, errorMsg(text, " cannot be written in a program except as a parameter's type."));
    }

    public static void checkComprisesClauses(List<? extends CUWrapper> units, CUWrapper main) {
        int m = units.indexOf(main);
        if (m < 0) return;
        ComprisesCheck check = new ComprisesCheck(units);
        check.check(m);
        check.checkFunctionalMethodMeets();
    }

    private static final class ComprisesCheck {

        /** A trait or object declaration of the program, in unit unit. */
        private static final class Declared {
            final TraitObjectDecl decl;
            final FType type;
            final Environment env;
            final int unit;
            final List<String> params = new ArrayList<String>();
            /** Its nat, int and type where-clause variables, each of which a type it lists may hold at any size or type. */
            final List<String> wheres = new ArrayList<String>();

            Declared(TraitObjectDecl decl, FType type, Environment env, int unit) {
                this.decl = decl;
                this.type = type;
                this.env = env;
                this.unit = unit;
                for (StaticParam sp : NodeUtil.getStaticParams(decl)) params.add(NodeUtil.getName(sp));
                Option<WhereClause> w = NodeUtil.getWhereClause(decl);
                if (w.isSome()) {
                    for (WhereBinding b : w.unwrap().getBindings()) {
                        if (b.getKind() instanceof KindNat || b.getKind() instanceof KindInt ||
                            b.getKind() instanceof KindType)
                            wheres.add(NodeUtil.nameString(b.getName()));
                    }
                }
            }

            String name() {
                return NodeUtil.getName(decl).getText();
            }
        }

        /**
         * A type or static argument as a declaration writes it: a declared
         * type with its static arguments, a static parameter of the
         * declaration being read (by position), or other text with its parts.
         */
        private static final class Term {
            final FType head;
            final int param;
            final String text;
            final List<Term> args;

            Term(FType head, int param, String text, List<Term> args) {
                this.head = head;
                this.param = param;
                this.text = text;
                this.args = args;
            }

            /** This term with each static parameter replaced by actuals' term at its position. */
            Term with(List<Term> actuals) {
                if (param >= 0) return actuals.get(param);
                if (args.isEmpty()) return this;
                List<Term> as = new ArrayList<Term>(args.size());
                for (Term a : args) as.add(a.with(actuals));
                return new Term(head, -1, text, as);
            }

            @Override
            public boolean equals(Object o) {
                if (!(o instanceof Term)) return false;
                Term t = (Term) o;
                return head == t.head && param == t.param && (text == null ? t.text == null : text.equals(t.text)) &&
                       args.equals(t.args);
            }

            @Override
            public int hashCode() {
                return System.identityHashCode(head) + 31 * param + (text == null ? 0 : text.hashCode()) +
                       args.hashCode();
            }
        }

        /** A declaration's extends entry, over that declaration's static parameters. */
        private static final class Extension {
            final Declared by;
            final Term entry;

            Extension(Declared by, Term entry) {
                this.by = by;
                this.entry = entry;
            }
        }

        private final List<Declared> declarations = new ArrayList<Declared>();
        private final Map<FType, Declared> declared = new IdentityHashMap<FType, Declared>();
        private final Map<Declared, List<Term>> supertypes = new IdentityHashMap<Declared, List<Term>>();
        private final Map<FType, List<Extension>> extenders = new IdentityHashMap<FType, List<Extension>>();

        ComprisesCheck(List<? extends CUWrapper> units) {
            int unit = 0;
            for (CUWrapper cw : units) {
                CompilationUnit cu = cw.getCompilationUnit();
                Environment env = cw.getEnvironment();
                if (cu instanceof Component) {
                    for (Decl d : ((Component) cu).getDecls()) {
                        if (!(d instanceof TraitDecl || d instanceof ObjectDecl)) continue;
                        TraitObjectDecl tod = (TraitObjectDecl) d;
                        FType t = env.getRootTypeNull(NodeUtil.getName(tod).getText());
                        if (t == null || declared.containsKey(t)) continue;
                        Declared x = new Declared(tod, t, env, unit);
                        declarations.add(x);
                        declared.put(t, x);
                    }
                }
                unit++;
            }
            for (Declared x : declarations) {
                for (Term e : supertypesOf(x)) {
                    if (e.head == null) continue;
                    List<Extension> l = extenders.get(e.head);
                    if (l == null) {
                        l = new ArrayList<Extension>();
                        extenders.put(e.head, l);
                    }
                    l.add(new Extension(x, e));
                }
            }
        }

        /** Checks every explicit extension of a trait with a comprises clause declared in unit main. */
        void check(int main) {
            for (Declared x : declarations) {
                for (Term e : supertypesOf(x)) {
                    Declared h = e.head == null ? null : declared.get(e.head);
                    if (h == null || h.unit != main) continue;
                    List<Term> listed = listedBy(h, e.args);
                    if (listed == null) continue;
                    String why = ineligible(x, listed);
                    if (why != null) error(x.decl, errorMsg("Invalid comprises clause: ",
                                                            h.name(),
                                                            " has a comprises clause but its immediate subtype ",
                                                            x.name(),
                                                            " is not eligible to extend it",
                                                            why));
                }
            }
        }

        /**
         * Checks the Meet Rule for Functional Methods for every trait or object,
         * one with static parameters through the type that stands for its
         * instances (symbolicInstance); an object expression is checked where
         * its type is made (finishObjectTrait, and ComponentWrapper.registerObjectExprs
         * for one with static parameters).
         */
        void checkFunctionalMethodMeets() {
            OverloadedFunction.FunctionalMethodMeets meets = new OverloadedFunction.FunctionalMethodMeets();
            for (Declared x : declarations) {
                if (x.type instanceof FTraitOrObject && !(x.type instanceof GenericTypeInstance) && x.params.isEmpty()) {
                    meets.check((FTraitOrObject) x.type, x.decl);
                } else if (x.type instanceof FTypeGeneric && !x.params.isEmpty()) {
                    FTraitOrObject t = symbolicInstance((FTypeGeneric) x.type);
                    if (t != null) meets.check(t, x.decl);
                }
            }
        }

        /**
         * Null when x may extend a trait whose clause lists listed (over x's
         * static parameters); otherwise the reason it may not, to follow the
         * message, or the empty string.
         */
        private String ineligible(Declared x, List<Term> listed) {
            Term self = self(x);
            if (below(self, listed)) return null;
            if (closedAndCovered(self, listed, new ArrayList<Declared>())) return null;
            if (!x.params.isEmpty() && x.decl instanceof TraitDecl) {
                List<Extension> exts = extenders.get(x.type);
                if (exts == null) return "; no trait or object extends it";
                for (Extension ext : exts) {
                    if (ext.entry.args.size() != x.params.size()) continue;
                    List<Term> forExt = new ArrayList<Term>(listed.size());
                    for (Term l : listed) forExt.add(l.with(ext.entry.args));
                    if (!below(self(ext.by), forExt)) return errorMsg("; ",
                                                                      ext.by.name(),
                                                                      " extends it and is a subtype of none of the types the clause lists");
                }
                return null;
            }
            return "";
        }

        /**
         * t is a trait with a comprises clause of its own, each of whose
         * listed types is a subtype of one of listed or is such a trait.
         */
        private boolean closedAndCovered(Term t, List<Term> listed, List<Declared> seen) {
            Declared d = t.head == null ? null : declared.get(t.head);
            if (d == null || seen.contains(d)) return false;
            List<Term> own = listedBy(d, t.args);
            if (own == null) return false;
            seen.add(d);
            for (Term l : own) {
                if (!below(l, listed) && !closedAndCovered(l, listed, seen)) return false;
            }
            seen.remove(d);
            return true;
        }

        /** The types h's comprises clause lists, its static parameters given actuals; null if it has none. */
        private List<Term> listedBy(Declared h, List<Term> actuals) {
            if (!(h.decl instanceof TraitDecl) || actuals.size() != h.params.size()) return null;
            TraitDecl td = (TraitDecl) h.decl;
            Option<List<NamedType>> comprs = td.getComprisesClause();
            if (comprs.isNone() || comprs.unwrap().isEmpty() || td.isComprisesEllipses()) return null;
            List<Term> res = new ArrayList<Term>();
            for (NamedType n : comprs.unwrap()) res.add(termOf(n, h).with(actuals));
            return res;
        }

        private boolean below(Term t, List<Term> listed) {
            for (Term l : listed) {
                if (subtype(t, l, 0)) return true;
            }
            return false;
        }

        /**
         * a is b, a where-clause variable of b standing for any term, the
         * same one at each of its places.
         */
        private static boolean matches(Term a, Term b, Map<String, Term> bound) {
            if (b.head == null && b.param < 0 && b.text != null && b.text.startsWith(WHERE_VARIABLE)) {
                Term was = bound.get(b.text);
                if (was == null) {
                    bound.put(b.text, a);
                    return true;
                }
                return was.equals(a);
            }
            if (a.head != b.head || a.param != b.param || !(a.text == null ? b.text == null : a.text.equals(b.text)) ||
                a.args.size() != b.args.size()) return false;
            for (int i = 0; i < a.args.size(); i++) {
                if (!matches(a.args.get(i), b.args.get(i), bound)) return false;
            }
            return true;
        }

        private static final String WHERE_VARIABLE = "where ";

        /** a is b, or extends b through the declarations' extends clauses. */
        private boolean subtype(Term a, Term b, int depth) {
            if (matches(a, b, new java.util.HashMap<String, Term>())) return true;
            if (depth > 64 || a.head == null) return false;
            Declared d = declared.get(a.head);
            if (d == null || a.args.size() != d.params.size()) return false;
            for (Term s : supertypesOf(d)) {
                if (subtype(s.with(a.args), b, depth + 1)) return true;
            }
            return false;
        }

        private Term self(Declared x) {
            List<Term> as = new ArrayList<Term>(x.params.size());
            for (int i = 0; i < x.params.size(); i++) as.add(new Term(null, i, null, Collections.<Term>emptyList()));
            return new Term(x.type, -1, null, as);
        }

        private List<Term> supertypesOf(Declared x) {
            List<Term> res = supertypes.get(x);
            if (res == null) {
                res = new ArrayList<Term>();
                for (BaseType b : NodeUtil.getTypes(NodeUtil.getExtendsClause(x.decl))) res.add(termOf(b, x));
                supertypes.put(x, res);
            }
            return res;
        }

        /** n as declaration x writes it, x's static parameters by position. */
        private Term termOf(Node n, Declared x) {
            List<Term> none = Collections.<Term>emptyList();
            if (n instanceof TypeArg) return termOf(((TypeArg) n).getTypeArg(), x);
            if (n instanceof IntArg) {
                IntExpr ie = ((IntArg) n).getIntVal();
                if (ie instanceof IntRef) return named(((IntRef) ie).getName(), x);
                if (ie instanceof IntBase) return new Term(null, -1, "nat " + ((IntBase) ie).getIntVal().getIntVal(), none);
            }
            if (n instanceof BoolArg) {
                BoolExpr be = ((BoolArg) n).getBoolArg();
                if (be instanceof BoolRef) return named(((BoolRef) be).getName(), x);
                if (be instanceof BoolBase) return new Term(null, -1, "bool " + ((BoolBase) be).isBoolVal(), none);
            }
            if (n instanceof VarType) {
                VarType v = (VarType) n;
                // A where-clause variable before the environment: a trait without
                // static parameters binds its where-clause variables in its
                // component's environment (processWhereClauses).
                if (x.params.contains(NodeUtil.nameString(v.getName())) ||
                    x.wheres.contains(NodeUtil.nameString(v.getName()))) return named(v.getName(), x);
                FType h;
                try {
                    h = x.env.getTypeNull(v);
                }
                catch (RuntimeException ex) {
                    h = null;
                }
                if (h != null) return new Term(h, -1, null, none);
                return named(v.getName(), x);
            }
            if (n instanceof AnyType) return new Term(FTypeTop.ONLY, -1, null, none);
            if (n instanceof TraitType) {
                TraitType tt = (TraitType) n;
                FType h;
                try {
                    h = x.env.getType(tt);
                }
                catch (RuntimeException ex) {
                    h = null;
                }
                if (h != null) {
                    List<Term> as = new ArrayList<Term>(tt.getArgs().size());
                    for (StaticArg a : tt.getArgs()) as.add(termOf(a, x));
                    return new Term(h, -1, null, as);
                }
            }
            if (n instanceof TupleType && ((TupleType) n).getVarargs().isNone() &&
                ((TupleType) n).getKeywords().isEmpty()) {
                List<Term> as = new ArrayList<Term>();
                for (Type t : ((TupleType) n).getElements()) as.add(termOf(t, x));
                return new Term(null, -1, "( )", as);
            }
            if (n instanceof ArrowType) {
                List<Term> as = new ArrayList<Term>(2);
                as.add(termOf(((ArrowType) n).getDomain(), x));
                as.add(termOf(((ArrowType) n).getRange(), x));
                return new Term(null, -1, "->", as);
            }
            return new Term(null, -1, "@" + System.identityHashCode(n), none);
        }

        private Term named(Id name, Declared x) {
            String s = NodeUtil.nameString(name);
            int i = x.params.indexOf(s);
            if (i >= 0) return new Term(null, i, null, Collections.<Term>emptyList());
            if (x.wheres.contains(s)) return new Term(null, -1, WHERE_VARIABLE + s, Collections.<Term>emptyList());
            return new Term(null, -1, "var " + s, Collections.<Term>emptyList());
        }
    }

}
