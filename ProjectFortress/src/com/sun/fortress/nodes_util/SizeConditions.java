package com.sun.fortress.nodes_util;

import java.math.BigInteger;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Supplier;

import com.sun.fortress.nodes.*;
import com.sun.fortress.runtimeSystem.Naming;
import edu.rice.cs.plt.tuple.Option;

/**
 * The size conditions of a where clause, its comparisons of sizes and its
 * boolean constraints, decided at sizes that are numerals. A condition is a
 * boolean static expression (constant.tex, section "Static Expressions"),
 * computed exactly, each operation as a size is (Naming.sizeOp). Both the
 * checker and walk decide conditions here, from the names that they bind:
 * a nat or int parameter to its size, a bool one to valueOf its boolean.
 */
public final class SizeConditions {

    private SizeConditions() {}

    /** Whether c is a size condition: a comparison of sizes or a boolean constraint. */
    public static boolean isCondition(WhereConstraint c) {
        return c instanceof IntConstraint || c instanceof BoolConstraintExpr;
    }

    /** Whether the where clause holds a size condition. */
    public static boolean hasConditions(Option<WhereClause> w) {
        if (w == null || w.isNone()) return false;
        for (WhereConstraint c : w.unwrap().getConstraints()) if (isCondition(c)) return true;
        return false;
    }

    /** The value of a size where each name that it reads is bound; null otherwise, or where an operation is not computed. */
    public static BigInteger eval(IntExpr e, Map<String, BigInteger> vals) {
        if (e instanceof IntBase) return ((IntBase) e).getIntVal().getIntVal();
        if (e instanceof IntRef) return vals.get(((IntRef) e).getName().getText());
        if (e instanceof IntBinaryOp) {
            IntBinaryOp b = (IntBinaryOp) e;
            BigInteger l = eval(b.getLeft(), vals);
            if (l == null) return null;
            BigInteger r = eval(b.getRight(), vals);
            if (r == null) return null;
            return Naming.sizeOp(b.getOp().getText(), l, r);
        }
        return null;
    }

    /** A boolean as the bindings hold it. */
    public static BigInteger valueOf(boolean b) {
        return b ? BigInteger.ONE : BigInteger.ZERO;
    }

    private static Boolean value(BoolRef r, Map<String, BigInteger> vals) {
        BigInteger v = vals.get(r.getName().getText());
        return v == null ? null : v.signum() != 0;
    }

    /** The value of a boolean static expression; null where it reads a name that is not bound. */
    public static Boolean decide(BoolExpr e, Map<String, BigInteger> vals) {
        if (e instanceof BoolBase) return ((BoolBase) e).isBoolVal();
        if (e instanceof BoolRef) return value((BoolRef) e, vals);
        if (e instanceof BoolUnaryOp) {
            Boolean v = decide(((BoolUnaryOp) e).getBoolVal(), vals);
            return v == null ? null : !v;
        }
        if (e instanceof BoolBinaryOp) {
            BoolBinaryOp b = (BoolBinaryOp) e;
            Boolean l = decide(b.getLeft(), vals), r = decide(b.getRight(), vals);
            String op = b.getOp().getText();
            if (op.equals("AND") || op.equals("\u2227")) {
                if (Boolean.FALSE.equals(l) || Boolean.FALSE.equals(r)) return false;
                return l == null || r == null ? null : true;
            }
            if (op.equals("OR") || op.equals("\u2228")) {
                if (Boolean.TRUE.equals(l) || Boolean.TRUE.equals(r)) return true;
                return l == null || r == null ? null : false;
            }
            if (l == null || r == null) return null;
            if (op.equals("IMPLIES") || op.equals("\u2192")) return !l || r;
            if (op.equals("=")) return l.equals(r);
            return null;
        }
        return null;
    }

