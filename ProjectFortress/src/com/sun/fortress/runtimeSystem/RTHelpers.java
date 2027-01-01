/*
 * Created on Aug 1, 2011
 *
 */
package com.sun.fortress.runtimeSystem;

import java.lang.invoke.MethodHandle;
import java.lang.invoke.MethodHandles;
import java.lang.invoke.MethodType;
import java.lang.reflect.Method;
import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.Iterator;
import java.util.List;
import java.util.Objects;
import java.util.concurrent.ConcurrentHashMap;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.runtimeValues.FVoid;
import com.sun.fortress.compiler.runtimeValues.FZZ32;
import com.sun.fortress.compiler.runtimeValues.RTTI;
import com.sun.fortress.compiler.runtimeValues.RTTIsize;
import com.sun.fortress.compiler.runtimeValues.TupleValue;
import com.sun.fortress.useful.MagicNumbers;

public class RTHelpers {   
    /** The class of the type stem at the static arguments params; stem holds the operator at each opr parameter, whose place in params is null. */
    static public Class getRTTIclass(String stem, RTTI[] params) {
        CompiledName type = CompiledName.ofClass(stem);
        List<String> operators = type.argumentTexts();
        List<String> arguments = new ArrayList<String>(params.length);
        int j = 0;
        for (RTTI param : params)
            arguments.add(param == null ? operators.get(j++) : param.className());
        String mangledClassName = Naming.mangleFortressIdentifier(CompiledName.spell(type.stem(), arguments));
        String mangledDots = Naming.sepToDot(mangledClassName);
        
        try {
            return MainWrapper.icl.loadClass(mangledDots); //ONLY.loadClass(Naming.sepToDot(mangledClassName), false);
        } catch (ClassNotFoundException e) {
            e.printStackTrace();
            throw new RuntimeException("class " + mangledClassName.toString() + " failed to load");
        }
    }
    
    static public Class getRTTIclass(String stem, RTTI param1) {
        RTTI[] params = { param1 };
        return getRTTIclass(stem, params);
    }
    
    static public Class getRTTIclass(String stem, RTTI param1, RTTI param2) {
        RTTI[] params = { param1, param2 };
        return getRTTIclass(stem, params);
    }
    
    static public Class getRTTIclass(String stem, RTTI param1, RTTI param2, RTTI param3) {
        RTTI[] params = { param1, param2, param3 };
        return getRTTIclass(stem, params);
    }
    
    static public Class getRTTIclass(String stem, RTTI param1, RTTI param2, RTTI param3, RTTI param4) {
        RTTI[] params = { param1, param2, param3, param4 };
        return getRTTIclass(stem, params);
    }
    
    static public Class getRTTIclass(String stem, RTTI param1, RTTI param2, RTTI param3, RTTI param4, RTTI param5) {
        RTTI[] params = { param1, param2, param3, param4, param5 };
        return getRTTIclass(stem, params);
    }

    static public Class getRTTIclass(String stem, RTTI param1, RTTI param2, RTTI param3, RTTI param4, RTTI param5, RTTI param6) {
        RTTI[] params = { param1, param2, param3, param4, param5, param6 };
        return getRTTIclass(stem, params);
    }

    //generic method in non-generic trait
    static public Object findGenericMethodClosure(long l, BAlongTree t, String tcn, String sig) {
        if (InstantiatingClassloader.LOG_LOADS)
            System.err.println("findGenericMethodClosure("+l+", t, " + tcn +", " + sig +")");
    
        CompiledName written = CompiledName.read(sig);
        String class_we_want = atArguments(asCalled(tcn, written), written.arguments());
        return RTHelpers.loadClosureClass(l, t, class_we_want, sig);
    }

