/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.phases;

import com.sun.fortress.Shell;
import com.sun.fortress.compiler.AnalyzeResult;
import com.sun.fortress.compiler.GlobalEnvironment;
import com.sun.fortress.compiler.StaticChecker;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.scala_src.typechecker.IndexBuilder;
import com.sun.fortress.scala_src.typechecker.ObjectExpressions;
import com.sun.fortress.useful.Debug;
import edu.rice.cs.plt.collect.CollectUtil;
import edu.rice.cs.plt.iter.IterUtil;
import edu.rice.cs.plt.tuple.Option;

import java.util.ArrayList;
import java.util.List;

public class TypeCheckPhase extends Phase {

    public TypeCheckPhase(Phase parentPhase) {
        super(parentPhase);
    }

    @Override
    public AnalyzeResult execute() throws StaticError {
        Debug.debug(Debug.Type.FORTRESS, 1, "Start phase TypeCheck");
        AnalyzeResult previous = parentPhase.getResult();
        com.sun.fortress.scala_src.useful.SNodeUtil.startFreshNames();

        IndexBuilder.ApiResult apiIndex = IndexBuilder.buildApis(previous.apiIterator(), this.env, lastModified);

        List<Component> components = new ArrayList<Component>();
        for (Component c : previous.componentIterator())
            components.add(Shell.getTypeChecking() ? ObjectExpressions.named(c) : c);
        IndexBuilder.ComponentResult componentIndex = IndexBuilder.buildComponents(components, lastModified);

        GlobalEnvironment apiEnv = new GlobalEnvironment.FromMap(CollectUtil.union(env.apis(), apiIndex.apis()));

        StaticChecker.ApiResult apiSR = StaticChecker.checkApis(apiIndex.apis(), apiEnv);

        StaticChecker.ComponentResult componentSR = StaticChecker.checkComponents(componentIndex.components(), env);

        return new AnalyzeResult(apiSR.apis(),
                                 componentSR.components(),
                                 IterUtil.compose(apiSR.errors(), componentSR.errors()), componentSR.typeCheckers());
    }

}
