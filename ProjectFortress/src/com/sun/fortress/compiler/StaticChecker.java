/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler;

import static com.sun.fortress.exceptions.InterpreterBug.bug;

import java.io.IOException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;
import java.util.function.Consumer;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.index.CompilationUnitIndex;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.compiler.typechecker.TypeCheckerResult;
import com.sun.fortress.compiler.typechecker.TypeNormalizer;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.Api;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.CompilationUnit;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes.Decl;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.Nodes;
import com.sun.fortress.repository.FortressRepository;
import com.sun.fortress.scala_src.linker.ApiLinker;
import com.sun.fortress.scala_src.linker.CompoundApiChecker;
import com.sun.fortress.scala_src.typechecker.ApiTypeExtractor;
import com.sun.fortress.scala_src.typechecker.CoercionTest;
import com.sun.fortress.scala_src.typechecker.ExportChecker;
import com.sun.fortress.scala_src.typechecker.FollowUps;
import com.sun.fortress.scala_src.typechecker.IndexBuilder;
import com.sun.fortress.scala_src.typechecker.TraitTable;
import com.sun.fortress.scala_src.typechecker.Thunker;
import com.sun.fortress.scala_src.typechecker.CyclicReferenceChecker;
import com.sun.fortress.scala_src.typechecker.TypeHierarchyChecker;
import com.sun.fortress.scala_src.typechecker.TypeWellFormedChecker;
import com.sun.fortress.scala_src.typechecker.OverloadingChecker;
import com.sun.fortress.scala_src.typechecker.STypeChecker;
import com.sun.fortress.scala_src.typechecker.TryChecker;
import com.sun.fortress.scala_src.typechecker.STypeCheckerFactory;
import com.sun.fortress.scala_src.typechecker.staticenv.STypeEnv;
import com.sun.fortress.scala_src.typechecker.VarianceChecker;
import com.sun.fortress.scala_src.types.TypeAnalyzer;
import com.sun.fortress.scala_src.useful.ErrorLog;
import com.sun.fortress.scala_src.useful.Lists;
import com.sun.fortress.scala_src.useful.STypesUtil;
import com.sun.fortress.useful.Debug;
import com.sun.fortress.useful.Useful;
import edu.rice.cs.plt.iter.IterUtil;
import edu.rice.cs.plt.tuple.Option;
import edu.rice.cs.plt.tuple.Pair;

/**
 * Verifies all static properties of a valid Fortress program that require
 * interpreting types.  Assumes all names referring to APIs are fully-qualified,
 * and that the other transformations handled by the {@link Disambiguator} have
 * been performed.  In addition to checking the program, performs the following
 * transformations:
 * <ul>
 * <li>All unknown placeholder types are provided explicit (inferred) values.</li>
 * <li>Explicit coercions are added where needed. (Not yet!) </li>
 * <li>Juxtapositions are given a binary structure.</li>
 * <li>FieldRefs that refer to methods and that are followed by an argument expression
 *     become MethodInvocations.</li>
 * </li>
 */
public class StaticChecker {

    public static class ApiResult extends StaticPhaseResult {
        private final Map<APIName, ApiIndex> _apis;
        private final List<APIName> _failedApis;

        public ApiResult(Map<APIName, ApiIndex> apis,
                         List<APIName> failedApis,
                         Iterable<? extends StaticError> errors) {
            super(errors);
            _apis = apis;
            _failedApis = failedApis;
        }
        public Map<APIName, ApiIndex> apis() { return _apis; }
        public List<APIName> failed() { return _failedApis; }
    }

    public static class ComponentResult extends StaticPhaseResult {
        private final Map<APIName, ComponentIndex> _components;
        private final List<APIName> _failedComponents;
        private final Map<APIName, STypeChecker> _typeCheckers;
        
        public ComponentResult(Map<APIName, ComponentIndex> components,
                               List<APIName> failedComponents,
                               Iterable<? extends StaticError> errors, Map<APIName, STypeChecker> typeCheckers) {
            super(errors);
            _components = components;
            _failedComponents = failedComponents;
            _typeCheckers = typeCheckers;
        }
        public Map<APIName, ComponentIndex> components() { return _components; }
        public List<APIName> failed() { return _failedComponents; }
        public Map<APIName,STypeChecker> typeCheckers() { return _typeCheckers; }
    }

