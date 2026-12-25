package com.sun.fortress.runtimeSystem;

import com.sun.fortress.repository.ProjectProperties;

import java.io.BufferedReader;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.net.JarURLConnection;
import java.net.URISyntaxException;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.Deque;
import java.util.Enumeration;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;

import org.objectweb.asm.ClassReader;

/**
 * The parts of a compiled program: its code, that of each component whose classes the parts' classes name, and that of the
 * library's roots.  They fit together where this build made them, for this library, for one text of each api and one version
 * of each imported Java class, and for what the other parts publish.
 *
 * Beside each part's code in the store lies what it was made from (repository/Fingerprint) and, as what a run asks of it
 * (asked), the classes that it names and the digests of what it publishes (repository/ComponentFacts).  A run compares these
 * with each other, never with sources, and reads no jar.  Code with nothing beside it, made by hand, is not judged.
 */
public final class ProgramParts {

    /** One line says one thing that does not fit. */
    private final Set<String> misfits = new LinkedHashSet<String>();
    private final Map<String, Part> parts = new LinkedHashMap<String, Part>();
    /** The names of the class path's jars. */
    private final Set<String> jars = new HashSet<String>();
    /** The classes of the program's components, and the names of all classes outside any other that the parts' classes name. */
    private final List<String> classes = new ArrayList<String>();
    private final Set<String> named = new HashSet<String>();
    private final String program;

    private static final int SAID = 6;

    /** What the classes of the library's root components have before their names. */
    private static final String LIBRARY = "fortress.";

    /** The start of the first line beside a part's code. */
    private static final String NAMES = "names ";

    /** The digest of what a component publishes where that is nothing (repository/ComponentFacts). */
    private static final String NOTHING = "-";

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

        /** The Java classes whose wrappers the part's code names, where the wrapper is not the one that the code was made with. */
        List<String> otherWrappers(boolean running) throws IOException {
            List<String> others = new ArrayList<String>();
            for (String name : names(code)) {
                String wrapped = NativeWrappers.wrapped(name);
                if (wrapped != null && !NativeWrappers.fits(wrapped, java.get(wrapped), running)) others.add(wrapped);
            }
            return others;
        }

