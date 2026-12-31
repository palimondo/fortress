package com.sun.fortress.runtimeSystem;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import com.sun.fortress.useful.F;

/**
 * A name of the compiled path, or a static argument within one, taken apart.  The one reader and
 * the one writer of the static arguments in a name: read takes a name apart, spell and text put
 * one together, and kind says what the name names.
 *
 * A name is its stem, its static arguments between brackets, each a name too, and the rest after
 * them.  The names, with D, R and Tk names again:
 *
 *   C$Box⟦T1,...,Tn⟧              a generic trait or object at its static arguments
 *   Tuple⟦T1,...,Tn⟧, Arrow⟦D,R⟧   a tuple or an arrow type; also Union and Intersection
 *   C⚙$f⟦T1,...,Tn⟧✉$✚Arrow⟦D,R⟧  a generic function's class, or C⚙$T☝m⟦...⟧... a generic
 *                                 method's, which ends in the declaration's schema
 *   C$f✉$Arrow⟦D,R⟧               the class of a function as a value
 *   C$B❮OP1,...,OPn❯$RTTIc        a type descriptor's class at opr arguments
 *   m☝✖Arrow⟦D,R⟧                 the finder of a generic method, with its schema
 *
 * The file of a template has no arguments between its brackets: C$Box⟦⟧.  Nothing in a schema is
 * replaced where the class loader stamps a class.
 *
 * This is the spelling that the code generator and the class loader compute with.  A class file
 * holds it with the characters that the JVM keeps for itself escaped (Naming.mangle... and
 * demangle...); ofClass reads a name from there.
 */
public final class CompiledName {

    /** What a name names. */
    public enum Kind {
        /** (), as a static argument. */
        VOID,
        /** A size, as a static argument: a number. */
        SIZE,
        /** An operation on sizes that is not computed: a static parameter's size is still open in
            it, or Naming.sizeOp leaves it uncomputed. */
        OPEN_SIZE,
        /** A name without package or component.  As a static argument: a static parameter, an
            operator or a boolean.  As a class: a component of no package. */
        WORD,
        /** Any other name without static arguments: a declared type, a Java class, a component,
            a task, a function expression. */
        CLASS,
        /** A declared type at its static arguments, or a class that stands for one, as its
            default methods' or its descriptor's; a function expression at its free types. */
        INSTANCE,
        TUPLE, ARROW, UNION, INTERSECTION,
        /** The classes that the class loader writes for the values and the descriptors of tuples and arrows. */
        ANY_TUPLE, CONCRETE_TUPLE, ANY_CONCRETE_TUPLE, TUPLE_DESCRIPTOR,
        ABSTRACT_ARROW, WRAPPED_ARROW, ARROW_DESCRIPTOR,
        /** The class of a generic function or method, at its static arguments. */
        GENERIC_FUNCTION,
        /** The class of a function as a value. */
        CLOSURE
    }

    private static final List<CompiledName> NONE = Collections.<CompiledName>emptyList();

    /** The brackets, empty, that stand for the static arguments in the name of a template's file. */
    public static final String TEMPLATE_ARGUMENTS = spell("", Collections.<String>emptyList());

    private final String stem;
    /* The opening bracket, or 0 where the name has no brackets. */
    private final char open;
    private final List<CompiledName> arguments;
    private final CompiledName rest;
    private Kind kind;

    private CompiledName(String stem, char open, List<CompiledName> arguments, CompiledName rest) {
        this.stem = stem;
        this.open = open;
        this.arguments = arguments;
        this.rest = rest;
    }

    /** The text before the static arguments, or the whole name where it has none. */
    public String stem() {
        return stem;
    }

    /** Whether the name has brackets, a template's empty ones among them. */
    public boolean hasBrackets() {
        return open != 0;
    }

    /** Whether the brackets hold the opr arguments of a type descriptor's class. */
    public boolean atOperators() {
        return open == Naming.LEFT_HEAVY_ANGLE_CHAR;
    }

    public List<CompiledName> arguments() {
        return arguments;
    }

    /** The spelling of each static argument, in a new list. */
    public List<String> argumentTexts() {
        ArrayList<String> texts = new ArrayList<String>(arguments.size());
        for (CompiledName a : arguments) texts.add(a.text());
        return texts;
    }

