package com.sun.fortress.runtimeSystem;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

import com.sun.fortress.repository.ProjectProperties;

/**
 * Whether the parts of a compiled program fit together.  The parts are the program's code, that of each component whose
 * classes the parts' classes name, and that of the library's roots.  They fit where this build made them, for this library,
 * for one text of each api and one version of each imported Java class, and for what the other parts publish.
 *
 * Beside each part's code in the store lies what it was made from (repository/Fingerprint) and the digests of what it
 * publishes (repository/ComponentFacts).  A run compares these with each other, never with sources.  Code with nothing
 * beside it, made by hand, is not judged.
 */
final class ProgramParts {

    /** One line says one thing that does not fit. */
    private final Set<String> misfits = new LinkedHashSet<String>();
    private final Map<String, Part> parts = new LinkedHashMap<String, Part>();
    private final Map<String, File> jars;
    private final String program;

    private static final int SAID = 6;

    /** What the classes of the library's root components have before their names. */
    private static final String LIBRARY = "fortress.";

    private static final class Part {
        final String name;
        final File code;
        final Map<String, String> apis = new LinkedHashMap<String, String>();
        final Map<String, String> java = new LinkedHashMap<String, String>();
        final Map<String, String> links = new HashMap<String, String>();
        final List<String> facts = new ArrayList<String>();
        String build = "", library = "";
        private Map<String, String> published;

        Part(String name, File code) throws IOException {
            this.name = name;
            this.code = code;
            for (String line : Files.readAllLines(new File(code.getPath() + ".fingerprint").toPath())) {
                String what = line.substring(0, Math.max(0, line.indexOf(' '))), rest = line.substring(what.length()).trim();
                int last = rest.lastIndexOf(' ');
                switch (what) {
                    case "compiler" : build = rest; break;
                    case "library"  : library = rest; break;
                    case "source"   : if (rest.startsWith(".fsi", last - 4)) apis.put(rest.substring(0, last - 4), rest.substring(last + 1)); break;
                    case "java"     : java.put(rest.substring(0, last), rest.substring(last + 1)); break;
                    case "link"     : links.put(rest.substring(0, last), rest.substring(last + 1)); break;
                    case "fact"     : facts.add(rest); break;
                }
            }
        }

        /** The component whose code this part's code meets where it names the api. */
        String component(String api) {
            return links.getOrDefault(api, api);
        }

        /** The digest of what the part publishes under the key, or null where nothing beside its code says it. */
        String published(String key) throws IOException {
            if (published == null) {
                published = new HashMap<String, String>();
                File f = new File(code.getPath() + ".published");
                if (f.isFile())
                    for (String line : Files.readAllLines(f.toPath())) {
                        int last = line.lastIndexOf(' ');
                        published.put(line.substring(0, last), line.substring(last + 1));
                    }
            }
            return published.isEmpty() ? null : published.getOrDefault(key, "-");
        }
    }

    private ProgramParts(String program, Map<String, File> jars) {
        this.program = program;
        this.jars = jars;
    }

    /**
     * What a run says instead of starting the program, or null where its parts fit.  The jars are the class path's
     * (InstantiatingClassloader.namedJars), and named are the classes outside any other that the parts' classes name.
     */
    static String misfit(String program, Map<String, File> jars, Set<String> named) {
        try {
            return new ProgramParts(program.startsWith(LIBRARY) ? program.substring(LIBRARY.length()) : program, jars).judged(named);
        } catch (IOException e) {
            return null;   // what lies beside a part's code goes away while it is read: another command makes it anew
        }
    }

    /** The part that the component's name means, which is one of the program's from now on; null where it has no code, or nothing lies beside it. */
    private Part part(String component) throws IOException {
        File code = code(component);
        if (code == null || !new File(code.getPath() + ".fingerprint").isFile()) return null;
        Part p = new Part(component, code);
        parts.put(component, p);
        return p;
    }

    private File code(String component) throws IOException {
        File f = jars.getOrDefault(LIBRARY + component, jars.get(component));
        return f == null || !f.isFile() ? null : f.toPath().toRealPath().toFile();
    }