        /** The digest of what the part publishes under the key, or null where nothing beside its code says it. */
        String published(String key) throws IOException {
            if (!beside(code).isFile()) return null;
            if (published == null) {
                published = new HashMap<String, String>();
                for (String line : digests(code).lines().toList()) {
                    int last = line.lastIndexOf(' ');
                    published.put(line.substring(0, last), line.substring(last + 1));
                }
            }
            return published.getOrDefault(key, NOTHING);
        }
    }

    /**
     * The parts of the program with that class.  The jars are the class path's, by their names there: a component's jar has the
     * name of the component's class, whatever the name of the file that it leads to (repository/ComponentCode).
     */
    ProgramParts(String programClass) {
        program = programClass.startsWith(LIBRARY) ? programClass.substring(LIBRARY.length()) : programClass;
        for (String entry : System.getProperty("java.class.path").split(File.pathSeparator)) {
            File f = new File(entry);
            if (f.getName().endsWith(".jar")) jars.add(f.getName().substring(0, f.getName().length() - 4));
        }
        named.add(programClass);
        classes.add(programClass);
        for (int i = 0; i < classes.size(); i++) {
            try {
                File code = code(classes.get(i));
                if (code == null) continue;
                for (String name : names(code))
                    if (named.add(name) && jars.contains(name)) classes.add(name);
            } catch (IOException e) {
                // a jar that cannot be read names no component
            }
        }
    }

    /**
     * The program's class, then the class of each component that it imports, at any depth, in the order in which the classes
     * of its jar name them: these name the class of each component whose members they use.
     */
    List<String> classes() {
        return classes;
    }

    /** Whether the caches folder has the wrappers of Java classes that the code calls, as this build makes them for the versions of the classes that the code was made for. */
    public static boolean hasItsWrappers(File code) throws IOException {
        return new Part(code.getName(), code).otherWrappers(false).isEmpty();
    }

    /** What lies beside a component's code for its runs: the classes that the code names, and these digests of what the component publishes, a line each. */
    public static String asked(File jar, String digests) throws IOException {
        return NAMES + String.join(" ", namesIn(jar)) + "\n" + digests;
    }

    public static File beside(File code) {
        return new File(code.getPath() + ".asked");
    }

    /** The digests that lie beside the code, a line each. */
    public static String digests(File code) throws IOException {
        String asked = Files.readString(beside(code).toPath());
        return asked.substring(asked.indexOf('\n') + 1);
    }

    private static Collection<String> names(File code) throws IOException {
        if (!beside(code).isFile()) return namesIn(code);
        try (BufferedReader r = Files.newBufferedReader(beside(code).toPath())) {
            return Arrays.asList(r.readLine().substring(NAMES.length()).split(" "));
        }
    }

    /** The classes outside any other that the classes of the jar name, in their order. */
    private static Collection<String> namesIn(File jar) throws IOException {
        Set<String> names = new LinkedHashSet<String>();
        try (JarFile jf = new JarFile(jar)) {
            for (Enumeration<JarEntry> es = jf.entries(); es.hasMoreElements();) {
                JarEntry e = es.nextElement();
                if (!e.getName().endsWith(".class")) continue;
                ClassReader cr;
                try (InputStream in = jf.getInputStream(e)) {
                    cr = new ClassReader(in);
                }
                char[] buf = new char[cr.getMaxStringLength()];
                for (int k = 1; k < cr.getItemCount(); k++) {
                    int at = cr.getItem(k);
                    if (at == 0 || cr.readByte(at - 1) != 7) continue;   // a CONSTANT_Class entry
                    String name = InstantiatingClassloader.topLevelName(cr.readUTF8(at, buf));
                    if (name != null) names.add(name);
                }
            }
        }
        return names;
    }

    /** What a run says instead of starting the program, or null where its parts fit. */
    String misfit() {
        try {
            return judged();
        } catch (IOException e) {
            return null;   // what lies beside a part's code goes away while it is read: another command makes it anew
        }
    }

    /** The part that the component's name means, which is one of the program's from now on; null where it has no code, or nothing lies beside it. */
    private Part part(String component) throws IOException {
        File code = codeOf(component);
        if (code == null || !new File(code.getPath() + ".fingerprint").isFile()) return null;
        Part p = new Part(component, code);
        parts.put(component, p);
        return p;
    }

    private File codeOf(String component) throws IOException {
        return code(jars.contains(LIBRARY + component) ? LIBRARY + component : component);
    }

    /**
     * The code of the component with that class, or null: the jar in which the class loader finds the class.  The JVM follows the
     * jars' names once, as it starts.  A compile that has ended since lets a name mean other code, which this run does not have.
     */
    private File code(String componentClass) throws IOException {
        URL place = jars.contains(componentClass) ? ClassLoader.getSystemResource(Naming.dotToSep(componentClass) + ".class") : null;
        if (place == null || !(place.openConnection() instanceof JarURLConnection)) return null;
        URL jar = ((JarURLConnection) place.openConnection()).getJarFileURL();
        try {
            return Path.of(jar.toURI()).toRealPath().toFile();
        } catch (URISyntaxException e) {
            throw new IOException(e);
        }
    }

    private String judged() throws IOException {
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
                else if (needed && codeOf(component) == null) misfits.add(program + " needs " + component + ", which is not compiled.");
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
                if (!j.getValue().equals(other.java.get(j.getKey()))) another(p, "Java class " + j.getKey().replace('/', '.'), other);
            }
            if (stamped)
                for (String java : p.otherWrappers(true))
                    misfits.add(p.name + " was compiled with a wrapper of the Java class " + java.replace('/', '.') + " that is not there now.");
            for (String f : p.facts) {
                int from = f.indexOf(' '), to = f.lastIndexOf(' ');
                // Code that was made while the other component said nothing, as one that was not written yet, rests on nothing of it.
                if (f.substring(to + 1).equals(NOTHING)) continue;
                Part other = parts.get(p.component(f.substring(0, from)));
                String key = f.substring(from + 1, to), has = other == null ? null : other.published(key);
                if (has != null && !has.equals(f.substring(to + 1)))
                    misfits.add(p.name + " was compiled for another " + declared(key) + " than " + other.name + " has.");
            }
        }
        return misfits.isEmpty() ? null : message();
    }

    /** The declaration that a fact's key names (compiler/FactsPublisher), as a message says it. */
    private static String declared(String key) {
        return key.substring(key.indexOf(' ') + 1).replace(' ', '.').replace("coerce" + Naming.GENERATED, "coercion to ");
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
