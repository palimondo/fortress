package com.sun.fortress.compiler.codegen;

import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.sun.fortress.compiler.FactsPublisher;
import com.sun.fortress.nodes.*;
import com.sun.fortress.runtimeSystem.Naming;

import edu.rice.cs.plt.tuple.Option;

/**
 * The fold of a numeral coercion (P-176): the body of a coercion generic over
 * a numeral's four numbers, read in the facts that the declaring component
 * publishes and evaluated at compile time with the four numbers bound to their exact
 * values. The fold evaluates a closed fragment: an integer, float or boolean
 * constant; one of the four numbers or another bound name; and a call of a
 * native over the built-in number types (a generated import java of a helper
 * of nativeHelpers/, run through its Java method on constant arguments) or
 * of a function or method, getter included, whose body is itself in the
 * fragment, to a depth of a few calls; a number that the checker typed at a
 * built-in type where it stands converts there. What it knows of the built-in types is
 * their representations, for the natives' arguments and results; it knows no
 * target type and no method by its name. Anything else, or a native that
 * raises, is not folded, and the place then takes its coercion's call once,
 * into a static final.
 */
public final class NumeralCoercionFold {

    private NumeralCoercionFold() {}

    /** The facts that a component publishes under a key (compiler/FactsPublisher), as the repository gives them. */
    public interface Facts {
        List<String> get(String component, String key);
    }

    /** The depth of calls the fold follows. */
    private static final int DEPTH = 8;

    /** The packages whose static methods the fold runs. */
    private static final String HELPERS = "com.sun.fortress.nativeHelpers.";

    /** The apis of the libraries, whose number types have the representations below. */
    private static final java.util.Set<String> LIBRARY_APIS = new java.util.HashSet<String>(java.util.Arrays.asList(
        "CompilerBuiltin", "FortressBuiltin", "FortressLibrary"));

    /** The representation of each built-in type, as the natives take and give it. */
    private static final Map<String, Class<?>> REPRESENTATION = new HashMap<String, Class<?>>();
    static {
        REPRESENTATION.put("ZZ32", Integer.class);
        REPRESENTATION.put("NN32", Integer.class);
        REPRESENTATION.put("ZZ64", Long.class);
        REPRESENTATION.put("NN64", Long.class);
        REPRESENTATION.put("ZZ8", Integer.class);
        REPRESENTATION.put("ZZ16", Integer.class);
        REPRESENTATION.put("NN8", Integer.class);
        REPRESENTATION.put("NN16", Integer.class);
        REPRESENTATION.put("RR32", Float.class);
        REPRESENTATION.put("RR64", Double.class);
        REPRESENTATION.put("ZZ", BigInteger.class);
        REPRESENTATION.put("Boolean", Boolean.class);
    }

    /** The Java type that represents a value of the type that this term writes, or null for a type of no built-in representation. */
    static Class<?> representation(Object type) {
        if (!(type instanceof String)) return null;
        String t = (String) type;
        int dot = t.lastIndexOf('.');
        return dot < 0 || !LIBRARY_APIS.contains(t.substring(0, dot)) ? null : REPRESENTATION.get(t.substring(dot + 1));
    }

    /** The JVM constant a place of a coercion with this result holds: an int, long, float or double; or null. */
    static boolean isJvmConstant(Object value) {
        return value instanceof Integer || value instanceof Long || value instanceof Float || value instanceof Double;
    }

    /**
     * The constant of a numeral's place: the value of the coercion that ref
     * names, at the four numbers of its static arguments, where it is a JVM
     * int, long, float or double of the representation of the coercion's
     * declared result; null otherwise.
     */
    public static Object fold(FnRef ref, Expr numeral, String component, Facts facts) {
        boolean point = numeral instanceof FloatLiteralExpr;
        int k = point ? 4 : 3;
        List<StaticArg> sargs = ref.getStaticArgs();
        if (sargs.size() < k) return null;
        List<BigInteger> numbers = new ArrayList<BigInteger>();
        for (StaticArg a : sargs.subList(sargs.size() - k, sargs.size())) {
            BigInteger b = sizeValue(a);
            if (b == null) return null;
            numbers.add(b);
        }
        List<IdOrOp> names = ref.getNames();
        Option<APIName> api = names.size() == 1 ? names.get(0).getApiName() : ref.getOriginalName().getApiName();
        String declaring = api.isSome() ? api.unwrap().getText() : component;
        List<Object> d = numeralCoercion(declaring, ref.getOriginalName().getText(), point, sargs.size(), facts);
        if (d == null) return null;
        Object value = evaluateCoercion(d, numbers, facts);
        Class<?> rep = representation(d.get(RESULT));
        if (value == null || rep == null || !rep.isInstance(value) || !isJvmConstant(value)) return null;
        return value;
    }

