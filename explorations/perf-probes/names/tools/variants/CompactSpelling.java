package com.sun.fortress.runtimeSystem;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * The variants that sizes.txt measures: put this file in the place of patch 5's class of the same
 * name, and switch a variant on with -Dnames.nowhole=true, -Dnames.backrefs=true or
 * -Dnames.heads=true.
 *
 * The spelling of a compiled name in a class file.  What stands outside the static arguments and
 * the schema of a name is spelled as it is, with the dangerous characters escaped
 * (Naming.mangleIdentifier).  Static arguments stand between braces, and a type among them, and
 * the schema, is spelled by the table below: one character for a common type, or for the common
 * beginning of a type's name.  A name that begins with a character of the table, as an operator
 * may, has \= before it.
 *
 * The spelling of a type is the same wherever it stands, so a name decodes in one pass, and two
 * names are one exactly where their spellings are.
 */
final class CompactSpelling {
    private CompactSpelling() {}

    static final boolean BACK = Boolean.getBoolean("names.backrefs");
    static final boolean HEADS = Boolean.getBoolean("names.heads");
    static final boolean WHOLE_TYPES = !Boolean.getBoolean("names.nowhole");

    private static final String NUMBERS = Naming.RT_VALUES_PKG + "F", LIBRARY = "fortress/FortressLibrary$";

    /* A type, without static arguments. */
    private static final Map<String, Character> TYPES = new HashMap<String, Character>();
    /* A stem, before static arguments. */
    private static final Map<String, Character> STEMS = new HashMap<String, Character>();
    /* What a code stands for; the beginning of a name where BEGINNINGS holds the code. */
    private static final Map<Character, String> MEANING = new HashMap<Character, String>();
    private static final String BEGINNINGS = "!%";
    private static final char REFERENCE = '\'';

    private static void row(Map<String, Character> to, char code, String text) {
        if (to != null) to.put(text, code);
        MEANING.put(code, text);
    }

    static {
        row(null, '!', LIBRARY);
        row(null, '%', NUMBERS);
        row(STEMS, '~', Naming.ARROW_TAG);
        row(STEMS, '&', Naming.TUPLE_TAG);
        row(TYPES, '*', Naming.SNOWMAN);
        row(TYPES, '^', Naming.UP_INDEX);
        row(TYPES, '@', Naming.ANY_TYPE_CLASS);
        row(TYPES, '?', Naming.javaObject);
        row(TYPES, ':', "fortress/FortressBuiltin$Object");
        if (WHOLE_TYPES) {
            row(TYPES, '#', NUMBERS + "ZZ32");
            row(TYPES, '=', NUMBERS + "Boolean");
            row(TYPES, '+', NUMBERS + "RR64");
            row(TYPES, '|', LIBRARY + "String");
        }
    }

    private static final String DANGEROUS = "/.;<>][:\\{}", ESCAPES = "|,?^_}{!-()";

    // ------------------------------------------------------------------ writing

    static String encodeClass(String name) { return encode(name, false); }
    static String encodeMember(String name) { return encode(name, true); }

    /** The spelling of the class or member named so; a member's name holds no slash and no dollar sign as such. */
    static String encode(String spelled, boolean member) {
        StringBuilder b = new StringBuilder(spelled.length());
        write(CompiledName.read(spelled), b, member, true, BACK ? new ArrayList<String>() : null);
        return b.toString();
    }

    private static void write(CompiledName n, StringBuilder b, boolean member, boolean first, List<String> seen) {
        String stem = n.stem();
        if (n.hasBrackets()) {
            int type = afterMark(stem);
            if (type > 0) {   // a schema, or the type of a function's value
                plain(stem.substring(0, type), b, member);
                argument(n.withStem(stem.substring(type)).withoutRest(), b, seen);
                write(n.rest(), b, member, false, seen);
                return;
            }
        }
        String[] derived = null;
        if (first && HEADS && !member && n.hasBrackets()) for (String[] h : HEAD_STEMS) if (h[0].equals(stem)) derived = h;
        if (derived != null) {
            b.append(derived[1]);
        } else if (first && HEADS && !member && headCoded(n)) {
            stem(n, b);
        } else plain(stem, b, member);
        if (!n.hasBrackets()) return;
        arguments(n, b, seen);
        write(n.rest(), b, member, false, seen);
    }

    private static final String[][] HEAD_STEMS = { { "AbstractArrow", "~~" }, { "ConcreteTuple", "&&" }, { "WrappedArrow", "~!" }, { "AnyTuple", "&?" } };

