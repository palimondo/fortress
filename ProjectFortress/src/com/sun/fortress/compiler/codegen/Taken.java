/*******************************************************************************
    Use is subject to license terms.

    This distribution may include materials developed by third parties.
 ******************************************************************************/

package com.sun.fortress.compiler.codegen;

import java.util.Collections;
import java.util.List;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.useful.Useful;

/**
 * What the JVM parameters of a called method take, one value each, in order.  A call asks the
 * evaluator of arguments for it (CodeGen.evalArguments), and the evaluator answers with what it
 * left on the stack, at which the call names the method.
 */
final class Taken {

    /** The domain of the method's arrow type: NamingCzar.jvmSignatureFor makes the JVM parameters of it. */
    final Type domain;

    /** The type at which each JVM parameter takes its value. */
    final List<Type> types;

    private Taken(Type domain, List<Type> types) {
        this.domain = domain;
        this.types = types;
    }

    /**
     * What a method of the domain takes: nothing at (), a tuple's elements at a tuple type, and
     * one value at any other type, a tuple or () at Any too.  A domain with a varargs part says
     * how many values it takes only at a call's arguments (CodeGen.evalVarargs).
     */
    static Taken at(Type domain) {
        List<Type> types = NodeUtil.isVoidType(domain) ? Collections.<Type>emptyList()
            : NamingCzar.spreadsTuple(domain, Flatten.Role.PARAMETERS) ? ((TupleType) domain).getElements()
            : Collections.singletonList(domain);
        return new Taken(domain, types);
    }

    /** What a method takes whose one parameter takes a value of the type t: the one value, also where t is a tuple type or (). */
    static Taken whole(Type t) {
        return t instanceof TupleType
            ? new Taken(NodeFactory.makeTupleType(NodeUtil.getSpan(t), Useful.list(t)), Collections.singletonList(t))
            : at(t);
    }

    /** The type of the varargs part of the domain, or null where it has none. */
    Type varargs() {
        return domain instanceof TupleType ? ((TupleType) domain).getVarargs().unwrap(null) : null;
    }
}