    //generic method in generic trait
    static public Object findGenericMethodClosure(long l, BAlongTree t,
            String tcn, String sig, String trait_sig) {
        if (InstantiatingClassloader.LOG_LOADS)
            System.err.println("findGenericMethodClosure("+l+", t, " + tcn +
                    ", " + sig +", " + trait_sig + ")");
    
        CompiledName written = CompiledName.read(sig);
        List<CompiledName> arguments = new ArrayList<CompiledName>(written.arguments());
        arguments.addAll(CompiledName.read(trait_sig).arguments());
        String class_we_want = atArguments(asCalled(tcn, written), arguments);
        return RTHelpers.loadClosureClass(l, t, class_we_want, sig);
    }

    /*
     * The template that a call reaches through a generic method's finder, which names the
     * template named template, with the static arguments' text sig: where the call writes them
     * (Naming.WRITTEN_TAG) and the finder's type chooses among several methods, the one that
     * chooses for such calls.
     */
    private static CompiledName asCalled(String template, CompiledName sig) {
        CompiledName plain = CompiledName.read(template);
        if (!sig.stem().equals(Naming.WRITTEN_TAG)) return plain;
        CompiledName tagged = plain.tagged(Naming.WRITTEN_TAG);
        return InstantiatingClassloader.hasTemplate(MainWrapper.icl, tagged) ? tagged : plain;
    }

    /* The class file's name for the class of the template at these static arguments. */
    private static String atArguments(CompiledName template, List<CompiledName> arguments) {
        return Naming.mangleFortressIdentifier(template.withArguments(arguments).text());
    }

    /**
     * The closure of a generic method's instance that table t keeps under key l for the static
     * arguments' text sig, or null.  The key is a hash of the text
     * (CodeGen.emitFindGenericMethodClosure), so a hit compares the text that its closure was
     * made for, by identity first.  The method's finder calls it
     * (CodeGen.generateGenericMethodClosureFinder).
     */
    public static Object cachedGenericMethodClosure(BAlongTree t, long l, String sig) {
        for (BAlongTree.Instance i = (BAlongTree.Instance) t.get(l); i != null; i = i.next)
            if (i.madeFor == sig || sig.equals(i.madeFor))
                return i.instance;
        return null;
    }

    /**
     * Loads class_we_want, and returns the closure that table t keeps under key l made for
     * madeFor, the static arguments' text or serial numbers, making it and keeping it there
     * where the table has none; one made for other static arguments under the same key stays.
     * @param l
     * @param t
     * @param class_we_want
     * @param madeFor
     * @throws Error
     */
    static Object loadClosureClass(long l, BAlongTree t,
            String class_we_want, Object madeFor) throws Error {
        Class cl;
        try {
            ClassLoader icl = MainWrapper.icl;
            cl = icl.loadClass(Naming.sepToDot(class_we_want));
            // cl = Class.forName(class_we_want, true, icl);
            synchronized (t) {
                BAlongTree.Instance first = (BAlongTree.Instance) t.get(l);
                for (BAlongTree.Instance i = first; i != null; i = i.next)
                    if (Objects.deepEquals(i.madeFor, madeFor))
                        return i.instance;
                Object o = cl.newInstance();
                t.put(l, new BAlongTree.Instance(madeFor, o, first));
                return o;
            }
        } catch (VerifyError e) {
            System.err.println("Class " + class_we_want + " failed to verify.");
            e.printStackTrace();
        } catch (ClassNotFoundException e) {
            System.err.println("Class " + class_we_want + " failed to load (class not found).");
            e.printStackTrace();
        } catch (InstantiationException e) {
            System.err.println("Class " + class_we_want + " failed to load (instantiation exception).");
            e.printStackTrace();
        } catch (IllegalAccessException e) {
            System.err.println("Class " + class_we_want + " failed to load (illegal access).");
            e.printStackTrace();
        }
        
        throw new Error("Not supposed to happen; some template class must be missing.");
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI[] params) {
        //compute hashed key from RTTIs
        long hash = 0;
        for(int i = 0; i < params.length; i++) {
            hash = hash + params[i].getSN()*MagicNumbers.a(i);
        }
        
        //look in tree: a hit is the closure made for these static arguments; a generic
        //method's table also keeps its finder's closures, made for a text
        for (BAlongTree.Instance i = (BAlongTree.Instance) t.get(hash); i != null; i = i.next)
            if (i.madeFor instanceof long[] && sameSerialNumbers((long[]) i.madeFor, params))
                return i.instance;
        
        //otherwise, get new instance by building class to get
        List<CompiledName> arguments = new ArrayList<CompiledName>(params.length);
        for (RTTI param : params) arguments.add(CompiledName.read(param.className()));
        String class_we_want = Naming.sepToDot(atArguments(CompiledName.read(stem), arguments));
        
        //load closure class and save into table, with the serial numbers that it is made for
        long[] serialNumbers = new long[params.length];
        for (int i = 0; i < params.length; i++) serialNumbers[i] = params[i].getSN();
        return loadClosureClass(hash,t,class_we_want,serialNumbers);   
    }

