/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.runtimeSystem;

/* NOTE: this should NOT depend on any part of the main compiler, because this
 * is used as part of the runtime system.  There's some refactoring of single
 * sources for important names, that still has to be moved into here.
 */
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.objectweb.asm.Type;

import com.sun.fortress.useful.CheapSerializer;
import com.sun.fortress.useful.F;
import com.sun.fortress.useful.Pair;
import com.sun.fortress.useful.ProjectedList;
import com.sun.fortress.useful.Triple;
import com.sun.fortress.useful.Useful;
import com.sun.fortress.useful.VersionMismatch;

public class Naming {
    
    public static final String ABSTRACT_ARROW = "AbstractArrow";
    public static final String CONCRETE_TUPLE = "ConcreteTuple";

    private final static
    
    CheapSerializer.PAIR<
        String,
        List<Triple<String, String, Integer>>> xlationSerializer = 
            
            new CheapSerializer.PAIR<String,List<Triple<String, String, Integer>>>(
                    CheapSerializer.STRING,
                    new CheapSerializer.LIST<Triple<String, String, Integer>>(
                            new CheapSerializer.TRIPLE<String, String, Integer>(
                                    CheapSerializer.STRING,
                                    CheapSerializer.STRING,
                                    CheapSerializer.INTEGER)
                            )
                    )
        ;
    
    public final static class XlationData {
        Pair<String, List<Triple<String, String, Integer>>> data;
        
        public XlationData(String tag) {
            data = new Pair<String, List<Triple<String, String, Integer>>>(tag,
                    new ArrayList<Triple<String, String, Integer>>());
        }
        
        private XlationData(byte[] bytes)  throws VersionMismatch {
            data = xlationSerializer.fromBytes(bytes);
        }
        
        private XlationData(String tag, XlationData other) {
            data =  new Pair<String, List<Triple<String, String, Integer>>>(tag,
                    other.data.getB());
        }
        
        static public XlationData fromBytes(byte[] bytes) throws VersionMismatch {
            return new XlationData(bytes);
        }
        
        public byte[] toBytes() {
            return Naming.xlationSerializer.toBytes(data);
        }
        
        /** The static parameters, without the size conditions. */
        private List<Triple<String, String, Integer>> params() {
            List<Triple<String, String, Integer>> all = data.getB();
            List<Triple<String, String, Integer>> ps = null;
            for (int i = 0; i < all.size(); i++) {
                Triple<String, String, Integer> t = all.get(i);
                if (XL_COND.equals(t.getA())) {
                    if (ps == null) ps = new ArrayList<Triple<String, String, Integer>>(all.subList(0, i));
                } else if (ps != null) ps.add(t);
            }
            return ps == null ? all : ps;
        }

        /** The size conditions of the trait's or object's where clause, each spelled in postfix. */
        public List<String> sizeConditions() {
            List<String> cs = new ArrayList<String>();
            for (Triple<String, String, Integer> t : data.getB())
                if (XL_COND.equals(t.getA())) cs.add(t.getB());
            return cs;
        }

        public void addSizeCondition(String spelled) {
            data.getB().add(new Triple<String, String, Integer>(XL_COND, spelled, 0));
        }

        public List<String> staticParameterNames() {
            List<String> xl =
                new ProjectedList<Triple<String, String, Integer>, String>(
                        params(),
                        new Triple.GetB<String, String, Integer>());
            return xl;
        }
        public List<String> staticParameterKinds() {
            List<String> xl =
                new ProjectedList<Triple<String, String, Integer>, String>(
                        params(),
                        new Triple.GetA<String, String, Integer>());
            return xl;
        }
        
        public final static F<String, Boolean> isOpr = new F<String, Boolean>() {
            @Override
            public Boolean apply(String x) {
                return x.equals(Naming.XL_OPR);
            }
            
        };
        
        public List<Boolean> isOprKind() {
            List<String> xl =
                new ProjectedList<Triple<String, String, Integer>, String>(
                        params(),
                        new Triple.GetA<String, String, Integer>());
            return Useful.applyToAll(xl, isOpr);
        }
        public List<Pair<String,String>> staticParameterKindNamePairs() {
            List<Pair<String,String>> xl =
                new ProjectedList<Triple<String, String, Integer>, Pair<String,String>>(
                        params(),
                        new Triple.GetAB<String, String, Integer>());
            return xl;
        }
        public XlationData setTraitObjectTag(String tag) {
            return new XlationData(tag, this);
        }
        public String first() {
            return data.first();
        }
        
        public void addKindAndNameToStaticParams(Triple<String, String, Integer> p) {
            data.getB().add(p);
        }
        public void addKindAndNameToStaticParams(String sort, String value) {
            data.getB().add(new Triple<String, String, Integer>(sort, value, 0));
        }
    }

    /* 
     * Refactoring note, there may be other defs of these names, that should
     * refer to here instead.
     */
    public final static String RT_VALUES_PKG = "com/sun/fortress/compiler/runtimeValues/";
    public final static String ANY_TYPE_CLASS = "fortress/AnyType$Any";
    
    public final static int TUPLE_ORIGIN = 1;
    public final static int STATIC_PARAMETER_ORIGIN = 1;
    public final static String RTTI_FIELD = "RTTI";
    public final static String RTTI_GETTER = "getRTTI";
    public final static String RTTI_GETTER_CLASS = ANY_TYPE_CLASS;
    public final static String RTTI_CONTAINER_TYPE = RT_VALUES_PKG + "RTTI";
    public final static String RTTI_SINGLETON = "ONLY";
    public final static String RTTI_FACTORY = "factory";
    public final static String TUPLE_RTTI_CONTAINER_TYPE = RT_VALUES_PKG + "TupleRTTI";
    public final static String ARROW_RTTI_CONTAINER_TYPE = RT_VALUES_PKG + "ArrowRTTI";
    public final static String JAVA_RTTI_CONTAINER_TYPE = RT_VALUES_PKG + "JavaRTTI";
    public final static String RTTI_CONTAINER_DESC = "L" + RTTI_CONTAINER_TYPE + ";";
    public final static String RTTI_CONTAINER_ARRAY_DESC = "[L" + RTTI_CONTAINER_TYPE + ";";
    public final static String STATIC_PARAMETER_GETTER_SIG = "()" + RTTI_CONTAINER_DESC;
    public final static String VOID_RTTI_CONTAINER_TYPE = RT_VALUES_PKG + "VoidRTTI";
    public final static String SIZE_RTTI_CONTAINER_TYPE = RT_VALUES_PKG + "RTTIsize";
    public final static String SIZE_RTTI_FACTORY = "of";
    public final static String RTTI_SUBTYPE_METHOD_SIG = "(" + RTTI_CONTAINER_DESC + ")Z";
    public final static String RTTI_SUBTYPE_METHOD_NAME = "runtimeSupertypeOf";

    
    /*
     * Special characters for tagging in generate names.
     * These should not be mathematical operators, nor should they be "letters",
     * including in foreign languages.  Best places to go looking for these are
     * in the "Miscellaneous symbols" (2600) and "Dingbats" (2700) code blocks.
     */
    
    // Used to indicate translation convention to apply to type parameter.
    public final static String FOREIGN_TAG = "\u2615"; // hot beverage == JAVA
    public final static String NORMAL_TAG = "\u263a"; // smiley face == normal case.
    // public final static String INTERNAL_TAG = "\u26a0"; // warning sign -- internal use only (fortress.)

