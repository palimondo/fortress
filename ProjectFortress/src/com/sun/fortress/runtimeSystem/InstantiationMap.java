/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.runtimeSystem;

import java.util.Map;

import com.sun.fortress.useful.F;

/**
 * The translation of the names in a template where the class loader stamps a class from it: each
 * static parameter, by its name, to the static argument in its place.  A name is given as the
 * template's class file holds it, and returned as CompiledName reads it.
 */
public class InstantiationMap  {
    /* The translation of a name or a descriptor never spreads a tuple: a static argument that
       is a tuple stays one type, within an arrow's oxfords as anywhere, and a field holds it
       boxed (Flatten.Role.FIELD).  The loader spreads only a method's one tuple parameter
       (Instantiater.visitMethod). */

    private final Map<String, String> p;

    public InstantiationMap(Map<String, String> p) {
        this.p = p;
    }

    /* A static parameter's argument; a size computed from static parameters, simplified; any other name as it is. */
    private final F<CompiledName, String> argumentFor = new F<CompiledName, String>() {
        public String apply(CompiledName n) {
            String t = p.get(n.stem());
            return t != null ? t : Naming.foldSize(n.stem(), p);
        }
    };

    /* A class's name between L and ;, where () is the class of its value. */
    private final F<String, String> inDescriptor = new F<String, String>() {
        public String apply(String s) {
            return Naming.internalToType(CompiledName.read(s).textWith(argumentFor));
        }
    };

    /** The name of a method: each of its words, which the characters of METHOD_SPECIALS part, as far as its schema. */
    public String getMethodName(String s) {
        if (s == null)
            return s;
        s = Naming.demangleFortressIdentifier(s);
        StringBuilder accum = new StringBuilder();
        int last = 0;
        for (int at = 0; at < s.length(); at++) {
            char ch = s.charAt(at);
            if (Naming.METHOD_SPECIALS.indexOf(ch) == -1) continue;
            accum.append(word(s.substring(last, at))).append(ch);
            last = at + 1;
            if (ch == Naming.HEAVY_X_CHAR || ch == Naming.HEAVY_CROSS_CHAR)
                return accum.append(s, last, s.length()).toString();
        }
        return accum.append(word(s.substring(last))).toString();
    }

    private String word(String part) {
        String repl = p.get(part);
        return repl != null ? repl : part;
    }

    /** The name of a field. */
    public String getName(String s) {
        return getTypeName(s);
    }

    /** The internal name of a class. */
    public String getTypeName(String s) {
        if (s == null)
            return s;
        return CompiledName.read(Naming.demangleFortressIdentifier(s)).textWith(argumentFor);
    }

    /** The internal name of the class that holds a static member: a word is a component there, which no static parameter of its name replaces. */
    public String getStaticOwner(String s) {
        CompiledName n = CompiledName.read(Naming.demangleFortressIdentifier(s));
        return n.kind() == CompiledName.Kind.WORD ? n.text() : n.textWith(argumentFor);
    }

    /** A descriptor that holds its names as CompiledName reads them. */
    public String getUnmangledTypeDesc(String s) {
        if (s == null)
            return s;
        return Naming.mapDescriptor(s, inDescriptor);
    }

    public String getFieldDesc(String s) {
        if (s == null)
            return s;
        return getUnmangledTypeDesc(Naming.demangleFortressDescriptor(s));
    }

    public String getMethodDesc(String s) {
        return getFieldDesc(s);
    }
}