    private static boolean headCoded(CompiledName n) {
        String s = n.stem();
        if (n.hasBrackets() && STEMS.containsKey(s)) return true;
        if (!s.startsWith(LIBRARY)) return false;
        String x = s.substring(LIBRARY.length());
        for (String java : new String[] { "String", "JavaBufferedReader", "JavaBufferedWriter", "JavaArrayStore", "JavaRR64ArrayStore" })
            if (x.equals(java) || x.startsWith(java + "$")) return false;
        return true;
    }

    /* Where the type begins that follows the mark of a schema or of a function's value in stem, or 0. */
    static int afterMark(String stem) {
        int at = Math.max(stem.lastIndexOf(Naming.HEAVY_X_CHAR), stem.lastIndexOf(Naming.HEAVY_CROSS_CHAR)) + 1;
        if (at == 0) {
            at = stem.lastIndexOf(Naming.ENVELOPE + "$");
            at = at < 0 ? 0 : at + 2;
        }
        return at < stem.length() ? at : 0;
    }

    private static void plain(String s, StringBuilder b, boolean member) {
        if (s.isEmpty()) return;
        if (member) {
            for (int i = 0; b.length() == 0 && i < BEGINNINGS.length(); i++) {
                String beginning = MEANING.get(BEGINNINGS.charAt(i));
                if (s.startsWith(beginning) && s.length() > beginning.length()) {
                    b.append(BEGINNINGS.charAt(i));
                    s = s.substring(beginning.length());
                }
            }
            if (b.length() == 0 && BEGINNINGS.indexOf(s.charAt(0)) >= 0) {
                String m = Naming.mangleIdentifier(s);
                b.append(m.charAt(0) == '\\' ? "" : "\\=").append(m);
                return;
            }
            b.append(Naming.mangleIdentifier(s));
            return;
        }
        int start = 0;
        for (int i = 0; i <= s.length(); i++) {
            char c = i < s.length() ? s.charAt(i) : '$';
            if (c != '$' && c != '/') continue;
            if (i > start) b.append(Naming.mangleIdentifier(s.substring(start, i)));
            if (i < s.length()) b.append(c);
            start = i + 1;
        }
    }

    private static void arguments(CompiledName n, StringBuilder b, List<String> seen) {
        b.append(n.atOperators() ? Naming.LEFT_HEAVY_ANGLE_CHAR : '{');
        boolean next = false;
        for (CompiledName a : n.arguments()) {
            if (next) b.append(',');
            next = true;
            argument(a, b, seen);
        }
        b.append(n.atOperators() ? Naming.RIGHT_HEAVY_ANGLE_CHAR : '}');
    }

    private static void argument(CompiledName n, StringBuilder b, List<String> seen) {
        int at = b.length();
        if (seen != null) {
            int i = seen.indexOf(n.text());
            if (i >= 0) {
                b.append(REFERENCE).append(Integer.toString(i, 36)).append(REFERENCE);
                return;
            }
        }
        stem(n, b);
        if (n.hasBrackets()) {
            arguments(n, b, seen);
            if (n.rest().hasBrackets()) throw new Error("A static argument with two lists of static arguments: " + n);
            escaped(n.rest().stem(), b);
        }
        if (seen != null && b.length() - at > 3) seen.add(n.text());
    }

    private static void stem(CompiledName n, StringBuilder b) {
        String s = n.stem();
        Character code = (n.hasBrackets() ? STEMS : TYPES).get(s);
        if (code != null) {
            b.append(code.charValue());
            return;
        }
        for (int i = 0; i < BEGINNINGS.length(); i++) {
            String beginning = MEANING.get(BEGINNINGS.charAt(i));
            if (s.startsWith(beginning) && s.length() > beginning.length()) {
                b.append(BEGINNINGS.charAt(i));
                escaped(s.substring(beginning.length()), b);
                return;
            }
        }
        if (s.isEmpty() || MEANING.containsKey(s.charAt(0)) || s.charAt(0) == REFERENCE) b.append("\\=");
        escaped(s, b);
    }

