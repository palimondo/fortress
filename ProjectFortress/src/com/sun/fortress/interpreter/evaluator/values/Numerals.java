package com.sun.fortress.interpreter.evaluator.values;

import com.sun.fortress.exceptions.FortressException;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.compiler.WellKnownNames;
import com.sun.fortress.interpreter.Driver;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.EvalType;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.interpreter.evaluator.types.FTypeRange;
import com.sun.fortress.interpreter.evaluator.types.FTypeTop;
import com.sun.fortress.interpreter.evaluator.types.FTypeVoid;
import com.sun.fortress.interpreter.evaluator.types.FTypeTuple;
import com.sun.fortress.interpreter.evaluator.types.FTypeObject;
import com.sun.fortress.interpreter.evaluator.types.BottomType;
import com.sun.fortress.nativeHelpers.simpleDoubleArith;
import com.sun.fortress.interpreter.evaluator.Evaluator;
import com.sun.fortress.interpreter.evaluator.LHSEvaluator;
import com.sun.fortress.interpreter.glue.Glue;
import com.sun.fortress.interpreter.evaluator.types.GenericTypeInstance;
import com.sun.fortress.interpreter.evaluator.types.LanguageTypes;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.IntArg;
import com.sun.fortress.nodes.IntBase;
import com.sun.fortress.nodes.IntBinaryOp;
import com.sun.fortress.nodes.IntConstraint;
import com.sun.fortress.nodes.IntExpr;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.WhereClause;
import com.sun.fortress.nodes.WhereConstraint;
import com.sun.fortress.nodes_util.NumeralNumbers;
import com.sun.fortress.nodes_util.SizeConditions;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.nodes.FloatLiteralExpr;
import com.sun.fortress.nodes.IntLiteralExpr;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.TypeOrPattern;
import com.sun.fortress.nodes.VarType;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.EquivalenceClass;
import com.sun.fortress.useful.Useful;
import edu.rice.cs.plt.tuple.Option;

import java.math.BigInteger;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.IdentityHashMap;
import java.util.List;
import java.util.Map;

/**
 * Walk's numerals (literals.tex, "Literals").  A numeral evaluates to its
 * default, a ZZ32, a ZZ64 or a ZZ by its value, or an RR64 with a radix point,
 * as a value that also carries the numeral's four numbers: its digit count,
 * the digits after the radix point, its radix, and its digits read as one
 * integer.  Where a place fixes a type the numeral converts there from those
 * numbers, through that type's coercion from the numeral type, generic over
 * the four numbers: the coercion's body runs once with the numbers bound, and
 * a site gives one value at each type.  A numeral's own type exists only at
 * compile time, so no value has it.  Elsewhere the numeral is its default,
 * and a binding keeps the default alone (plain).
 */
public final class Numerals {

    private Numerals() {
    }

    /** A numeral's value at its default. */
    public interface Numeral {
        Site site();
    }

    /** One numeral of the program: its four numbers, its default, and what it converts to. */
    public static final class Site {
        final int digits;
        final int fractionDigits;
        final int radix;
        final BigInteger digitValue;
        final boolean radixPoint;
        /** The numeral's kind: as written, prefix minus on one, or a folded static expression. */
        final NumeralNumbers.Kind kind;
        /** The signed exact value of an integer numeral; of a radix-point numeral, its numerator over exactDen. */
        final BigInteger signed;
        /** The denominator of a radix-point numeral's exact value, signed over denomBase^denomPower; one for an integer numeral. */
        int denomBase = 10;
        int denomPower = 0;
        FValue value;
        FValue plain;
        /** Which float types the exact value rounds to an infinity at: -1 not yet known, 0 none, 1 RR32, 2 RR32 and RR64. */
        private int infiniteAt = -1;
        private final Map<FType, FValue> converted = new HashMap<FType, FValue>();
        /** Whether this is one of a numeral coercion's four numbers, whose default is a ZZ. */
        final boolean number;
        /** This numeral at a wider default, as a join of numerals gives it (atJoin), by type. */
        private final Map<FType, FValue> redefaulted = new HashMap<FType, FValue>();

        /** The numeral of s at another default: its numbers and exact value, its own conversions. */
        Site(Site s) {
            this.digits = s.digits;
            this.fractionDigits = s.fractionDigits;
            this.radix = s.radix;
            this.digitValue = s.digitValue;
            this.radixPoint = s.radixPoint;
            this.kind = s.kind;
            this.signed = s.signed;
            this.number = s.number;
            this.denomBase = s.denomBase;
            this.denomPower = s.denomPower;
        }

        Site(NumeralNumbers x, BigInteger signed) {
            this.digits = x.n.intValue();
            this.fractionDigits = x.m.intValue();
            this.radix = x.r.intValue();
            this.digitValue = x.v;
            this.radixPoint = x.radixPoint;
            this.kind = x.kind;
            this.signed = signed;
            this.number = false;
        }

        /**
         * A quotient num/den of two integer numerals that the fold leaves, den
         * positive: a static constant whose exact value is its numerator over
         * its denominator, and whose default is a QQ.
         */
        Site(BigInteger num, int den) {
            this.digits = num.abs().toString().length();
            this.fractionDigits = 0;
            this.radix = 10;
            this.digitValue = num.abs();
            this.radixPoint = false;
            this.kind = NumeralNumbers.Kind.STATIC;
            this.signed = num;
            this.number = false;
            this.denomBase = den;
            this.denomPower = 1;
        }

        /** One of a numeral coercion's four numbers, the natural v: a static integer whose default is a ZZ. */
        Site(BigInteger v) {
            this.digits = v.toString().length();
            this.fractionDigits = 0;
            this.radix = 10;
            this.digitValue = v;
            this.radixPoint = false;
            this.kind = NumeralNumbers.Kind.STATIC;
            this.signed = v;
            this.number = true;
        }
    }

    /**
     * One of a numeral coercion's four numbers, v, as a value of its body
     * (literals.tex, "Literals"): it converts where it stands, as a folded
     * static constant does, into the type that its place fixes, from its exact
     * value, and is refused there where it does not fit; where nothing fixes a
     * type it is an exact integer, a ZZ.
     */
    static FValue number(BigInteger v) {
        Site s = new Site(v);
        s.value = new BigNumeral(v, s);
        s.plain = FBigNum.make(v);
        return s.value;
    }

    static final class IntNumeral extends FInt implements Numeral {
        private final Site site;

        IntNumeral(int x, Site s) {
            super(x);
            site = s;
        }

        public Site site() {
            return site;
        }
    }

