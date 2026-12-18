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
import com.sun.fortress.useful.Useful;

public class RTHelpers {   
    static public Class getRTTIclass(String stem, RTTI[] params) {
        int lh_angle_index = stem.indexOf(Naming.LEFT_HEAVY_ANGLE);
        List<String> opr_params = null;
        if (lh_angle_index != -1 ) {
            // Not 100% sure of the mangling/dot status here. 
            // might be none because we are dealing with opr parameters.
            String dename = Naming.dotToSep(stem);
            dename = Naming.demangleFortressIdentifier(dename);
            int left = dename.indexOf(Naming.LEFT_HEAVY_ANGLE);
            int right = dename.lastIndexOf(Naming.RIGHT_HEAVY_ANGLE);
            stem = dename.substring(0,lh_angle_index);
            opr_params = RTHelpers.extractStringParameters(dename, left, right);
        }
        StringBuilder classNameBuf = new StringBuilder(stem + Naming.LEFT_OXFORD);
        int j = 0;
        for (int i = 0; i < params.length - 1; i++) {
            String pcl = params[i] == null ?
                    opr_params.get(j++) : params[i].className();
            classNameBuf.append(pcl + Naming.GENERIC_SEPARATOR);
        }
        {
        int i = params.length-1;
        String pcl = params[i] == null ?
                opr_params.get(j++) : params[i].className();
        classNameBuf.append(pcl + Naming.RIGHT_OXFORD);
        }
        
        String mangledClassName = Naming.mangleFortressIdentifier(classNameBuf.toString());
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
    
        int up_index = tcn.indexOf(Naming.UP_INDEX);
        int envelope = tcn.indexOf(Naming.ENVELOPE); // Preceding char is RIGHT_OXFORD;
        int begin_static_params = tcn.indexOf(Naming.LEFT_OXFORD, up_index);
        // int gear_index = tcn.indexOf(Naming.GEAR);
        // String self_class = tcn.substring(0,gear_index) + tcn.substring(gear_index+1,up_index);
        
        String class_we_want = tcn.substring(0,begin_static_params+1) + // self_class + ";" +
            sig.substring(1) + tcn.substring(envelope);
        class_we_want = Naming.mangleFortressIdentifier(class_we_want);
        return RTHelpers.loadClosureClass(l, t, class_we_want, sig);
    }

    //generic method in generic trait
    static public Object findGenericMethodClosure(long l, BAlongTree t,
            String tcn, String sig, String trait_sig) {
        if (InstantiatingClassloader.LOG_LOADS)
            System.err.println("findGenericMethodClosure("+l+", t, " + tcn +
                    ", " + sig +", " + trait_sig + ")");
    
        int up_index = tcn.indexOf(Naming.UP_INDEX);
        int envelope = tcn.indexOf(Naming.ENVELOPE); // Preceding char is RIGHT_OXFORD;
        int begin_static_params = tcn.indexOf(Naming.LEFT_OXFORD, up_index);
        // int gear_index = tcn.indexOf(Naming.GEAR);
        // String self_class = tcn.substring(0,gear_index) + tcn.substring(gear_index+1,up_index);
        
        String class_we_want = tcn.substring(0,begin_static_params+1) + // self_class + ";" +
            Useful.substring(sig,1,-1) + Naming.GENERIC_SEPARATOR + trait_sig.substring(1) + tcn.substring(envelope);
        class_we_want = Naming.mangleFortressIdentifier(class_we_want);
        return RTHelpers.loadClosureClass(l, t, class_we_want, sig);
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
        StringBuilder paramList = new StringBuilder(Naming.LEFT_OXFORD);
        for (int i = 0; i < params.length-1; i++) paramList.append(params[i].className() + Naming.GENERIC_SEPARATOR);
        paramList.append(params[params.length-1].className() + Naming.RIGHT_OXFORD);
        int insertLoc = stem.indexOf(Naming.LEFT_OXFORD + Naming.RIGHT_OXFORD);
        String className = stem.substring(0,insertLoc) + paramList.toString() + stem.substring(insertLoc+2);
        String class_we_want = Naming.sepToDot(Naming.mangleFortressIdentifier(className));
        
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
     * @param s
     * @param leftBracket
     * @param rightBracket
     * @return
     */
    static List<String> extractStringParameters(String s,
                                                             int leftBracket, int rightBracket) {
        
        ArrayList<String> parameters = new ArrayList<String>();
        return InstantiationMap.extractStringParameters(s, leftBracket, rightBracket, parameters);
    }

    public static List<String> extractStringParameters(String s) {
        int leftBracket = s.indexOf(Naming.LEFT_OXFORD);
        int rightBracket = InstantiationMap.templateClosingRightOxford(s);
        return extractStringParameters(s, leftBracket, rightBracket);
    }

    /**
     * @param string_constant
     */
    public static void symbolicLdc( MethodVisitor mv, String string_constant) {
        String loadString = Naming.opForString(Naming.stringMethod, string_constant);
        mv.visitMethodInsn(Opcodes.INVOKESTATIC, Naming.magicInterpClass, loadString, "()Ljava/lang/String;");
    }
}
