/*******************************************************************************
    Copyright 2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.desugarer;

import java.util.List;

import com.sun.fortress.nodes.Block;
import com.sun.fortress.nodes.TypecaseClause;
import com.sun.fortress.nodes.Typecase;
import com.sun.fortress.nodes.Expr;
import com.sun.fortress.nodes.ExprInfo;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.NodeUpdateVisitor;
import com.sun.fortress.nodes_util.ExprFactory;
import com.sun.fortress.nodes_util.NodeFactory;

import edu.rice.cs.plt.tuple.Option;




public class TypecaseExprDesugarer extends NodeUpdateVisitor {
	
    public TypecaseExprDesugarer() {}
    

    /* A typecase without an else clause gets one that throws, also where the typecase stands in another. */
    @Override
    public Node forTypecaseOnly(Typecase x, ExprInfo info, Expr bindExpr, List<TypecaseClause> clauses,
                                Option<Block> elseClause) {
        if (elseClause.isNone())
            elseClause = Option.some(ExprFactory.makeBlock(ExprFactory.makeThrow(NodeFactory.desugarerSpan, "MatchFailure")));
        return super.forTypecaseOnly(x, info, bindExpr, clauses, elseClause);
    }

}