    static final class LongNumeral extends FLong implements Numeral {
        private final Site site;

        LongNumeral(long x, Site s) {
            super(x);
            site = s;
        }

        public Site site() {
            return site;
        }
    }

    static final class BigNumeral extends FBigNum implements Numeral {
        private final Site site;

        BigNumeral(BigInteger x, Site s) {
            super(x);
            site = s;
        }

        public Site site() {
            return site;
        }
    }

    static final class FloatNumeral extends FFloat implements Numeral {
        private final Site site;

        FloatNumeral(double x, Site s) {
            super(x);
            site = s;
        }

        public Site site() {
            return site;
        }
    }

    /** A quotient of integer numerals at its default, a QQ: a Ratio object that is its site's numeral. */
    static final class QuotientNumeral extends FOrdinaryObject implements Numeral {
        private final Site site;

        QuotientNumeral(FOrdinaryObject ratio, Site s) {
            super((FTypeObject) ratio.type(), ratio.getLexicalEnv(), ratio.getSelfEnv());
            site = s;
        }

        public Site site() {
            return site;
        }
    }

    private static final Map<Object, Site> sites = new IdentityHashMap<Object, Site>();

    public static synchronized void reset() {
        sites.clear();
    }

    /** The digit part of a numeral's text, before its radix: digit-group separators and the radix point removed. */
    private static String digitPart(String text) {
        String s = text.replace("'", "").replace(" ", "");
        int under = s.indexOf('_');
        if (under >= 0) s = s.substring(0, under);
        return s.replace(".", "").replace("-", "");
    }

    private static int radixOf(String text) {
        int under = text.indexOf('_');
        if (under < 0) return 10;
        try {
            return Integer.parseInt(text.substring(under + 1).trim());
        }
        catch (NumberFormatException ex) {
            return 10;
        }
    }

    /** The value of the integer numeral x at its site. */
    public static FValue integer(IntLiteralExpr x) {
        synchronized (Numerals.class) {
            Site s = sites.get(x);
            if (s != null) return s.value;
            BigInteger v = x.getIntVal();
            s = new Site(NumeralNumbers.of(x), v);
            String byDefault = Naming.integerDefault(v);
            if (byDefault.equals("ZZ32")) {
                s.value = new IntNumeral(v.intValue(), s);
                s.plain = FInt.make(v.intValue());
            } else if (byDefault.equals("ZZ64")) {
                s.value = new LongNumeral(v.longValue(), s);
                s.plain = FLong.make(v.longValue());
            } else {
                s.value = new BigNumeral(v, s);
                s.plain = FBigNum.make(v);
            }
            sites.put(x, s);
            return s.value;
        }
    }

    /** The value of the numeral with a radix point x at its site. */
    public static FValue radixPoint(FloatLiteralExpr x) {
        synchronized (Numerals.class) {
            Site s = sites.get(x);
            if (s != null) return s.value;
            NumeralNumbers nn = NumeralNumbers.of(x);
            BigInteger v = nn.v;
            int r = nn.r.intValue();
            int m = nn.m.intValue();
            // The exact value as the node holds it, a negated numeral's magnitude negated.
            BigInteger den = BigInteger.valueOf(x.getDenomBase()).pow(x.getDenomPower());
            BigInteger num = x.getIntPart().multiply(den).add(x.getNumerator());
            if (nn.kind == NumeralNumbers.Kind.NEGATED) num = num.abs().negate();
            s = new Site(nn, num);
            s.denomBase = x.getDenomBase();
            s.denomPower = x.getDenomPower();
            double d = simpleDoubleArith.numeralToDouble(v, r, m);
            if (nn.kind == NumeralNumbers.Kind.NEGATED) d = -d;   // -0.0 keeps its sign
            s.value = new FloatNumeral(d, s);
            s.plain = FFloat.make(d);
            sites.put(x, s);
            return s.value;
        }
    }

    /** The value of the quotient x of two integer numerals that the fold leaves, once known; or null. */
    public static FValue knownQuotient(Object x) {
        synchronized (Numerals.class) {
            Site s = sites.get(x);
            return s == null ? null : s.value;
        }
    }

    /**
     * The value of the quotient x, num/den, of two integer numerals that the
     * fold leaves, whose value at its default is ratio, a QQ: a constant that
     * converts as a numeral does where a place fixes a number type, from its
     * exact value, and is ratio elsewhere (literals.tex, "Literals").  ratio
     * itself where it is not an object, or no int holds the denominator.
     */
    public static FValue quotient(Object x, BigInteger num, BigInteger den, FValue ratio) {
        if (den.signum() < 0) {
            num = num.negate();
            den = den.negate();
        }
        FType qq = libraryType("QQ");
        if (!(ratio instanceof FOrdinaryObject) || qq == null || !ratio.type().subtypeOf(qq) ||
            den.signum() == 0 || den.bitLength() > 31) return ratio;
        synchronized (Numerals.class) {
            Site s = sites.get(x);
            if (s != null) return s.value;
            s = new Site(num, den.intValue());
            s.plain = ratio;
            s.value = new QuotientNumeral((FOrdinaryObject) ratio, s);
            sites.put(x, s);
            return s.value;
        }
    }

    public static boolean isNumeral(FValue v) {
        return v instanceof Numeral;
    }

    /** Some argument is a numeral. */
    public static boolean anyNumeral(List<FValue> args) {
        for (FValue v : args) if (v instanceof Numeral) return true;
        return false;
    }

    /**
     * v is a numeral, an array literal's paste, which a place converts as it
     * converts a numeral, or a tuple that holds one.
     */
    public static boolean hasNumeral(FValue v) {
        if (v instanceof Numeral || v instanceof IUOTuple) return true;
        if (v instanceof FTuple) for (FValue e : ((FTuple) v).getVals()) if (hasNumeral(e)) return true;
        return false;
    }

    /**
     * v without its numeral: a numeral's default alone, an array literal's
     * paste the array at its default (pasteDefault), a tuple element by
     * element.
     */
    public static FValue plain(FValue v) {
        if (v instanceof Numeral) return ((Numeral) v).site().plain;
        if (v instanceof IUOTuple) return pasteDefault((IUOTuple) v);
        if (v instanceof FTuple) {
            if (!hasNumeral(v)) return v;
            return FTuple.make(plain(((FTuple) v).getVals()));
        }
        return v;
    }