    /**
     * Whether the condition holds at the bindings: TRUE or FALSE where every
     * name that it reads is bound and every operation computed; null
     * otherwise, and for a constraint that is not a size condition.
     */
    public static Boolean decide(WhereConstraint c, Map<String, BigInteger> vals) {
        if (c instanceof IntConstraint) {
            IntConstraint ic = (IntConstraint) c;
            BigInteger l = eval(ic.getLeft(), vals);
            if (l == null) return null;
            BigInteger r = eval(ic.getRight(), vals);
            if (r == null) return null;
            return Naming.sizeCompare(ic.getOp().getText(), l, r);
        }
        if (c instanceof BoolConstraintExpr) return decide(((BoolConstraintExpr) c).getConstraint(), vals);
        return null;
    }

    /**
     * The first size condition of the where clause that the bindings do not
     * meet: one false at them, or one whose names are all bound and that is
     * still not computed (an exponent above 4096), which is refused as a size
     * power that is not computed is (constant.tex, section "Static
     * Expressions"); null if none. A condition that reads a name not bound
     * is open, and passed over.
     */
    public static WhereConstraint firstFalse(Option<WhereClause> w, Map<String, BigInteger> vals) {
        if (w == null || w.isNone()) return null;
        for (WhereConstraint c : w.unwrap().getConstraints())
            if (unmet(c, vals)) return c;
        return null;
    }

    /** Whether the condition is false at the bindings, or closed and not computed. */
    public static boolean unmet(WhereConstraint c, Map<String, BigInteger> vals) {
        if (!isCondition(c)) return false;
        Boolean b = decide(c, vals);
        return b == null ? isClosed(c, vals) : !b;
    }

    /** Whether every name that the condition reads is bound. */
    public static boolean isClosed(WhereConstraint c, Map<String, BigInteger> vals) {
        if (c instanceof IntConstraint)
            return isClosed(((IntConstraint) c).getLeft(), vals) && isClosed(((IntConstraint) c).getRight(), vals);
        if (c instanceof BoolConstraintExpr) return isClosed(((BoolConstraintExpr) c).getConstraint(), vals);
        return false;
    }

    private static boolean isClosed(IntExpr e, Map<String, BigInteger> vals) {
        if (e instanceof IntBase) return true;
        if (e instanceof IntRef) return vals.get(((IntRef) e).getName().getText()) != null;
        if (e instanceof IntBinaryOp) return isClosed(((IntBinaryOp) e).getLeft(), vals) && isClosed(((IntBinaryOp) e).getRight(), vals);
        return false;
    }

    private static boolean isClosed(BoolExpr e, Map<String, BigInteger> vals) {
        if (e instanceof BoolBase) return true;
        if (e instanceof BoolRef) return value((BoolRef) e, vals) != null;
        if (e instanceof BoolUnaryOp) return isClosed(((BoolUnaryOp) e).getBoolVal(), vals);
        if (e instanceof BoolBinaryOp) return isClosed(((BoolBinaryOp) e).getLeft(), vals) && isClosed(((BoolBinaryOp) e).getRight(), vals);
        return false;
    }

    /** The condition as it reads at the bindings, with why it is unmet where it is not computed. */
    public static String explain(WhereConstraint c, Map<String, BigInteger> vals) {
        return show(c, vals) + (decide(c, vals) == null ? ", which is not computed" : "");
    }

    /** The values that the static arguments give the nat, int and bool parameters, by name, where an argument computes to one. */
    public static Map<String, BigInteger> bindings(List<StaticParam> params, List<StaticArg> args) {
        return new Sizes().bind(params, args).values;
    }

    /** How a size condition of a declaration stands at the static arguments of a call or a coercion. */
    public enum Standing {
        /** It holds at them, or is open and stated by a where clause around the call or the coercion. */
        MET,
        /** It is false at them, or closed and not computed. */
        FALSE,
        /** It is open, since it reads a size that is no numeral, and nothing around states it. */
        UNSTATED
    }