    /**
     * What is told of a check as it goes: all that each stage finds, also the errors that the programmer is not shown
     * (FollowUps), and what the check dies on. The program that counts the errors of a library by stage listens so:
     * explorations/coordinator/tools/check-stages/CheckStages.java.
     */
    public interface Listener {
        /** The stage came to its end, and found these errors. */
        void found(CompilationUnit unit, String stage, List<StaticError> errors);
        /** The stage died, on one declaration alone if one is given. */
        void died(CompilationUnit unit, String stage, Option<Decl> on, Throwable t);
        /** The unit's check ended, and the programmer is shown these errors. */
        void checked(CompilationUnit unit, List<StaticError> shown);
    }

    private static Listener listener = null;

    /** The listener to the checks from now on, or null for none. */
    public static void setListener(Listener l) { listener = l; }

    /**
     * Check the given apis. To support circular references, the apis should appear
     * in the given environment.
     */
    public static ApiResult checkApis(Map<APIName, ApiIndex> apis,
                                      GlobalEnvironment env) {
        HashSet<Api> checkedApis = new HashSet<Api>();
        List<APIName> failedApis = new ArrayList<APIName>();
        Iterable<? extends StaticError> errors = new HashSet<StaticError>();
        Throwable death = null;

        for (Map.Entry<APIName, ApiIndex> api : apis.entrySet()) {
            TypeCheckerResult checked = checkCompilationUnit(api.getValue(), env, true);
            checkedApis.add((Api)checked.ast());
            if (!checked.isSuccessful()) failedApis.add(api.getKey());
            if (death == null) death = checked.death();
            errors = IterUtil.compose(checked.errors(), errors);
        }
        if (IterUtil.isEmpty(errors)) rethrow(death);
        return new ApiResult
            (IndexBuilder.buildApis(checkedApis,
                                    env,
                                    System.currentTimeMillis()).apis(),
             failedApis,
             errors);
    }

    /** Statically check the given components. */
    public static ComponentResult
        checkComponents(Map<APIName, ComponentIndex> components,
                        GlobalEnvironment env) {
        HashSet<Component> checkedComponents = new HashSet<Component>();
        List<APIName> failedComponents = new ArrayList<APIName>();
        Iterable<? extends StaticError> errors = new HashSet<StaticError>();
        Map<APIName,STypeChecker> typeCheckers = new HashMap<APIName,STypeChecker>();
        Throwable death = null;
        
        for (Map.Entry<APIName, ComponentIndex> component : components.entrySet()) {
            com.sun.fortress.scala_src.typechecker.staticenv.KindEnv.startOpened();
            TypeCheckerResult checked = checkCompilationUnit(component.getValue(),
                                                             env, false);
            checkedComponents.add((Component)checked.ast());
            typeCheckers.put(component.getKey(), checked.typeChecker());
            if (!checked.isSuccessful()) failedComponents.add(component.getKey());
            if (death == null) death = checked.death();
            errors = IterUtil.compose(checked.errors(), errors);
        }
        if (IterUtil.isEmpty(errors)) rethrow(death);
        return new ComponentResult
            (IndexBuilder.buildComponents(checkedComponents,
                                          System.currentTimeMillis()).components(),
             failedComponents,
             errors,typeCheckers);
    }

    /* Where the check found an error too, that can be what it died of, so that the error alone is reported. */
    private static void rethrow(Throwable death) {
        if (death instanceof Error) throw (Error) death;
        if (death != null) throw (RuntimeException) death;
    }

    public static TypeCheckerResult checkCompilationUnit(CompilationUnitIndex index,
                                                         GlobalEnvironment env,
                                                         boolean isApi) {
        if (Shell.getTypeChecking() == true) return new Check(index, env, isApi).run();
        return new TypeCheckerResult(index.ast(), IterUtil.<StaticError>empty());
    }

    /**
     * A stage of a unit's check. It runs once those that it needs have come to their end: the ones named in over whatever
     * they found, the ones named in clean without an error.
     */
    private static final class Stage {
        private final String name;
        private final boolean ofApis;
        private final boolean ofComponents;
        private final List<String> clean;
        private final List<String> over;
        private final Consumer<Check> step;

        private Stage(String name, String units, List<String> clean, List<String> over, Consumer<Check> step) {
            this.name = name;
            this.ofApis = !units.equals("component");
            this.ofComponents = !units.equals("api");
            this.clean = clean;
            this.over = over;
            this.step = step;
        }
    }

    private static List<String> each(String... stages) {
        return Arrays.asList(stages);
    }

