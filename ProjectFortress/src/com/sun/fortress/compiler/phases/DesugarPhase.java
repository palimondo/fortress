/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.phases;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.AnalyzeResult;
import com.sun.fortress.compiler.Desugarer;
import com.sun.fortress.compiler.GlobalEnvironment;
import com.sun.fortress.compiler.TreeCheck;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.exceptions.MultipleStaticError;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.scala_src.typechecker.TraitTable;
import com.sun.fortress.scala_src.types.TypeAnalyzer$;
import com.sun.fortress.useful.Debug;
import edu.rice.cs.plt.collect.CollectUtil;
import edu.rice.cs.plt.iter.IterUtil;
import edu.rice.cs.plt.tuple.Option;

public class DesugarPhase extends Phase {

    public DesugarPhase(Phase parentPhase) {
        super(parentPhase);
    }

    @Override
    public AnalyzeResult execute() throws StaticError {
        Debug.debug(Debug.Type.FORTRESS, 1, "Start phase Desugar");
        AnalyzeResult previous = parentPhase.getResult();

        GlobalEnvironment apiEnv = new GlobalEnvironment.FromMap(CollectUtil.union(env.apis(), previous.apis()));

        Desugarer.ApiResult apiDSR = Desugarer.desugarApis(previous.apis(), apiEnv);

        if (!apiDSR.isSuccessful()) {
            throw new MultipleStaticError(apiDSR.errors());
        }

        checkTrees(TreeCheck.Stage.CHECKED, previous.components().values(), apiEnv);

        Desugarer.ComponentResult componentDSR = Desugarer.desugarComponents(previous.components(), apiEnv, previous.typeCheckers());

        if (!componentDSR.isSuccessful()) {
            throw new MultipleStaticError(componentDSR.errors());
        }

        checkTrees(TreeCheck.Stage.DESUGARED, componentDSR.components().values(), apiEnv);

        return new AnalyzeResult(apiDSR.apis(),
                                 componentDSR.components(),
                                 IterUtil.<StaticError>empty());
    }

    /* Asks each component's tree for what the later phases read in it; walk's trees hold no types. */
    private static void checkTrees(TreeCheck.Stage stage, Iterable<ComponentIndex> components, GlobalEnvironment env) {
        if (!Shell.getTypeChecking()) return;
        for (ComponentIndex ci : components)
            TreeCheck.check(stage, (Component) ci.ast(), TypeAnalyzer$.MODULE$.make(new TraitTable(ci, env)));
    }

}