    /** What follows the static arguments, a name with an empty stem where nothing does; null where the name has no brackets. */
    public CompiledName rest() {
        return rest;
    }

    public Kind kind() {
        if (kind == null) kind = kindOf();
        return kind;
    }

    private Kind kindOf() {
        if (stem.contains(Naming.GEAR)) return Kind.GENERIC_FUNCTION;
        if (stem.contains(Naming.ENVELOPE) || (open != 0 && rest.stem.contains(Naming.ENVELOPE))) return Kind.CLOSURE;
        if (open != 0) {
            if (stem.equals(Naming.TUPLE_TAG)) return Kind.TUPLE;
            if (stem.equals(Naming.ARROW_TAG)) return Kind.ARROW;
            if (stem.equals(Naming.UNION)) return Kind.UNION;
            if (stem.equals(Naming.INTERSECTION)) return Kind.INTERSECTION;
            if (stem.equals(InstantiatingClassloader.CONCRETE_TUPLE)) return Kind.CONCRETE_TUPLE;
            if (stem.equals(InstantiatingClassloader.ABSTRACT_ARROW)) return Kind.ABSTRACT_ARROW;
            if (stem.equals(InstantiatingClassloader.WRAPPED_ARROW)) return Kind.WRAPPED_ARROW;
            if (stem.equals(InstantiatingClassloader.ANY_TUPLE)) return Kind.ANY_TUPLE;
            if (stem.equals(InstantiatingClassloader.ANY_CONCRETE_TUPLE)) return Kind.ANY_CONCRETE_TUPLE;
            return Kind.INSTANCE;
        }
        if (stem.equals(Naming.SNOWMAN)) return Kind.VOID;
        if (isNumber(stem)) return Kind.SIZE;
        if (stem.contains(Naming.ENTER)) return Kind.OPEN_SIZE;
        if (stem.startsWith(Naming.TUPLE_RTTI_TAG)) return Kind.TUPLE_DESCRIPTOR;
        if (stem.startsWith(Naming.ARROW_RTTI_TAG)) return Kind.ARROW_DESCRIPTOR;
        return inAPackageOrComponent(stem) ? Kind.CLASS : Kind.WORD;
    }

    private static boolean isNumber(String s) {
        int i = s.startsWith("-") ? 1 : 0;
        if (i >= s.length()) return false;
        for (; i < s.length(); i++) if (!Character.isDigit(s.charAt(i))) return false;
        return true;
    }

    /* An operator may hold a slash, but does not begin with a letter then. */
    private static boolean inAPackageOrComponent(String s) {
        return s.length() > 0 && Character.isJavaIdentifierStart(s.charAt(0))
            && (s.indexOf('/') > 0 || s.indexOf('$') > 0);
    }

    /** Whether the name is that of the class of a type's descriptor. */
    public boolean isDescriptorClass() {
        return lastText().endsWith(Naming.RTTI_CLASS_SUFFIX);
    }

    private String lastText() {
        return open == 0 ? stem : rest.lastText();
    }

    /** The name of the template from which the class loader makes this name's class: this name without its static arguments. */
    public CompiledName template() {
        return new CompiledName(stem, open, NONE, rest);
    }

    /** This name to the end of its static arguments. */
    public CompiledName withoutRest() {
        return open == 0 ? this : new CompiledName(stem, open, arguments, new CompiledName("", (char) 0, NONE, null));
    }

    /** This name with the text tag after its stem. */
    public CompiledName tagged(String tag) {
        return new CompiledName(stem + tag, open, arguments, rest);
    }

    /** This name at other static arguments. */
    public CompiledName withArguments(List<CompiledName> others) {
        return new CompiledName(stem, open, others, rest);
    }

    /** This name's spelling. */
    public String text() {
        return open == 0 ? stem : textWith(null);
    }

    /**
     * This name's spelling with each name in it that has no brackets, itself or a static
     * argument at any depth, spelled as f gives it; a schema stays as it is.
     */
    public String textWith(F<CompiledName, String> f) {
        if (open == 0) return f == null ? stem : f.apply(this);
        StringBuilder b = new StringBuilder();
        appendTo(b, f);
        return b.toString();
    }

