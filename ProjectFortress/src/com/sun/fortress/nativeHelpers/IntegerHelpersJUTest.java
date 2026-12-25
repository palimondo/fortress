package com.sun.fortress.nativeHelpers;

import static java.math.BigInteger.ONE;
import static java.math.BigInteger.TWO;
import static java.math.BigInteger.ZERO;

import java.io.File;
import java.io.IOException;
import java.lang.invoke.MethodHandles;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.math.BigInteger;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;
import java.util.function.BinaryOperator;
import java.util.function.Predicate;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.Parser;
import com.sun.fortress.compiler.runtimeValues.FException;
import com.sun.fortress.compiler.runtimeValues.FValue;
import com.sun.fortress.compiler.runtimeValues.LibraryNames;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes.Decl;
import com.sun.fortress.nodes.Expr;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.Juxt;
import com.sun.fortress.nodes.NamedType;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.StringLiteralExpr;
import com.sun.fortress.nodes.TraitObjectDecl;
import com.sun.fortress.nodes.VarRef;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.parser_util.precedence_resolver.PrecedenceMap;
import com.sun.fortress.repository.ProjectProperties;
import com.sun.fortress.useful.TestCaseWrapper;

/**
 * Each integer helper that the one library binds answers what exact arithmetic over BigInteger gives, or raises the exception
 * that the specification names.
 *
 * The library's declarations are the list of the helpers.  The test reads each declaration whose body names a class of integer
 * helpers, and takes from it the operation, the operands' types and the result's type.  The table REFERENCES has one line for
 * an operation, which says what it answers at every type.  So a helper that the library newly binds to one of these operations
 * is tested without a line of its own, a helper bound to the wrong operator fails, and so does a declaration of an operation
 * that the table lacks.
 *
 * The operands are all the values and all the pairs of an 8-bit type.  Of the others they are the limits, zero, the powers of
 * two and the bits 0101...01, each with the values beside it, the pairs whose exact result lies at a limit, and random ones
 * from a fixed seed.
 */
public class IntegerHelpersJUTest extends TestCaseWrapper {

    private static final long SEED = 45;
    private static final int RANDOM = 2000;

    /**
     * A result on ZZ of this many bits stands for one of 2^31 bits or more, which BigInteger cannot represent and whose operation
     * raises IntegerOverflow.  The operands below give no result between the two sizes.
     */
    private static final int BEYOND_ZZ = 4096;

    /** An integer type of the library: its values, and the Java value that carries each to a helper. */
    private enum Type {
        ZZ8(8, true), ZZ16(16, true), ZZ32(32, true), ZZ64(64, true),
        NN8(8, false), NN16(16, false), NN32(32, false), NN64(64, false),
        ZZ(0, true);

        final int bits;                     // 0 for ZZ, which has no width
        final BigInteger least, greatest;   // null for ZZ

        Type(int bits, boolean signed) {
            this.bits = bits;
            least = bits == 0 ? null : signed ? ONE.shiftLeft(bits - 1).negate() : ZERO;
            greatest = bits == 0 ? null : ONE.shiftLeft(signed ? bits - 1 : bits).subtract(ONE);
        }

        boolean holds(BigInteger v) {
            return bits == 0 ? v.bitLength() < BEYOND_ZZ : v.compareTo(least) >= 0 && v.compareTo(greatest) <= 0;
        }

        /** v, or its overflow. */
        Object exact(BigInteger v) {
            return holds(v) ? v : OVERFLOW;
        }

        /** The value congruent to v modulo 2^bits. */
        Object lowBits(BigInteger v) {
            if (bits == 0) return exact(v);
            BigInteger low = v.mod(ONE.shiftLeft(bits));
            return holds(low) ? low : low.subtract(ONE.shiftLeft(bits));
        }

        /** v, or the limit that it lies beyond. */
        Object nearest(BigInteger v) {
            return bits == 0 ? exact(v) : v.max(least).min(greatest);
        }

        /** v as a helper takes it: an int for a type of up to 32 bits, a long for one of 64, each with v's low bits. */
        Object carried(BigInteger v) {
            return bits == 0 ? v : bits == 64 ? (Object) v.longValue() : (Object) v.intValue();
        }