    public final static String ENVELOPE = "\u2709"; // Signals necessary closure
    public final static String CLOSURE_FIELD_NAME = ENVELOPE; // Name of closure field
    public final static String SNOWMAN = "\u2603"; // for empty tuple, sigh.
    public final static String INDEX = "\u261e";  // "__"; // "\u261e"; // white right point index (for dotted of functional methods)
    public final static String BOX = "\u2610"; // ballot box, used to indicate prefix or postfix.
    
    public final static String HEAVY_X = "\u2716"; // heavy X -- stop rewriting in an instantiation, for method_schema tags
    public final static String HEAVY_CROSS = "\u271A"; // heavy CROSS -- stop rewriting in an instantiation, for closure schema tags

    public static final String UP_INDEX = "\u261d"; // Special static parameter for static type of self in generic method invocation
    
    public static final String BOTTOM = "\u2620"; // Bottom --  skull and crossbones
    
    /* Enter is used in calculated references for nat args appearing
     * within uninstantiated generics.  Calculations are converted to RPN,
     * to be simplified at instantiation.
     */
    public static final String ENTER = "\u2386"; // used
    public static final String GENERATED = "\u270e"; // lower right pencil == Desugarer gensyms

    public static final String INTERNAL_SNOWMAN = SNOWMAN;

    public final static char FOREIGN_TAG_CHAR = FOREIGN_TAG.charAt(0);
    public final static char NORMAL_TAG_CHAR = NORMAL_TAG.charAt(0);
    
    public static final char HEAVY_X_CHAR = HEAVY_X.charAt(0);
    public static final char HEAVY_CROSS_CHAR = HEAVY_CROSS.charAt(0);

    public final static String GEAR = "\u2699";

    public final static char LEFT_OXFORD_CHAR = '\u27e6'; // generic
    public final static char RIGHT_OXFORD_CHAR = '\u27e7'; // generic
    public final static char LEFT_PAREN_ORNAMENT_CHAR = '\u2768'; // sig disambig tag
    public final static char RIGHT_PAREN_ORNAMENT_CHAR = '\u2769'; // sig disambig tag
    public final static String LEFT_OXFORD = "\u27e6";
    public final static String RIGHT_OXFORD = "\u27e7";
    
    public final static String LEFT_HEAVY_ANGLE = "\u276e"; // marks Opr parameters in RTTI types
    public final static String RIGHT_HEAVY_ANGLE = "\u276f"; // marks Opr parameters in RTTI types
    public final static char LEFT_HEAVY_ANGLE_CHAR = LEFT_HEAVY_ANGLE.charAt(0); // marks Opr parameters in RTTI types
    public final static char RIGHT_HEAVY_ANGLE_CHAR = RIGHT_HEAVY_ANGLE.charAt(0); // marks Opr parameters in RTTI types

    public final static String XL_BOOL = "bool";
    public final static String XL_INTNAT = "intnat";
    /** A nat static parameter's kind, which the class loader tells from an int's. */
    public final static String XL_NAT = "nat";
    /** A size condition of a trait's or object's where clause, spelled in postfix. */
    public final static String XL_COND = "cond";
    public final static String XL_OPR = "opr";
    public final static String XL_TYPE = "type";
    public final static String XL_UNIT = "unit";
    public final static String XL_DIM = "dim";
    
    /**
     * Name for Arrow-interface generic.
     */
    public final static String ARROW_TAG="Arrow";
    public final static String ARROW_RTTI_TAG = "Arrow*";
    public static String arrowRTTIclass(int n) {
    	return ARROW_RTTI_TAG + n;
    }
    
    /**
     * Name for Tuple-interface generic.
     */
    public final static String TUPLE_TAG="Tuple";
    public final static String TUPLE_RTTI_TAG="Tuple*";
    public static String tupleRTTIclass(int n) {
    	return TUPLE_RTTI_TAG + n;
    }

    public final static String COMPILER_BUILTIN = "CompilerBuiltin";
    public final static String NATIVE_PREFIX_DOT = "native.";

    private static final java.util.regex.Pattern NUMERAL_TYPE =
        java.util.regex.Pattern.compile("fortress/[^/$]*\\$(?:NaturalNumeral|RadixPointNumeral)" + LEFT_OXFORD + ".*");

    /**
     * Whether the name is of a numeral's own type, a library's NaturalNumeral or
     * RadixPointNumeral at its static arguments.  That is a type of the checker
     * alone: a value of it is of the class of the number type that the numeral
     * takes.
     */
    public static boolean isNumeralType(String name) {
        return NUMERAL_TYPE.matcher(name).matches();
    }

    public final static String APPLY_METHOD = "apply";
    public final static String APPLIED_METHOD = "the_function";

    /**
     * The springboard's name and descriptor: the static method of an executable component's
     * class that starts the task pool and calls the component's run, which the code generator
     * writes (CodeGen.generateMainMethod) and MainWrapper calls.  No Fortress function has
     * the descriptor: a compiled function answers an object, FVoid for ().
     */
    public static final String SPRINGBOARD_NAME = "main";
    public static final String SPRINGBOARD_DESC = "()V";
    
    // By default, the static and instance methods would have the same name, which does not work.
    public final static String GENERIC_METHOD_FINDER_SUFFIX_IN_TRAIT = "_static";

    public static final String runtimeValues = "com/sun/fortress/compiler/runtimeValues/";

    // java.lang.Object correctly formatted for asm generation
    public static final String javaObject = "java/lang/Object";
    public static final String javaString = "java/lang/String";
    public static final String javaClass = "java/lang/Class";
    
    //BAlongTrees used to keep track of instantiated instances of generic closures
    public static final String CACHE_TABLE_TYPE = "com/sun/fortress/runtimeSystem/BAlongTree";
    public static final String CACHE_TABLE_DESC = internalToDesc(CACHE_TABLE_TYPE);
    public static String cacheTableName(String definitionID) {
        return withoutFolders(definitionID) + HEAVY_X + "table";
    }

    /* The folders of a place's file in a name made from unambiguous names
     * (NodeFactory.uaName): '_' for the tree's root, or nothing for the root of
     * the disk, then each folder ended by '|', before the file's name, which
     * ends in .fss or .fsi and is followed by the ':' of the line. */
    private static final java.util.regex.Pattern FOLDERS_OF_PLACE =
        java.util.regex.Pattern.compile("_?\\|(?:[^|:{},]*\\|)*(?=[^|:{},]*\\.fs[si]:)");

    /**
     * name with the folders of each source file that it names left out, so that
     * a name made from a declaration's place names the component's file, and not
     * where the file sits on disk.
     */
    public static String withoutFolders(String name) {
        return FOLDERS_OF_PLACE.matcher(name).replaceAll("");
    }
    
    /* Sometimes a generated constant or string depends on a type parameter.
     * In order to efficiently insert the substituted value, it is encoded
     * into a (bogus) method invocation returning the appropriate type.
     * For example, INTERP.hash"this is some string constant"() (returns long).
     * When the Instantiating classloader encounters such a method invocation,
     * it performs the appropriate calculation and replacement.
     * Plan, likely, is to encode strings with a count and characters.
     */
    public static final String magicInterpClass = "CONST";
    public static final String hashMethod = "hash";
    public static final String stringMethod = "String";
    public static final String natMethod = "Nat";

    /**
     * Java descriptors for (boxed) Fortress types, INCLUDING leading L and trailing ;
     */
    static Map<String, String> specialFortressDescriptors = new HashMap<String, String>();
    /**
     * Java descriptors for (boxed) Fortress types, WITHOUT leading L and trailing ;
     */
    static Map<String, String> specialFortressTypes = new HashMap<String, String>();