    /**
     * The value of the lifted numeral coercion of this name in this component, of
     * a natural numeral or one with a radix point, at its four numbers (n, r, v,
     * or n, m, r, v); null where the fragment does not cover it.
     */
    public static Object coercion(String component, String name, boolean radixPoint, List<BigInteger> numbers, Facts facts) {
        List<Object> d = numeralCoercion(component, name, radixPoint, -1, facts);
        return d == null ? null : evaluateCoercion(d, numbers, facts);
    }

    /** The value of the expression with these names bound, read in this component; null where it is outside the fragment. */
    public static Object evaluate(Expr e, List<String> names, List<Object> values, String component, Facts facts) {
        String t = FactsPublisher.term(component, names, Collections.<String>emptyList(), e);
        return t == null ? null : new Fold(facts).eval(parse(t), values, null, Collections.<BigInteger>emptyList(), DEPTH);
    }

    private static Object evaluateCoercion(List<Object> d, List<BigInteger> numbers, Facts facts) {
        int sps = list(d.get(STATIC_PARAMETERS)).size();
        if (sps < numbers.size()) return null;
        // The numbers are the last static parameters, after those of the coercion's type.
        List<BigInteger> sizes = new ArrayList<BigInteger>(Collections.<BigInteger>nCopies(sps - numbers.size(), null));
        sizes.addAll(numbers);
        return new Fold(facts).eval(d.get(BODY), Collections.<Object>emptyList(), null, sizes, DEPTH);
    }

    /**
     * The coercion of this name that the component publishes, whose one
     * parameter has the numeral type of the numeral's kind, generic over its
     * four numbers, with this many static parameters where it is not -1.
     */
    private static List<Object> numeralCoercion(String component, String name, boolean point, int staticParams, Facts facts) {
        for (List<Object> d : declarations(facts, component, "fn " + FactsPublisher.atom(name))) {
            List<Object> ps = list(d.get(PARAMETERS));
            if (ps.size() != 1 || !(ps.get(0) instanceof List) || !numeralType((String) list(ps.get(0)).get(0), point)) continue;
            if (staticParams >= 0 && list(d.get(STATIC_PARAMETERS)).size() != staticParams) continue;
            return d;
        }
        return null;
    }

    /** Whether the name is a library's numeral type of this kind, NaturalNumeral or RadixPointNumeral. */
    private static boolean numeralType(String t, boolean point) {
        int dot = t.lastIndexOf('.');
        return dot >= 0 && LIBRARY_APIS.contains(t.substring(0, dot))
            && t.substring(dot + 1).equals(point ? "RadixPointNumeral" : "NaturalNumeral");
    }

    /* The places of a declaration's fact, (decl STATIC-PARAMETERS PARAMETERS RESULT WHERE SELF BODY). */
    private static final int STATIC_PARAMETERS = 1, PARAMETERS = 2, RESULT = 3, SELF = 5, BODY = 6;

    /** The declarations that the component publishes under the key and that have a body, also one outside the language. */
    private static List<List<Object>> declarations(Facts facts, String component, String key) {
        List<List<Object>> out = new ArrayList<List<Object>>();
        for (String s : facts.get(component, key)) {
            List<Object> d = list(parse(s));
            if (!d.get(BODY).equals("-")) out.add(d);
        }
        return out;
    }

    @SuppressWarnings("unchecked")
    private static List<Object> list(Object term) { return (List<Object>) term; }

    /** A term as a String, an atom, or a List of terms. */
    static Object parse(String s) {
        int[] at = { 0 };
        Object t = parse(s, at);
        if (at[0] != s.length()) throw new IllegalArgumentException("Not one term: " + s);
        return t;
    }