    /* Whether serialNumbers are those of the static arguments params. */
    private static boolean sameSerialNumbers(long[] serialNumbers, RTTI[] params) {
        if (serialNumbers.length != params.length) return false;
        for (int i = 0; i < params.length; i++)
            if (serialNumbers[i] != params[i].getSN()) return false;
        return true;
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI param1) {
        RTTI[] params = { param1 };
        Object cclass = loadClosureClass(t, stem, params); 
        return cclass;
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI param1, RTTI param2) {
        RTTI[] params = { param1, param2 };
        return loadClosureClass(t, stem, params);
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI param1, RTTI param2, RTTI param3) {
        RTTI[] params = { param1, param2, param3 };
        return loadClosureClass(t, stem, params);
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI param1, RTTI param2, RTTI param3, RTTI param4) {
        RTTI[] params = { param1, param2, param3, param4 };
        return loadClosureClass(t, stem, params);
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI param1, RTTI param2, RTTI param3, RTTI param4, RTTI param5) {
        RTTI[] params = { param1, param2, param3, param4, param5 };
        return loadClosureClass(t, stem, params);
    }

    public static Object loadClosureClass(BAlongTree t, String stem, RTTI param1, RTTI param2, RTTI param3, RTTI param4, RTTI param5, RTTI param6) {
        RTTI[] params = { param1, param2, param3, param4, param5, param6 };
        return loadClosureClass(t, stem, params);
    }

    /** The greatest type below a and b: one of them, or their intersection.  One that is null has no say. */
    public static RTTI least(RTTI a, RTTI b) {
        if (a == null || b == null) return a == null ? b : a;
        if (!(a instanceof Meet || b instanceof Meet))
            return b.runtimeSupertypeOf(a) ? a : a.runtimeSupertypeOf(b) ? b : Meet.of(new RTTI[] { a, b });
        List<RTTI> types = new ArrayList<RTTI>(Arrays.asList(members(a)));
        for (RTTI t : members(b)) {
            boolean above = false;
            for (RTTI u : types) above |= t.runtimeSupertypeOf(u);
            if (above) continue;
            for (Iterator<RTTI> i = types.iterator(); i.hasNext();)
                if (i.next().runtimeSupertypeOf(t)) i.remove();
            types.add(t);
        }
        return types.size() == 1 ? types.get(0) : Meet.of(types.toArray(new RTTI[0]));
    }

    private static RTTI[] members(RTTI t) {
        return t instanceof Meet ? ((Meet) t).types : new RTTI[] { t };
    }

    /** The one of a and b that lies above the other, or what lies below each type that both lie below.  One that is null has no say. */
    public static RTTI join(RTTI a, RTTI b) {
        if (a == null || b == null) return a == null ? b : a;
        return a.runtimeSupertypeOf(b) ? a : b.runtimeSupertypeOf(a) ? b : union(new RTTI[] { a, b });
    }

    /** The descriptor of the union of types. */
    public static RTTI union(RTTI[] types) {
        List<RTTI> key = Arrays.asList(types);
        Join before = Join.made.get(key);
        if (before != null) return before;
        Join one = new Join(types);
        before = Join.made.putIfAbsent(key, one);
        return before == null ? one : before;
    }