    private String judged(Set<String> named) throws IOException {
        Part first = part(program);
        if (first == null) return null;
        List<String> roots = Arrays.asList(first.library.split(" "));
        boolean one = roots.contains("FortressLibrary");
        if (one != ProjectProperties.compiledPathUsesOneLibrary) {
            misfits.add(program + " was compiled for " + (one ? "the one library" : "the compiler's library") +
                        ", and this run has the other library: " + (one ? "set FORTRESS_LIBRARY=one." : "unset FORTRESS_LIBRARY."));
            return message();
        }
        Deque<Part> next = new ArrayDeque<Part>();
        next.add(first);
        Set<String> met = new HashSet<String>();
        met.add(program);
        while (!next.isEmpty()) {
            Part p = next.remove();
            for (String api : p.apis.keySet()) {
                String component = p.component(api);
                boolean needed = named.contains(component) || named.contains(LIBRARY + component);
                if (!needed && !roots.contains(component) || !met.add(component)) continue;
                Part other = part(component);
                if (other != null) next.add(other);
                else if (needed && code(component) == null) misfits.add(program + " needs " + component + ", which is not compiled.");
            }
        }
        // An unfinished build has a name that no other has, and says nothing of what another made.
        boolean stamped = !ProjectProperties.IMPLEMENTATION_STAMP.startsWith("unstamped");
        if (stamped && builds()) return message();
        for (Part p : parts.values()) {
            if (!p.library.equals(first.library)) misfits.add(p.name + " was compiled for another library than " + program + ".");
            for (Map.Entry<String, String> a : p.apis.entrySet()) {
                Part other = parts.get(p.component(a.getKey()));
                if (other == null || !other.apis.containsKey(a.getKey())) other = firstWith(a.getKey(), false);
                if (!a.getValue().equals(other.apis.get(a.getKey()))) another(p, a.getKey() + ".fsi", other);
            }
            for (Map.Entry<String, String> j : p.java.entrySet()) {
                Part other = firstWith(j.getKey(), true);
                String name = "Java class " + j.getKey().replace('/', '.');
                if (!j.getValue().equals(other.java.get(j.getKey()))) another(p, name, other);
                else if (stamped && !NativeWrappers.fits(j.getKey(), j.getValue()))
                    misfits.add(p.name + " was compiled for another " + name + " than the one that is wrapped now.");
            }
            for (String f : p.facts) {
                int from = f.indexOf(' '), to = f.lastIndexOf(' ');
                Part other = parts.get(p.component(f.substring(0, from)));
                String key = f.substring(from + 1, to), has = other == null ? null : other.published(key);
                if (has != null && !has.equals(f.substring(to + 1)))
                    misfits.add(p.name + " was compiled for another " + key.substring(key.indexOf(' ') + 1).replace(' ', '.') + " than " + other.name + " has.");
            }
        }
        return misfits.isEmpty() ? null : message();
    }

    /** Whether another build made one of the parts. */
    private boolean builds() {
        String build = ProjectProperties.IMPLEMENTATION_STAMP;
        List<String> others = new ArrayList<String>();
        for (Part p : parts.values()) if (!p.build.equals(build)) others.add(p.name);
        int n = others.size();
        if (n == 0) return false;
        String who = n <= 4 ? String.join(", ", others) : String.join(", ", others.subList(0, 3)) + " and " + (n - 3) + " more";
        misfits.add(who + (n == 1 ? " was" : " were") + " compiled by another build of Fortress than this one.");
        return true;
    }

    private Part firstWith(String name, boolean java) {
        for (Part p : parts.values()) if ((java ? p.java : p.apis).containsKey(name)) return p;
        throw new IllegalArgumentException(name);
    }

    private void another(Part p, String what, Part other) {
        misfits.add(p.name + " was compiled for another " + what + " than " + other.name + ".");
    }

    private String message() {
        StringBuilder b = new StringBuilder("The parts of " + program + " do not fit together, so it is not run.\n");
        int n = 0;
        for (String m : misfits) if (n++ < SAID) b.append("  ").append(m).append('\n');
        if (n > SAID) b.append("  And ").append(n - SAID).append(" more like these.\n");
        return b.append("To compile what has changed and to link the program again:  fortress link ").append(program).append(".fss").toString();
    }
}
