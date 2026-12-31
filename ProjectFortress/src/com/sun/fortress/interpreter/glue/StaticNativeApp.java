package com.sun.fortress.interpreter.glue;

import static com.sun.fortress.exceptions.ProgramError.error;
import com.sun.fortress.compiler.NativeTypes;
import com.sun.fortress.compiler.runtimeValues.FortressBufferedReader;
import com.sun.fortress.compiler.runtimeValues.FortressBufferedWriter;
import com.sun.fortress.compiler.runtimeValues.FortressImplementationError;
import com.sun.fortress.exceptions.FortressError;
import com.sun.fortress.interpreter.Driver;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.interpreter.evaluator.types.LanguageTypes;
import com.sun.fortress.interpreter.evaluator.values.*;
import com.sun.fortress.interpreter.glue.prim.JavaBufferedReaderObject;
import com.sun.fortress.interpreter.glue.prim.JavaBufferedWriterObject;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeUtil;
import edu.rice.cs.plt.tuple.Option;

import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.math.BigInteger;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * A native whose builtinPrimitive string names a static Java method of the
 * package com.sun.fortress.nativeHelpers, "com.sun.fortress.nativeHelpers.Class.method",
 * in place of a glue class.  Among the class's public static methods of that
 * name it takes the one whose Java parameter and result types carry the
 * declaration's types; a functional method's self, and a dotted method's self,
 * go first.  It calls the method by reflection, each argument unboxed and the
 * result boxed at the declared result type.  A helper's raise of an exception
 * class of the compiled path, "fortress.<Api>$<Name>", becomes the raise of the
 * library's own exception object <Name>, as ZZ32.overflow() raises IntegerOverflow.
 */
public class StaticNativeApp extends NativeMeth {
    private final Method m;
    private final Class<?>[] ps;
    private final String result;     // the declared result type's name
    private final int selfAt;        // index of self among the declared parameters, or -1
    private int arity;
    private final NativeApp own;     // walk's own operation that answers the helper, or null

    private static String typeName(TypeOrPattern t) {
        if (t instanceof TupleType && ((TupleType) t).getElements().isEmpty()) return "()";
        if (t instanceof NamedType) return ((NamedType) t).getName().getText();
        return null;
    }

    static boolean hasResultType(Applicable defn) {
        Option<Type> r = NodeUtil.getReturnType(defn);
        return r != null && r.isSome();
    }

    /** The name of the declared result type, or null. */
    static String declaredResult(Applicable defn) {
        return hasResultType(defn) ? typeName(NodeUtil.getReturnType(defn).unwrap()) : null;
    }

    /** The Java types whose values walk makes of its own and takes back (unbox and box). */
    static boolean carried(Class<?> c) {
        return c == int.class || c == long.class || c == double.class || c == float.class
            || c == boolean.class || c == String.class || c == BigInteger.class
            || c == FortressBufferedWriter.class || c == FortressBufferedReader.class;
    }

    /**
     * Whether t, written in the component unit, is the row's type.  A name of another component's type holds
     * its api; a name without one is a type of unit itself, and none of the table where unit is not known.
     */
    private static boolean isRow(NativeTypes.Row r, TypeOrPattern t, APIName unit) {
        if (!(t instanceof NamedType)) return t instanceof Type && r.names((Type) t, unit);
        Id name = ((NamedType) t).getName();
        APIName api = name.getApiName().unwrap(unit);
        return api != null && r.names(name.getText(), api.getText());
    }

    /** Whether t names a static parameter: walk's rewrite has every named type as a VarType, and a trait or an object at the top level. */
    private static boolean isTypeParameter(Type t) {
        return t instanceof VarType && ((VarType) t).getLexicalDepth() != Environment.TOP_LEVEL;
    }

    /** Whether the declaration is a method: its operation has self beside the declared parameters, or self is one of them. */
    static boolean hasSelf(NativeOperation op, Applicable defn) {
        return op.getArgs().size() > NodeUtil.getParams(defn).size() || NodeUtil.selfParameterIndex(defn) >= 0;
    }

