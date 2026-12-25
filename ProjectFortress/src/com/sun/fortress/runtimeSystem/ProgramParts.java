package com.sun.fortress.runtimeSystem;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

import com.sun.fortress.repository.ProjectProperties;

/**
 * Whether the parts of a compiled program fit together: the code of the program and of each component that it imports, at any
 * depth, was made by this build, for this library, for one text of each api and one version of each imported Java class, and
 * for what the other parts publish.  Beside each part's code in the store lies what it was made from
 * (repository/Fingerprint) and the digests of what it publishes (repository/ComponentFacts).  A run compares these with each
 * other, never with sources.  Code with nothing beside it, made by hand, is not judged.
 */
final class ProgramParts {

    /** One line says one thing that does not fit. */
    private final Set<String> misfits = new LinkedHashSet<String>();
    private final Map<String, Part> parts = new LinkedHashMap<String, Part>();
    private final File folder;
    private final String program;

    private static final int SAID = 6;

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

    private ProgramParts(String program, File folder) {
        this.program = program;
        this.folder = folder;
    }

    /**
     * What a run says instead of starting the program, or null where its parts fit.  The names are those of the classes
     * outside any other that the parts' classes name.
     */
    static String misfit(String program, Set<String> named) {
        for (String entry : System.getProperty("java.class.path").split(File.pathSeparator)) {
            File f = new File(entry);
            if (!f.getName().equals(program + ".jar")) continue;
            String name = program.startsWith("fortress.") ? program.substring(9) : program;
            try {
                return new ProgramParts(name, f.getAbsoluteFile().getParentFile()).judged(named);
            } catch (IOException e) {
                return null;   // nothing beside a part's code, or it goes away while it is read: another command makes it anew
            }
        }
        return null;
    }

    private File code(String component) throws IOException {
        for (String prefix : new String[] { "fortress.", "" }) {
            File f = new File(folder, prefix + component + ".jar");
            if (f.isFile()) return f.toPath().toRealPath().toFile();
        }
        return null;
    }

    private String judged(Set<String> named) throws IOException {
        Set<String> absent = new LinkedHashSet<String>();
        Deque<String> next = new ArrayDeque<String>();
        next.add(program);
        for (Set<String> met = new LinkedHashSet<String>(next); !next.isEmpty(); ) {
            String name = next.remove();
            File code = code(name);
            if (code == null) absent.add(name);
            else if (new File(code.getPath() + ".fingerprint").isFile()) {
                Part p = new Part(name, code);
                parts.put(name, p);
                for (String api : p.apis.keySet())
                    if (met.add(p.component(api))) next.add(p.component(api));
            }
        }
        Part first = parts.get(program);
        if (first == null) return null;
        boolean one = (" " + first.library + " ").contains(" FortressLibrary ");
        if (one != ProjectProperties.compiledPathUsesOneLibrary) {
            misfits.add(program + " was compiled for " + (one ? "the one library" : "the compiler's library") +
                        ", and this run has the other library: " + (one ? "set FORTRESS_LIBRARY=one." : "unset FORTRESS_LIBRARY."));
            return message();
        }
        for (Part p : parts.values())
            if (!p.library.equals(first.library)) misfits.add(p.name + " was compiled for another library than " + program + ".");
        if (!misfits.isEmpty()) return message();
        // An unfinished build has a name that no other has, and says nothing of what another made.
        boolean stamped = !ProjectProperties.IMPLEMENTATION_STAMP.startsWith("unstamped");
        if (stamped) builds();
        for (String a : absent)
            if (named.contains(a) || named.contains("fortress." + a)) misfits.add(program + " needs " + a + ", which is not compiled.");
        for (Part p : parts.values()) {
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

    private void builds() {
        String build = ProjectProperties.IMPLEMENTATION_STAMP;
        List<String> others = new ArrayList<String>();
        for (Part p : parts.values()) if (!p.build.equals(build)) others.add(p.name);
        int n = others.size();
        if (n == 0) return;
        String who = n <= 4 ? String.join(", ", others) : String.join(", ", others.subList(0, 3)) + " and " + (n - 3) + " more";
        misfits.add(who + (n == 1 ? " was" : " were") + " compiled by another build of Fortress than this one.");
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