    /**
     * The elements of the paste p, row by row, into out: a scalar as it is,
     * and for an element that is an array, which is pasted, a stand-in of its
     * element type (aggregate.tex, "Array Expressions"); false where an
     * array's element type is not known.
     */
    private static boolean pasteElements(IUOTuple p, List<FValue> out) {
        for (FValue v : p.getVals()) {
            if (v instanceof IUOTuple) {
                if (!pasteElements((IUOTuple) v, out)) return false;
            } else if (Glue.arrayRank(v) > 0) {
                int rank = Glue.arrayRank(v);
                FType et = rank <= 3 ? Glue.typeFromGeneric(v.type(), WellKnownNames.arrayTrait(rank),
                                                            WellKnownNames.arrayElementTypeName) : null;
                if (et == null) return false;
                out.add(new DummyValue(et));
            } else out.add(v);
        }
        return true;
    }

    /**
     * An array literal's paste where no type fixes its element type: the
     * library array of the narrowest type that holds its elements (meet),
     * each numeral converted into it, or of their join where none is
     * narrowest (aggregate.tex, "Array Expressions"), an element that is an
     * array pasted; the paste itself where the array cannot be built.
     */
    static FValue pasteDefault(IUOTuple p) {
        List<FValue> es = new ArrayList<FValue>();
        if (!pasteElements(p, es) || es.isEmpty()) return p;
        FType t = meet(es, null);
        if (t == null) {
            List<FType> ts = new ArrayList<FType>(es.size());
            for (FValue e : es) ts.add(LanguageTypes.traitOf(plain(e).type()));
            java.util.Set<FType> j = FType.joinTypes(ts);
            t = j.size() == 1 ? j.iterator().next() : FTypeTop.ONLY;
        }
        try {
            return LHSEvaluator.libraryArrayAt(p, t, p.at);
        }
        catch (FortressException ex) {
            return p;
        }
    }

    /**
     * v at its default where a place takes the default as the value it
     * binds, as plain gives it, and refused there where v is a numeral with
     * a radix point whose exact value rounds to an infinity at RR64, its
     * default, as a place of type RR64 refuses it (literals.tex, "Literals").
     */
    public static FValue atDefault(FValue v) {
        if (v instanceof FloatNumeral && ((Numeral) v).site().radixPoint && infiniteAt(((Numeral) v).site()) == 2) {
            return error(errorMsg("The numeral ", ((Numeral) v).site().digitValue, " with ",
                                  ((Numeral) v).site().fractionDigits,
                                  " digits after its radix point rounds to an infinity at RR64, its default"));
        }
        return plain(v);
    }

    /**
     * The value v of a join whose results are the numerals results (an if,
     * case, typecase, label or try, read from the tree), where v is the
     * numeral of the result that ran: that numeral at the narrowest default
     * that holds every result, so that a place that fixes no type binds it
     * there, as a type parameter that numerals alone fix takes the
     * narrowest default of them all (inference.tex, "A Numeral Whose
     * Conversions Tie"); a place that fixes a type still converts it from
     * its exact value.  Where the results are tuples, v's elements so, each
     * with the results at its position.  A result that is no literal is a
     * quotient of integer numerals that the fold left, whose default is QQ.
     * v itself where results is null, or some result is a tuple and another
     * is not.
     */
    public static FValue atJoin(FValue v, List<com.sun.fortress.nodes.Expr> results) {
        if (results == null || !hasNumeral(v)) return v;
        if (v instanceof FTuple) {
            List<FValue> es = ((FTuple) v).getVals(), at = new ArrayList<FValue>(es.size());
            for (int i = 0; i < es.size(); i++)
                at.add(atJoin(es.get(i), Evaluator.numeralResultsAt(results, i, es.size())));
            return FTuple.make(at);
        }
        if (!(v instanceof Numeral)) return v;
        int own = defaultRank((Numeral) v), widest = own;
        Numeral wide = null;
        for (com.sun.fortress.nodes.Expr r : results) {
            if (r instanceof com.sun.fortress.nodes.TupleExpr) return v;
            FValue n = r instanceof IntLiteralExpr ? integer((IntLiteralExpr) r)
                       : r instanceof FloatLiteralExpr ? radixPoint((FloatLiteralExpr) r) : null;
            int k = n instanceof Numeral ? defaultRank((Numeral) n) : QUOTIENT_RANK;
            if (k > widest) {
                widest = k;
                wide = n instanceof Numeral ? (Numeral) n : null;
            }
        }
        if (widest == own) return v;
        FType t = wide != null ? wide.site().plain.type() : libraryType("QQ");
        return t == null ? v : atDefaultOf((Numeral) v, t);
    }

    /** The numeral v at the default type t of a wider numeral: its own site, its default converted exactly. */
    private static FValue atDefaultOf(Numeral v, FType t) {
        Site s = v.site();
        synchronized (s) {
            FValue known = s.redefaulted.get(t);
            if (known != null) return known;
        }
        FValue p = exactAt(t, s);
        if (p == null) return (FValue) v;
        Site c = new Site(s);
        c.plain = p;
        if (p instanceof FFloat) c.value = new FloatNumeral(((FFloat) p).getFloat(), c);
        else if (p instanceof FLong) c.value = new LongNumeral(((FLong) p).getLong(), c);
        else if (p instanceof FBigNum) c.value = new BigNumeral(((FBigNum) p).getBigInteger(), c);
        else if (p instanceof FOrdinaryObject) c.value = new QuotientNumeral((FOrdinaryObject) p, c);
        else return (FValue) v;
        synchronized (s) {
            s.redefaulted.put(t, c.value);
        }
        return c.value;
    }

    /** args with each array literal's paste the array at its default (pasteDefault). */
    public static List<FValue> pastesAtDefault(List<FValue> args) {
        List<FValue> l = null;
        for (int j = 0; j < args.size(); j++) {
            if (!(args.get(j) instanceof IUOTuple)) continue;
            if (l == null) l = new ArrayList<FValue>(args);
            l.set(j, pasteDefault((IUOTuple) args.get(j)));
        }
        return l == null ? args : l;
    }

    public static List<FValue> plain(List<FValue> args) {
        boolean any = false;
        for (FValue v : args) if (hasNumeral(v)) any = true;
        if (!any) return args;
        List<FValue> l = new ArrayList<FValue>(args.size());
        for (FValue v : args) l.add(plain(v));
        return l;
    }

    private static Environment library() {
        return Driver.getFortressLibrary();
    }

    private static FType libraryType(String name) {
        try {
            return library().getRootTypeNull(name);
        }
        catch (RuntimeException ex) {
            return null;
        }
    }