    private static Object parse(String s, int[] at) {
        char c = s.charAt(at[0]);
        if (c == '(') {
            List<Object> l = new ArrayList<Object>();
            at[0]++;
            while (s.charAt(at[0]) != ')') {
                if (s.charAt(at[0]) == ' ') at[0]++;
                else l.add(parse(s, at));
            }
            at[0]++;
            return l;
        }
        StringBuilder b = new StringBuilder();
        if (c == '"') {
            for (at[0]++; s.charAt(at[0]) != '"'; at[0]++) {
                if (s.charAt(at[0]) == '\\') {
                    at[0]++;
                    b.append(s.charAt(at[0]) == 'n' ? '\n' : s.charAt(at[0]));
                } else b.append(s.charAt(at[0]));
            }
            at[0]++;
        } else {
            while (at[0] < s.length() && " ()".indexOf(s.charAt(at[0])) < 0) b.append(s.charAt(at[0]++));
        }
        return b.toString();
    }

    private static BigInteger sizeValue(StaticArg a) {
        if (a instanceof IntArg && ((IntArg) a).getIntVal() instanceof IntBase)
            return ((IntBase) ((IntArg) a).getIntVal()).getIntVal().getIntVal();
        return null;
    }

    /** One evaluation, with the facts it reads. */
    private static final class Fold {
        private final Facts facts;

        Fold(Facts facts) { this.facts = facts; }

        /** The value of a term, at these parameters, receiver and static parameters. */
        Object eval(Object term, List<Object> args, Object self, List<BigInteger> sizes, int depth) {
            if (term instanceof String) {
                String s = (String) term;
                if (s.equals("$self")) return self;
                return s.startsWith("$") ? args.get(Integer.parseInt(s.substring(1))) : null;
            }
            List<Object> t = list(term);
            String head = (String) t.get(0);
            if (head.equals("size")) {
                // One of the four numbers, which the checker typed where it
                // stands, converts there: into its place's representation.
                BigInteger b = sizes.get(Integer.parseInt((String) t.get(1)));
                return b == null || representation(t.get(2)) == null ? b : integer(b, t.get(2));
            }
            if (head.equals("int")) return integer(new BigInteger((String) t.get(1)), t.get(2));
            if (head.equals("point")) return radixPoint((String) t.get(1), new BigInteger((String) t.get(2)), t.get(3));
            if (head.equals("bool")) return Boolean.valueOf((String) t.get(1));
            if (depth <= 0) return null;
            int first = head.equals("java") || head.equals("call") || head.equals("send") ? 4 : t.size();
            List<Object> vs = new ArrayList<Object>();
            for (Object x : t.subList(first, t.size())) {
                Object v = eval(x, args, self, sizes, depth);
                if (v == null) return null;
                vs.add(v);
            }
            if (head.equals("java")) return foreign((String) t.get(1), (String) t.get(2), (String) t.get(3), vs);
            if (head.equals("call")) return call((String) t.get(1), (String) t.get(2), list(t.get(3)), vs, depth - 1);
            if (head.equals("send")) return send(t.get(1), (String) t.get(2), Integer.parseInt((String) t.get(3)), vs, depth - 1);
            return null;
        }

        private Object call(String component, String name, List<Object> sargs, List<Object> args, int depth) {
            List<Object> found = null;
            for (List<Object> d : declarations(facts, component, "fn " + FactsPublisher.atom(name))) {
                if (list(d.get(PARAMETERS)).size() != args.size()) continue;
                if (found != null) return null; // overloaded: not chosen here
                found = d;
            }
            if (found == null || list(found.get(STATIC_PARAMETERS)).size() != sargs.size()) return null;
            List<BigInteger> sizes = new ArrayList<BigInteger>();
            for (Object a : sargs)
                sizes.add(a instanceof String && ((String) a).matches("-?[0-9]+") ? new BigInteger((String) a) : null);
            return eval(found.get(BODY), args, null, sizes, depth);
        }

        /**
         * The call of the method of the trait or object that owner names, with
         * self at selfPosition (a functional method) or its receiver first (a
         * dotted one, at -1), declared in the component of the owner's api.
         */
        private Object send(Object owner, String name, int selfPosition, List<Object> args, int depth) {
            String type = (String) (owner instanceof List ? list(owner).get(0) : owner);
            int dot = type.lastIndexOf('.');
            boolean dotted = selfPosition < 0;
            List<Object> found = null;
            for (List<Object> d : declarations(facts, type.substring(0, dot),
                                               "method " + FactsPublisher.atom(type.substring(dot + 1)) + " " + FactsPublisher.atom(name))) {
                if (list(d.get(PARAMETERS)).size() != (dotted ? args.size() - 1 : args.size())) continue;
                if (Integer.parseInt((String) d.get(SELF)) != selfPosition) continue;
                if (found != null) return null; // overloaded: not chosen here
                found = d;
            }
            if (found == null) return null;
            return eval(found.get(BODY), dotted ? args.subList(1, args.size()) : args, dotted ? args.get(0) : null,
                        Collections.<BigInteger>nCopies(list(found.get(STATIC_PARAMETERS)).size(), null), depth);
        }

