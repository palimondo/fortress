/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeComparator;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.OprUtil;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.AnyListComparer;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.DefaultComparator;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.Useful;

import edu.rice.cs.plt.tuple.Option;

public class OverloadRewriteVisitor extends NodeUpdateVisitor {

    static class TypedIdOrOpList  {
        final List<IdOrOp> names;
        final  Option<Type> type;
        final String name;
        final Span span;

        TypedIdOrOpList (Span span, String name, List<IdOrOp> names, Option<Type> type) {
            this.names = names;
            this.type = type;
            this.name = name;
            this.span = span;
        }
    }


    final private static F<Overloading, IdOrOp> overloadingToIdOrOp = new F<Overloading, IdOrOp>() {
        @Override
        public IdOrOp apply(Overloading x) {
            return x.getUnambiguousName();
        }
    };

    public final static Comparator<Overloading> overloadComparator = new Comparator<Overloading>() {

        @Override
        public int compare(Overloading o1, Overloading o2) {
            int rc = NodeComparator.idOrOpComparer.compare(o1.getUnambiguousName(), o2.getUnambiguousName());
            if (rc != 0)
                return rc;
            Option<ArrowType> ot1 = o1.getType();
            Option<ArrowType> ot2 = o2.getType();
            if (ot1.isNone()) {
                if (ot2.isNone()) {
                    return 0;
                } else {
                    return -1;
                }
            } else if (ot2.isNone()) {
                return 1;
            } else {
                ArrowType t1 = ot1.unwrap();
                ArrowType t2 = ot2.unwrap();
                return NodeComparator.typeComparer.compare(t1, t2);
            }
        }
    };

    public final static Comparator<List<? extends Overloading>> overloadListComparator = new AnyListComparer<Overloading>(overloadComparator);



    final private Map<List<? extends Overloading>, TypedIdOrOpList> overloadedFunctions = new BATree<List<? extends Overloading>, TypedIdOrOpList>(overloadListComparator);
    final private Map<List<? extends Overloading>, TypedIdOrOpList> overloadedOperators = new BATree<List<? extends Overloading>, TypedIdOrOpList>(overloadListComparator);

    final private boolean forInterpreter;

    public OverloadRewriteVisitor(boolean forInterpreter) {
        this.forInterpreter = forInterpreter;
    }


    @Override
    public Node forFnRefOnly(FnRef that, ExprInfo info,
                             List<StaticArg> staticArgs, IdOrOp originalName, List<IdOrOp> fns,
                             List<Overloading> interp_overloadings,
                             List<Overloading> newOverloadings,
                             Option<Type> type_result,
                             Option<Type> schema_result) {

        List<Overloading> the_overloads = forInterpreter ? interp_overloadings : newOverloadings;

        Collections.<Overloading>sort(the_overloads, overloadComparator);
        NamedSet named = nameSet(that, staticArgs, originalName, the_overloads, overloadedFunctions,
                                 type_result, schema_result);
        return super.forFnRefOnly(that, info, staticArgs , originalName, named.names,
                Collections.<Overloading>emptyList(), Collections.<Overloading>emptyList(),
                named.type, named.schema);
    }


    @Override
    public Node forOpRefOnly(OpRef that, ExprInfo info,
                             List<StaticArg> staticArgs, IdOrOp originalName, List<IdOrOp> ops,
                             List<Overloading>  interp_overloadings,
                             List<Overloading> newOverloadings,
                             Option<Type> type_result,
                             Option<Type> schema_result) {
        Op originalOp = (Op)originalName;

        List<Overloading> the_overloads = forInterpreter ? interp_overloadings : newOverloadings;

        Collections.<Overloading>sort(the_overloads, overloadComparator);
        List<Overloading> newNewOverloadings = new ArrayList<Overloading>();
        for (Overloading o : the_overloads) {
            Op op_i = (Op) o.getUnambiguousName();
            if (OprUtil.equal(op_i.getFixity(), originalOp.getFixity()))
                newNewOverloadings.add(o);
        }

        NamedSet named = nameSet(that, staticArgs, originalName, newNewOverloadings, overloadedOperators,
                                 type_result, schema_result);
        return super.forOpRefOnly(that, info, staticArgs, originalName, named.names,
                                  // interp_overloadings, newOverloadings,
                                  Collections.<Overloading>emptyList(), Collections.<Overloading>emptyList(),
                                  named.type, named.schema);
    }

