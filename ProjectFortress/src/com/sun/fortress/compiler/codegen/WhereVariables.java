/*******************************************************************************
    Use is subject to license terms.

    This distribution may include materials developed by third parties.
 ******************************************************************************/

package com.sun.fortress.compiler.codegen;

import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.sun.fortress.compiler.GlobalEnvironment;
import com.sun.fortress.compiler.index.ApiIndex;
import com.sun.fortress.compiler.index.ComponentIndex;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Api;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes.FnHeader;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.NodeUpdateVisitor;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.scala_src.overloading.Signature;
import com.sun.fortress.scala_src.typechecker.IndexBuilder;
import com.sun.fortress.useful.Useful;

/**
 * The variables of a function's or a method's where clause (basic/trait-parameters.tex, "Where
 * Clauses") as its last static parameters.  The checker infers a static argument for each at a
 * call, so to the code generator they are static parameters like its others: the template
 * carries them, and the class that a call names is the one that the run makes.  The source and
 * the checker keep them apart, since a call that writes its static arguments writes none for them.
 */
public final class WhereVariables extends NodeUpdateVisitor {

    private WhereVariables() { }

    /** The api or the component with them as static parameters; ast itself where it has none. */
    private static Node in(Node ast) {
        return ast.accept(new WhereVariables());
    }

    @Override
    public Node forFnHeader(FnHeader that) {
        List<StaticParam> variables = Signature.variablesAtCall(that);
        return variables.isEmpty() ? that
            : NodeFactory.makeFnHeader(that.getMods(), that.getName(), Useful.concat(that.getStaticParams(), variables),
                                       that.getWhereClause(), that.getThrowsClause(), that.getContract(),
                                       that.getParams(), that.getReturnType());
    }

    public static ComponentIndex in(ComponentIndex component) {
        Component ast = (Component) in(component.ast());
        return ast == component.ast() ? component
            : IndexBuilder.buildComponents(Collections.singletonList(ast), component.modifiedDate())
                          .components().get(ast.getName());
    }

    public static Map<APIName, ApiIndex> in(Map<APIName, ApiIndex> apis) {
        Map<APIName, ApiIndex> result = new HashMap<APIName, ApiIndex>(apis);
        GlobalEnvironment env = new GlobalEnvironment.FromMap(apis);
        for (Map.Entry<APIName, ApiIndex> api : apis.entrySet()) {
            Api ast = (Api) in(api.getValue().ast());
            if (ast != api.getValue().ast())
                result.put(api.getKey(), IndexBuilder.buildApis(Collections.singletonList(ast), env, api.getValue().modifiedDate())
                                                     .apis().get(api.getKey()));
        }
        return result;
    }
}