    /* The stages in their order. All from normalize on climb the type hierarchy, which must have no cycle. The last three
     * compare declarations, at the types that the type check found for them. */
    private static final List<Stage> STAGES = Arrays.asList(
        new Stage("linking",     "api",       each(),            each(),                       Check::link),
        new Stage("hierarchy",   "both",      each("linking"),   each(),                       Check::hierarchy),
        new Stage("apiextract",  "component", each("hierarchy"), each(),                       Check::typesOfApis),
        new Stage("normalize",   "both",      each("hierarchy"), each("apiextract"),           Check::normalize),
        new Stage("acyclic",     "both",      each(),            each("normalize"),            Check::acyclicHierarchy),
        new Stage("wellformed1", "both",      each(),            each("normalize"),            Check::wellFormed),
        new Stage("thunker",     "component", each(),            each("normalize"),            Check::thunks),
        new Stage("typecheck",   "component", each(),            each("thunker"),              Check::types),
        new Stage("leftover",    "both",      each("acyclic", "wellformed1", "typecheck"), each("normalize"), Check::noneOpen),
        new Stage("wellformed2", "both",      each(),            each("normalize", "typecheck"), Check::wellFormed),
        new Stage("overloading", "both",      each(),            each("acyclic", "typecheck"), Check::overloadings),
        new Stage("export",      "component", each(),            each("acyclic", "typecheck"), Check::exports),
        new Stage("variance",    "component", each(),            each("normalize", "typecheck"), Check::variances));

    private static final List<String> COMPARING = each("overloading", "export", "variance");

    /** The check of one unit. */
    private static final class Check {
        private final CompilationUnit unit;
        private final GlobalEnvironment env;
        private final boolean isApi;

        /* The unit as the stages so far left it, and its index. */
        private CompilationUnit ast;
        private CompilationUnitIndex index;

        private TypeHierarchyChecker typeHierarchyChecker;
        private TraitTable traitTable;
        private TypeAnalyzer typeAnalyzer;
        private STypeEnv typeEnv;
        private ErrorLog log;
        private CyclicReferenceChecker cycleChecker;
        private STypeChecker typeChecker;

        /* The unit before its type check, and its declarations for which that found no type. */
        private CompilationUnit written;
        private List<Decl> open = Collections.emptyList();

        /* What each stage that is over found, and what the first one that died threw. */
        private final Map<String, List<StaticError>> found = new HashMap<String, List<StaticError>>();
        private Throwable death = null;

        /* The errors of the stage that runs. */
        private List<StaticError> errors;

        private Check(CompilationUnitIndex index, GlobalEnvironment env, boolean isApi) {
            this.unit = index.ast();
            this.ast = unit;
            this.written = unit;
            this.index = index;
            this.env = env;
            this.isApi = isApi;
        }

        private TypeCheckerResult run() {
            List<StaticError> checked = new ArrayList<StaticError>();
            List<StaticError> typed = new ArrayList<StaticError>();
            List<StaticError> compared = new ArrayList<StaticError>();
            for (Stage stage : STAGES) {
                errors = new ArrayList<StaticError>();
                if (!(isApi ? stage.ofApis : stage.ofComponents)) found.put(stage.name, errors);
                else if (canRun(stage) && runs(stage))
                    (COMPARING.contains(stage.name) ? compared : stage.name.equals("typecheck") ? typed : checked).addAll(errors);
            }
            List<StaticError> shown = FollowUps.without(written, env, checked, typed, compared, open);
            if (listener != null) listener.checked(unit, shown);
            return new TypeCheckerResult(ast, shown, typeChecker, death);
        }

        private boolean canRun(Stage stage) {
            for (String s : stage.clean) if (!found.containsKey(s) || !found.get(s).isEmpty()) return false;
            return found.keySet().containsAll(stage.over);
        }

        private boolean runs(Stage stage) {
            try {
                stage.step.accept(this);
            } catch (RuntimeException | Error e) {
                died(stage.name, Option.<Decl>none(), e);
                return false;
            }
            found.put(stage.name, errors);
            if (listener != null) listener.found(unit, stage.name, errors);
            return true;
        }

        private void died(String stage, Option<Decl> on, Throwable e) {
            if (!Useful.canGoOnAfter(e)) throw (Error) e;
            if (death == null) death = e;
            if (listener != null) listener.died(unit, stage, on, e);
        }

        /* A compound API is linked into a single API. The AST associated with an ApiIndex is always an Api. */
        private void link() {
            Api api_ast = (Api)ast;
            errors.addAll(new CompoundApiChecker(env.apis(), env).check(api_ast));
            if (!errors.isEmpty()) return;
            ast = new ApiLinker(env.apis(), env).link(api_ast);
            index = buildIndex(api_ast);
        }

