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
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;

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
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.Nodes;
import com.sun.fortress.repository.FortressRepository;
import com.sun.fortress.scala_src.linker.ApiLinker;
import com.sun.fortress.scala_src.linker.CompoundApiChecker;
import com.sun.fortress.scala_src.typechecker.ApiTypeExtractor;
import com.sun.fortress.scala_src.typechecker.CoercionTest;
import com.sun.fortress.scala_src.typechecker.ExportChecker;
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

    /* checker-library-growth: with -Dclg.dump=DIR, the checked tree of each unit, types, overloadings and
       coercions among it, written to DIR, so that two checkers' answers can be compared in full. */
    static void dump(CompilationUnit ast, boolean isApi) {
        String dir = System.getProperty("clg.dump");
        String name = dir + "/" + ast.getName() + (isApi ? ".api.gz" : ".component.gz");
        if (dir != null) try (java.io.OutputStream out = new java.util.zip.GZIPOutputStream(new java.io.FileOutputStream(name), 1 << 16)) {
            com.sun.fortress.nodes_util.ASTIO.writeJavaAst(ast, name, out);
        } catch (java.io.IOException e) { throw new RuntimeException(e); }
    }
    /* checker-library-growth: a line at each phase boundary, with the thread's CPU time so far. */
    static final java.lang.management.ThreadMXBean MX = java.lang.management.ManagementFactory.getThreadMXBean();
    static long mark(CompilationUnitIndex index, String phase, long from) {
        long now = MX.getCurrentThreadCpuTime();
        try { Class.forName("clg.Probe").getMethod("phase", String.class).invoke(null, index.ast().getName() + "/" + (index instanceof ComponentIndex ? "component" : "api") + "/" + phase); }
        catch (ClassNotFoundException e) { }
        catch (Exception e) { throw new RuntimeException(e); }
        System.err.println("@@PHASE " + index.ast().getName() + " " + phase + " cpu-ms " + (now - from) / 1000000 + " epoch " + System.currentTimeMillis());
        return MX.getCurrentThreadCpuTime();
    }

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
     * Check the given apis. To support circular references, the apis should appear
     * in the given environment.
     */
    public static ApiResult checkApis(Map<APIName, ApiIndex> apis,
                                      GlobalEnvironment env) {
        HashSet<Api> checkedApis = new HashSet<Api>();
        List<APIName> failedApis = new ArrayList<APIName>();
        Iterable<? extends StaticError> errors = new HashSet<StaticError>();

        for (Map.Entry<APIName, ApiIndex> api : apis.entrySet()) {
            System.err.println("@@PROBE checkApi " + api.getKey());
            TypeCheckerResult checked = checkCompilationUnit(api.getValue(), env, true);
            System.err.println("@@PROBE checkApi " + api.getKey() + " -> errors=" + edu.rice.cs.plt.iter.IterUtil.sizeOf(checked.errors()));
            if (System.getProperty("probe.dropApiErrors") != null) {
                // PROBE ONLY: keep the checked ast, throw the api's errors away, so the
                // pipeline runs on to the component, DESUGAR and CODEGEN. Results past
                // this point are only meaningful as "what is the NEXT wall", not as a
                // claim that the library is well typed.
                checkedApis.add((Api)checked.ast());
                continue;
            }
            checkedApis.add((Api)checked.ast());
            if (!checked.isSuccessful()) failedApis.add(api.getKey());
            errors = IterUtil.compose(checked.errors(), errors);
        }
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
        
        for (Map.Entry<APIName, ComponentIndex> component : components.entrySet()) {
            System.err.println("@@PROBE checkComponent " + component.getKey());
            TypeCheckerResult checked = checkCompilationUnit(component.getValue(),
                                                             env, false);
            checkedComponents.add((Component)checked.ast());
            typeCheckers.put(component.getKey(), checked.typeChecker());
            if (!checked.isSuccessful()) failedComponents.add(component.getKey());
            errors = IterUtil.compose(checked.errors(), errors);
        }
        return new ComponentResult
            (IndexBuilder.buildComponents(checkedComponents,
                                          System.currentTimeMillis()).components(),
             failedComponents,
             errors,typeCheckers);
    }

    public static TypeCheckerResult checkCompilationUnit(CompilationUnitIndex index,
                                                         GlobalEnvironment env,
                                                         boolean isApi) {
        if (Shell.getTypeChecking() == true) {
            long t0 = MX.getCurrentThreadCpuTime();
            CompilationUnit ast = index.ast();
            List<StaticError> errors = new ArrayList<StaticError>();

            if (isApi) {
                Api api_ast = (Api)ast;
//                 Nodes.printNode((Api)api_ast, "api_ast.");

                // Check if this is a compound API, and, if so, link it into a single API.
                // The AST associated with an ApiIndex is always an Api.
                errors = new CompoundApiChecker(env.apis(), env).check(api_ast);
                if (! errors.isEmpty()) {
                    return new TypeCheckerResult(ast, errors);
                }
                ast = new ApiLinker(env.apis(), env).link(api_ast);
//                 Nodes.printNode((Api)ast, "api_linked_ast.");
                index = IndexBuilder.buildCompilationUnitIndex(api_ast,
                                                               System.currentTimeMillis(),
                                                               isApi);
            }

            // Check type hierarchy to ensure acyclicity.
            TypeHierarchyChecker typeHierarchyChecker =
                new TypeHierarchyChecker(index, env, isApi);
            errors.addAll(typeHierarchyChecker.checkHierarchy());
            if (! errors.isEmpty()) {
                return new TypeCheckerResult(ast, errors);
            }

            if (!isApi) { // if component
                ApiTypeExtractor typeExtractor =
                    new ApiTypeExtractor((ComponentIndex)index, env);
                ast = (Component)typeExtractor.check();
                errors.addAll(typeExtractor.getErrors());
                if(!errors.isEmpty())
                    return new TypeCheckerResult(ast,errors);
            }

            // Pass 'false' argument to TypeNormalizer constructor to indicate that 
            // additional bounds should not be added to naked type parameters that also 
            // appear naked in the comprises clause. (That conversion is now done in
            // PreDisambiguationDesugarPhase, in order to correct a bug in checking
            // that static arguments satisfy the corresponding parameters' bounds.
            // EricAllen 4/27/2011
            ast = (CompilationUnit)ast.accept(new TypeNormalizer());
            index = buildIndex(ast, isApi);

            TraitTable traitTable = new TraitTable(index, env);
            TypeAnalyzer typeAnalyzer = com.sun.fortress.scala_src.types.TypeAnalyzer$.MODULE$.make(traitTable);

            t0 = mark(index, "hierarchy", t0);
            if (Shell.testCoercion())
                errors.addAll(new CoercionTest(typeAnalyzer).run());

            errors.addAll(typeHierarchyChecker.checkAcyclicHierarchy(typeAnalyzer));
            errors.addAll(new TypeWellFormedChecker(index, env, typeAnalyzer).check());

            t0 = mark(index, "acyclic+wellformed1", t0);
            TypeCheckerResult result;
            // The type check's held errors, kept aside for the overloading
            // check: each is a call's tie among the component's own
            // declarations, reported only where the check refuses nothing.
            List<StaticError> heldErrors = new ArrayList<StaticError>();
            if (isApi) {
                result = new TypeCheckerResult(ast, errors);
            } else {
                ComponentIndex componentIndex = (ComponentIndex)index;
                Component component_ast = (Component)ast;
                if ( ! Shell.getScala() ) {
                    throw new Error("The Java version of the type checker is gone now.");
                } else {
                    STypeEnv typeEnv = com.sun.fortress.scala_src.typechecker.staticenv.STypeEnv$.MODULE$.make(componentIndex);
                    ErrorLog log = new ErrorLog();

                    //Create thunks for when the user elides function return types
                    CyclicReferenceChecker cycleChecker = new CyclicReferenceChecker(log);
                    STypeChecker thunkChecker =
                      STypeCheckerFactory.make(componentIndex, traitTable, typeEnv, typeAnalyzer, cycleChecker);
                    Thunker thunker = new Thunker(thunkChecker,cycleChecker);
                    thunker.walk(component_ast);
                    //make sure to do toplevel functions after walking so functional methods and operators will already have thunks
                    TryChecker tryChecker = STypeCheckerFactory.makeTryChecker(componentIndex,traitTable,typeEnv,typeAnalyzer, cycleChecker);
                    com.sun.fortress.scala_src.typechecker.Thunker$.MODULE$.primeFunctionals(componentIndex.parametricOperators(), tryChecker, cycleChecker);
                    com.sun.fortress.scala_src.typechecker.Thunker$.MODULE$.primeFunctionals(componentIndex.functions().secondSet(), tryChecker, cycleChecker);
                    t0 = mark(index, "thunker", t0);
                    //Typecheck
                    STypeChecker typeChecker =
                        STypeCheckerFactory.make(componentIndex, traitTable, typeEnv, log, typeAnalyzer, cycleChecker);
                    ast = (Component)typeChecker.typeCheck(component_ast);
                    t0 = mark(index, "typecheck", t0);
                    componentIndex = (ComponentIndex)buildIndex(ast, isApi);
                    // Where the type check's errors are all held and no stage
                    // before it found any, they wait for the overloading check,
                    // whose refusal of a set is reported in their place (fork K1).
                    List<StaticError> typeErrors = Lists.toJavaList(typeChecker.getErrors());
                    if (errors.isEmpty() && !typeErrors.isEmpty() &&
                        Lists.toJavaList(log.held()).containsAll(typeErrors))
                        heldErrors.addAll(typeErrors);
                    else
                        errors.addAll(typeErrors);
                    result = new TypeCheckerResult(ast, errors, typeChecker);
                                        
                                        
                }
                index = componentIndex;
            }
            // Pass 'false' argument to TypeNormalizer constructor to indicate that 
            // additional bounds should not be added to naked type parameters that also 
            // appear naked in the comprises clause. (That conversion is now done in
            // PreDisambiguationDesugarPhase, in order to correct a bug in checking
            // that static arguments satisfy the corresponding parameters' bounds.
            // EricAllen 4/27/2011
            result.setAst(result.ast().accept(new TypeNormalizer()));
            // There should be no Inference vars left at this point, unless a
            // held error left a call unresolved
            if( errors.isEmpty() && heldErrors.isEmpty() &&
                STypesUtil.assertAfterTypeChecking(result.ast()) )
                bug("Result of typechecking still contains intermediate nodes.\n" +
                    result.ast());
            dump((CompilationUnit) result.ast(), isApi);
            //System.out.println("WF");
            errors.addAll(new TypeWellFormedChecker(index, env, typeAnalyzer).check());
            if ( ! errors.isEmpty() ) {
                errors.addAll(heldErrors);
                result = addErrors(errors, result);
                return result;
            }
            //System.out.println("Overloading\n");
            t0 = mark(index, "wellformed2", t0);
            // Check overloadings in this compilation unit.
            try {
                errors.addAll(new OverloadingChecker(index, env).checkOverloading());
            } catch (Throwable probeT) {
                System.err.println("@@PROBE OverloadingChecker CRASHED on " + index.ast().getName()
                                   + " : " + probeT);
                StackTraceElement[] probeSt = probeT.getStackTrace();
                for (int probeI = 0; probeI < Math.min(6, probeSt.length); probeI++)
                    System.err.println("@@PROBE    at " + probeSt[probeI]);
            }
            t0 = mark(index, "overloading", t0);
            // The check's refusal is reported in place of the held errors;
            // where it refuses nothing, the held errors are reported.
            if ( errors.isEmpty() )
                errors.addAll(heldErrors);
            if ( ! errors.isEmpty() ) {
                result = addErrors(errors, result);
                return result;
            }
            //System.out.println("Export\n");
            if (!isApi) {
                // Check the set of exported APIs in this component.
                errors.addAll(ExportChecker.checkExports((ComponentIndex)index, env));
                result = addErrors(errors, result);
            }
            
            //System.out.println("Variance\n");
            t0 = mark(index, "export", t0);
            // Hack: don't run the variance checker if running the interpreter
            if (!isApi && Shell.getCompiledExprDesugaring()) { 
                errors.addAll(VarianceChecker.run((Component) result.ast()));            	
                result = addErrors(errors, result);
            }
            //System.out.println("Done\n");
            return result;
        } else {
            return new TypeCheckerResult(index.ast(), IterUtil.<StaticError>empty());
        }
    }

    private static CompilationUnitIndex buildIndex(CompilationUnit ast, boolean isApi) {
        if (isApi)
            return IndexBuilder.buildCompilationUnitIndex(ast,
                                                          System.currentTimeMillis(),
                                                          isApi);
        else
            return IndexBuilder.buildCompilationUnitIndex(ast,
                                                          System.currentTimeMillis(),
                                                          isApi);
    }

    private static TypeCheckerResult addErrors(List<StaticError> errors,
                                               TypeCheckerResult result) {
        if ( ! errors.isEmpty() ) {
            for ( StaticError error : errors ) {
                result = TypeCheckerResult.addError(result, error);
            }
        }
        return result;
    }

}