        /** The value that a helper's answer carries.  An NN32 is the int, and an NN64 the long, of its bits; an NN8 or NN16 is an int of its value. */
        BigInteger value(Object answer) {
            BigInteger v = bits == 0 ? (BigInteger) answer : BigInteger.valueOf(((Number) answer).longValue());
            return v.signum() < 0 && (this == NN32 || this == NN64) ? v.add(ONE.shiftLeft(bits)) : v;
        }
    }

    /** The answer of a call that raises the exception of this Fortress name. */
    private record Raises(String exception) {}

    private static final Raises OVERFLOW = new Raises("IntegerOverflow");
    private static final Raises DIVISION_BY_ZERO = new Raises("DivisionByZero");

    /** What an operation answers at the result type t: a BigInteger, a Boolean, a String, a Double or a Raises.  b is null for one operand. */
    private interface Reference {
        Object answer(Type t, BigInteger a, BigInteger b);
    }

    /** Each operation, by its canonical name and its number of operands, self among them. */
    private static final Map<String, Reference> REFERENCES = new TreeMap<String, Reference>();

    private static String key(String name, int operands) {
        return PrecedenceMap.ONLY.canon(name) + "/" + operands;
    }

    private static void line(int operands, Reference r, String... names) {
        for (String name : names) REFERENCES.put(key(name, operands), r);
    }

    /** Operations that answer f where the result's type holds it, and raise IntegerOverflow where it does not. */
    private static void exact(int operands, BinaryOperator<BigInteger> f, String... names) {
        line(operands, (t, a, b) -> t.exact(f.apply(a, b)), names);
    }

    /** Operations that answer the low bits of f. */
    private static void lowBits(int operands, BinaryOperator<BigInteger> f, String... names) {
        line(operands, (t, a, b) -> t.lowBits(f.apply(a, b)), names);
    }

    /** Operations that answer the result type's nearest value to f. */
    private static void nearest(int operands, BinaryOperator<BigInteger> f, String... names) {
        line(operands, (t, a, b) -> t.nearest(f.apply(a, b)), names);
    }

    static {
        // The three arithmetics; opr-overview.tex, "Addition and Subtraction Operators" and "Multiplication, Division, Modulo, and Remainder Operators".
        exact(2, BigInteger::add, "+");
        lowBits(2, BigInteger::add, "DOTPLUS");
        nearest(2, BigInteger::add, "BOXPLUS");
        exact(2, BigInteger::subtract, "-");
        lowBits(2, BigInteger::subtract, "DOTMINUS");
        nearest(2, BigInteger::subtract, "BOXMINUS");
        exact(2, BigInteger::multiply, "DOT", "TIMES", "juxtaposition");
        lowBits(2, BigInteger::multiply, "DOTTIMES");
        nearest(2, BigInteger::multiply, "BOXDOT", "BOXTIMES");
        exact(1, (a, b) -> a.negate(), "-");
        lowBits(1, (a, b) -> a.negate(), "DOTMINUS");
        nearest(1, (a, b) -> a.negate(), "BOXMINUS");

        // basic-integers.tex, "Integers", from here on, each by its method entry.
        exact(1, (a, b) -> a.abs(), "|_|");
        line(2, (t, a, b) -> b.signum() == 0 ? DIVISION_BY_ZERO : t.exact(a.divide(b)), "DIV");
        line(2, (t, a, b) -> b.signum() == 0 ? DIVISION_BY_ZERO : t.exact(a.subtract(b.multiply(a.divide(b)))), "REM");
        line(2, (t, a, b) -> b.signum() == 0 ? DIVISION_BY_ZERO : t.exact(a.subtract(b.multiply(floor(a, b)))), "MOD");
        exact(2, BigInteger::gcd, "GCD");
        exact(2, (a, b) -> a.signum() == 0 || b.signum() == 0 ? ZERO : a.multiply(b).abs().divide(a.gcd(b)), "LCM");
        line(2, IntegerHelpersJUTest::choose, "CHOOSE");
        line(2, IntegerHelpersJUTest::power, "^");

        exact(2, BigInteger::and, "BITAND");
        exact(2, BigInteger::or, "BITOR");
        exact(2, BigInteger::xor, "BITXOR");
        lowBits(1, (a, b) -> a.not(), "BITNOT");
        lowBits(2, IntegerHelpersJUTest::shift, "LSHIFT");
        lowBits(2, (a, k) -> shift(a, k.negate()), "RSHIFT");
        exact(2, IntegerHelpersJUTest::shift, "<<<", "shift");

        line(2, (t, a, b) -> a.equals(b), "=");
        line(2, (t, a, b) -> a.compareTo(b) < 0, "<");
        // The declaration leaves open which number cmp answers for less and for greater, and the library reads only its sign.
        line(2, (t, a, b) -> BigInteger.valueOf(a.compareTo(b)), "cmp");

        // The conversions that keep the value, and those that keep the bits.
        exact(1, (a, b) -> a, "asZZ8", "asZZ16", "asZZ32", "asZZ64", "asZZ", "asNN8", "asNN16", "asNN32", "asNN64", "widen", "big");
        lowBits(1, (a, b) -> a, "narrow", "signed", "unsigned", "bitsAsZZ8", "bitsAsZZ16", "bitsAsNN8", "bitsAsNN16");
        line(1, (t, a, b) -> Double.valueOf(a.toString()), "asRR64");
        line(1, (t, a, b) -> a.toString(), "asString", "asExprString");

        // The library's comment on partition gives partitionL of a positive number as the greatest power of two below it.  The
        // library also calls it on a sum that wrapped: a value of 0 or less stands for the one 2^bits above it.  1 gives 0.
        line(1, (t, a, b) -> {
            BigInteger n = a.signum() > 0 ? a : a.add(ONE.shiftLeft(t.bits));
            return n.equals(ONE) ? ZERO : t.lowBits(ONE.shiftLeft(n.subtract(ONE).bitLength() - 1));
        }, "partitionL");

        // The clock's reading has no reference.
        line(0, null, "nanoTime");
    }