    /**
     * The helper of the operation that is the body of defn, by the table's one rule (NativeTypes.choose), at
     * the types that defn declares, as the environment e of the declaration reads them.  declarer is the type
     * of self, where it is known; where it is not, any Java type takes self.  own holds where walk answers the
     * helper with an operation of its own, which takes and gives walk's values as they are: there each Java
     * type of the table is carried.  A declaration without a result type is refused by NativeApp.init.
     */
    static NativeTypes.Choice choose(NativeOperation op, final Applicable defn, final FType declarer, Environment e, final boolean own) {
        final List<String> names = new ArrayList<String>();
        final List<TypeOrPattern> types = new ArrayList<TypeOrPattern>();   // null for self, and where none is declared
        if (hasSelf(op, defn)) {
            names.add("self");
            types.add(null);
        }
        for (Param p : NodeUtil.getParams(defn)) {
            if (p.getName().getText().equals("self")) continue;
            names.add(p.getName().getText());
            types.add(p.getIdType().unwrap(null));
        }
        final Type result = hasResultType(defn) ? NodeUtil.getReturnType(defn).unwrap() : null;
        final APIName unit = LanguageTypes.component(e);
        return NativeTypes.choose(op.getText(), new NativeTypes.Declaration() {
            private boolean isSelf(int i) { return i == 0 && names.get(0).equals("self"); }

            public List<String> arguments() { return names; }

            public boolean carries(NativeTypes.Row r) { return own || r.java == void.class || carried(r.java); }

            public boolean takes(int i, NativeTypes.Row r) {
                if (isSelf(i)) return declarer == null || r.names(declarer.getName(), LanguageTypes.declaringComponent(declarer));
                return isRow(r, types.get(i), unit);
            }

            public boolean gives(NativeTypes.Row r) {
                return result == null || isRow(r, result, unit) || r.carriesAny() && isTypeParameter(result);
            }

            public String types() {
                List<String> shown = new ArrayList<String>();
                for (int i = 0; i < names.size(); i++) shown.add(isSelf(i) ? self() : shown(types.get(i)));
                return (shown.size() == 1 ? shown.get(0) : "(" + String.join(", ", shown) + ")") + "->" + shown(result);
            }

            private String shown(TypeOrPattern t) { return typeName(t) != null ? typeName(t) : String.valueOf(t); }

            public String self() { return declarer == null ? "self" : declarer.getName(); }
        });
    }

    /**
     * own is null, or walk's own operation in the helper's place, a function or a method: whichever the
     * declaration is, the operation gets what the helper would, self first.
     */
    StaticNativeApp(Method m, Applicable defn, NativeApp own) {
        this.m = m;
        this.own = own;
        this.ps = m.getParameterTypes();
        this.result = declaredResult(defn);
        int at = -1, i = 0;
        for (Param p : NodeUtil.getParams(defn)) { if (p.getName().getText().equals("self")) at = i; i++; }
        this.selfAt = at;
    }

    public int getArity() { return arity; }

    protected void init(Applicable app, boolean isFunctionalMethod) {
        arity = NodeUtil.getParams(app).size() - (isFunctionalMethod ? 1 : 0);
        super.init(app, isFunctionalMethod);
    }

    /** A function, or a functional method with its self among the arguments: self goes first. */
    public FValue applyToArgs(List<FValue> args) {
        if (selfAt <= 0) return call(args);
        List<FValue> all = new ArrayList<FValue>(args);
        all.add(0, all.remove(selfAt));
        return call(all);
    }

    /** A dotted method: self first. */
    public FValue applyMethod(FObject self, List<FValue> args) {
        List<FValue> all = new ArrayList<FValue>(args.size() + 1);
        all.add(self);
        all.addAll(args);
        return call(all);
    }