    private void appendTo(StringBuilder b, F<CompiledName, String> f) {
        b.append(stem);
        if (open == 0) return;
        if (stem.indexOf(Naming.HEAVY_X_CHAR) >= 0 || stem.indexOf(Naming.HEAVY_CROSS_CHAR) >= 0) f = null;
        b.append(open);
        for (int i = 0; i < arguments.size(); i++) {
            if (i > 0) b.append(Naming.GENERIC_SEPARATOR_CHAR);
            CompiledName a = arguments.get(i);
            if (a.open == 0 && f != null) b.append(f.apply(a));
            else a.appendTo(b, f);
        }
        b.append(closing(open));
        rest.appendTo(b, f);
    }

    /** This name with the stems of its static arguments, at any depth, and its own as f gives them; what follows static arguments stays. */
    public CompiledName withStems(F<String, String> f) {
        List<CompiledName> renamed = new ArrayList<CompiledName>(arguments.size());
        for (CompiledName a : arguments) renamed.add(a.withStems(f));
        return new CompiledName(f.apply(stem), open, renamed, rest);
    }

    @Override
    public String toString() {
        return text();
    }

    /** The spelling of stem at the static arguments spelled so; stem⟦⟧, a template's file, where there are none. */
    public static String spell(String stem, List<String> arguments) {
        return spell(stem, Naming.LEFT_OXFORD_CHAR, arguments);
    }

    /** The spelling of a type descriptor's stem at the operators given for its opr parameters. */
    public static String spellAtOperators(String stem, List<String> operators) {
        return spell(stem, Naming.LEFT_HEAVY_ANGLE_CHAR, operators);
    }

    private static String spell(String stem, char open, List<String> arguments) {
        StringBuilder b = new StringBuilder(stem);
        b.append(open);
        for (int i = 0; i < arguments.size(); i++) {
            if (i > 0) b.append(Naming.GENERIC_SEPARATOR_CHAR);
            b.append(arguments.get(i));
        }
        return b.append(closing(open)).toString();
    }

    private static char closing(char open) {
        return open == Naming.LEFT_OXFORD_CHAR ? Naming.RIGHT_OXFORD_CHAR : Naming.RIGHT_HEAVY_ANGLE_CHAR;
    }

    private static boolean opens(char c) {
        return c == Naming.LEFT_OXFORD_CHAR || c == Naming.LEFT_HEAVY_ANGLE_CHAR;
    }

    private static boolean closes(char c) {
        return c == Naming.RIGHT_OXFORD_CHAR || c == Naming.RIGHT_HEAVY_ANGLE_CHAR;
    }

    /** The name of a class as a class file or the JVM gives it, its packages parted by slashes or by dots. */
    public static CompiledName ofClass(String jvmName) {
        return read(Naming.demangleFortressIdentifier(Naming.dotToSep(jvmName)));
    }

    /** The name spelled so.  A comma outside the brackets belongs to the name. */
    public static CompiledName read(String spelled) {
        int[] at = { 0 };
        CompiledName n = read(spelled, at, false);
        if (at[0] != spelled.length())
            throw new Error("The static arguments of the name " + spelled + " end twice, at " + at[0]);
        return n;
    }

    /* The name that begins at at[0]: to the end, or, among static arguments, to the comma or the closing bracket after it. */
    private static CompiledName read(String s, int[] at, boolean among) {
        int begin = at[0], i = begin;
        while (i < s.length()) {
            char c = s.charAt(i);
            if (opens(c) || closes(c) || (among && c == Naming.GENERIC_SEPARATOR_CHAR)) break;
            i++;
        }
        String stem = s.substring(begin, i);
        at[0] = i;
        if (i == s.length() || !opens(s.charAt(i))) return new CompiledName(stem, (char) 0, NONE, null);
        char open = s.charAt(i);
        List<CompiledName> arguments = NONE;
        at[0] = i + 1;
        if (at[0] < s.length() && s.charAt(at[0]) == closing(open)) {
            at[0]++;
        } else {
            arguments = new ArrayList<CompiledName>();
            while (true) {
                arguments.add(read(s, at, true));
                if (at[0] >= s.length())
                    throw new Error("The static arguments of the name " + s + " do not end");
                char c = s.charAt(at[0]++);
                if (c == closing(open)) break;
                if (c != Naming.GENERIC_SEPARATOR_CHAR)
                    throw new Error("The static arguments of the name " + s + " end in the wrong bracket, at " + (at[0] - 1));
            }
        }
        return new CompiledName(stem, open, arguments, read(s, at, among));
    }
}