    /** The greatest integer at most a/b. */
    private static BigInteger floor(BigInteger a, BigInteger b) {
        BigInteger[] q = a.divideAndRemainder(b);
        return q[1].signum() != 0 && q[1].signum() != b.signum() ? q[0].subtract(ONE) : q[0];
    }

    /** The greatest integer at most a 2^k.  A count of BEYOND_ZZ or more, either way, shifts as BEYOND_ZZ does: past every bit of every type. */
    private static BigInteger shift(BigInteger a, BigInteger k) {
        int n = k.max(BigInteger.valueOf(-BEYOND_ZZ)).min(BigInteger.valueOf(BEYOND_ZZ)).intValue();
        return n >= 0 ? a.multiply(TWO.pow(n)) : floor(a, TWO.pow(-n));
    }

    private static Object power(Type t, BigInteger a, BigInteger b) {
        if (a.abs().compareTo(ONE) > 0) {
            if (b.signum() < 0) return OVERFLOW;
            BigInteger r = ONE;
            for (BigInteger i = ZERO; i.compareTo(b) < 0; i = i.add(ONE)) {
                r = r.multiply(a);
                if (!t.holds(r)) return OVERFLOW;   // and each further power is greater
            }
            return r;
        }
        if (b.signum() < 0 && a.signum() == 0) return DIVISION_BY_ZERO;
        return b.signum() == 0 ? ONE : b.testBit(0) ? a : a.abs();
    }

    private static Object choose(Type t, BigInteger n, BigInteger k) {
        if (k.signum() < 0 || k.compareTo(n) > 0) return ZERO;
        BigInteger steps = k.min(n.subtract(k)), c = ONE;
        for (BigInteger j = ONE; j.compareTo(steps) <= 0; j = j.add(ONE)) {
            c = c.multiply(n.subtract(j).add(ONE)).divide(j);   // n CHOOSE j, which grows with j up to n/2
            if (!t.holds(c)) return OVERFLOW;
        }
        return c;
    }

    /** A declaration of the library whose body names an integer helper; the types are the operands', self's first, and the result's, last. */
    private record Binding(String at, String name, List<String> types, Method helper) {
        int operands() { return types.size() - 1; }
        String operation() { return key(name, operands()); }
        Type type(int i) { return Type.valueOf(types.get(i)); }
        String result() { return types.get(types.size() - 1); }
        public String toString() {
            return at + ": " + name + types + " = " + helper.getDeclaringClass().getSimpleName() + "." + helper.getName();
        }
    }

    /** A helper of a class of integer arithmetic: simpleIntArith and its like, all but the two classes of the floats. */
    private static final Pattern HELPER = Pattern.compile(
        "(com\\.sun\\.fortress\\.nativeHelpers\\.simple(?!Double|Float)\\w*Arith)\\.(\\w+)");

