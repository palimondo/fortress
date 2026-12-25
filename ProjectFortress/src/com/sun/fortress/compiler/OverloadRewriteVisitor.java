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

    /*
     * The order of a set's members on the compiled path, which its name lists (setName) and by
     * which a set is found again: two names by the places of their declarations
     * (Span.comparePlaces), then by their apis, as a.Shapes and b.Shapes, whose files have one
     * name, and by their text, which holds the folders of the file, only where these find them
     * alike; one name at two types, as a type's coercions have it, by the types.
     */
    public final static Comparator<Overloading> overloadComparator = new Comparator<Overloading>() {

        @Override
        public int compare(Overloading o1, Overloading o2) {
            IdOrOp n1 = o1.getUnambiguousName();
            IdOrOp n2 = o2.getUnambiguousName();
            int rc = NodeComparator.idOrOpComparer.compare(n1, n2);
            if (rc != 0) {
                int c = Span.comparePlaces(NodeUtil.getSpan(n1), NodeUtil.getSpan(n2));
                if (c == 0) c = apiText(n1).compareTo(apiText(n2));
                return c != 0 ? c : rc;
            }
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

    private static String apiText(IdOrOp name) {
        return name.getApiName().isSome() ? NodeUtil.nameString(name.getApiName().unwrap()) : "";
    }

    /*
     * The order of walk's sets.  Their members are the names as the program writes them, a
     * component's own at the place of the reference, not of its declaration: two names go by
     * their text alone, so that two references to one name find one set.
     */
    private final static Comparator<Overloading> walksComparator = new Comparator<Overloading>() {
        @Override
        public int compare(Overloading o1, Overloading o2) {
            int rc = NodeComparator.idOrOpComparer.compare(o1.getUnambiguousName(), o2.getUnambiguousName());
            return rc != 0 ? rc : overloadComparator.compare(o1, o2);
        }
    };

    final private boolean forInterpreter;
    final private Comparator<Overloading> order;
    final private Map<List<? extends Overloading>, TypedIdOrOpList> overloadedFunctions;
    final private Map<List<? extends Overloading>, TypedIdOrOpList> overloadedOperators;

    public OverloadRewriteVisitor(boolean forInterpreter) {
        this.forInterpreter = forInterpreter;
        order = forInterpreter ? walksComparator : overloadComparator;
        overloadedFunctions = new BATree<List<? extends Overloading>, TypedIdOrOpList>(new AnyListComparer<Overloading>(order));
        overloadedOperators = new BATree<List<? extends Overloading>, TypedIdOrOpList>(new AnyListComparer<Overloading>(order));
    }


    @Override
    public Node forFnRefOnly(FnRef that, ExprInfo info,
                             List<StaticArg> staticArgs, IdOrOp originalName, List<IdOrOp> fns,
                             List<Overloading> interp_overloadings,
                             List<Overloading> newOverloadings,
                             Option<Type> type_result,
                             Option<Type> schema_result) {

        List<Overloading> the_overloads = forInterpreter ? interp_overloadings : newOverloadings;

        Collections.<Overloading>sort(the_overloads, order);
        NamedSet named = nameSet(that, originalName, the_overloads, overloadedFunctions,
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

        Collections.<Overloading>sort(the_overloads, order);
        List<Overloading> newNewOverloadings = new ArrayList<Overloading>();
        for (Overloading o : the_overloads) {
            Op op_i = (Op) o.getUnambiguousName();
            if (OprUtil.equal(op_i.getFixity(), originalOp.getFixity()))
                newNewOverloadings.add(o);
        }

        NamedSet named = nameSet(that, originalName, newNewOverloadings, overloadedOperators,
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
     * of one member is named by that member, with its schema.  The template class at which a
     * set with a generic principal member is written, and named, is the code generator's
     * reading of the set (CodeGen.genericTemplate, OverloadSet.templateSchema), so the
     * reference keeps the type and schema that the checker gave it.
     */
    private NamedSet nameSet(FunctionalRef that, IdOrOp originalName,
                             List<Overloading> the_overloads,
                             Map<List<? extends Overloading>, TypedIdOrOpList> sets,
                             Option<Type> type_result, Option<Type> schema_result) {
        List<IdOrOp> members = Useful.applyToAll(the_overloads, overloadingToIdOrOp);
        if (the_overloads.size() > 1) {
            String overloadingName = setName(originalName, members, hasGenericMember(the_overloads));
            sets.put(the_overloads, new TypedIdOrOpList(NodeUtil.getSpan(that), overloadingName, members,
                                                        that.getInfo().getExprType()));
            IdOrOp overloadingName_ = that instanceof OpRef
                ? NodeFactory.makeOp(NodeUtil.getSpan(that), overloadingName)
                : NodeFactory.makeId(NodeUtil.getSpan(that), overloadingName);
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
     * a member is generic (hasGenericMember), the set is written as a template class
     * (OverloadSet, generateAnOverloadDefinition), whose name the class loader reads: there
     * the members are parted by a middle dot, and a dot of a member's name is a character
     * that no api's name holds, since the loader reads a comma as the static arguments'
     * separator and a dot as a package's, and a low line would give the members of A.B and
     * A_B one name.  Each member's name leaves out the folders of its source file
     * (Naming.withoutFolders) first.
     */
    private static String setName(IdOrOp originalName, List<IdOrOp> members, boolean template) {
        StringBuilder buffer = new StringBuilder();
        buffer.append(NodeUtil.nameString(originalName));
        buffer.append('{');
        for (int i = 0; i < members.size(); i++) {
            String m = Naming.withoutFolders(NodeUtil.nameString(members.get(i)));
            buffer.append(template ? m.replace('.', '\u2726') : m);
            if (i < (members.size() - 1)) {
                buffer.append(template ? '\u00b7' : ',');
            }
        }
        buffer.append('}');
        return Naming.withoutFolders(buffer.toString());
    }

    /*
     * Whether a member of a call's overload set has static parameters in its schema: where
     * the set's principal member, less specific than each other member, is such a one, the
     * set's template is written at its schema (OverloadSet.templateSchema).
     */
    private static boolean hasGenericMember(List<Overloading> set) {
        for (Overloading o : set) {
            Option<ArrowType> s = o.getSchema();
            if (s.isSome() && !s.unwrap().getInfo().getStaticParams().isEmpty() && o.getType().isSome())
                return true;
        }
        return false;
    }


    public Map<List<? extends Overloading>, TypedIdOrOpList> getOverloadedFunctions() {
        return overloadedFunctions;
    }

    public Map<List<? extends Overloading>, TypedIdOrOpList> getOverloadedOperators() {
        return overloadedOperators;
    }


}
