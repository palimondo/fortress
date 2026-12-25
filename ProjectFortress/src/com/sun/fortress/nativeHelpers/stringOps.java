/*******************************************************************************
 Copyright 2011, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.nativeHelpers;

import java.util.List;

import com.sun.fortress.compiler.runtimeValues.FValue;
import com.sun.fortress.runtimeSystem.CompiledName;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.Useful;

public class stringOps {

    public static int compareTo(String s, String t) {
        return s.compareTo(t);
    }

    public static boolean stringEquals(String s, String t) {
        return s.equals(t);
    }
    
    public static String substring(String s, int start, int finish) {
        return Useful.substring(s, start, finish);
    }
    
    public static int charAt(String s, int at) {
        return s.charAt(at);
    }

    public static int indexOf(String s, int t) {
	return s.indexOf(t);
    }

    public static int lastIndexOf(String s, int t) {
	return s.lastIndexOf(t);
    }

    /* The string quoted and escaped as walk's FString.toString renders it: FlatString's asExprString. */
    public static String asExprString(String s) {
        return "\"" + com.sun.fortress.nodes_util.Unprinter.enQuote(s) + "\"";
    }

    public static int compareToIgnoreCase(String s, String t) {
        return s.compareToIgnoreCase(t);
    }

    /* Java's substring, which raises out of range, unlike substring above, which clamps. */
    public static String javaSubstr(String s, int lo, int hi) {
        return s.substring(lo, hi);
    }

    public static boolean javaRegExpMatches(String s, String regex) {
        return java.util.regex.Pattern.matches(regex, s);
    }

    /* The piece at index i of s split at regex, or the empty string past the last piece. */
    public static String javaRegExpSplit(String s, String regex, int i) {
        String[] pieces = java.util.regex.Pattern.compile(regex).split(s);
        return i < pieces.length ? pieces[i] : "";
    }

    public static boolean match(String regex, String some) {
        return some.matches(regex);
    }

    /* The JVM's line separator, FlatString's lineSeparator. */
    public static String lineSeparator() {
        return System.getProperty("line.separator");
    }

    /* The run's property what, or ifMissing where it is not set: System's getProperty. */
    public static String getProperty(String what, String ifMissing) {
        return com.sun.fortress.repository.ProjectProperties.get(what, ifMissing);
    }

    /* The environment variable name, or ifMissing where it is not set: System's getEnvironment. */
    public static String getEnvironment(String name, String ifMissing) {
        String result = System.getenv(name);
        return result == null ? ifMissing : result;
    }
    
    public static String asString(fortress.AnyType.Any a) { // this can't be right! DRC
        //        return "<" + a.getClass() + ">";
        return a.toString(); // I think this is better CHF
    }

    /* The Fortress type name of a value, static arguments included: Box[\ZZ32\]. */
    public static String typeName(fortress.AnyType.Any a) {
        return fortressTypeName(CompiledName.ofClass(a.getClass().getName()));
    }

    /* The one library's objects that hold the values of a trait of the language, by the name of
       their class, each named by that trait, as walk names them in its ilk and type text
       (interpreter/evaluator/types/LanguageTypes.java): a string's objects String, a Ratio QQ.
       Entered only where the one library is the library in use, since a program's component may
       have the name of one of its components. */
    private static final java.util.Map<String, String> LANGUAGE_TRAITS = new java.util.HashMap<String, String>();
    static {
        if (com.sun.fortress.repository.ProjectProperties.compiledPathUsesOneLibrary) {
            LANGUAGE_TRAITS.put("FlatString$FlatString", "String");
            LANGUAGE_TRAITS.put("String$CatString", "String");
            LANGUAGE_TRAITS.put("String$EmptyString", "String");
            LANGUAGE_TRAITS.put("String$SubString", "String");
            LANGUAGE_TRAITS.put("fortress/FortressLibrary$Ratio", "QQ");
        }
    }

    private static String fortressTypeName(CompiledName type) {
        if (type.kind() == CompiledName.Kind.VOID) return "()";
        String trait = LANGUAGE_TRAITS.get(type.text());
        if (trait != null) return trait;
        List<CompiledName> args = type.arguments();
        switch (type.kind()) {
        case ARROW:
        case ABSTRACT_ARROW: {
            int last = args.size() - 1;
            String inner = typeNames(args.subList(0, last));
            return (last == 1 ? inner : "(" + inner + ")") + "->" + fortressTypeName(args.get(last));
        }
        case TUPLE:
        case CONCRETE_TUPLE:
            return "(" + typeNames(args) + ")";
        case WORD:
            return type.text(); // an operator may hold a slash
        }
        String stem = type.stem();
        String name = stem.substring(Math.max(stem.lastIndexOf('/'), stem.lastIndexOf('$')) + 1);
        if (stem.startsWith(Naming.RT_VALUES_PKG)) name = name.substring(1); // FZZ32 is ZZ32
        return type.hasBrackets() ? name + "[\\" + typeNames(args) + "\\]" : name;
    }

    private static String typeNames(List<CompiledName> types) {
        StringBuilder sb = new StringBuilder();
        for (CompiledName t : types) {
            if (sb.length() > 0) sb.append(",");
            sb.append(fortressTypeName(t));
        }
        return sb.toString();
    }

    /* The compiled default asString: the Java rendering a value's class has of its own, else its Fortress type name. */
    public static String defaultAsString(fortress.AnyType.Any a) {
        return hasOwnToString(a) ? a.toString() : typeName(a);
    }

    private static boolean hasOwnToString(fortress.AnyType.Any a) {
        try {
            Class<?> d = a.getClass().getMethod("toString").getDeclaringClass();
            return d != FValue.class && d != Object.class;
        } catch (NoSuchMethodException e) {
            return false;
        }
    }

}