    /** The library's bindings of integer helpers, in the order of the files' names and of the declarations. */
    private static List<Binding> bindings() throws IOException {
        List<File> files = new ArrayList<File>();
        for (String folder : new String[] { ProjectProperties.BASEDIR + "LibraryBuiltin", ProjectProperties.ROOTDIR + "Library" })
            for (File f : new File(folder).listFiles())
                if (f.getName().endsWith(".fss") && !f.getName().startsWith("Compiler")) files.add(f);   // the compiler's prelude has its own
        files.sort(null);
        List<Binding> found = new ArrayList<Binding>();
        for (File f : files) {
            Matcher named = HELPER.matcher(Files.readString(f.toPath()));
            int before = found.size(), count = 0;
            while (named.find()) count++;
            if (count == 0) continue;
            read(f.getName(), ((Component) Parser.parseFileConvertExn(f)).getDecls(), null, found);
            assertEquals("the declarations of " + f.getName() + " that bind an integer helper, against the helpers that its text names",
                         count, found.size() - before);
        }
        return found;
    }

    private static void read(String file, List<Decl> decls, String owner, List<Binding> found) {
        for (Decl d : decls) {
            if (d instanceof TraitObjectDecl) {
                TraitObjectDecl t = (TraitObjectDecl) d;
                read(file, t.getHeader().getDecls(), NodeUtil.nameString(t.getHeader().getName()), found);
            } else if (d instanceof FnDecl && ((FnDecl) d).getBody().isSome()) {
                FnDecl f = (FnDecl) d;
                Matcher named = HELPER.matcher(nativeName(f.getBody().unwrap()));
                if (!named.matches()) continue;
                List<String> types = new ArrayList<String>();
                if (owner != null) types.add(owner);
                for (Param p : NodeUtil.getParams(f))
                    if (!p.getName().getText().equals("self")) types.add(text(p.getIdType().unwrap()));
                types.add(text(NodeUtil.getReturnType(f).unwrap()));
                found.add(new Binding(file + ":" + NodeUtil.getSpan(f).getBegin().getLine(), ((IdOrOp) NodeUtil.getName(f)).getText(),
                                      types, method(named.group(1), named.group(2))));
            }
        }
    }

    /** The string of a body builtinPrimitive("..."); an empty one for another body. */
    private static String nativeName(Expr body) {
        if (!(body instanceof Juxt)) return "";
        List<Expr> es = ((Juxt) body).getExprs();
        return es.size() == 2 && es.get(0) instanceof VarRef && ((VarRef) es.get(0)).getVarId().getText().equals("builtinPrimitive")
               && es.get(1) instanceof StringLiteralExpr ? ((StringLiteralExpr) es.get(1)).getText() : "";
    }

    private static String text(Object type) {
        return type instanceof NamedType ? ((NamedType) type).getName().getText() : String.valueOf(type);
    }

    private static Method method(String owner, String name) {
        Method m = null;
        try {
            for (Method x : Class.forName(owner).getMethods())
                if (x.getName().equals(name) && Modifier.isStatic(x.getModifiers())) {
                    assertNull("two static methods " + owner + "." + name, m);
                    m = x;
                }
        } catch (ClassNotFoundException e) {
            fail(e.toString());
        }
        assertNotNull("no public static method " + owner + "." + name, m);
        return m;
    }

    /** What the helper answers: at an integer type the value that its Java answer carries, else that answer itself. */
    private static Object call(Binding b, BigInteger[] x) throws IllegalAccessException {
        Object[] args = new Object[b.operands()];
        for (int i = 0; i < args.length; i++) args[i] = b.type(i).carried(x[i]);
        try {
            Object answer = b.helper.invoke(null, args);
            return isInteger(b.result()) ? b.type(b.operands()).value(answer) : answer;
        } catch (InvocationTargetException e) {
            return raised(e.getCause());
        }
    }

    private static boolean isInteger(String type) {
        return Arrays.stream(Type.values()).anyMatch(t -> t.name().equals(type));
    }

    /** A Fortress exception by its name, the last part of its object's class name; any other as it is. */
    private static Object raised(Throwable t) {
        if (!(t instanceof FException)) return t;
        String c = ((FException) t).getValue().getClass().getName();
        return new Raises(c.substring(c.indexOf('$') + 1));
    }