    /**
     * The type of an integer type that FortressBuiltin declares, NN32, ZZ8, ZZ16, NN8 or NN16, so that
     * FortressLibrary's root types do not hold it; or null, for another name or where it is not loaded.
     */
    private static FType builtinIntegerType(String n) {
        try {
            if (n.equals("NN32")) return FNN32.ZERO.type();
            if (n.equals("ZZ8")) return FZZ8.ZERO.type();
            if (n.equals("ZZ16")) return FZZ16.ZERO.type();
            if (n.equals("NN8")) return FNN8.ZERO.type();
            if (n.equals("NN16")) return FNN16.ZERO.type();
            return null;
        }
        catch (RuntimeException ex) {
            return null;
        }
    }

    /** The numeral's own type, NaturalNumeral or RadixPointNumeral, or null where the library has none. */
    public static FType numeralType(FValue v) {
        // The static numerals: a numeral's type exists only at compile time, so
        // no value has it when the program runs.
        return null;
    }

    /** v is a numeral whose own type fits t as it is. */
    public static boolean fitsAsIs(FType t, FValue v) {
        FType nt = numeralType(v);
        return nt != null && !(t instanceof BottomType) && nt.subtypeOf(t);
    }

    /**
     * Which of the float types the exact value of the site's numeral, as
     * written or folded, rounds to an infinity at: 0 none, 1 RR32 alone, 2
     * RR32 and RR64.
     */
    private static int infiniteAt(Site s) {
        // the answer is one for the site, so a read of it needs no lock
        int known = s.infiniteAt;
        if (known >= 0) return known;
        synchronized (s) {
            if (s.infiniteAt < 0) {
                BigInteger mag = s.signed.abs();
                // a magnitude below 2^127 rounds to a finite float
                if (mag.bitLength() <= 127) s.infiniteAt = 0;
                else if (!Float.isInfinite(simpleDoubleArith.numeralToFloat(mag, s.denomBase, s.denomPower))) s.infiniteAt = 0;
                else s.infiniteAt = Double.isInfinite(simpleDoubleArith.numeralToDouble(mag, s.denomBase, s.denomPower)) ? 2 : 1;
            }
            return s.infiniteAt;
        }
    }

    /**
     * Whether v is a numeral with a radix point, as written or folded, t is
     * the library's RR64, the type of v's default, and v's exact value
     * rounds to an infinity there: at a place that fixes RR64 such a numeral
     * is refused as at any other type (literals.tex, "Literals"), though its
     * default is an RR64.  FType.typeMatch asks, so that the place looks for
     * a coercion, and inRange finds none.
     */
    public static boolean roundsToInfinityAsItIs(FType t, FValue v) {
        if (!(v instanceof FloatNumeral)) return false;
        if (t != v.type() && !(t.getName().equals("RR64") && t == libraryType("RR64"))) return false;
        return infiniteAt(((Numeral) v).site()) == 2;
    }

    /** RR32's type, which FortressBuiltin declares, as NN32's; or null. */
    private static FType rr32Type() {
        try {
            return FRR32.ZERO.type();
        }
        catch (RuntimeException ex) {
            return null;
        }
    }

    /**
     * Whether the numeral v is inside the range of target, where target is
     * one of the library's integer types, or rounds to a finite value there,
     * where target is the library's RR64 or RR32 (literals.tex, "Literals": a
     * numeral that rounds to an infinity is refused); true for every other
     * type.
     */
    static boolean inRange(FType target, FValue v) {
        Site s = ((Numeral) v).site();
        String n = target.getName();
        if (n.equals("RR64") || n.equals("RR32")) {
            if (target != (n.equals("RR32") ? rr32Type() : libraryType(n))) return true;
            return infiniteAt(s) < (n.equals("RR64") ? 2 : 1);
        }
        Naming.IntegerRange range = Naming.integerRange(n);
        if (range == null) return true;
        FType builtin = builtinIntegerType(n);
        if (target != (builtin != null ? builtin : libraryType(n))) return true;
        return range.holds(s.radixPoint ? s.digitValue : s.signed);
    }

    /** The numeral v converted to target by its coercion c, one value for its site at each type. */
    static FValue converted(FValue v, FType target, SingleFcn c) {
        Site s = ((Numeral) v).site();
        synchronized (s) {
            FValue r = s.converted.get(target);
            if (r == null) {
                r = convert(target, s, c);
                s.converted.put(target, r);
            }
            return r;
        }
    }

    private static final java.util.Set<String> NUMBER_TYPES = new java.util.HashSet<String>(java.util.Arrays.asList(
        "ZZ32", "ZZ64", "NN32", "NN64", "ZZ", "QQ", "RR64", "RR32", "ZZ8", "ZZ16", "NN8", "NN16"));

    /** Whether t is one of the library's twelve number types, whose names no program may declare. */
    public static boolean isLibraryNumber(FType t) {
        return NUMBER_TYPES.contains(t.getName());
    }

    /**
     * Whether target, a type that is not one of the library's number types,
     * declares a coercion from the type of the numeral v.  Its where clause
     * may take one numeral and refuse another of the same default, which the
     * dispatch caches' key does not tell apart.  A folded static expression
     * reaches such a type only as its default, so never by such a coercion.
     */
    static boolean ownCoercionFrom(FType target, FValue v) {
        // A coercion's number has a ZZ default whatever its value, so the key
        // does not hold whether it fits a narrower number type.
        if (v instanceof Numeral && ((Numeral) v).site().number) return isLibraryNumber(target);
        if (!(v instanceof Numeral) || isStaticExpression(v) || isLibraryNumber(target)) return false;
        return !Coercions.numeralCoercions(target, ((Numeral) v).site().radixPoint).isEmpty();
    }

    /** Whether v is the value of a folded static expression, not a numeral as written. */
    public static boolean isStaticExpression(FValue v) {
        return v instanceof Numeral && ((Numeral) v).site().kind == NumeralNumbers.Kind.STATIC;
    }

    /**
     * The coercion to target that is generic over the numeral v's four
     * numbers, where its where clause holds at them; or null. For a negative
     * constant at a program's own type, also null where the type's prefix
     * minus does not apply to the coercion's result. The conversion runs here,
     * once for the site and the type, so that a refusal is known.
     */
    static SingleFcn numeralCoercion(FType target, FValue v) {
        Site s = ((Numeral) v).site();
        for (FGenericFunction g : Coercions.numeralCoercions(target, s.radixPoint)) {
            if (!whereHolds(target, g.getFnDecl(), numbers(g.getFnDecl(), s))) continue;
            synchronized (s) {
                if (!s.converted.containsKey(target)) {
                    FValue r = convert(target, s, g);
                    if (r == null) return null;
                    s.converted.put(target, r);
                }
            }
            return g;
        }
        return null;
    }

