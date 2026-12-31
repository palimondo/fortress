package com.sun.fortress.repository;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.SortedMap;
import java.util.TreeMap;

import com.sun.fortress.useful.WholeFile;

/**
 * The facts that a checked component publishes for the code of other
 * components: what its api does not say, and their class files rest on. A
 * function of the component's checked tree alone. It holds a fact of another
 * component by reference, never by content, so that no component's facts
 * depend on another's.
 *
 * The file is text, one group after another in the order of their keys. A
 * group is a line with its key, a kind and names, and below it one indented
 * line for each of its facts, a term in parentheses (compiler/FactsPublisher).
 * A key's group is the whole answer to one question, "what does this component
 * publish under this key"; a key with no group has the answer "nothing". Both
 * answers have a digest, which the fingerprint of the code that asked holds.
 */
public final class ComponentFacts {

    public static final String SUFFIX = "facts";
    private static final String HEADER = "facts 1 ";

    /** The digest of "nothing". */
    public static final String NOTHING = "-";

    /** The facts of a component that is not there. */
    public static final ComponentFacts NONE = new ComponentFacts("", new TreeMap<String, List<String>>());

    private final String component;
    private final SortedMap<String, List<String>> groups;

    private ComponentFacts(String component, SortedMap<String, List<String>> groups) {
        this.component = component;
        this.groups = groups;
    }

    /** The facts of a component; each group's facts are put in order. */
    public static ComponentFacts of(String component, Map<String, List<String>> facts) {
        SortedMap<String, List<String>> groups = new TreeMap<String, List<String>>();
        for (Map.Entry<String, List<String>> e : facts.entrySet()) {
            List<String> l = new ArrayList<String>(e.getValue());
            Collections.sort(l);
            groups.put(e.getKey(), l);
        }
        return new ComponentFacts(component, groups);
    }

    public String component() { return component; }

    public Collection<String> keys() { return groups.keySet(); }

    /** The facts under this key, or none. */
    public List<String> get(String key) {
        List<String> l = groups.get(key);
        return l == null ? Collections.<String>emptyList() : l;
    }

    /** The digest of the facts under this key. */
    public static String digest(List<String> facts) {
        if (facts.isEmpty()) return NOTHING;
        try {
            MessageDigest d = MessageDigest.getInstance("SHA-1");
            for (String s : facts) {
                d.update(s.getBytes(StandardCharsets.UTF_8));
                d.update((byte) '\n');
            }
            StringBuilder b = new StringBuilder();
            for (byte x : d.digest()) b.append(String.format("%02x", x));
            return b.toString();
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException(e);
        }
    }

    /** The digest of each group, a line with its key and its digest: beside the component's code, what fortress run judges. */
    String digests() {
        StringBuilder b = new StringBuilder();
        for (Map.Entry<String, List<String>> e : groups.entrySet())
            b.append(e.getKey()).append(' ').append(digest(e.getValue())).append('\n');
        return b.toString();
    }

    /** Writes the file whole or not at all. */
    public void write(File f) throws IOException {
        StringBuilder b = new StringBuilder(HEADER).append(component).append('\n');
        for (Map.Entry<String, List<String>> e : groups.entrySet()) {
            b.append(e.getKey()).append('\n');
            for (String s : e.getValue()) b.append(' ').append(s).append('\n');
        }
        WholeFile.write(f, b.toString());
    }

    /** The facts that the file holds; an IOException where it is not a facts file of this version. */
    public static ComponentFacts read(File f) throws IOException {
        BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(f), StandardCharsets.UTF_8));
        try {
            String first = r.readLine();
            if (first == null || !first.startsWith(HEADER)) throw new IOException("Not a facts file: " + f);
            SortedMap<String, List<String>> groups = new TreeMap<String, List<String>>();
            List<String> group = null;
            for (String s = r.readLine(); s != null; s = r.readLine()) {
                if (s.startsWith(" ")) {
                    if (group == null) throw new IOException("A fact under no key: " + f);
                    group.add(s.substring(1));
                } else {
                    groups.put(s, group = new ArrayList<String>());
                }
            }
            return new ComponentFacts(first.substring(HEADER.length()), groups);
        } finally {
            r.close();
        }
    }
}