    static void bl(String lib, String ft, String cl) {
        cl = runtimeValues + cl;
        specialFortressDescriptors.put(lib+ft, "L" + cl + ";");
        specialFortressTypes.put(lib+ft, cl );
    }

    static {
        /*
         * This code is duplicated, mostly, in runtime Naming.java,
         * except that it deals only in strings.
         */
        bl(COMPILER_BUILTIN, "$Boolean", "FBoolean");
        bl(COMPILER_BUILTIN, "$Character", "FCharacter");
        bl(COMPILER_BUILTIN, "$JavaBufferedReader", "FJavaBufferedReader");
        bl(COMPILER_BUILTIN, "$JavaBufferedWriter", "FJavaBufferedWriter");
        bl(COMPILER_BUILTIN, "$RR32", "FRR32");
        bl(COMPILER_BUILTIN, "$RR64", "FRR64");
        bl(COMPILER_BUILTIN, "$ZZ32", "FZZ32");
        bl(COMPILER_BUILTIN, "$ZZ64", "FZZ64");
        bl(COMPILER_BUILTIN, "$ZZ", "FZZ");        
        bl(COMPILER_BUILTIN, "$JavaString", "FJavaString");
        bl("", SNOWMAN, "FVoid");
        bl("", INTERNAL_SNOWMAN, "FVoid");
        bl(COMPILER_BUILTIN, "$Vector", "FVector");
        /* The one library's types that a run-time class of the second set carries, as
           NamingCzar's rows; each key names its library, so both libraries' rows stand. */
        bl("FortressLibrary", "$ZZ32", "FZZ32");
        bl("FortressLibrary", "$ZZ64", "FZZ64");
        bl("FortressLibrary", "$ZZ", "FZZ");
        bl("FortressLibrary", "$NN64", "FNN64");
        bl("FortressLibrary", "$RR64", "FRR64");
        bl("FortressLibrary", "$JavaBufferedReader", "FJavaBufferedReader");
        bl("FortressLibrary", "$JavaBufferedWriter", "FJavaBufferedWriter");
        bl("FortressLibrary", "$JavaArrayStore", "FJavaArrayStore");
        bl("FortressLibrary", "$JavaRR64ArrayStore", "FJavaRR64ArrayStore");
        bl("FortressBuiltin", "$Boolean", "FBoolean");
        bl("FortressBuiltin", "$NN32", "FNN32");
        bl("FortressBuiltin", "$RR32", "FRR32");
        bl("FortressBuiltin", "$Char", "FCharacter");
        bl("FortressBuiltin", "$ZZ8", "FZZ8");
        bl("FortressBuiltin", "$ZZ16", "FZZ16");
        bl("FortressBuiltin", "$NN8", "FNN8");
        bl("FortressBuiltin", "$NN16", "FNN16");
        bl("FlatString", "$FlatString", "FJavaString");
    }

    public static String opForString(String op, String s) {
        return op + "." + s;
    }

    
    private final static String magicDot = magicInterpClass + "." ;
    public static boolean isEncodedConst(String s) {
        return s.startsWith(magicDot);
    }

    public static String encodedOp(String s) {
        int first = s.indexOf('.');
        return s.substring(0, first);
    }
    
    public static String encodedConst(String s) {
        int first = s.indexOf('.');
        return s.substring(first+1);      
    }
    
    /**
     * (Symbolic Freedom) Dangerous characters should not appear in JVM identifiers
     */
    private static final String SF_DANGEROUS = "/.;$<>][:";
    /**
     * (Symbolic Freedom) Escape characters have a translation if they appear following
     * a backslash.
     * Note omitted special case -- leading \= is empty string.
     * Note note \ by itself is not escaped unless it is followed by
     * one of the escape characters.
     */
    private static final String    SF_ESCAPES = "|,?%^_}{!-";
    /**
     * (Symbolic Freedom) Translations of escapes, in corresponding order.
     */
    private static final String SF_TRANSLATES = "/.;$<>][:\\";

    private static final String SF_FIRST_ESCAPES = SF_ESCAPES + "=";

    public static final String FUNCTION_GENERIC_TAG = "function";
    public static final String TRAIT_GENERIC_TAG = "trait";
    public static final String OBJECT_GENERIC_TAG = "object";
    public static final String RTTI_GENERIC_TAG = "rtti";

    public static String javaDescForTaggedFortressType(String ft) {

        //char ch = ft.charAt(0);
        String tx = specialFortressDescriptors.get(ft);
        if (tx != null) {
            return tx; // Should be correct by construction
        }
        return internalToDesc(ft);

//        else if (ch == NORMAL_TAG_CHAR) {
//            //return "L" + mangleFortressIdentifier(ft) + ";";
//            return "L" + (ft) + ";";
//        } else if (ch == INTERNAL_TAG_CHAR) {
//            //return "Lfortress/" + mangleFortressIdentifier(ft) + ";";
//            return "Lfortress/" + (ft) + ";";
//        } else if (ch == FOREIGN_TAG_CHAR) {
//            throw new Error("Haven't figured out JVM xlation of foreign type " + ft);
//        }
//        throw new Error("Bad fortress naming scheme tag (unicode " + Integer.toHexString(ch) +
//                    ") on fortress type " + ft);
    }

    public static String deDot(String s) {
        int lox = s.indexOf(LEFT_OXFORD_CHAR);
        if (lox == -1)
            return s.replace(".", "/");
        // don't de-dot inside of oxford brackets.
        //int rox = s.indexOf(RIGHT_OXFORD_CHAR);
        return s.substring(0, lox).replace(".", "/") +
               s.substring(lox);
    }

    public static String deDollar(String s) {
        return s.replace(".", "$");
    }

    public static String deMangle(String s) {
        if (s.length() < 2 || s.charAt(0) != '\\')
            return s;
        if (s.charAt(1) == '=')
            s = s.substring(2);
        int l = s.length();
        if (l == 0)
            return s;
        StringBuilder sb = new StringBuilder();
        boolean sawback = false;
        for (int i = 0; i < l; i++) {
            char ch = s.charAt(i);
            if (sawback) {
                int j = SF_ESCAPES.indexOf(ch);
                if (j != -1) {
                    sb.append(SF_TRANSLATES.charAt(j));
                    sawback = false;
                    continue;
                }
                sb.append('\\');
            }
            if (ch == '\\') {
                sawback = true;
            } else {
                sawback = false;
                sb.append(ch);
            }
        }
        if (sawback)
            sb.append('\\');

        return sb.toString();
    }



    public static boolean likelyMangled(String s) {
        if (s.length() < 2) return false;
        if (s.charAt(0) != '\\') return false;
        // if (-1 == NF_FIRST_ESCAPES.indexOf(s.charAt(1))) return false;
        return true;
    }



    public static boolean isMangled(String s) {
        int l = s.length();
        if (l < 2) return false;
        if (s.charAt(0) != '\\') return false;
        if (s.charAt(1) == '=') return true;
        return isSubstringMangled(s, l);
    }



    /**
     * @param s
     * @param l
     * @return
     */
    private static boolean isSubstringMangled(String s, int l) {
        for (int i = 0; i < l-1; i++) {
            char ch = s.charAt(i);
            if (ch == '\\' && -1 != SF_ESCAPES.indexOf(s.charAt(i+1)))
                return true;
        }
        return false;
    }