    /**
     * Defines the class of an exception object that the helpers raise, where no compiled library on the class path has it.
     * Without it, each of a million raises would search the class path and fail.
     */
    private static void define(String exception) throws ReflectiveOperationException {
        String c = LibraryNames.exceptionClass(exception);
        try {
            Class.forName(c);
        } catch (ClassNotFoundException absent) {
            String parent = FValue.class.getName().replace('.', '/');
            ClassWriter w = new ClassWriter(0);
            w.visit(Opcodes.V17, Opcodes.ACC_PUBLIC, c.replace('.', '/'), null, parent, null);
            MethodVisitor init = w.visitMethod(Opcodes.ACC_PUBLIC, "<init>", "()V", null, null);
            init.visitCode();
            init.visitVarInsn(Opcodes.ALOAD, 0);
            init.visitMethodInsn(Opcodes.INVOKESPECIAL, parent, "<init>", "()V", false);
            init.visitInsn(Opcodes.RETURN);
            init.visitMaxs(1, 1);
            init.visitEnd();
            MethodHandles.privateLookupIn(fortress.CompilerBuiltin.class, MethodHandles.lookup()).defineClass(w.toByteArray());
        }
    }

    public void testEachHelperAgainstExactArithmetic() throws Exception {
        define(OVERFLOW.exception());
        define(DIVISION_BY_ZERO.exception());
        Set<Object> done = new HashSet<Object>();
        Map<String, List<BigInteger[]>> operands = new HashMap<String, List<BigInteger[]>>();
        StringBuilder wrong = new StringBuilder();
        for (Binding b : bindings()) {
            Reference r = REFERENCES.get(b.operation());
            if (r == null || !done.add(Arrays.asList(r, b.types, b.helper))) continue;
            Type result = isInteger(b.result()) ? b.type(b.operands()) : null;
            int differ = 0;
            for (BigInteger[] x : operands.computeIfAbsent(kindOfOperands(b), k -> operands(b))) {
                Object expected = r.answer(result, x[0], x.length == 2 ? x[1] : null), actual = call(b, x);
                if (!expected.equals(actual) && differ++ < 3)
                    wrong.append("\n").append(b).append(" at ").append(Arrays.toString(x)).append(": ").append(actual).append(", not ").append(expected);
            }
            if (differ > 3) wrong.append("\n  and at ").append(differ - 3).append(" more operands");
        }
        assertEquals("the helpers' answers that differ from exact arithmetic", "", wrong.toString());
    }

    /** The library binds a helper to each operation of the table, and to no other. */
    public void testEachDeclarationHasItsReference() throws Exception {
        Set<String> bound = new TreeSet<String>();
        StringBuilder lacking = new StringBuilder();
        for (Binding b : bindings()) {
            bound.add(b.operation());
            if (!REFERENCES.containsKey(b.operation())) lacking.append("\n").append(b);
        }
        assertEquals("the declarations whose operation the table lacks", "", lacking.toString());
        assertEquals("the operations of the table, against those that the library binds", REFERENCES.keySet(), bound);
    }

    /** The operations that have operands of their own: at most of the others' a shift, a power or a coefficient is 0 or an overflow. */
    private static final List<String> SHIFTS = Arrays.asList(key("LSHIFT", 2), key("RSHIFT", 2), key("<<<", 2), key("shift", 2));
    private static final String POWER = key("^", 2), CHOOSE = key("CHOOSE", 2), ROUNDING = key("asRR64", 1);

    /** The operands to call the helper at, which every binding of one kind and one list of operand types shares. */
    private static String kindOfOperands(Binding b) {
        String k = b.operation();
        boolean own = SHIFTS.contains(k) || k.equals(POWER) || k.equals(CHOOSE) || k.equals(ROUNDING);
        return (own ? k : "") + b.types.subList(0, b.operands());
    }