    /* The names that a reference to an overloaded name gets, with its type and schema. */
    private static final class NamedSet {
        final List<IdOrOp> names;
        final Option<Type> type;
        final Option<Type> schema;
        NamedSet(List<IdOrOp> names, Option<Type> type, Option<Type> schema) {
            this.names = names;
            this.type = type;
            this.schema = schema;
        }
    }

    /*
     * The one place that names a reference's overload set, for a function and an operator
     * alike: a set of several members is recorded in sets, under its members, for the
     * declaration that OverloadRewriter writes, and the reference names it (setName); a set
     * of one member is named by that member, with its schema.  Where the set has one generic
     * member (genericMember) and the reference has static arguments, the reference gets that
     * member's type and schema, at which the set's template is written.
     */
    private NamedSet nameSet(FunctionalRef that, List<StaticArg> staticArgs, IdOrOp originalName,
                             List<Overloading> the_overloads,
                             Map<List<? extends Overloading>, TypedIdOrOpList> sets,
                             Option<Type> type_result, Option<Type> schema_result) {
        List<IdOrOp> members = Useful.applyToAll(the_overloads, overloadingToIdOrOp);
        if (the_overloads.size() > 1) {
            Overloading g = genericMember(the_overloads);
            String overloadingName = setName(originalName, members, g != null);
            sets.put(the_overloads, new TypedIdOrOpList(NodeUtil.getSpan(that), overloadingName, members,
                                                        that.getInfo().getExprType()));
            IdOrOp overloadingName_ = that instanceof OpRef
                ? NodeFactory.makeOp(NodeUtil.getSpan(that), overloadingName)
                : NodeFactory.makeId(NodeUtil.getSpan(that), overloadingName);
            if (g != null && !staticArgs.isEmpty()) {
                type_result = Option.<Type>wrap(g.getType().unwrap());
                schema_result = Option.<Type>wrap(g.getSchema().unwrap());
            }
            return new NamedSet(Collections.singletonList(overloadingName_), type_result, schema_result);
        } else if (the_overloads.size() == 1) {
            Overloading the_overload = the_overloads.get(0);
            Option<ArrowType> oat = the_overload.getSchema();
            if (oat.isSome())
                schema_result = Option.<Type>wrap(oat.unwrap());
            return new NamedSet(Collections.singletonList(the_overload.getUnambiguousName()), type_result, schema_result);
        } else {
            return new NamedSet(Collections.singletonList(originalName), type_result, schema_result);
        }
    }

    /*
     * The name of a call's overload set: the call's name, then its members' names.  The name
     * is a function of the members alone, since one declaration is made for each list of
     * members (OverloadRewriter.rewriteComponent), and walk binds the set by its name.  Where
     * a member is generic (genericMember), the set is written as a template class (OverloadSet,
     * generateAnOverloadDefinition), whose name the class loader reads: there the members are
     * parted by a middle dot, and a dot of a member's name is a low line, since the loader
     * reads a comma as the static arguments' separator and a dot as a package's.  Each
     * member's name leaves out the folders of its source file (Naming.withoutFolders) first.
     */
    private static String setName(IdOrOp originalName, List<IdOrOp> members, boolean template) {
        StringBuilder buffer = new StringBuilder();
        buffer.append(NodeUtil.nameString(originalName));
        buffer.append('{');
        for (int i = 0; i < members.size(); i++) {
            String m = Naming.withoutFolders(NodeUtil.nameString(members.get(i)));
            buffer.append(template ? m.replace('.', '_') : m);
            if (i < (members.size() - 1)) {
                buffer.append(template ? '\u00b7' : ',');
            }
        }
        buffer.append('}');
        return Naming.withoutFolders(buffer.toString());
    }

    /*
     * The one member of a call's overload set whose schema has static parameters: the
     * declaration that the call chose at its static arguments, less specific than each other
     * member, at whose schema the set's template is written (OverloadSet, principalMember).
     * Null where no member has static parameters, or several do.
     */
    private static Overloading genericMember(List<Overloading> set) {
        Overloading found = null;
        for (Overloading o : set) {
            Option<ArrowType> s = o.getSchema();
            if (s.isSome() && !s.unwrap().getInfo().getStaticParams().isEmpty() && o.getType().isSome()) {
                if (found != null) return null;
                found = o;
            }
        }
        return found;
    }


    public Map<List<? extends Overloading>, TypedIdOrOpList> getOverloadedFunctions() {
        return overloadedFunctions;
    }

    public Map<List<? extends Overloading>, TypedIdOrOpList> getOverloadedOperators() {
        return overloadedOperators;
    }


}