    /** The sizes that static arguments give the nat and int parameters of a declaration, by the parameters' names. */
    public static final class Sizes {
        /** The size of each parameter whose argument computes to a numeral, and the boolean of each whose argument has one. */
        public final Map<String, BigInteger> values = new HashMap<String, BigInteger>();
        private final Map<String, IntExpr> written = new HashMap<String, IntExpr>();
        private final Map<String, BoolExpr> writtenBooleans = new HashMap<String, BoolExpr>();

        /** These sizes with those that args give params; none more where the two differ in number. */
        public Sizes bind(List<StaticParam> params, List<StaticArg> args) {
            if (params.size() != args.size()) return this;
            Map<String, BigInteger> none = new HashMap<String, BigInteger>();
            for (int i = 0; i < params.size(); i++) {
                StaticParam p = params.get(i);
                StaticArg a = args.get(i);
                if ((NodeUtil.isNatParam(p) || NodeUtil.isIntParam(p)) && a instanceof IntArg) {
                    IntExpr e = ((IntArg) a).getIntVal();
                    written.put(p.getName().getText(), e);
                    BigInteger v = eval(e, none);
                    if (v != null) values.put(p.getName().getText(), v);
                } else if (NodeUtil.isBoolParam(p) && a instanceof BoolArg) {
                    BoolExpr e = ((BoolArg) a).getBoolArg();
                    writtenBooleans.put(p.getName().getText(), e);
                    Boolean v = decide(e, none);
                    if (v != null) values.put(p.getName().getText(), valueOf(v));
                }
            }
            return this;
        }

        /** The condition as it is read at these sizes: each parameter's name replaced by the size or boolean written for it. */
        public WhereConstraint at(WhereConstraint c) {
            if (c instanceof BoolConstraintExpr) {
                BoolConstraintExpr b = (BoolConstraintExpr) c;
                return new BoolConstraintExpr(b.getInfo(), (BoolConstraint) at(b.getConstraint()));
            }
            return substitute(c, written);
        }

        private BoolExpr at(BoolExpr e) {
            if (e instanceof BoolRef) {
                BoolExpr a = writtenBooleans.get(((BoolRef) e).getName().getText());
                return a != null ? a : e;
            }
            if (e instanceof BoolUnaryOp) {
                BoolUnaryOp u = (BoolUnaryOp) e;
                return new BoolUnaryOp(u.getInfo(), u.isParenthesized(), at(u.getBoolVal()), u.getOp());
            }
            if (e instanceof BoolBinaryOp) {
                BoolBinaryOp b = (BoolBinaryOp) e;
                return new BoolBinaryOp(b.getInfo(), b.isParenthesized(), at(b.getLeft()), at(b.getRight()), b.getOp());
            }
            return e;
        }

        /**
         * How the size condition c stands at these sizes. Where a name that c reads has no numeral here,
         * c holds only if one of the conditions stated around is written alike (trait-parameters.tex,
         * section "Where Clauses"); they are asked for only then.
         */
        public Standing standing(WhereConstraint c, Supplier<List<WhereConstraint>> stated) {
            if (unmet(c, values)) return Standing.FALSE;
            if (decide(c, values) != null) return Standing.MET;
            WhereConstraint here = at(c);
            for (WhereConstraint h : stated.get()) if (alike(h, here)) return Standing.MET;
            return Standing.UNSTATED;
        }
    }

    /** The size as written, each bound name replaced by its value. */
    public static String show(IntExpr e, Map<String, BigInteger> vals) {
        if (e instanceof IntBase) return ((IntBase) e).getIntVal().getIntVal().toString();
        if (e instanceof IntRef) {
            BigInteger v = vals.get(((IntRef) e).getName().getText());
            return v != null ? v.toString() : ((IntRef) e).getName().getText();
        }
        if (e instanceof IntBinaryOp) {
            IntBinaryOp b = (IntBinaryOp) e;
            return Naming.showSizeOp(b.getOp().getText(), show(b.getLeft(), vals), b.getLeft() instanceof IntBinaryOp,
                                     show(b.getRight(), vals), b.getRight() instanceof IntBinaryOp);
        }
        return e.toString();
    }