    private static List<BigInteger[]> operands(Binding b) {
        Random random = new Random(SEED);
        List<BigInteger[]> found = new ArrayList<BigInteger[]>();
        Type t = b.type(0);
        String k = b.operation();
        if (b.operands() == 1) {
            Set<BigInteger> values = t.bits == 8 ? all(t) : edges(t);
            if (k.equals(ROUNDING)) halfway(t, values);
            for (int i = 0; i < RANDOM; i++) values.add(random(t, random));
            for (BigInteger v : values) found.add(new BigInteger[] { v });
            return found;
        }
        Type u = b.type(1);
        if (k.equals(CHOOSE)) {
            choices(t, found);
        } else if (SHIFTS.contains(k) || k.equals(POWER)) {
            Set<BigInteger> values = t.bits == 8 ? all(t) : edges(t), counts = new TreeSet<BigInteger>();
            for (int i = 0; i < RANDOM / 20; i++) values.add(random(t, random));
            for (int i = -70; i <= 70; i++) counts.add(BigInteger.valueOf(i));
            pairs(values, counts, found);
            pairs(limits(t), edges(u), found);
            if (k.equals(POWER)) roots(t, found);
            if (t == Type.ZZ) found.removeIf(x -> !(k.equals(POWER) ? powerIsSmallOrBeyond(x[0], x[1]) : shiftIsSmallOrBeyond(x[0], x[1])));
        } else if (t.bits == 8) {
            pairs(all(t), all(t), found);
        } else {
            pairs(edges(t), limits(t), found);
            pairs(limits(t), edges(t), found);
            for (BigInteger x : edges(t)) atLimits(t, x, found);
            for (int i = 0; i < RANDOM; i++) {
                BigInteger x = random(t, random), y = random(t, random), g = random(t, random);
                found.add(new BigInteger[] { x, y });
                found.add(new BigInteger[] { x.multiply(g), y.multiply(g) });   // with a common divisor
                if (i % 10 == 0) atLimits(t, x, found);
            }
        }
        found.removeIf(x -> !t.holds(x[0]) || !u.holds(x[1]));
        return found;
    }

    private static void pairs(Set<BigInteger> xs, Set<BigInteger> ys, List<BigInteger[]> found) {
        for (BigInteger x : xs) for (BigInteger y : ys) found.add(new BigInteger[] { x, y });
    }

    private static Set<BigInteger> all(Type t) {
        Set<BigInteger> vs = new TreeSet<BigInteger>();
        for (BigInteger v = t.least; v.compareTo(t.greatest) <= 0; v = v.add(ONE)) vs.add(v);
        return vs;
    }

    /** Adds v and -v, each with the values beside it, as far as t holds them. */
    private static void around(Type t, BigInteger v, Set<BigInteger> vs) {
        for (BigInteger x : new BigInteger[] { v, v.negate() })
            for (BigInteger y : new BigInteger[] { x.subtract(ONE), x, x.add(ONE) })
                if (t.holds(y)) vs.add(y);
    }

    /** Zero, each power of two of t and its negative, and the bits 0101...01, each with the values beside it: the limits are among them. */
    private static Set<BigInteger> edges(Type t) {
        Set<BigInteger> vs = new TreeSet<BigInteger>();
        for (int p = 0; p <= width(t); p++) around(t, ONE.shiftLeft(p), vs);
        around(t, alternating(t), vs);
        return vs;
    }

    /** The limits of t, zero, one, minus one, the powers of two about half the width and the bits 0101...01, each with the values beside it. */
    private static Set<BigInteger> limits(Type t) {
        Set<BigInteger> vs = new TreeSet<BigInteger>();
        for (int p : new int[] { 0, width(t) / 2 - 1, width(t) / 2, width(t) - 1, width(t) }) around(t, ONE.shiftLeft(p), vs);
        around(t, alternating(t), vs);
        return vs;
    }

    /** The bits 0101...01.  Twice it, and its complement less it, set every bit of the mask by which a checked sum or difference finds its overflow. */
    private static BigInteger alternating(Type t) {
        return ONE.shiftLeft(width(t)).divide(BigInteger.valueOf(3));
    }

    /** For the power: each exponent up to 72 with the greatest base whose power t holds, and with its negative, each with the values beside it. */
    private static void roots(Type t, List<BigInteger[]> found) {
        if (t == Type.ZZ) return;
        for (int i = 2; i <= 72; i++) {
            BigInteger k = BigInteger.valueOf(i);
            Set<BigInteger> bases = new TreeSet<BigInteger>();
            around(t, greatest(t.greatest, a -> power(t, a, k) != OVERFLOW), bases);
            pairs(bases, Set.of(k), found);
        }
    }