    /**
     * The static argument below which joined lies, the join of some types, and which least is
     * the greatest type below the bounds of.  An intersection has no descriptor that a class
     * can read, so joined stands in for it where it is one type.
     */
    public static RTTI argument(RTTI least, RTTI joined) {
        return least instanceof Meet && !(joined instanceof Join) ? joined : least;
    }

    /** Whether t is an intersection, which can be of types that exclude each other. */
    public static boolean isIntersection(RTTI t) {
        return t instanceof Meet;
    }

    /** The intersection of types of which none lies below another. */
    private static final class Meet extends RTTI {
        private static final ConcurrentHashMap<List<RTTI>, Meet> made = new ConcurrentHashMap<List<RTTI>, Meet>();
        final RTTI[] types;

        private Meet(RTTI[] types) {
            super(Meet.class);
            this.types = types;
        }

        /* One for the same types, since the closures of an instance are kept by the serial numbers. */
        static Meet of(RTTI[] types) {
            Arrays.sort(types, new Comparator<RTTI>() {
                public int compare(RTTI a, RTTI b) {
                    return a.className().compareTo(b.className());
                }
            });
            Meet one = new Meet(types), before = made.putIfAbsent(Arrays.asList(types), one);
            return before == null ? one : before;
        }

        @Override
        public boolean runtimeSupertypeOf(RTTI other) {
            for (RTTI t : types)
                if (!t.runtimeSupertypeOf(other)) return false;
            return true;
        }

        /* As the code generator names the type (NamingCzar.makeBoxedIntersectionName). */
        @Override
        public String className() {
            return CompiledName.spell(Naming.INTERSECTION, classNames(types));
        }
    }

    /** The union of types: one for the same types, since the closures of an instance are kept by the serial numbers. */
    private static final class Join extends RTTI {
        static final ConcurrentHashMap<List<RTTI>, Join> made = new ConcurrentHashMap<List<RTTI>, Join>();
        private final RTTI[] types;

        Join(RTTI[] types) {
            super(Join.class);
            this.types = types;
        }

        @Override
        public boolean runtimeSupertypeOf(RTTI other) {
            if (other.unionMembers() != null) return super.runtimeSupertypeOf(other);
            for (RTTI t : types)
                if (t.runtimeSupertypeOf(other)) return true;
            return false;
        }

        /* As the code generator names the type (NamingCzar.makeBoxedUnionName). */
        @Override
        public String className() {
            return CompiledName.spell(Naming.UNION, classNames(types));
        }

        @Override
        public RTTI[] unionMembers() {
            return types;
        }
    }

    /** The number that the static argument of a size's descriptor is. */
    public static BigInteger size(RTTI size) {
        return ((RTTIsize) size).value();
    }

    /** The size that op makes of l and r, null where it is not computed (Naming.sizeOp). */
    public static BigInteger size(BigInteger l, BigInteger r, String op) {
        return l == null || r == null ? null : Naming.sizeOp(op, l, r);
    }

    /** Whether the condition l op r holds; a size that is not computed meets none. */
    public static boolean sizesHold(BigInteger l, BigInteger r, String op) {
        return l != null && r != null && Naming.sizeCompare(op, l, r);
    }

    /** Whether the static argument of a boolean's descriptor is true. */
    public static boolean isTrue(RTTI bool) {
        return bool.className().equals("true");
    }

    /* argumentsOf's answers, by the type and then by the stem; NONE where there is none. */
    private static final ConcurrentHashMap<RTTI, ConcurrentHashMap<String, RTTI[]>> argumentsFound =
        new ConcurrentHashMap<RTTI, ConcurrentHashMap<String, RTTI[]>>();
    private static final RTTI[] NONE = {};