    /**
     * The four numbers by the names the coercion's parameter type gives them:
     * NaturalNumeral[\n, r, v\] or RadixPointNumeral[\n, m, r, v\]. A numeral
     * has no sign: v is the numeral's digits read as one integer.
     */
    private static Map<String, BigInteger> numbers(FnDecl fd, Site s) {
        Map<String, BigInteger> m = new HashMap<String, BigInteger>();
        Type pt = (Type) fd.getHeader().getParams().get(0).getIdType().unwrap();
        List<StaticArg> args = ((TraitType) pt).getArgs();
        BigInteger last = s.digitValue;
        BigInteger[] ns = s.radixPoint
            ? new BigInteger[] { BigInteger.valueOf(s.digits), BigInteger.valueOf(s.fractionDigits), BigInteger.valueOf(s.radix), last }
            : new BigInteger[] { BigInteger.valueOf(s.digits), BigInteger.valueOf(s.radix), last };
        for (int i = 0; i < args.size() && i < ns.length; i++) {
            StaticArg a = args.get(i);
            if (a instanceof IntArg && ((IntArg) a).getIntVal() instanceof IntRef)
                m.put(((IntRef) ((IntArg) a).getIntVal()).getName().getText(), ns[i]);
        }
        return m;
    }

    /**
     * Whether each size condition of the coercion's where clause holds at the
     * four numbers and at the sizes of the coercion's type, the target's
     * (SizeConditions); a condition still open is passed over.
     */
    private static boolean whereHolds(FType target, FnDecl fd, final Map<String, BigInteger> numbers) {
        Option<WhereClause> w = fd.getHeader().getWhereClause();
        if (!SizeConditions.hasConditions(w)) return true;
        final Map<String, BigInteger> sizes = target.getWithin() == null ? null : EvalType.sizesOf(target.getWithin());
        Map<String, BigInteger> vals = new java.util.AbstractMap<String, BigInteger>() {
            @Override public BigInteger get(Object k) {
                BigInteger v = numbers.get(k);
                return v != null || sizes == null ? v : sizes.get(k);
            }
            @Override public java.util.Set<Map.Entry<String, BigInteger>> entrySet() { return numbers.entrySet(); }
        };
        return SizeConditions.firstFalse(w, vals) == null;
    }

    /**
     * The coercion's body, run once with the four numbers bound as numbers
     * that convert where they stand (number), and the coercion's type's own
     * static parameters bound to target's; its parameter is bound to no
     * numeral value, since none exists. A number that it returns converts at
     * target, the coercion's result type, as at a declared return type. For a negative
     * constant at a program's own type, the type's own prefix minus on the
     * result; null where it does not apply.
     */
    private static FValue convert(FType target, Site s, SingleFcn c) {
        FGenericFunction g = (FGenericFunction) c;
        FnDecl fd = g.getFnDecl();
        boolean library = isLibraryNumber(target);
        // A folded constant at a library type, a negative constant among them,
        // converts from its exact value (P-173): only a numeral as written
        // reaches a numeral coercion. At a program's type a negative constant
        // is the type's own minus on the coercion of its magnitude (P-174).
        if (library && s.kind != NumeralNumbers.Kind.WRITTEN) return exactAt(target, s);
        boolean minusAfter = s.kind == NumeralNumbers.Kind.NEGATED;
        Map<String, BigInteger> vals = numbers(fd, s);
        Environment clenv = g.getEnv().extendAt(fd);
        List<StaticParam> sps = fd.getHeader().getStaticParams();
        if (target instanceof GenericTypeInstance) {
            List<FType> targs = ((GenericTypeInstance) target).getTypeParams();
            for (int i = 0; i < targs.size() && i < sps.size(); i++) clenv.putType(NodeUtil.getName(sps.get(i)), targs.get(i));
        }
        for (Map.Entry<String, BigInteger> e : vals.entrySet()) clenv.putValue(e.getKey(), number(e.getValue()));
        clenv.bless();
        Environment penv = clenv.extendAt(fd);
        penv.putValue(NodeUtil.nameString(fd.getHeader().getParams().get(0).getName()), FVoid.V);
        penv.bless();
        FValue r = new Evaluator(penv).eval(fd.getBody().unwrap());
        // A number that the body returns as it is converts at the result type.
        if (r instanceof Numeral && ((Numeral) r).site().number) r = atReturn(target, r);
        if (minusAfter) {
            Environment within = target.getWithin();
            // walk keys a prefix operator by its fixity (OprUtil.fixityDecorator)
            FValue minus = within == null ? null : within.getTopLevel().getRootValueNull("prefix -");
            if (minus == null && within != null) minus = within.getTopLevel().getRootValueNull("-");
            if (!(minus instanceof Fcn)) return null;
            try {
                r = ((Fcn) minus).applyToArgs(r);
            } catch (FortressException ex) {
                return null;
            }
            if (!target.typeMatch(r)) return null;
        }
        return r;
    }

    /**
     * A folded constant's exact value at one of the library's number types:
     * exactly into an integer type or QQ, by one rounding into RR64 or RR32,
     * a negated zero IEEE's negative zero; null for a value the type cannot
     * hold exactly, a fraction at an integer type, which the range check and
     * the coercions' kinds already exclude.
     */
    private static FValue exactAt(FType target, Site s) {
        BigInteger num = s.signed;
        BigInteger den = BigInteger.valueOf(s.denomBase).pow(s.denomPower);
        String n = target.getName();
        if (n.equals("RR64") || n.equals("RR32")) {
            // the magnitude rounded once, then negated, as rounding to nearest is
            // symmetric; a negated zero is IEEE's negative zero
            BigInteger mag = num.abs();
            boolean neg = num.signum() < 0 || (s.kind == NumeralNumbers.Kind.NEGATED && num.signum() == 0);
            if (n.equals("RR64")) {
                double d = simpleDoubleArith.numeralToDouble(mag, s.denomBase, s.denomPower);
                return FFloat.make(neg ? -d : d);
            }
            float f = simpleDoubleArith.numeralToFloat(mag, s.denomBase, s.denomPower);
            return FRR32.make(neg ? -f : f);
        }
        if (n.equals("QQ")) {
            BigInteger g = num.gcd(den);
            if (g.signum() == 0) g = BigInteger.ONE;
            FValue ratio = library().getRootValueNull("Ratio");
            if (!(ratio instanceof Fcn)) return null;
            List<FValue> args = new ArrayList<FValue>(2);
            args.add(FBigNum.make(num.divide(g)));
            args.add(FBigNum.make(den.divide(g)));
            return ((Fcn) ratio).applyToArgs(args);
        }
        if (!den.equals(BigInteger.ONE)) return null;
        if (n.equals("ZZ32")) return FInt.make(num.intValue());
        if (n.equals("ZZ64")) return FLong.make(num.longValue());
        if (n.equals("NN32")) return FNN32.make(num.intValue());
        if (n.equals("NN64")) return FNN64.make(num.longValue());
        if (n.equals("ZZ8")) return FZZ8.make(num.intValue());
        if (n.equals("ZZ16")) return FZZ16.make(num.intValue());
        if (n.equals("NN8")) return FNN8.make(num.intValue());
        if (n.equals("NN16")) return FNN16.make(num.intValue());
        if (n.equals("ZZ")) return FBigNum.make(num);
        return null;
    }

