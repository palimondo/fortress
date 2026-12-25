package com.sun.fortress.interpreter.glue;

import static com.sun.fortress.exceptions.ProgramError.error;
import com.sun.fortress.compiler.NativeTypes;
import com.sun.fortress.compiler.runtimeValues.FortressBufferedReader;
import com.sun.fortress.compiler.runtimeValues.FortressBufferedWriter;
import com.sun.fortress.compiler.runtimeValues.FortressImplementationError;
import com.sun.fortress.exceptions.FortressError;
import com.sun.fortress.interpreter.Driver;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.types.FTraitOrObjectOrGeneric;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.interpreter.evaluator.values.*;
import com.sun.fortress.interpreter.glue.prim.JavaBufferedReaderObject;
import com.sun.fortress.interpreter.glue.prim.JavaBufferedWriterObject;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.HasAt;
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

    static String typeName(TypeOrPattern t) {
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

    /** The component whose own FlatString declares the library's String values. */
    static final String FLAT_STRING_COMPONENT = "FlatString";

    /**
     * The name at which a value of the type t, declared in the environment e, is read, or null: t's own name,
     * which no program can give its own type where the table has it, except FlatString; that is the library's
     * own only as the api FlatString's, or where the component FlatString declares it.
     */
    private static String nameOf(TypeOrPattern t, Environment e) {
        String n = typeName(t);
        if (!"FlatString".equals(n)) return n;
        Option<APIName> api = ((NamedType) t).getName().getApiName();
        return FLAT_STRING_COMPONENT.equals(api.isSome() ? api.unwrap().getText() : component(e)) ? n : null;
    }

    /** As nameOf, for the declaring type t, the type of a method's self. */
    static String selfName(FType t) {
        String n = t.getName();
        return "FlatString".equals(n) && !FLAT_STRING_COMPONENT.equals(declaringComponent(t)) ? null : n;
    }

    /** The name of the component that declares the trait or object t, by the environment in which t was built; or null. */
    static String declaringComponent(FType t) {
        return t instanceof FTraitOrObjectOrGeneric ? component(((FTraitOrObjectOrGeneric) t).getWithin()) : null;
    }

    /**
     * The name of the component in which the environment e lies, read from its top level, whose
     * location is that component's node (CUWrapper); or null.
     * A native component's object is built in an environment at its own declaration, under the
     * component's top level.  The linker gives one component to a name, so in a run the component's
     * name and a type's own name identify the type's declaration.
     */
    private static String component(Environment e) {
        if (e == null) return null;
        try {
            HasAt at = (e.isTopLevel() ? e : e.getTopLevel()).getAt();
            return at instanceof Component ? NodeUtil.nameString(((Component) at).getName()) : null;
        } catch (RuntimeException x) {    // an environment with no top level
            return null;
        }
    }

    /**
     * The helper of the operation that is the body of defn, by the table's one rule (NativeTypes.choose), at
     * the declared types' names, as the environment e of the declaration reads them.  declarer is the type of
     * self, where it is known; where it is not, any Java type that walk holds takes self.  A declaration
     * without a result type is refused by NativeApp.init.
     */
    static NativeTypes.Choice choose(NativeOperation op, final Applicable defn, final FType declarer, Environment e) {
        final List<String> names = new ArrayList<String>(), types = new ArrayList<String>();
        boolean hasSelf = op.getArgs().size() > NodeUtil.getParams(defn).size();
        for (Param p : NodeUtil.getParams(defn)) {
            if (p.getName().getText().equals("self")) { hasSelf = true; continue; }
            names.add(p.getName().getText());
            types.add(p.getIdType().isSome() ? nameOf(p.getIdType().unwrap(), e) : null);
        }
        if (hasSelf) {
            names.add(0, "self");
            types.add(0, declarer == null ? ANY_SELF : selfName(declarer));
        }
        final String result = hasResultType(defn) ? nameOf(NodeUtil.getReturnType(defn).unwrap(), e) : null;
        return NativeTypes.choose(op.getText(), new NativeTypes.Declaration() {
            public List<String> arguments() { return names; }

            public boolean carries(NativeTypes.Row r) { return r.java == void.class || carried(r.java); }

            public boolean takes(int i, NativeTypes.Row r) {
                return r.name().equals(types.get(i)) || ANY_SELF.equals(types.get(i));
            }

            public boolean gives(NativeTypes.Row r) {
                return !hasResultType(defn) || r.name().equals(result);
            }

            public String types() {
                List<String> shown = new ArrayList<String>(types);
                if (!names.isEmpty() && names.get(0).equals("self")) shown.set(0, self());
                return (shown.size() == 1 ? shown.get(0) : "(" + String.join(", ", shown) + ")") + "->" + declaredResult(defn);
            }

            public String self() { return declarer == null ? "self" : declarer.getName(); }
        });
    }

    /** The name of a self whose type is not known. */
    private static final String ANY_SELF = "self";

    StaticNativeApp(Method m, Applicable defn) {
        this.m = m;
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