        /** An integer constant in the representation of its type, its default where its type is its own. */
        private Object integer(BigInteger v, Object t) {
            Class<?> rep = representation(t);
            if (rep == null) {
                String byDefault = Naming.integerDefault(v);
                rep = byDefault.equals("ZZ32") ? Integer.class : byDefault.equals("ZZ64") ? Long.class : BigInteger.class;
            }
            if (rep == Integer.class) return Integer.valueOf(v.intValue());
            if (rep == Long.class) return Long.valueOf(v.longValue());
            if (rep == BigInteger.class) return v;
            if (rep == Double.class) return Double.valueOf(CodeGen.roundToDouble(v, BigInteger.ONE));
            if (rep == Float.class) return Float.valueOf(CodeGen.roundToFloat(v, BigInteger.ONE));
            return null;
        }

        /** A fraction, rounded once into the representation of its type, an RR64 by default; -0 has its sign. */
        private Object radixPoint(String numerator, BigInteger den, Object t) {
            Class<?> rep = representation(t);
            if (rep == null) rep = Double.class;
            boolean negated = numerator.startsWith("-");
            BigInteger num = new BigInteger(negated ? numerator.substring(1) : numerator);
            if (rep == Double.class) {
                double d = CodeGen.roundToDouble(num, den);
                return Double.valueOf(negated ? -d : d);
            }
            if (rep == Float.class) {
                float f = CodeGen.roundToFloat(num, den);
                return Float.valueOf(negated ? -f : f);
            }
            return null;
        }

        /** A static helper, run on the arguments, where its Java types are the representations. */
        private Object foreign(String cls, String method, String descriptor, List<Object> args) {
            if (!cls.startsWith(HELPERS)) return null;
            int close = descriptor.indexOf(')');
            List<Class<?>> params = new ArrayList<Class<?>>();
            List<Class<?>> boxes = new ArrayList<Class<?>>();
            String ps = descriptor.substring(1, close);
            int i = 0;
            while (i < ps.length()) {
                int j = descriptorEnd(ps, i);
                if (j < 0) return null;
                Class<?>[] pair = javaType(ps.substring(i, j));
                if (pair == null) return null;
                params.add(pair[0]);
                boxes.add(pair[1]);
                i = j;
            }
            Class<?>[] result = javaType(descriptor.substring(close + 1));
            if (result == null || params.size() != args.size()) return null;
            for (int a = 0; a < args.size(); a++)
                if (!boxes.get(a).isInstance(args.get(a))) return null;
            try {
                Method m = Class.forName(cls).getMethod(method, params.toArray(new Class<?>[0]));
                if (!Modifier.isStatic(m.getModifiers())) return null;
                Object r = m.invoke(null, args.toArray());
                return result[1].isInstance(r) ? r : null;
            } catch (InvocationTargetException ex) {
                return null; // a native that raises: the place takes the call
            } catch (Exception ex) {
                return null;
            } catch (LinkageError ex) {
                return null;
            }
        }

        private int descriptorEnd(String s, int i) {
            char ch = s.charAt(i);
            if (ch == 'L') {
                int semi = s.indexOf(';', i);
                return semi < 0 ? -1 : semi + 1;
            }
            return "IJFDZ".indexOf(ch) >= 0 ? i + 1 : -1;
        }

        /** The Java type of a descriptor and its box, for the representations only. */
        private Class<?>[] javaType(String d) {
            if (d.equals("I")) return new Class<?>[] { int.class, Integer.class };
            if (d.equals("J")) return new Class<?>[] { long.class, Long.class };
            if (d.equals("F")) return new Class<?>[] { float.class, Float.class };
            if (d.equals("D")) return new Class<?>[] { double.class, Double.class };
            if (d.equals("Z")) return new Class<?>[] { boolean.class, Boolean.class };
            if (d.equals("Ljava/math/BigInteger;")) return new Class<?>[] { BigInteger.class, BigInteger.class };
            return null;
        }
    }
}