    /**
     * Concatenates s1 and s2, preserving valid-mangling property.
     *
     * @param s1 Validly mangled ("naming freedom") JVM identifier
     * @param s2 Validly mangled ("naming freedom") JVM identifier
     * @return concatenation of s1 and s2, validly mangled if s1 and s2 were validly mangled.
     */
    public static String catMangled(String s1, String s2) {
        int l1 = s1.length();
        int l2 = s2.length();

        // Strictly speaking, empty strings are illegal inputs.
        if (l1 == 0) return s2;
        if (l2 == 0) return s1;

        boolean ms1 = likelyMangled(s1);
        boolean ms2 = likelyMangled(s2);

        if (ms1) {
            // Fancy way to encode the empty string.
            if (l1 == 2 && s1.charAt(1) == '=')
                return s2;

            if (ms2) {
                // ms2 begins with \, hence no accidental escapes
                char ch1 = s2.charAt(1);
                if (ch1 == '=') {
                    // remove embedded \=
                    return Naming.catMangledCheckingJoint(s1, s2.substring(2));
                } else if (ch1 == '-' && l2 > 2 && s2.charAt(2) == '=') {
                    // replace non-first \-= with \=
                    return s1 + "\\" + s2.substring(2);
                } else{
                  return s1 + s2;
                }
            } else {
                return Naming.catMangledCheckingJoint(s1, s2);
            }
        } else if (ms2) {
            char ch1 = s2.charAt(1);

            // If s2 is truly mangled, then prepend \= to concatenation.
                if (ch1 == '=') {
                    if (l2 == 2) {
                        // Fancy way to encode the empty string.
                        return s1;
                    }
                    // definitely mangled, but embedded \=
                    return "\\=" + Naming.catMangledCheckingJoint(s1, s2.substring(2));
                } else if (ch1 == '-' && l2 > 2 && s2.charAt(2) == '=') {
                    // Embedded \-= goes away.
                    String s2sub = s2.substring(3);
                    if (isSubstringMangled(s2sub, l2-3)) {
                        // Joints ok
                        return "\\=" + s1 + "\\=" + s2sub;
                    } else {
                        // Joints ok
                        return s1 + "\\=" + s2sub;
                    }
                } else if (isMangled(s2)) {
                    // mangled for some other reason.
                    return "\\=" + s1 + s2;
                } else {
                    // Joints ok (s2 begins with \\)
                    return s1 + s2;
                }
        } else {
            return Naming.catMangledCheckingJoint(s1, s2);
        }
    }



    /**
     * @param s1
     * @param s2
     * @return
     */
    public static String catMangledCheckingJoint(String s1, String s2) {
        int l1 = s1.length();
        int l2 = s2.length();

        if (l2 == 0)
            return s1;

        if (s1.endsWith("\\") &&
                -1 != (l1 == 1 ? SF_FIRST_ESCAPES : SF_ESCAPES).indexOf(s2.charAt(0))) {
            // must escape trailing \
            return s1.charAt(0) != '\\'
                ? "\\=" + s1 + "-" + s2
                : s1 + "-" + s2;

        } else {
            return s1 + s2;
        }
    }



    public static String catMangled(String s1, String s2, String s3) {
        return catMangled(catMangled(s1,s2), s3);
    }
    public static String catMangled(String s1, String s2, String s3, String s4) {
        return catMangled(catMangled(s1,s2), catMangled(s3,s4));
    }

    public static String mangleMethodSignature(String s) {
        StringBuilder sb = new StringBuilder();
        int l = s.length();
        int i = 0;
        while (i < l) {
            char ch = s.charAt(i);
            switch (ch) {
            case 'B':
            case 'C':
            case 'D':
            case 'F':
            case 'I':
            case 'J':
            case 'S':
            case 'Z':
            case 'V': // should only appear in return if well-formed

            case '[': // eat array indicator
            case '(': // eat intro and outro, assume well-formed
            case ')':
                sb.append(ch);
                i++;
                break;
            case 'L':
                sb.append(ch);
                i = mangleFortressIdentifier(s, i+1, sb, null, false);
                break;
            default:
                Error e = new Error("Was not expecting to see character " + ch + " in " + s);
                throw e;
            }
        }
        return sb.toString();
    }
    
    public static String mangleMethodSignature(String s, StringBuilder erasedContent, boolean erase_UI) {
        // need to work on the erasedContent mangling
        StringBuilder sb = new StringBuilder();
        int l = s.length();
        int i = 0;
        while (i < l) {
            char ch = s.charAt(i);
            switch (ch) {
            case 'B':
            case 'C':
            case 'D':
            case 'F':
            case 'I':
            case 'J':
            case 'S':
            case 'Z':
            case 'V': // should only appear in return if well-formed

            case '[': // eat array indicator
            case ')':
                if (erase_UI && erasedContent.length() > 0) {
                    erasedContent.append("->");
                }
            case '(': // eat intro and outro, assume well-formed
                sb.append(ch);
                i++;
                break;
            case 'L':
                sb.append(ch);
                i = mangleFortressIdentifier(s, i+1, sb, erasedContent, erase_UI);
                break;
            default:
                Error e = new Error("Was not expecting to see character " + ch + " in " + s);
                throw e;
            }
        }
        return sb.toString();
    }

    public static String demangleMethodSignature(String s) {
        StringBuilder sb = new StringBuilder();
        int l = s.length();
        int i = 0;
        while (i < l) {
            char ch = s.charAt(i);
            switch (ch) {
            case 'B':
            case 'C':
            case 'D':
            case 'F':
            case 'I':
            case 'J':
            case 'S':
            case 'Z':
            case 'V': // should only appear in return if well-formed

            case '[': // eat array indicator
            case '(': // eat intro and outro, assume well-formed
            case ')':
                sb.append(ch);
                i++;
                break;
            case 'L':
                sb.append(ch);
                i = demangleFortressIdentifier(s, i+1, sb);
                break;
            default:
                throw new Error("Was not expecting to see character " + ch);
            }
        }
        return sb.toString();
    }

    /**
     * Mangles the chunks of a fortress identifier, where the chunks are
     * delimited by $, /, and ; appearing outside of Oxford brackets.
     *
     * Returns either when the string is exhausted,
     * or after a semicolon is processed.
     *
     * @param s  the string to mangle
     * @param i  the index to begin at
     * @param sb the stringbuffer to which the transformed string is appended.
     * @return the index of the next character to process (if any).
     */
    private static int mangleFortressIdentifier(String s, int start, StringBuilder sb, StringBuilder erasedContent, boolean erase_UI) {
        return mangleOrNotFortressIdentifier(s, start, sb, true, erasedContent, erase_UI);
    }

    public static String mangleFortressIdentifier(String s) {
        if (s == null)
            return null;
        //int l = s.length();
        // Special case of <init> and <clinit>
        if (pointyDelimitedInitMethod(s))
            return s;
        StringBuilder sb = new StringBuilder();
         mangleOrNotFortressIdentifier(s,0, sb, true, null, false);
         String t = sb.toString();
         if (t.contains("\\|FVoid"))
             throw new Error("AHA!");
         return t;
    }

    public static String mangleFortressFileName(String s) {
        if (s == null)
            return null;
       
         StringBuilder sb = new StringBuilder();
         mangleOrNotFortressFileName(s,0, sb,true);
         String t = sb.toString();
         
         return t;
    }