    /** The greatest integer from 0 to the limit that passes, where each below it passes. */
    private static BigInteger greatest(BigInteger limit, Predicate<BigInteger> passes) {
        BigInteger low = ZERO, high = limit;
        while (low.compareTo(high) < 0) {
            BigInteger v = low.add(high).add(ONE).shiftRight(1);
            if (passes.test(v)) low = v; else high = v.subtract(ONE);
        }
        return low;
    }

    /** The bits of the type's operands: its own, or 130 for ZZ, past every fixed width. */
    private static int width(Type t) {
        return t.bits == 0 ? 130 : t.bits;
    }

    /** Adds integers halfway between two doubles, of which one rounds down and two up, and those up to 3 above, at each scale to the end of the double range. */
    private static void halfway(Type t, Set<BigInteger> vs) {
        for (long v : new long[] { (1L << 53) + 1, (1L << 53) + 3, (1L << 54) - 1 })
            for (int p = 0; p <= 970; p++) {
                BigInteger half = BigInteger.valueOf(v).shiftLeft(p);
                around(t, half, vs);
                around(t, half.add(TWO), vs);
            }
    }

    /** A value of t with a random number of bits, so that small values come as often as great ones. */
    private static BigInteger random(Type t, Random random) {
        BigInteger v = new BigInteger(random.nextInt(width(t) + 1), random);
        return (BigInteger) t.lowBits(random.nextBoolean() ? v : v.negate());
    }

    /** Adds x with each partner at which the sum, the difference or the product lies at a limit of t, or beside it. */
    private static void atLimits(Type t, BigInteger x, List<BigInteger[]> found) {
        if (t == Type.ZZ) return;
        for (BigInteger limit : new BigInteger[] { t.least, t.greatest })
            for (BigInteger y : new BigInteger[] { limit.subtract(x), x.subtract(limit), x.signum() == 0 ? ZERO : limit.divide(x) })
                for (BigInteger z : new BigInteger[] { y.subtract(ONE), y, y.add(ONE) }) {
                    found.add(new BigInteger[] { x, z });
                    found.add(new BigInteger[] { z, x });
                }
    }

    /**
     * For CHOOSE: each n and k from -5 to 72, and each edge of t as n, with the k near 0 and near n.  At a fixed width also each
     * edge as k; and for each k up to 72, as k and as n - k, the greatest n whose coefficient t holds, and the greatest whose
     * coefficient times k it holds, past which a product on the way to the coefficient overflows, each with the n beside it.
     */
    private static void choices(Type t, List<BigInteger[]> found) {
        Set<BigInteger> small = new TreeSet<BigInteger>();
        for (int i = -5; i <= 72; i++) small.add(BigInteger.valueOf(i));
        pairs(small, small, found);
        for (BigInteger n : edges(t))
            for (int i = -5; i <= 5; i++) {
                found.add(new BigInteger[] { n, BigInteger.valueOf(i) });
                found.add(new BigInteger[] { n, n.add(BigInteger.valueOf(i)) });
            }
        if (t == Type.ZZ) return;
        pairs(edges(t), edges(t), found);
        for (int i = 1; i <= 72; i++) {
            BigInteger k = BigInteger.valueOf(i);
            for (BigInteger limit : new BigInteger[] { t.greatest, t.greatest.divide(k) }) {
                Set<BigInteger> ns = new TreeSet<BigInteger>();
                around(t, greatest(t.greatest, n -> {
                    Object c = choose(t, n, k);
                    return c != OVERFLOW && ((BigInteger) c).compareTo(limit) <= 0;
                }), ns);
                for (BigInteger n : ns) {
                    found.add(new BigInteger[] { n, k });
                    found.add(new BigInteger[] { n, n.subtract(k) });
                }
            }
        }
    }

    /** Whether a shift of the ZZ x by k, either way, is far below BEYOND_ZZ bits, or is past what BigInteger represents. */
    private static boolean shiftIsSmallOrBeyond(BigInteger x, BigInteger k) {
        return x.signum() == 0 || k.abs().bitLength() <= 10 || k.abs().compareTo(Type.ZZ32.greatest) >= 0;
    }

    /** The same of the power x^k. */
    private static boolean powerIsSmallOrBeyond(BigInteger x, BigInteger k) {
        return x.abs().compareTo(ONE) <= 0 || k.signum() < 0 || k.equals(Type.ZZ32.greatest)
            || k.multiply(BigInteger.valueOf(x.bitLength())).bitLength() <= 10;
    }
}