    /**
     * The quotient num/den of two integer numerals that the fold left as
     * written, at t where t is the library's RR64 or RR32: its exact value
     * rounded once there (literals.tex, "Literals"); null at any other type,
     * for a zero denominator and for one that no int holds.
     */
    public static FValue quotientAt(FType t, BigInteger num, BigInteger den) {
        String n = t.getName();
        boolean r64 = n.equals("RR64") && t == libraryType("RR64");
        boolean r32 = n.equals("RR32") && t == rr32Type();
        if (!r64 && !r32) return null;
        if (den.signum() == 0 || den.abs().bitLength() > 31) return null;
        boolean neg = num.signum() * den.signum() < 0;
        BigInteger mag = num.abs();
        int d = den.abs().intValue();
        if (r64) {
            double x = simpleDoubleArith.numeralToDouble(mag, d, 1);
            return FFloat.make(neg ? -x : x);
        }
        float f = simpleDoubleArith.numeralToFloat(mag, d, 1);
        return FRR32.make(neg ? -f : f);
    }

    /**
     * The value a function declared with the return type range answers, where
     * its body's value is v: a numeral converted where range fixes a type, as
     * a binding converts it, and refused there where it does not convert;
     * without a declared return type, its default.
     */
    public static FValue atReturn(FType range, FValue v) {
        if (!hasNumeral(v)) return v;
        if (range != null && !range.typeMatch(v)) {
            FValue c = Coercions.coerce(range, v);
            if (c == null) {
                return error(errorMsg("Type mismatch returning ", v, " (type ", v.type(), ") at the declared return type ", range));
            }
            return c;
        }
        return plain(v);
    }

    /** A value beside a numeral in a call: its position, and the type of it that takes the numeral. */
    static final class Beside {
        final int at;
        final FType type;
        Beside(int at, FType type) {
            this.at = at;
            this.type = type;
        }
    }

    /**
     * For each of args that is a numeral, the values beside it whose types
     * take it, as the checker finds them (Functionals.besideValues): those on
     * its left before those on its right, the nearest first.  A value's type
     * is its own, or, where that declares no coercion from a numeral, the
     * one narrowest above it that does.  ownCoercion[0] is set where the
     * answer rests on a program's own coercion (ownCoercionFrom).
     */
    static List<List<Beside>> besideValues(List<FValue> args, boolean[] ownCoercion) {
        int n = args.size();
        List<List<Beside>> res = new ArrayList<List<Beside>>(n);
        for (int i = 0; i < n; i++) {
            List<Beside> values = new ArrayList<Beside>();
            res.add(values);
            if (!isNumeral(args.get(i))) continue;
            for (int k = 1; k < n; k++) {
                int j = k <= i ? i - k : k;
                FType t = taking(args.get(j), args.get(i), ownCoercion);
                if (t != null) values.add(new Beside(j, t));
            }
        }
        return res;
    }

    /** The type of the value v that takes the numeral n, or null; none where v is a numeral. */
    static FType taking(FValue v, FValue n, boolean[] ownCoercion) {
        if (isNumeral(v)) return null;
        FType own = LanguageTypes.traitOf(v.type());
        if (takes(own, n, ownCoercion)) return own;
        if (!Coercions.numeralCoercions(own, true).isEmpty() || !Coercions.numeralCoercions(own, false).isEmpty()) return null;
        List<FType> above = new ArrayList<FType>();
        for (FType t : own.getTransitiveExtends()) {
            if (t != own && !(t instanceof FTypeTop) && takes(t, n, ownCoercion)) above.add(t);
        }
        for (FType t : above) {
            boolean narrowest = true;
            for (FType u : above) if (!t.subtypeOf(u)) narrowest = false;
            if (narrowest) return t;
        }
        return null;
    }

    private static boolean takes(FType t, FValue n, boolean[] ownCoercion) {
        if (ownCoercionFrom(t, n)) ownCoercion[0] = true;
        return Coercions.coercionFor(t, n) != null;
    }

    /** The rank of a quotient's default, QQ, among the defaults (defaultRank). */
    private static final int QUOTIENT_RANK = 3;

    /**
     * The rank of a numeral's default among ZZ32, ZZ64, ZZ, QQ and RR64, the
     * order in which each holds the one before; an RR64 is narrowest where a
     * numeral has a radix point.
     */
    private static int defaultRank(Numeral v) {
        FValue p = v.site().plain;
        if (p instanceof FInt) return 0;
        if (p instanceof FLong) return 1;
        if (p instanceof FBigNum) return 2;
        if (v instanceof QuotientNumeral) return QUOTIENT_RANK;
        return 4;
    }

    /** The type of a numeral's default: a quotient's is the trait QQ, whose values are Ratio objects. */
    private static FType defaultType(Numeral v) {
        if (v instanceof QuotientNumeral) {
            FType qq = libraryType("QQ");
            if (qq != null) return qq;
        }
        return v.site().plain.type();
    }

