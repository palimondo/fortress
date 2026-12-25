package com.sun.fortress.interpreter.evaluator.types;

import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Component;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.HasAt;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * The language's type that five objects of the library stand for: the string objects FlatString of
 * FlatString and CatString, EmptyString and SubString of String, values of String, and Ratio of
 * FortressLibrary, the values of QQ.  Each object is told by the component that declares it, so that
 * a program's own type of one of these names keeps its name.  Walk reads a value's type through
 * traitOf where it infers a static argument, and prints each of the five by its trait, in its type
 * text and its ilk.
 */
public final class LanguageTypes {

    private LanguageTypes() {
    }

    /** Each object's name, with the trait it stands for and the component that declares it. */
    private static final Map<String, String[]> OBJECTS = new HashMap<String, String[]>();

    static {
        OBJECTS.put("FlatString", new String[]{"String", "FlatString"});
        OBJECTS.put("CatString", new String[]{"String", "String"});
        OBJECTS.put("EmptyString", new String[]{"String", "String"});
        OBJECTS.put("SubString", new String[]{"String", "String"});
        OBJECTS.put("Ratio", new String[]{"QQ", "FortressLibrary"});
    }

    /** The name of the trait that t, one of the five objects, stands for; or null. */
    public static String traitName(FType t) {
        if (!(t instanceof FTypeObject) || t instanceof GenericTypeInstance) return null;
        String[] entry = OBJECTS.get(t.getName());
        if (entry == null) return null;
        return entry[1].equals(declaringComponent(t)) ? entry[0] : null;
    }

    /**
     * The type at which walk reads a value of the type t: the trait that t stands for, where t is one
     * of the five objects; a tuple type with each element type read so; else t itself.
     */
    public static FType traitOf(FType t) {
        if (t instanceof FTypeTuple) {
            List<FType> elements = ((FTypeTuple) t).getTypes();
            List<FType> read = new ArrayList<FType>(elements.size());
            boolean changed = false;
            for (FType e : elements) {
                FType r = traitOf(e);
                changed |= r != e;
                read.add(r);
            }
            return changed ? FTypeTuple.make(read) : t;
        }
        String trait = traitName(t);
        if (trait == null) return t;
        for (FType s : t.getTransitiveExtends()) {
            if (s instanceof FTypeTrait && trait.equals(s.getName())) return s;
        }
        return t;
    }

    /** The name of the component that declares the trait or object t, by the environment in which t was built; or null. */
    public static String declaringComponent(FType t) {
        APIName c = t instanceof FTraitOrObjectOrGeneric ? component(((FTraitOrObjectOrGeneric) t).getWithin()) : null;
        return c == null ? null : NodeUtil.nameString(c);
    }

    /**
     * The component in which the environment e lies, read from its top level, whose location is that
     * component's node (CUWrapper); or null.
     * A native component's object is built in an environment at its own declaration, under the
     * component's top level.  The linker gives one component to a name, so in a run the component's
     * name and a type's own name identify the type's declaration.
     */
    public static APIName component(Environment e) {
        if (e == null) return null;
        try {
            HasAt at = (e.isTopLevel() ? e : e.getTopLevel()).getAt();
            return at instanceof Component ? ((Component) at).getName() : null;
        } catch (RuntimeException x) {    // an environment with no top level
            return null;
        }
    }
}