    /**
     * Expects a type, surrounded by L;, or one of the descriptor type characters.
     * @param s
     * @return
     */
    public static String mangleFortressDescriptor(String s) {
        // This is a degenerate case of "signature"; if that is made pickier, this will not work.
        String t =  mangleMethodSignature(s);
        if (t.contains("\\|FVoid"))
            throw new Error("AHA!");
        return t;
    }
    public static String mangleFortressDescriptor(String s, StringBuilder erasedContent, boolean erase_UI) {
        // This is a degenerate case of "signature"; if that is made pickier, this will not work.
        String t =  mangleMethodSignature(s, erasedContent, erase_UI);
        if (t.contains("\\|FVoid"))
            throw new Error("AHA!");
        return t;
    }
    public static String demangleFortressDescriptor(String s) {
        // This is a degenerate case of "signature"; if that is made pickier, this will not work.
        return demangleMethodSignature(s);
    }

    /**
     * Mangles names of methods (and fields?).
     * Mangling includes / and $.
     * Names beginning and end with less-than and greater-than are left along
     * (init, clinit)
     *
     * @param s
     * @return
     */
    public static String mangleMemberName(String s) {
        if (s == null)
            return null;
        //int l = s.length();
        // Special case of <init> and <clinit>
        if (pointyDelimitedInitMethod(s))
            return s;
        return mangleIdentifier(s);
    }

    /**
     * DE-mangles the chunks of a fortress identifier, where the chunks are
     * delimited by $, /, and ; appearing outside of Oxford brackets.
     *
     * Returns either when the string is exhausted,
     * or after a semicolon is processed.
     *
     * @param s  the string to mangle
     * @param i  the index to begin at
     * @param sb the stringbuffer to which the transformed string is appended.
     * @return the index of the next character to process (if any).
     */
    private static int demangleFortressIdentifier(String s, int start, StringBuilder sb) {
        return mangleOrNotFortressIdentifier(s,start, sb, false, null, false);
    }

    public static String demangleFortressIdentifier(String s) {
        if (s == null)
            return null;
        //int l = s.length();

        // Special case of <init> and <clinit>
        if (pointyDelimitedInitMethod(s))
            return s;

        StringBuilder sb = new StringBuilder();
         mangleOrNotFortressIdentifier(s,0, sb, false, null, false);
         return sb.toString();
    }

    /**
     * @param s
     * @param l
     * @return
     */
    public static boolean pointyDelimitedInitMethod(String s) {
        //int l = s.length();
        return s.length() > 0 && s.charAt(0) == '<' && s.endsWith("init>");
    }


    private static int mangleOrNotFortressIdentifier(String s, int start,
            StringBuilder sb, boolean mangleOrNot, StringBuilder erasedContent, boolean erase_UI) {
        // specials = $/;
        return mangleOrNotFortressIdentifier(s, start, sb, mangleOrNot,"$/;", erasedContent, erase_UI);
    }

    private static int mangleOrNotFortressFileName(String s, int start,
            StringBuilder sb, boolean mangleOrNot) {
        // specials = $/;
        return mangleOrNotFortressIdentifier(s, start, sb, mangleOrNot,"$/;.", null, false);
    }

    private static int mangleOrNotFortressIdentifier(String s, int start,
            StringBuilder sb, boolean mangleOrNot,
            String specials, StringBuilder erasedContent, boolean erase_UI) {
        int l = s.length();
        int nesting = 0;

        for (int i = start; i < l; i++) {
            char ch = s.charAt(i);
            if (ch == LEFT_OXFORD_CHAR) {
                nesting++;
            } else if (ch == RIGHT_OXFORD_CHAR) {
                nesting--;
            } else if (nesting == 0 && (-1 != specials.indexOf(ch))) {
                appendNonEmptyMangledSubstring(sb, s, start, i, mangleOrNot, erasedContent, erase_UI);
                sb.append(ch);
                if (ch == ';')
                    return i+1;
                start = i+1;
            }
        }
        appendNonEmptyMangledSubstring(sb, s, start, l, mangleOrNot, erasedContent, erase_UI);
        return l;
    }


    /**
     * @param sb
     * @param s
     * @param start
     * @param i
     */
    private static void appendNonEmptyMangledSubstring(StringBuilder sb,
            String s, int start, int i, boolean mangleOrNot, StringBuilder erasedContent, boolean erase_UI) {
        if (i - start > 0) {
            s = s.substring(start, i);
            if (erase_UI && (s.startsWith(UNION_OX) || s.startsWith(INTERSECTION_OX))) {
                    erasedContent.append(s);
                    s = ERASED_UNION_TYPE;
                    sb.append(s);
            } else {
                sb.append(mangleOrNot ? mangleIdentifier(s) : deMangle(s));
            }
        }
    }


    /**
         * Convert a string identifier into something that will be legal in a
         * JVM.
         *
         * http://blogs.sun.com/jrose/entry/symbolic_freedom_in_the_vm
         * Dangerous characters are the union of all characters forbidden
         * or otherwise restricted by the JVM specification, plus their mates,
         * if they are brackets.

         * @param identifier
         * @return
         */
        public static String mangleIdentifier(String identifier) {

            /* This is not quite right; accidental escapes are those
             * where the backslash is followed by one of |,?%^_{}!
             */

            // 1. In each accidental escape, replace the backslash with an escape sequence (\-)
            StringBuilder mangledStringBuilder = null;
            String mangledString = identifier;

            int l = identifier.length();
            if (l == 0)
                return "\\=";

            for (int j = 0; j < l-1; j++) {
                char ch = identifier.charAt(j);
                if (ch == '\\') {
                    ch = identifier.charAt(j+1);
                    if (-1 != SF_ESCAPES.indexOf(ch) || j == 0 && ch == '=') {
                        // found one, do the translation.
                        mangledStringBuilder = new StringBuilder(mangledString.substring(0, j+1));
                        mangledStringBuilder.append('-');
                        mangledStringBuilder.append(ch);
                         for (int i = j+2; i < l-1; i++) {
                            ch = identifier.charAt(i);
                            mangledStringBuilder.append(ch);
                            if (ch == '\\') {
                                ch = identifier.charAt(i+1);
                                if (-1 !=  SF_ESCAPES.indexOf(ch)) {
                                    // found one, do the translation.
                                    mangledStringBuilder.append('-');
                                }
                            }

                        }
                         if (j + 2 < l)
                             mangledStringBuilder.append(identifier.charAt(l-1));
                        mangledString = mangledStringBuilder.toString();
                        break;
                    }
                }
            }

    //        if (mangledString.startsWith("\\=")) {
    //            mangledString = "\\-=" + mangledString.substring(2);
    //        }

            // 2. Replace each dangerous character with an escape sequence (\| for /, etc.)

            mangledString = mangledString.replace("/", "\\|");
            mangledString = mangledString.replace(".", "\\,");
            mangledString = mangledString.replace(";", "\\?");
            mangledString = mangledString.replace("$", "\\%");
            mangledString = mangledString.replace("<", "\\^");
            mangledString = mangledString.replace(">", "\\_");
            mangledString = mangledString.replace("[", "\\{");
            mangledString = mangledString.replace("]", "\\}");
            mangledString = mangledString.replace(":", "\\!");

            // Actually, this is NOT ALLOWED.
    //        // Non-standard name-mangling convention.  Michael Spiegel 6/16/2008
    //        mangledString = mangledString.replaceAll("\\ ", "\\\\~");

            // 3. If the first two steps introduced any change, <em>and</em> if the
            // string does not already begin with a backslash, prepend a null prefix (\=)
            if (!mangledString.equals(identifier))
                if (!(mangledString.charAt(0) == '\\'))
                mangledString = "\\=" + mangledString;

            // debugging check for double-mangling
            if (mangledString.startsWith("\\-")) {}

            return mangledString;
        }