    private static void escaped(String s, StringBuilder b) {
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            int e = DANGEROUS.indexOf(c);
            if (e < 0) b.append(c);
            else b.append('\\').append(ESCAPES.charAt(e));
        }
    }

    // ------------------------------------------------------------------ reading

    /** The name whose spelling in a class file is s. */
    static String decode(String s) {
        boolean coded = s.length() > 1 && BEGINNINGS.indexOf(s.charAt(0)) >= 0;
        if (!coded && s.indexOf('{') < 0 && s.indexOf(Naming.LEFT_HEAVY_ANGLE_CHAR) < 0)
            return Naming.demanglePlain(s);
        StringBuilder b = new StringBuilder(s.length() * 2);
        new Reader(s, b).name();
        return b.toString();
    }

    private static final class Reader {
        private final String s;
        private final StringBuilder b;
        private final List<String> seen = BACK ? new ArrayList<String>() : null;
        private int at = 0;

        Reader(String s, StringBuilder b) {
            this.s = s;
            this.b = b;
        }

        void name() {
            if (s.length() > 1 && (BEGINNINGS.indexOf(s.charAt(0)) >= 0 || ((s.charAt(0) == '~' || s.charAt(0) == '&') && s.charAt(1) == '{'))) {
                b.append(MEANING.get(s.charAt(at++)));
            }
            if (HEADS) for (String[] h : HEAD_STEMS) if (s.startsWith(h[1])) { b.append(h[0]); at = h[1].length(); }
            int start = at;
            while (at < s.length()) {
                char c = s.charAt(at);
                if (c == '\\') { at += 2; continue; }
                boolean mark = c == Naming.HEAVY_X_CHAR || c == Naming.HEAVY_CROSS_CHAR
                    || (c == '$' && at > 0 && s.charAt(at - 1) == Naming.ENVELOPE.charAt(0) && at + 1 < s.length() && s.charAt(at + 1) != Naming.HEAVY_CROSS_CHAR);
                if (mark) {
                    at++;
                    // the finder of a table's name has a mark and no type after it
                    b.append(Naming.demanglePlain(s.substring(start, at)));
                    if (at < s.length() && typeAhead()) argument(false);
                    start = at;
                } else if (c == '{' || c == Naming.LEFT_HEAVY_ANGLE_CHAR) {
                    b.append(Naming.demanglePlain(s.substring(start, at)));
                    arguments();
                    start = at;
                } else at++;
            }
            b.append(Naming.demanglePlain(s.substring(start)));
        }

        private boolean typeAhead() {
            for (int i = at; i < s.length(); i++) {
                char c = s.charAt(i);
                if (c == '\\') i++;
                else if (c == '{') return true;
                else if (c == Naming.HEAVY_X_CHAR || c == Naming.HEAVY_CROSS_CHAR) return false;
            }
            return false;
        }

        private void arguments() {
            boolean operators = s.charAt(at++) != '{';
            char close = operators ? Naming.RIGHT_HEAVY_ANGLE_CHAR : '}';
            b.append(operators ? Naming.LEFT_HEAVY_ANGLE_CHAR : Naming.LEFT_OXFORD_CHAR);
            while (s.charAt(at) != close) {
                if (s.charAt(at) == ',') { b.append(','); at++; }
                argument(true);
            }
            at++;
            b.append(operators ? Naming.RIGHT_HEAVY_ANGLE_CHAR : Naming.RIGHT_OXFORD_CHAR);
        }

        /* A static argument, or the type of a schema, whose rest is the name's. */
        private void argument(boolean nested) {
            int from = at, to = b.length();
            char c = s.charAt(at);
            if (c == REFERENCE) {
                int end = s.indexOf(REFERENCE, at + 1);
                b.append(seen.get(Integer.parseInt(s.substring(at + 1, end), 36)));
                at = end + 1;
                return;
            }
            String meaning = MEANING.get(c);
            if (meaning != null) { b.append(meaning); at++; }
            else if (c == '\\' && s.charAt(at + 1) == '=') at += 2;
            if (meaning == null || BEGINNINGS.indexOf(c) >= 0) literal();
            if (at < s.length() && (s.charAt(at) == '{' || s.charAt(at) == Naming.LEFT_HEAVY_ANGLE_CHAR)) {
                arguments();
                if (nested) literal();
            }
            if (seen != null && at - from > 3) seen.add(b.substring(to));
        }

        private void literal() {
            for (; at < s.length(); at++) {
                char c = s.charAt(at);
                if (c == ',' || c == '{' || c == '}' || c == Naming.LEFT_HEAVY_ANGLE_CHAR || c == Naming.RIGHT_HEAVY_ANGLE_CHAR
                    || c == Naming.HEAVY_X_CHAR || c == Naming.HEAVY_CROSS_CHAR || c == Naming.ENVELOPE.charAt(0)) return;
                if (c == '\\') c = DANGEROUS.charAt(ESCAPES.indexOf(s.charAt(++at)));
                b.append(c);
            }
        }
    }
}