    /**
     * The static arguments of the instance of the type stem that the type t is or extends, null
     * where it is below none.  places has for each static parameter of stem an o where it is an
     * operator, which the names of a type's descriptors hold, or a t where a descriptor's
     * getter answers the argument.
     */
    public static RTTI[] argumentsOf(RTTI t, String stem, String places) {
        ConcurrentHashMap<String, RTTI[]> found = argumentsFound.get(t);
        if (found == null) {
            argumentsFound.putIfAbsent(t, new ConcurrentHashMap<String, RTTI[]>());
            found = argumentsFound.get(t);
        }
        RTTI[] arguments = found.get(stem);
        if (arguments == null) {
            for (Class c = t.getClass(); c != null; c = c.getSuperclass())
                arguments = argumentsIn(c.getInterfaces(), t, stem, places, arguments);
            found.put(stem, arguments == null ? NONE : arguments);
        }
        return arguments == NONE ? null : arguments;
    }

    private static RTTI[] argumentsIn(Class[] interfaces, RTTI t, String stem, String places, RTTI[] found) {
        for (Class c : interfaces) {
            CompiledName name = CompiledName.ofClass(c.getName());
            if (name.hasBrackets() && name.atOperators() && name.stem().equals(stem)) {
                RTTI[] here = argumentsAt(c, name.argumentTexts(), t, places);
                if (found != null && !Arrays.equals(found, here))
                    throw new Error("The type " + t.className() + " is below two instances of " + stem);
                found = here;
            }
            found = argumentsIn(c.getInterfaces(), t, stem, places, found);
        }
        return found;
    }

    private static RTTI[] argumentsAt(Class descriptors, List<String> operators, RTTI t, String places) {
        RTTI[] arguments = new RTTI[places.length()];
        int operator = 0, other = Naming.STATIC_PARAMETER_ORIGIN;
        for (int i = 0; i < arguments.length; i++)
            if (places.charAt(i) == 'o') {
                arguments[i] = RTTIsize.of(operators.get(operator++));
            } else {
                String getter = Naming.staticParameterGetterName("", other++);
                for (Method m : descriptors.getDeclaredMethods())
                    if (m.getName().endsWith(getter))
                        try {
                            arguments[i] = (RTTI) m.invoke(t);
                        } catch (ReflectiveOperationException e) {
                            throw new Error(e);
                        }
            }
        return arguments;
    }

    /** The values that a call hands over as the one value v: the elements of a tuple, none for (), else v alone. */
    public static Object[] values(Object v) {
        if (v instanceof FVoid) return new Object[0];
        if (!(v instanceof TupleValue)) return new Object[] { v };
        TupleValue t = (TupleValue) v;
        Object[] values = new Object[t.size()];
        for (int i = 0; i < values.length; i++) values[i] = t.get(i);
        return values;
    }

    /** The values that v, the one argument of a call, hands over where it is a tuple or () and they are least or more; else null. */
    public static Object[] elements(Object v, int least) {
        if (!(v instanceof TupleValue || v instanceof FVoid)) return null;
        Object[] values = values(v);
        return values.length < least ? null : values;
    }

    /** Whether each of values from the place from up to the place to is of the type t. */
    public static boolean areOf(Object[] values, int from, int to, RTTI t) {
        for (int i = from; i < to; i++)
            if (!t.runtimeSupertypeOf(((fortress.AnyType.Any) values[i]).getRTTI())) return false;
        return true;
    }

    /**
     * The one value that values are together: a tuple, () of none, or one value itself.  The
     * tuple's class has the element type Any at each place, which every value has.  Its type is
     * that of its elements, whatever its class (InstantiatingClassloader.instantiateConcreteTuple).
     */
    public static Object tuple(Object[] values) {
        if (values.length == 0) return FVoid.make();
        if (values.length == 1) return values[0];
        String tuple = CompiledName.spell(InstantiatingClassloader.CONCRETE_TUPLE, Collections.nCopies(values.length, Naming.ANY_TYPE_CLASS));
        try {
            return method(MainWrapper.icl.loadClass(Naming.sepToDot(Naming.mangleFortressIdentifier(tuple))), "make", values.length).invoke(null, values);
        } catch (ReflectiveOperationException e) {
            throw new Error(e);
        }
    }