        /**
         * Need to generalize to include BCDFIJS, too.
         * @param sig
         * @param selfIndex
         * @return
         */
    public static String removeNthSigParameter(String sig, int selfIndex) {
        if (selfIndex == NO_SELF)
            return sig;
        // start, end, are inclusive bounds of nth parameter in sig.
        // This probably needs to parse Oxford brackets, else we will be sorry.
        SignatureParser parsedSig = new SignatureParser(sig);
        return parsedSig.removeNthParameter(selfIndex);
    }

    /**
     * Need to generalize to include BCDFIJS, too.
     * @param sig
     * @param selfIndex
     * @return
     */
    public static String replaceNthSigParameter(String sig, int selfIndex, String newParamDesc) {
        if (selfIndex == NO_SELF)
            return sig;
        // start, end, are inclusive bounds of nth parameter in sig.
        // This probably needs to parse Oxford brackets, else we will be sorry.
        SignatureParser parsedSig = new SignatureParser(sig);
        return parsedSig.replaceNthParameter(selfIndex, newParamDesc);
    }

    // This seems wrong if applied to non-mangled generics.
    public static String nthSigParameter(String sig, int selfIndex) {
        SignatureParser parsedSig = new SignatureParser(sig);
        return parsedSig.getJVMArguments().get(selfIndex);
    }
    
    public static String sigRet(String sig) {
        SignatureParser parsedSig = new SignatureParser(sig);
        String ret = parsedSig.getJVMResult();
        // lose the L;
        return ret.substring(1,ret.length()-1);
    }

    public static String dotToSep(String name) {
        name = name.replace('.', '/');
        return name;
    }

    public static String sepToDot(String name) {
        name = name.replace('/', '.');
        return name;
    }

    /**
     * Returns the package+class name for the class generated for the closure
     * implementing a generic method.  Includes GEAR  (generic function),
     * ENVELOPE (closure), static parameters, and schema.
     * 
     * @param simple_name
     * @param static_parameters
     * @param generic_arrow_schema
     * @return
     */
    public static String genericFunctionPkgClass(String component_pkg_class, String simple_name,
            String static_parameters, String generic_arrow_schema) {
        return component_pkg_class + GEAR +"$" +
        simple_name + static_parameters + ENVELOPE + "$" + HEAVY_CROSS + generic_arrow_schema;
    }


    //Asm requires you to call visitMaxs for every method
    // but ignores the arguments.
    public static final int ignoredMaxsParameter = 1;

    public static final String RTTI_CLASS_SUFFIX = "$RTTIc";

    public static final String RTTI_INTERFACE_SUFFIX = "$RTTIi";
    
    public static final String RTTI_MAP_TYPE =
        "com/sun/fortress/runtimeSystem/RttiTupleMap";
    public static final String RTTI_MAP_DESC = internalToDesc(RTTI_MAP_TYPE);


    /**
     * Returns the name of the RTTI class for a Fortress type,
     * given the (Java) name of the stem of the type.
     * The "stem" is the type name, minus static parameters (in Oxford
     * brackets) if there are any.
     * 
     * For Arrows and Tuples, the stem should already be in RTTI form:
     *  Tuple,# - where # is the length of the tuple
     *  Arrow,# - where # is the number of arguments plus 1 for the return type
     *      (note that a single tuple argument would be un-tupled while a tupled
     *       return type will not)
     * 
     * This is used to allocate the type names, and in certain instances of
     * type queries (e.g., for Object types).
     * 
     * @param stemClassName
     * @return
     */
    public static String stemClassToRTTIclass(String stemClassName) {
//        if (stemClassName.startsWith("ConcreteTuple")) {
//            java.lang.System.err.println("stemClassToRTTIclass called with ConcreteTuple - FIX");
//            //concrete tuples n-ary use the RTTI class Tuple,<n>$RTTIc
//        	int n = InstantiatingClassloader.extractStringParameters(stemClassName).size();
//        	return TUPLE_RTTI_TAG + n + RTTI_CLASS_SUFFIX;
//        }
    	return stemClassName + RTTI_CLASS_SUFFIX;
    }

    public static String oprArgAnnotatedRTTI(String stemClassName,
            List<String> opr_args) {
        if (opr_args.size() == 0)
            return stemClassName;
        StringBuffer sb = new StringBuffer(stemClassName);
        String sep = LEFT_HEAVY_ANGLE;
        for (String op : opr_args) {
            sb.append(sep);
            sep = ",";
            sb.append(op);
        }
        sb.append(RIGHT_HEAVY_ANGLE);
        return sb.toString();
    }

    public static String fileForOprTaggedGeneric(String stemClassName) {
        return stemClassName + LEFT_HEAVY_ANGLE + RIGHT_HEAVY_ANGLE;
    }


    
    /**
     * Returns the name of the RTTI interface for a Fortress type,
     * given the (Java) name of the stem of the type.
     * The "stem" is the type name, minus static parameters (in Oxford
     * brackets) if there are any.
     * 
     * For Arrows and Tuples, the stem should already be in RTTI form:
     *  Tuple,# - where # is the length of the tuple
     *  Arrow,# - where # is the number of arguments plus 1 for the return type
     *      (note that a single tuple argument would be un-tupled while a tupled
     *       return type will not)
     * Since we don't have interfaces for these RTTI types, we just use the class
     * 
     * In general, this is what is tested against and cast to in type queries.
     * 
     * @param stemClassName
     * @return
     */
    public static String stemInterfaceToRTTIinterface(String stemClassName) {
        if (stemClassName.startsWith(TUPLE_RTTI_TAG) || stemClassName.startsWith(ARROW_RTTI_TAG) )
            return stemClassName + RTTI_CLASS_SUFFIX;
        
        return stemClassName + RTTI_INTERFACE_SUFFIX;
    }

    /**
     * @param owner_and_result_class The java class implementing a (generic) fortress class's RTTI.
     * @param n_static_params
     * @return
     */
    public static String rttiFactorySig(final int n_static_params) {
        return InstantiatingClassloader.jvmSignatureForNTypes(
                n_static_params, RTTI_CONTAINER_TYPE, internalToDesc(RTTI_CONTAINER_TYPE));
    }
    
    public static String combineStemAndSparams(String stem, String sparams_in_oxfords) {
        return stem + sparams_in_oxfords;
    }
    
    public static String rttiClassToBaseClass(String rttiClass) {
        if (rttiClass.startsWith(ARROW_RTTI_TAG)) {
            return ABSTRACT_ARROW;
        } else if (rttiClass.startsWith(TUPLE_RTTI_TAG)) {
            return CONCRETE_TUPLE;
        } else {
            return rttiClass.substring(0,rttiClass.length() - Naming.RTTI_CLASS_SUFFIX.length());
        }
        
    }
    
    /**
     * Convert an ASM internal form to a Java descriptor form.
     * That is, surround a class type with L and ;
     * Special case for snowman - use FVoid type
     */
    // Widely used
    public static String internalToDesc(String type) {
        if (type.equals(INTERNAL_SNOWMAN)) type = specialFortressTypes.get(type);
    	return "L" + type + ";";
    }

    public static String internalToType(String type) {
        if (type.equals(INTERNAL_SNOWMAN)) type = specialFortressTypes.get(type);
        return  type ;
    }

    /**
         * Returns "(" + param + ")" + result ; converts
         * to JVM method descriptor form.
         *
         * @param param
         * @param result
         * @return
         */
        // Widely used internally, not much outside.
        public static String makeMethodDesc(String param, String result) {
            return "(" + param + ")" + result;
        }

        /**
         * Returns the mangling of the static parameter list appropriate for
         * use in a template file name.
         */
        
