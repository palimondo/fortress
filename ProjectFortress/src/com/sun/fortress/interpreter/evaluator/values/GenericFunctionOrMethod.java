/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.values;

import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.WhereClause;
import com.sun.fortress.nodes.WhereConstraint;
import com.sun.fortress.nodes.WhereExtends;
import com.sun.fortress.nodes_util.NodeComparator;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.BATree;
import com.sun.fortress.useful.HasAt;
import edu.rice.cs.plt.tuple.Option;

import java.io.Serializable;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;


public interface GenericFunctionOrMethod {

    IdOrOpOrAnonymousName getName();

    List<StaticParam> getStaticParams();

    List<Param> getParams();

    Option<Type> getReturnType();

    Simple_fcn typeApply(List<FType> argValues);

    Simple_fcn typeApply(List<FType> argValues, HasAt site);

    static class GenericComparer implements Comparator<GenericFunctionOrMethod>, Serializable {

        public int compare(GenericFunctionOrMethod a0, GenericFunctionOrMethod a1) {

            IdOrOpOrAnonymousName fn0 = a0.getName();
            IdOrOpOrAnonymousName fn1 = a1.getName();
            int x = NodeComparator.compare(fn0, fn1);
            if (x != 0) return x;


            List<StaticParam> oltp0 = a0.getStaticParams();
            List<StaticParam> oltp1 = a1.getStaticParams();

            x = NodeComparator.compare(oltp0, oltp1);
            if (x != 0) return x;

            for (int i = 0; i < oltp0.size(); i++) {
                StaticParam p0 = oltp0.get(i);
                StaticParam p1 = oltp1.get(i);
                x = p0.getKind().getClass().getName().compareTo(p1.getKind().getClass().getName());
                if (x != 0) return x;
                x = NodeComparator.traitTypeListComparer.compare(p0.getExtendsClause(), p1.getExtendsClause());
                if (x != 0) return x;
            }
            return compareWhere(a0, a1);

        }

        /**
         * Orders the where clauses of two generics by the constraints that
         * their symbolic instances read (SingleFcn.createSymbolicInstantiation):
         * each "T extends S", by its name and its supers, in order.
         */
        static int compareWhere(GenericFunctionOrMethod a0, GenericFunctionOrMethod a1) {
            List<WhereExtends> w0 = extendsOf(whereOf(a0));
            List<WhereExtends> w1 = extendsOf(whereOf(a1));
            int x = w0.size() - w1.size();
            if (x != 0) return x;
            for (int i = 0; i < w0.size(); i++) {
                x = NodeComparator.compare(w0.get(i).getName(), w1.get(i).getName());
                if (x != 0) return x;
                x = NodeComparator.traitTypeListComparer.compare(w0.get(i).getSupers(), w1.get(i).getSupers());
                if (x != 0) return x;
            }
            return 0;
        }

        private static List<WhereExtends> extendsOf(Option<WhereClause> where) {
            List<WhereExtends> l = new ArrayList<WhereExtends>();
            if (where.isNone()) return l;
            for (WhereConstraint w : where.unwrap().getConstraints()) {
                if (w instanceof WhereExtends) l.add((WhereExtends) w);
            }
            return l;
        }

        /**
         * The where clause that g's symbolic instance reads.
         */
        static Option<WhereClause> whereOf(GenericFunctionOrMethod g) {
            if (g instanceof FGenericFunction) return ((FGenericFunction) g).getWhere();
            if (g instanceof GenericConstructor) return ((GenericConstructor) g).getWhere();
            if (g instanceof GenericMethod) return NodeUtil.getWhereClause(((GenericMethod) g).getDef());
            return Option.<WhereClause>none();
        }

    }

    static final GenericComparer genComparer = new GenericComparer();


    static public class FunctionsAndState {
        protected static BATree<GenericFunctionOrMethod, List<FType>> symbolicStaticsByPartition =
                new BATree<GenericFunctionOrMethod, List<FType>>(genComparer);

        public static void reset() {
            symbolicStaticsByPartition = new BATree<GenericFunctionOrMethod, List<FType>>(genComparer);
        }
    }


    Environment getWithin();

}
