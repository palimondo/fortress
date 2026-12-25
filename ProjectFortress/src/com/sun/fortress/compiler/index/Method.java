/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.index;

import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;

import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.LValue;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.Op;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes_util.Modifiers;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;

import edu.rice.cs.plt.collect.CollectUtil;
import edu.rice.cs.plt.iter.IterUtil;
import edu.rice.cs.plt.tuple.Option;

import java.util.List;

/**
 * Comprises DeclaredMethod, FieldGetterMethod, and FieldSetterMethod.
 */
public abstract class Method extends Functional implements HasSelfType, HasTraitStaticParameters {
    public abstract Node ast();
    public abstract Method originalMethod();
    public abstract List<StaticParam> traitStaticParameters();

    /** The api in whose index this method stands; none where it stands in a component's. */
    public abstract Option<APIName> declaringApi();

    private IdOrOp _nameAtCalls = null;

    /**
     * The name by which a call holds this declaration (Overloading): its unambiguous name,
     * qualified with its api where it stands in an api's index, as name binding qualifies the
     * unambiguous name of an imported function (TopLevelEnv.unambiguousFunctionNames).
     */
    public IdOrOp nameAtCalls() {
        Method original = originalMethod();
        if (original != this) return original.nameAtCalls();
        if (_nameAtCalls == null) {
            IdOrOp n = unambiguousName();
            _nameAtCalls = declaringApi().isNone() ? n
                : n instanceof Id ? NodeFactory.makeId(declaringApi(), (Id) n)
                : NodeFactory.makeOp(declaringApi(), (Op) n);
        }
        return _nameAtCalls;
    }

    /**
     * Returns a version of this Functional, with params replaced with args.
     * The contract of this method requires
     * that all implementing subtypes must return their own type, rather than a supertype.
     */
    @Override
    public abstract Method instantiateTraitStaticParameters(List<StaticParam> params, List<StaticArg> args);
    @Override
    public abstract Method instantiateTraitStaticParameters(List<StaticParam> params, StaticTypeReplacer str);

    public Modifiers mods() {
        Node _ast = ast();
        if (_ast instanceof FnDecl)
            return NodeUtil.getMods((FnDecl)ast());
        else if (_ast instanceof LValue)
            return NodeUtil.getMods((LValue)ast());
        else
            return Modifiers.None;
    }

    @Override
    public String toString() {
        String receiver;
        if (selfType().isSome()) {
            receiver = selfType().unwrap().toString();
        } else {
            receiver = declaringTrait().getText();
        }
        return String.format("%s.%s", receiver, super.toString());
    }

    public int selfPosition() {
        return -1;
    }
}