    /**
     * The narrowest type that holds every value of vals, the arguments at
     * the positions of one type parameter or the elements of an aggregate
     * that no type fixes, by one rule (inference.tex, "The Static Arguments
     * of a Call" and "A Numeral Whose Conversions Tie"): of numerals alone,
     * the narrowest default that holds them all, an RR64 where one is an
     * RR64; beside a value that is not a numeral, the narrowest of the
     * types of those values and the types they coerce into that each of
     * them is or coerces into and into which each numeral converts from its
     * exact value (P-74, P-173), and where such types tie, the numerals'
     * default where it is one of them; of typed values alone, the narrowest
     * of those types that each of them is or coerces into.  Null where vals
     * are empty, or where no type is narrowest; within is the environment
     * whose coercions also count.
     */
    public static FType meet(List<FValue> vals, Environment within) {
        Numeral widest = null;
        List<FValue> typed = new ArrayList<FValue>();
        for (FValue v : vals) {
            if (v instanceof Numeral) {
                if (widest == null || defaultRank((Numeral) v) > defaultRank(widest)) widest = (Numeral) v;
            } else typed.add(v);
        }
        if (widest == null && typed.isEmpty()) return null;
        if (typed.isEmpty()) return defaultType(widest);
        java.util.LinkedHashSet<FType> candidates = new java.util.LinkedHashSet<FType>();
        for (FValue v : typed) {
            // its supertypes too: a value of the library's QQ is a Ratio, whose trait QQ takes a numeral
            FType vt = LanguageTypes.traitOf(v.type());
            candidates.add(vt);
            candidates.addAll(vt.getTransitiveExtends());
            candidates.addAll(Coercions.coercionTargets(v, within));
        }
        List<FType> admitted = new ArrayList<FType>();
        for (FType c : candidates) {
            if (c instanceof BottomType || c instanceof FTypeTop) continue;
            boolean all = true;
            for (FValue v : vals) {
                if (!Coercions.admits(c, v)) {
                    all = false;
                    break;
                }
            }
            if (all) admitted.add(c);
        }
        FType best = null;
        for (FType c : admitted) {
            boolean narrower = true;
            for (FType d : admitted) {
                if (d != c && !c.subtypeOf(d) && !Coercions.convertsInto(c, d)) {
                    narrower = false;
                    break;
                }
            }
            if (narrower) {
                if (best != null && best != c) return null;
                best = c;
            }
        }
        if (best != null || widest == null) return best;
        // A tie that a numeral makes reads it at its default: where the
        // narrowest types that hold every value tie, and its default is one
        // of them, they meet there (inference.tex, "A Numeral Whose
        // Conversions Tie"): [k 2.5] for k: ZZ32 at RR64, of QQ and RR64.
        FType d = defaultType(widest);
        if (!admitted.contains(d)) return null;
        for (FType c : admitted) {
            boolean below = c != d && (c.subtypeOf(d) || Coercions.convertsInto(c, d));
            boolean above = d.subtypeOf(c) || Coercions.convertsInto(d, c);
            if (below && !above) return null;
        }
        return d;
    }

    /**
     * The value that inference reads for v at the type t that meet found: a
     * numeral at its default where t is its default's type, else a stand-in
     * of type t, since a converted value can be of an object type below t,
     * as QQ's values are Ratio objects; any other value as it is.
     */
    private static FValue metAt(FType t, FValue v) {
        if (!(v instanceof Numeral)) return v;
        if (t == ((Numeral) v).site().plain.type()) return ((Numeral) v).site().plain;
        return new DummyValue(t);
    }

    /**
     * The name of the type parameter of sps that the declared type ty is as
     * a whole, or null.
     */
    static String wholeTypeParam(Type ty, List<StaticParam> sps) {
        if (!(ty instanceof VarType)) return null;
        String n = NodeUtil.nameString(((VarType) ty).getName());
        for (StaticParam sp : sps) if (NodeUtil.isTypeParam(sp) && NodeUtil.getName(sp).equals(n)) return n;
        return null;
    }

    /**
     * Adds to byParam each position at which the value v stands at the
     * declared type ty as a whole type parameter: v itself, or where ty is
     * a tuple type and v a tuple of its size, each element of v at its
     * element type; a position is the argument's index and the element's,
     * -1 for the argument itself.
     */
    private static void positions(FValue v, Type ty, int arg, List<StaticParam> sps,
                                  Map<String, List<int[]>> byParam) {
        String n = wholeTypeParam(ty, sps);
        if (n != null) {
            List<int[]> l = byParam.get(n);
            if (l == null) byParam.put(n, l = new ArrayList<int[]>());
            l.add(new int[] { arg, -1 });
            return;
        }
        if (!(ty instanceof TupleType) || !(v instanceof FTuple)) return;
        TupleType tt = (TupleType) ty;
        List<Type> ets = tt.getElements();
        List<FValue> vals = ((FTuple) v).getVals();
        if (tt.getVarargs().isSome() || !tt.getKeywords().isEmpty() || ets.size() != vals.size()) return;
        for (int k = 0; k < ets.size(); k++) {
            String m = wholeTypeParam(ets.get(k), sps);
            if (m == null) continue;
            List<int[]> l = byParam.get(m);
            if (l == null) byParam.put(m, l = new ArrayList<int[]>());
            l.add(new int[] { arg, k });
        }
    }

    private static FValue at(List<FValue> args, int[] pos) {
        FValue a = args.get(pos[0]);
        return pos[1] < 0 ? a : ((FTuple) a).getVals().get(pos[1]);
    }

