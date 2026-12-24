/*
 * Created on Aug 1, 2011
 *
 */
package com.sun.fortress.runtimeSystem;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.runtimeValues.RTTI;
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
    
        String class_we_want = atArguments(tcn, CompiledName.read(sig).arguments());
        return RTHelpers.loadClosureClass(l, t, class_we_want, sig);
    }

    //generic method in generic trait
    static public Object findGenericMethodClosure(long l, BAlongTree t,
            String tcn, String sig, String trait_sig) {
        if (InstantiatingClassloader.LOG_LOADS)
            System.err.println("findGenericMethodClosure("+l+", t, " + tcn +
                    ", " + sig +", " + trait_sig + ")");
    
        List<CompiledName> arguments = new ArrayList<CompiledName>(CompiledName.read(sig).arguments());
        arguments.addAll(CompiledName.read(trait_sig).arguments());
        String class_we_want = atArguments(tcn, arguments);
        return RTHelpers.loadClosureClass(l, t, class_we_want, sig);
    }

    /* The class file's name for the class of the template named template at these static arguments. */
    private static String atArguments(String template, List<CompiledName> arguments) {
        return Naming.mangleFortressIdentifier(CompiledName.read(template).withArguments(arguments).text());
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
        String class_we_want = Naming.sepToDot(atArguments(stem, arguments));
        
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

    /**
     * @param string_constant
     */
    public static void symbolicLdc( MethodVisitor mv, String string_constant) {
        String loadString = Naming.opForString(Naming.stringMethod, string_constant);
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.magicInterpClass, loadString, "()Ljava/lang/String;");
    }
}