    /**
     * The array of a varargs parameter whose elements have the type elem, of the values from the
     * place from on, in order.  factory names the template of the library's function that makes
     * one (CodeGen.varargsFactory).
     */
    public static Object varargsArray(String factory, RTTI elem, Object[] values, int from) {
        try {
            Object make = loadClosureClass(factories, factory, elem, RTTIsize.of("0"), RTTIsize.of(String.valueOf(values.length - from)));
            Object array = (Object) MADE.get(make.getClass()).invokeExact(make);
            MethodHandle put = PUT.get(array.getClass());
            for (int i = from; i < values.length; i++) put.invokeExact(array, FZZ32.make(i - from), values[i]);
            return array;
        } catch (RuntimeException | Error e) {
            throw e;
        } catch (Throwable e) {
            throw new Error(e);
        }
    }

    private static final BAlongTree factories = new BAlongTree();

    /** By the class of the closure of a function without parameters: its call. */
    private static final ClassValue<MethodHandle> MADE = new ClassValue<MethodHandle>() {
        @Override
        protected MethodHandle computeValue(Class<?> c) {
            try {
                return MethodHandles.publicLookup().unreflect(method(c, Naming.APPLY_METHOD, 0)).asType(MethodType.genericMethodType(1));
            } catch (IllegalAccessException e) {
                throw new Error(e);
            }
        }
    };

    /** By the class of a varargs parameter's array: what puts an element, cast to the elements' type, at its index. */
    private static final ClassValue<MethodHandle> PUT = new ClassValue<MethodHandle>() {
        @Override
        protected MethodHandle computeValue(Class<?> c) {
            try {
                MethodHandle put = MethodHandles.publicLookup().unreflect(method(c, Naming.ARRAY_PUTTER, 2));
                Class<?> elem = put.type().parameterType(2);
                CompiledName.Kind kind = CompiledName.ofClass(elem.getName()).kind();
                /* as InstantiatingClassloader.generalizedCastTo casts it */
                Method cast = kind == CompiledName.Kind.TUPLE ? method(ofValues(InstantiatingClassloader.CONCRETE_, elem), InstantiatingClassloader.CAST_TO, 1)
                    : kind == CompiledName.Kind.ARROW ? ofValues(InstantiatingClassloader.ABSTRACT_, elem).getMethod(InstantiatingClassloader.CAST_TO, Object.class)
                    : null;
                if (cast != null) put = MethodHandles.filterArguments(put, 2, MethodHandles.publicLookup().unreflect(cast));
                return put.asType(MethodType.methodType(void.class, Object.class, FZZ32.class, Object.class));
            } catch (ReflectiveOperationException e) {
                throw new Error(e);
            }
        }
    };

    /* The class of the values of the tuple or arrow type of the class type, whose name begins with prefix. */
    private static Class<?> ofValues(String prefix, Class<?> type) throws ClassNotFoundException {
        String name = prefix + CompiledName.ofClass(type.getName()).text();
        return MainWrapper.icl.loadClass(Naming.sepToDot(Naming.mangleFortressIdentifier(name)));
    }

    /* The method of the class c of that name and number of parameters whose last parameter's type is the narrowest.
       One with an erased parameter has the type's name after its own (Naming.mangleMethodSignature). */
    private static Method method(Class<?> c, String name, int parameters) {
        Method found = null;
        for (Method m : c.getMethods())
            if ((m.getName().equals(name) || Naming.demangleFortressIdentifier(m.getName()).startsWith(name + Naming.UNION_OX)) && m.getParameterCount() == parameters &&
                (found == null || parameters > 0 && found.getParameterTypes()[parameters - 1].isAssignableFrom(m.getParameterTypes()[parameters - 1])))
                found = m;
        if (found == null) throw new Error("No method " + name + " in " + c.getName());
        return found;
    }

    /**
     * @param string_constant
     */
    public static void symbolicLdc( MethodVisitor mv, String string_constant) {
        String loadString = Naming.opForString(Naming.stringMethod, string_constant);
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.magicInterpClass, loadString, "()Ljava/lang/String;");
    }
}