    private FValue call(List<FValue> args) {
        if (own != null)
            return own instanceof NativeMeth && args.get(0) instanceof FObject
                ? ((NativeMeth) own).applyMethod((FObject) args.get(0), args.subList(1, args.size())) : own.applyToArgs(args);
        if (args.size() != ps.length) return error("Native " + m + " given " + args.size() + " arguments");
        Object[] xs = new Object[ps.length];
        for (int i = 0; i < ps.length; i++) xs[i] = unbox(ps[i], args.get(i));
        try {
            return box(m.getReturnType(), result, m.invoke(null, xs));
        }
        catch (InvocationTargetException e) {
            Throwable t = e.getCause();
            FortressError f = raised(t);
            if (f != null) throw f;
            if (t instanceof RuntimeException) throw (RuntimeException) t;
            if (t instanceof Error) throw (Error) t;
            return error(t.toString());
        }
        catch (IllegalAccessException e) {
            return error(e.toString());
        }
    }

    private static final Pattern RAISE = Pattern.compile("^fortress\\.\\w+\\$(\\w+)$");

    /** A helper's Utility.makeFortressException("fortress.<Api>$<Name>") names a compiled class;
        under walk it becomes the library's own exception object <Name>. */
    static FortressError raised(Throwable t) {
        if (!(t instanceof FortressImplementationError) || t.getMessage() == null) return null;
        Matcher x = RAISE.matcher(t.getMessage());
        if (!x.matches()) return null;
        return new FortressError((FObject) Driver.getFortressLibrary().getRootValue(x.group(1)));
    }

    static Object unbox(Class<?> c, FValue v) {
        if (c == int.class) return v instanceof FChar ? ((FChar) v).getChar() : v.getInt();
        if (c == long.class) return v.getLong();
        if (c == double.class) return v.getFloat();
        if (c == float.class) return (float) v.getFloat();
        if (c == boolean.class) return ((FBool) v).getBool();
        if (c == String.class) return v.getString();
        if (c == BigInteger.class) return v.getBigInteger();
        if (c == FortressBufferedWriter.class) {
            if (v instanceof JavaBufferedWriterObject.Value) return ((JavaBufferedWriterObject.Value) v).getWriter();
            return error("No Java FortressBufferedWriter carries " + v);
        }
        if (c == FortressBufferedReader.class) {
            if (v instanceof JavaBufferedReaderObject.Value) return ((JavaBufferedReaderObject.Value) v).getReader();
            return error("No Java FortressBufferedReader carries " + v);
        }
        return error("No interpreter value for a Java " + c.getName());
    }

    /** The result at the declared type: int as ZZ32, NN32, Char, ZZ8, ZZ16, NN8 or NN16; long as ZZ64 or NN64. */
    static FValue box(Class<?> c, String declared, Object r) {
        if (c == void.class) return FVoid.V;
        if (c == int.class) {
            int i = (Integer) r;
            if ("NN32".equals(declared)) return FNN32.make(i);
            if ("Char".equals(declared)) return FChar.make(i);
            if ("ZZ8".equals(declared)) return FZZ8.make(i);
            if ("ZZ16".equals(declared)) return FZZ16.make(i);
            if ("NN8".equals(declared)) return FNN8.make(i);
            if ("NN16".equals(declared)) return FNN16.make(i);
            return FInt.make(i);
        }
        if (c == long.class) {
            long l = (Long) r;
            if ("NN64".equals(declared)) return FNN64.make(l);
            return FLong.make(l);
        }
        if (c == double.class) return FFloat.make((Double) r);
        if (c == float.class) return FRR32.make((Float) r);
        if (c == boolean.class) return FBool.make((Boolean) r);
        if (c == String.class) return FString.make((String) r);
        if (c == BigInteger.class) return FBigNum.make((BigInteger) r);
        if (c == FortressBufferedWriter.class) return JavaBufferedWriterObject.make((FortressBufferedWriter) r);
        if (c == FortressBufferedReader.class) return JavaBufferedReaderObject.make((FortressBufferedReader) r);
        return error("No interpreter value for a Java " + c.getName());
    }
}