    /**
     * The arguments a generic call infers its static arguments from.  The
     * values at the positions of one type parameter that is their whole
     * declared type meet by one rule (meet), whether each is an argument at
     * a parameter, at a varargs parameter or an element of a tuple at a
     * tuple parameter, and each numeral among them is read as its
     * conversion into the type they meet at, which inference then finds for
     * the type parameter: the narrowest default of numerals alone, the type
     * of a value beside them that each converts into.  Every other numeral
     * is read at its default.  The call itself receives the numerals, which
     * convert at the instance's parameters.
     */
    public static List<FValue> forInference(List<FValue> args, GenericFunctionOrMethod g) {
        if (!anyNumeral(args)) {
            boolean inTuple = false;
            for (FValue a : args) if ((a instanceof FTuple || a instanceof IUOTuple) && hasNumeral(a)) inTuple = true;
            if (!inTuple) return args;
        }
        List<FValue> res = plain(args);
        List<Param> params;
        List<StaticParam> sps;
        try {
            params = g.getParams();
            sps = g.getStaticParams();
        }
        catch (RuntimeException ex) {
            return res;
        }
        if (params == null || sps == null || params.isEmpty()) return res;
        Map<String, List<int[]>> byParam = new HashMap<String, List<int[]>>();
        Param last = params.get(params.size() - 1);
        boolean varargs = NodeUtil.isVarargsParam(last);
        if (params.size() == 1 && args.size() != 1 && !varargs) {
            // the arguments are the elements of the one parameter's tuple
            Option<TypeOrPattern> ot = last.getIdType();
            if (ot.isNone() || !(ot.unwrap() instanceof Type)) return res;
            FValue whole = FTuple.make(args);
            Map<String, List<int[]>> inTuple = new HashMap<String, List<int[]>>();
            positions(whole, (Type) ot.unwrap(), 0, sps, inTuple);
            for (Map.Entry<String, List<int[]>> e : inTuple.entrySet()) {
                List<int[]> l = new ArrayList<int[]>();
                for (int[] p : e.getValue()) if (p[1] >= 0) l.add(new int[] { p[1], -1 });
                byParam.put(e.getKey(), l);
            }
        } else {
            if (varargs ? args.size() < params.size() - 1 : args.size() != params.size()) return res;
            for (int j = 0; j < args.size(); j++) {
                Param p = j < params.size() ? params.get(j) : last;
                Type ty;
                if (NodeUtil.isVarargsParam(p)) ty = p.getVarargsType().unwrap();
                else {
                    Option<TypeOrPattern> ot = p.getIdType();
                    if (ot.isNone() || !(ot.unwrap() instanceof Type)) continue;
                    ty = (Type) ot.unwrap();
                }
                positions(args.get(j), ty, j, sps, byParam);
            }
        }
        Environment within = g instanceof Fcn ? ((Fcn) g).getWithin() : null;
        for (List<int[]> group : byParam.values()) {
            List<FValue> vals = new ArrayList<FValue>(group.size());
            for (int[] p : group) vals.add(at(args, p));
            FType t = meet(vals, within);
            if (t == null) continue;
            for (int[] p : group) {
                FValue m = metAt(t, at(args, p));
                if (p[1] < 0) res.set(p[0], m);
                else {
                    List<FValue> es = new ArrayList<FValue>(((FTuple) res.get(p[0])).getVals());
                    es.set(p[1], m);
                    res.set(p[0], FTuple.make(es));
                }
            }
        }
        return res;
    }

    /**
     * The dispatch caches' key of an argument list: each argument's type, and
     * for a numeral the bottom type, its default's type, its own type and its
     * range, so that a numeral and a value of its default type have different
     * keys, and so do two numerals of one default that an unsigned type of
     * its width holds and does not, and a negative constant and a numeral.
     */
    public static final class Keys implements EquivalenceClass<List<FValue>, List<FType>> {
        public int compare(List<FValue> x, List<FType> y) {
            int k = 0;
            int ly = y.size();
            for (FValue v : x) {
                if (v instanceof Numeral) {
                    int c = cmp(BottomType.ONLY, y, k++, ly);
                    if (c != 0) return c;
                    c = cmp(v.type(), y, k++, ly);
                    if (c != 0) return c;
                    c = cmp(numeralKey(v), y, k++, ly);
                    if (c != 0) return c;
                    c = cmp(rangeKey(v), y, k++, ly);
                    if (c != 0) return c;
                    c = cmp(smallRangeKey(v), y, k++, ly);
                    if (c != 0) return c;
                } else {
                    int c = cmp(keyType(v), y, k++, ly);
                    if (c != 0) return c;
                }
            }
            return k < ly ? -1 : 0;
        }

        private static int cmp(FType t, List<FType> y, int k, int ly) {
            if (k >= ly) return 1;
            return t.compareTo(y.get(k));
        }

        public int compareRightKeys(List<FType> x, List<FType> y) {
            return FValue.asTypesList.compareRightKeys(x, y);
        }

        public int compareLeftKeys(List<FValue> x, List<FValue> y) {
            return compareRightKeys(translate(x), translate(y));
        }

        public List<FType> translate(List<FValue> x) {
            List<FType> l = new ArrayList<FType>(x.size());
            for (FValue v : x) {
                if (v instanceof Numeral) {
                    l.add(BottomType.ONLY);
                    l.add(v.type());
                    l.add(numeralKey(v));
                    l.add(rangeKey(v));
                    l.add(smallRangeKey(v));
                } else l.add(keyType(v));
            }
            return l;
        }
    }

    public static final Keys keys = new Keys();

    private static FType numeralKey(FValue v) {
        FType t = numeralType(v);
        return t != null ? t : v.type();
    }

    /**
     * Whether the integer numeral v lies in the range of the unsigned type of
     * its default's width, NN32 for a ZZ64 default and NN64 for a ZZ default,
     * as the bottom type, else the top type; and for a numeral that rounds to
     * an infinity at RR32 alone the void type, at RR32 and RR64 the range
     * type: the parts of a numeral's dispatch that its default's type does
     * not fix (inRange).  For a negative integer constant, which no unsigned
     * type holds whatever its width, the pair of that key.
     */
    private static FType rangeKey(FValue v) {
        Site s = ((Numeral) v).site();
        int inf = infiniteAt(s);
        FType key;
        if (inf > 0) key = inf == 1 ? FTypeVoid.ONLY : FTypeRange.ONLY;
        else {
            BigInteger d = s.digitValue;
            boolean fits = v instanceof LongNumeral ? Naming.integerRange("NN32").holds(d)
                           : v instanceof BigNumeral ? Naming.integerRange("NN64").holds(d) : true;
            key = fits ? BottomType.ONLY : FTypeTop.ONLY;
        }
        if (s.radixPoint || s.signed == null || s.signed.signum() >= 0) return key;
        List<FType> pair = new ArrayList<FType>(2);
        pair.add(key);
        pair.add(key);
        return FTypeTuple.make(pair);
    }

    /**
     * Whether the integer numeral v lies in the range of each of ZZ8, NN8, ZZ16 and NN16, as a
     * tuple of four, the bottom type for a type that holds it and the top type for one that does
     * not; the bottom type alone for a numeral with a radix point: the part of a numeral's
     * dispatch that its default's type and rangeKey do not fix, where a declaration at one of
     * these types takes one integer numeral and not another of the same default.
     */
    private static FType smallRangeKey(FValue v) {
        Site s = ((Numeral) v).site();
        if (s.radixPoint || s.signed == null) return BottomType.ONLY;
        BigInteger x = s.signed;
        List<FType> fits = new ArrayList<FType>(4);
        fits.add(within(x, "ZZ8"));
        fits.add(within(x, "NN8"));
        fits.add(within(x, "ZZ16"));
        fits.add(within(x, "NN16"));
        return FTypeTuple.make(fits);
    }

    private static FType within(BigInteger x, String type) {
        return Naming.integerRange(type).holds(x) ? BottomType.ONLY : FTypeTop.ONLY;
    }

    /** A tuple that holds a numeral is keyed by its plain type, and is told apart from one that does not. */
    private static FType keyType(FValue v) {
        return v.type();
    }
}