    public static String makeTemplateSParams(String sparamsPart) {
        if (sparamsPart.length() == 0)
            return "";
        else
            return LEFT_OXFORD + RIGHT_OXFORD;
    }

        static public String staticParameterGetterName(String stem_class_name, int index) {
            // using __ for separator to ease native/primitive type story.
            return stem_class_name + "__" + index;
        }

        public static final String descVoid          = org.objectweb.asm.Type.getDescriptor(void.class);

        public static final String voidToVoid        = makeMethodDesc("", Naming.descVoid);


        // belongs in Naming perhaps
        public static String fmDottedName(String name, int selfIndex) {
            if (selfIndex != Naming.NO_SELF)
                name = name + INDEX + selfIndex;
            return name;
        }


        public static final int NO_SELF = -1;
        public static final String RT_HELPERS = "com/sun/fortress/runtimeSystem/RTHelpers";
        public static final String ERASED_UNION_TYPE = "java/lang/Object";
        public static final String ERASED_UNION_DESC = "L" + ERASED_UNION_TYPE + ";" ;
        public static final String UNION = "Union";
        public final static String UNION_OX = Naming.UNION + Naming.LEFT_OXFORD;
        public static final String INTERSECTION = "Intersection";
        public final static String INTERSECTION_OX = Naming.INTERSECTION + Naming.LEFT_OXFORD;
        public static final String ARROW_OX = ARROW_TAG + "\u27e6";
        public static final String TUPLE_OX = TUPLE_TAG + "\u27e6";
        
        public static final String GENERIC_SEPARATOR = ",";
        public static final char GENERIC_SEPARATOR_CHAR = GENERIC_SEPARATOR.charAt(0);
        public static final String NON_OVERLOADED_TAG = "\u2659"; // Pawn
        public static final String METHOD_SPECIALS =
            NON_OVERLOADED_TAG + INDEX + GENERIC_SEPARATOR +
            LEFT_HEAVY_ANGLE + RIGHT_HEAVY_ANGLE + HEAVY_X + HEAVY_CROSS;

    /**
     * The value of a size operation on two numbers, the operator as the
     * parser writes it ("+", "-", " " for a product, "^"); null if it is
     * not computed (an unknown operator, a power whose exponent is
     * negative, or a power of a base other than 0, 1 and -1 at an exponent
     * above 4096, whose magnitude is then at least 2^4097).
     */
    public static java.math.BigInteger sizeOp(String op, java.math.BigInteger l, java.math.BigInteger r) {
        if (op.equals("+")) return l.add(r);
        if (op.equals("-")) return l.subtract(r);
        if (op.equals(" ")) return l.multiply(r);
        if (op.equals("^") && r.signum() >= 0) {
            if (r.signum() == 0) return java.math.BigInteger.ONE;
            if (l.abs().compareTo(java.math.BigInteger.ONE) <= 0) return l.pow(r.testBit(0) ? 1 : 2);
            if (r.compareTo(java.math.BigInteger.valueOf(4096)) <= 0) return l.pow(r.intValue());
        }
        return null;
    }

    /**
     * A size operation as a message shows it, from its operands as shown,
     * each with whether it is itself an operation: such an operand in
     * parentheses, whatever was written, so that a form is shown one way; a
     * product as juxtaposition and a power with ^, else the operator between
     * spaces. With showSizeCondition, the one display of a size and of a size
     * condition: the checker's and walk's (SizeConditions.show), the class
     * loader's (refusedInstance) and walk's symbolic sizes (EvalType).
     */
    public static String showSizeOp(String op, String left, boolean leftIsOp, String right, boolean rightIsOp) {
        return (leftIsOp ? "(" + left + ")" : left)
            + (op.equals("^") ? "^" : op.equals(" ") ? " " : " " + op + " ")
            + (rightIsOp ? "(" + right + ")" : right);
    }

    /** A size condition as a message shows it, from its two sides as shown (showSizeOp) and its comparison. */
    public static String showSizeCondition(String left, String cmp, String right) {
        return left + " " + cmp + " " + right;
    }

    /**
     * The value of a size condition's comparison of two numbers, the
     * comparison as the parser writes it ("<", "<=", ">", ">=", "=");
     * null for another operator.
     */
    public static Boolean sizeCompare(String op, java.math.BigInteger l, java.math.BigInteger r) {
        int k = l.compareTo(r);
        if (op.equals("<")) return k < 0;
        if (op.equals("<=")) return k <= 0;
        if (op.equals(">")) return k > 0;
        if (op.equals(">=")) return k >= 0;
        if (op.equals("=")) return k == 0;
        return null;
    }

    /** The values of an integer type: its least and its greatest value, each null where the type has none. */
    public static final class IntegerRange {
        /** The least value; null where no value is least. */
        public final java.math.BigInteger least;
        /** The greatest value; null where no value is greatest. */
        public final java.math.BigInteger greatest;

        IntegerRange(String least, String greatest) {
            this.least = least == null ? null : new java.math.BigInteger(least);
            this.greatest = greatest == null ? null : new java.math.BigInteger(greatest);
        }

        /** Whether v is one of the values. */
        public boolean holds(java.math.BigInteger v) {
            return (least == null || v.compareTo(least) >= 0) && (greatest == null || v.compareTo(greatest) <= 0);
        }
    }

    /**
     * The values of each of the nine integer types, by name: a numeral
     * converts into the type only where its value is one of them
     * (literals.tex, "Literals"), and a nat or int size's values are NN32's
     * or ZZ32's (sizeOutOfKind). ZZ's are every integer. The one table of
     * them: walk (Numerals), the compiled checker (NumeralConversion) and the
     * desugarer (CoercionDesugarer) read it here.
     */
    private static final Map<String, IntegerRange> INTEGER_RANGES = new HashMap<String, IntegerRange>();
    static {
        INTEGER_RANGES.put("ZZ8", new IntegerRange("-128", "127"));
        INTEGER_RANGES.put("ZZ16", new IntegerRange("-32768", "32767"));
        INTEGER_RANGES.put("ZZ32", new IntegerRange("-2147483648", "2147483647"));
        INTEGER_RANGES.put("ZZ64", new IntegerRange("-9223372036854775808", "9223372036854775807"));
        INTEGER_RANGES.put("NN8", new IntegerRange("0", "255"));
        INTEGER_RANGES.put("NN16", new IntegerRange("0", "65535"));
        INTEGER_RANGES.put("NN32", new IntegerRange("0", "4294967295"));
        INTEGER_RANGES.put("NN64", new IntegerRange("0", "18446744073709551615"));
        INTEGER_RANGES.put("ZZ", new IntegerRange(null, null));
    }

    /**
     * The values of the integer type of this name, one of ZZ8, ZZ16, ZZ32,
     * ZZ64, NN8, NN16, NN32, NN64 and ZZ; null for any other name.
     */
    public static IntegerRange integerRange(String type) {
        return INTEGER_RANGES.get(type);
    }

    /**
     * The default type of the integer numerals of these values, where nothing
     * fixes a type (literals.tex, "Literals"): the first of ZZ32, ZZ64 and ZZ
     * that holds them all. The one place that decides it: the compiled
     * checker, the code generator and walk read it here.
     */
    public static String integerDefault(java.math.BigInteger... values) {
        for (String type : new String[] {"ZZ32", "ZZ64"}) {
            boolean all = true;
            for (java.math.BigInteger v : values) if (!integerRange(type).holds(v)) all = false;
            if (all) return type;
        }
        return "ZZ";
    }