        /* Check type hierarchy to ensure acyclicity. */
        private void hierarchy() {
            typeHierarchyChecker = new TypeHierarchyChecker(index, env, isApi);
            errors.addAll(typeHierarchyChecker.checkHierarchy());
        }

        private void typesOfApis() {
            ApiTypeExtractor typeExtractor = new ApiTypeExtractor((ComponentIndex)index, env);
            ast = (Component)typeExtractor.check();
            errors.addAll(typeExtractor.getErrors());
        }

        // Pass 'false' argument to TypeNormalizer constructor to indicate that 
        // additional bounds should not be added to naked type parameters that also 
        // appear naked in the comprises clause. (That conversion is now done in
        // PreDisambiguationDesugarPhase, in order to correct a bug in checking
        // that static arguments satisfy the corresponding parameters' bounds.
        // EricAllen 4/27/2011
        private void normalize() {
            ast = (CompilationUnit)ast.accept(new TypeNormalizer());
            index = buildIndex(ast);
            traitTable = new TraitTable(index, env);
            typeAnalyzer = com.sun.fortress.scala_src.types.TypeAnalyzer$.MODULE$.make(traitTable);
        }

        private void acyclicHierarchy() {
            if (Shell.testCoercion())
                errors.addAll(new CoercionTest(typeAnalyzer).run());
            errors.addAll(typeHierarchyChecker.checkAcyclicHierarchy(typeAnalyzer));
        }

        private void wellFormed() {
            errors.addAll(new TypeWellFormedChecker(index, env, typeAnalyzer).check());
        }

        /* Create thunks for when the user elides function return types. */
        private void thunks() {
            if (!Shell.getScala()) throw new Error("The Java version of the type checker is gone now.");
            ComponentIndex componentIndex = (ComponentIndex)index;
            typeEnv = com.sun.fortress.scala_src.typechecker.staticenv.STypeEnv$.MODULE$.make(componentIndex);
            log = new ErrorLog();
            cycleChecker = new CyclicReferenceChecker(log);
            STypeChecker thunkChecker =
                STypeCheckerFactory.make(componentIndex, traitTable, typeEnv, typeAnalyzer, cycleChecker);
            new Thunker(thunkChecker, cycleChecker).walk(ast);
            //make sure to do toplevel functions after walking so functional methods and operators will already have thunks
            TryChecker tryChecker = STypeCheckerFactory.makeTryChecker(componentIndex, traitTable, typeEnv, typeAnalyzer, cycleChecker);
            com.sun.fortress.scala_src.typechecker.Thunker$.MODULE$.primeFunctionals(componentIndex.parametricOperators(), tryChecker, cycleChecker);
            com.sun.fortress.scala_src.typechecker.Thunker$.MODULE$.primeFunctionals(componentIndex.functions().secondSet(), tryChecker, cycleChecker);
        }

        private void types() {
            written = ast;
            typeChecker = STypeCheckerFactory.make((ComponentIndex)index, traitTable, typeEnv, log, typeAnalyzer, cycleChecker);
            ast = (Component)typeChecker.typeCheck(ast);
            errors.addAll(Lists.toJavaList(typeChecker.getErrors()));
            for (scala.Tuple2<Decl, Throwable> d : Lists.toJavaList(typeChecker.died().reverse()))
                died("typecheck", Option.some(d._1()), d._2());
            if (!errors.isEmpty() || death != null) {
                scala.Tuple2<Component, List<Decl>> closed = FollowUps.closed((Component)ast);
                ast = closed._1();
                open = closed._2();
            }
            index = buildIndex(ast);
            ast = (CompilationUnit)ast.accept(new TypeNormalizer());
        }

        /* There should be no Inference vars left at this point. */
        private void noneOpen() {
            if (STypesUtil.assertAfterTypeChecking(ast))
                bug("Result of typechecking still contains intermediate nodes.\n" + ast);
        }

        /* Check overloadings in this compilation unit. */
        private void overloadings() {
            errors.addAll(new OverloadingChecker(index, env).checkOverloading());
        }

        /* Check the set of exported APIs in this component. */
        private void exports() {
            errors.addAll(ExportChecker.checkExports((ComponentIndex)index, env));
        }

        // Hack: don't run the variance checker if running the interpreter
        private void variances() {
            if (Shell.getCompiledExprDesugaring())
                errors.addAll(VarianceChecker.run((Component)ast));
        }

        private CompilationUnitIndex buildIndex(CompilationUnit ast) {
            return IndexBuilder.buildCompilationUnitIndex(ast, System.currentTimeMillis(), isApi);
        }
    }
}