    public static String show(BoolExpr e, Map<String, BigInteger> vals) {
        if (e instanceof BoolBase) return ((BoolBase) e).isBoolVal() ? "true" : "false";
        if (e instanceof BoolRef) {
            Boolean v = value((BoolRef) e, vals);
            return v != null ? v.toString() : ((BoolRef) e).getName().getText();
        }
        if (e instanceof BoolUnaryOp) return "NOT " + show(((BoolUnaryOp) e).getBoolVal(), vals);
        if (e instanceof BoolBinaryOp) {
            BoolBinaryOp b = (BoolBinaryOp) e;
            return show(b.getLeft(), vals) + " " + b.getOp().getText() + " " + show(b.getRight(), vals);
        }
        return e.toString();
    }

    /** The condition as written, each bound name replaced by its value, as 0 > 0. */
    public static String show(WhereConstraint c, Map<String, BigInteger> vals) {
        if (c instanceof IntConstraint) {
            IntConstraint ic = (IntConstraint) c;
            return Naming.showSizeCondition(show(ic.getLeft(), vals), ic.getOp().getText(), show(ic.getRight(), vals));
        }
        if (c instanceof BoolConstraintExpr) return show(((BoolConstraintExpr) c).getConstraint(), vals);
        return c.toString();
    }

    /** The condition with each name that args binds replaced by its size. */
    private static WhereConstraint substitute(WhereConstraint c, Map<String, IntExpr> args) {
        if (!(c instanceof IntConstraint) || args.isEmpty()) return c;
        IntConstraint ic = (IntConstraint) c;
        return new IntConstraint(ic.getInfo(), substitute(ic.getLeft(), args), substitute(ic.getRight(), args), ic.getOp());
    }

    private static IntExpr substitute(IntExpr e, Map<String, IntExpr> args) {
        if (e instanceof IntRef) {
            IntExpr a = args.get(((IntRef) e).getName().getText());
            return a != null ? a : e;
        }
        if (e instanceof IntBinaryOp) {
            IntBinaryOp b = (IntBinaryOp) e;
            return new IntBinaryOp(b.getInfo(), b.isParenthesized(), substitute(b.getLeft(), args), substitute(b.getRight(), args), b.getOp());
        }
        return e;
    }

    /**
     * Whether two conditions are written alike once each operation on
     * numerals is computed: the same comparison of sizes written alike (P-55's
     * identity of sizes, applied to conditions).
     */
    public static boolean alike(WhereConstraint a, WhereConstraint b) {
        Map<String, BigInteger> none = new HashMap<String, BigInteger>();
        return isCondition(a) && isCondition(b) && show(fold(a), none).equals(show(fold(b), none));
    }

    private static WhereConstraint fold(WhereConstraint c) {
        if (!(c instanceof IntConstraint)) return c;
        IntConstraint ic = (IntConstraint) c;
        return new IntConstraint(ic.getInfo(), fold(ic.getLeft()), fold(ic.getRight()), ic.getOp());
    }

    private static IntExpr fold(IntExpr e) {
        if (!(e instanceof IntBinaryOp)) return e;
        IntBinaryOp b = (IntBinaryOp) e;
        IntExpr l = fold(b.getLeft()), r = fold(b.getRight());
        if (l instanceof IntBase && r instanceof IntBase) {
            BigInteger v = Naming.sizeOp(b.getOp().getText(), ((IntBase) l).getIntVal().getIntVal(),
                                         ((IntBase) r).getIntVal().getIntVal());
            if (v != null) return NodeFactory.makeIntBase(NodeUtil.getSpan(b), false,
                                                          ExprFactory.makeIntLiteralExpr(NodeUtil.getSpan(b), v));
        }
        return new IntBinaryOp(b.getInfo(), b.isParenthesized(), l, r, b.getOp());
    }
}