    /**
     * Whether a size is a value of a size static parameter's kind, and the
     * words that refuse it where it is not: null where it fits, else the
     * refusal, the size shown as shown. A nat parameter's values are those
     * of NN32 and an int parameter's those of ZZ32 (trait-parameters.tex,
     * section "Nat and Int Parameters"); with both kinds, or none known,
     * those of either. A size not computed (v null: an operation that
     * sizeOp leaves uncomputed, a power at a negative exponent) fits no kind.
     * The class loader, the compiled checker and walk each refuse a size here.
     */
    public static String sizeOutOfKind(java.math.BigInteger v, String shown, boolean nat, boolean intKind) {
        IntegerRange nn32 = integerRange("NN32"), zz32 = integerRange("ZZ32");
        boolean fitsNat = v != null && nn32.holds(v);
        boolean fitsInt = v != null && zz32.holds(v);
        if (nat && !intKind)
            return fitsNat ? null : "The static argument " + shown + " is out of range for a nat parameter, whose values are those of NN32, " + nn32.least + " to " + nn32.greatest + ".";
        if (intKind && !nat)
            return fitsInt ? null : "The static argument " + shown + " is out of range for an int parameter, whose values are those of ZZ32, " + zz32.least + " to " + zz32.greatest + ".";
        return fitsNat || fitsInt ? null : "The static argument " + shown + " is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.";
    }

    /**
     * Why a generic's instance at these static arguments is not made: a size
     * outside its parameter's kind (sizeOutOfKind), one that is not computed,
     * as a power at a negative exponent, among them, or a size condition of
     * the generic's where clause that is false, or not computed, at its
     * sizes; null where none applies. A size that reads a name whose size is
     * not known is passed over.
     */
    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {
        List<String> kinds = xl.staticParameterKinds();
        List<String> names = xl.staticParameterNames();
        Map<String, String> sizes = new java.util.HashMap<String, String>();
        for (int i = 0; i < kinds.size() && i < sargs.size(); i++) {
            String k = kinds.get(i), a = sargs.get(i);
            boolean nat = XL_NAT.equals(k), intKind = XL_INTNAT.equals(k);
            if (!(nat || intKind)) continue;
            String[] ts = a.split(ENTER, -1);
            ArrayList<PostfixSize> read = readPostfix(ts, ts.length, null);
            if (read.size() != 1 || read.get(0).open) continue;
            PostfixSize size = read.get(0);
            String out = sizeOutOfKind(size.value, size.shown, nat, intKind);
            // the refusal's words continue the instance's name
            if (out != null) return stem + ": " + Character.toLowerCase(out.charAt(0)) + out.substring(1);
            sizes.put(names.get(i), size.spelled);
        }
        for (String c : xl.sizeConditions()) {
            // a condition's two sides in postfix, then its comparison (NamingCzar.addSizeConditions)
            String[] ts = c.split(ENTER, -1);
            String cmp = ts[ts.length - 1];
            ArrayList<PostfixSize> sides = readPostfix(ts, ts.length - 1, sizes);
            if (sides.size() != 2 || !isSizeComparison(cmp)) continue;
            PostfixSize l = sides.get(0), r = sides.get(1);
            if (l.open || r.open) continue;
            boolean uncomputed = l.uncomputed || r.uncomputed;
            if (uncomputed || !sizeCompare(cmp, l.value, r.value))
                return stem + " does not meet the where clause of its type: " + showSizeCondition(l.shown, cmp, r.shown)
                    + (uncomputed ? ", which is not computed." : ".");
        }
        return null;
    }

    private static boolean isSizeNumeral(String s) {
        int i = s.startsWith("-") ? 1 : 0;
        if (i >= s.length()) return false;
        for (; i < s.length(); i++) if (!Character.isDigit(s.charAt(i))) return false;
        return true;
    }

    /** Whether t is an operator of sizes, one that sizeOp computes. */
    private static boolean isSizeOperator(String t) {
        return sizeOp(t, java.math.BigInteger.ONE, java.math.BigInteger.ONE) != null;
    }

    /** Whether t is a comparison of sizes, one that sizeCompare decides. */
    private static boolean isSizeComparison(String t) {
        return sizeCompare(t, java.math.BigInteger.ZERO, java.math.BigInteger.ZERO) != null;
    }

    /** A size read from its postfix spelling (readPostfix). */
    private static final class PostfixSize {
        /** Its value; null where it reads a name whose size is not known, or an operation that sizeOp does not compute. */
        final java.math.BigInteger value;
        /** Its postfix spelling, each name of a known size replaced by the size and each computed operation by its value. */
        final String spelled;
        /** It as a message shows it (showSizeOp), each name of a known size replaced by the size. */
        final String shown;
        /** Whether it is an operation. */
        final boolean operation;
        /** Whether it reads a name whose size is not known. */
        final boolean open;
        /** Whether it holds an operation on known sizes that sizeOp does not compute. */
        final boolean uncomputed;

        PostfixSize(java.math.BigInteger value, String spelled, String shown, boolean operation, boolean open, boolean uncomputed) {
            this.value = value;
            this.spelled = spelled;
            this.shown = shown;
            this.operation = operation;
            this.open = open;
            this.uncomputed = uncomputed;
        }
    }

    /**
     * Reads ts[0] to ts[end - 1], sizes spelled in postfix, their operands and
     * operators joined by ENTER as NamingCzar spells a size, at the sizes
     * known: an operand is a numeral, or a name that sizes, which may be null,
     * maps to its numeral where its size is known; an operator, one of
     * sizeOp's, takes the two sizes before it. Returns the sizes read, one
     * for a size's spelling. The one reader of a size's postfix spelling:
     * foldSize spells its result, and refusedInstance decides each size
     * condition by it.
     */
    private static ArrayList<PostfixSize> readPostfix(String[] ts, int end, Map<String, String> sizes) {
        ArrayList<PostfixSize> stack = new ArrayList<PostfixSize>();
        for (int i = 0; i < end; i++) {
            String t = ts[i];
            if (stack.size() >= 2 && isSizeOperator(t)) {
                PostfixSize r = stack.remove(stack.size() - 1), l = stack.remove(stack.size() - 1);
                boolean known = l.value != null && r.value != null;
                java.math.BigInteger v = known ? sizeOp(t, l.value, r.value) : null;
                stack.add(new PostfixSize(v,
                                          v != null ? v.toString() : l.spelled + ENTER + r.spelled + ENTER + t,
                                          showSizeOp(t, l.shown, l.operation, r.shown, r.operation),
                                          true,
                                          l.open || r.open,
                                          l.uncomputed || r.uncomputed || (known && v == null)));
            } else {
                String s = isSizeNumeral(t) ? t : sizes == null ? null : sizes.get(t);
                boolean known = s != null && isSizeNumeral(s);
                stack.add(new PostfixSize(known ? new java.math.BigInteger(s) : null,
                                          known ? s : t, known ? s : t, false, !known, false));
            }
        }
        return stack;
    }

    /**
     * A size static argument as NamingCzar spells it, a numeral, a name, or
     * an operation in postfix, its operands and its operator joined by ENTER,
     * with each name that sizes maps to a numeral replaced, and each operation
     * whose operands are then numerals computed: Box[\2 + 1\] and Box[\3\]
     * name one class.  Text that is not such a spelling is returned unchanged.
     */
    public static String foldSize(String spelled, Map<String, String> sizes) {
        if (!spelled.contains(ENTER)) return spelled;
        String[] parts = spelled.split(ENTER, -1);
        ArrayList<PostfixSize> read = readPostfix(parts, parts.length, sizes);
        return read.size() == 1 ? read.get(0).spelled : spelled;
    }
}
