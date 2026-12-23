package com.sun.fortress.repository;

import com.sun.fortress.nodes.APIName;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.Arrays;
import java.util.Comparator;
import java.util.HashSet;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Removes a unit's old entries from the store when it gets a new one: all but the last few, and but for the code that a name
 * means.  To remove an entry costs time at most: it is made again when it is asked for.
 */
final class StoreSweep {

    private static final int KEPT = 4;

    private StoreSweep() {}

    static void sweep(String folder, APIName unit) throws IOException {
        File[] all = new File(folder).listFiles((dir, name) -> name.startsWith(unit.getText() + "-"));
        if (all == null) return;
        Pattern part = Pattern.compile(".*\\.(\\d+)\\.part");
        Set<String> used = null;
        for (String kind : new String[] { ProjectProperties.API_TREE_SUFFIX, ProjectProperties.COMP_TREE_SUFFIX, "jar" }) {
            File[] entries = Arrays.stream(all).filter(f -> f.getName().endsWith("." + kind)).toArray(File[]::new);
            if (entries.length <= KEPT) continue;
            if (used == null) used = used();
            Arrays.sort(entries, Comparator.comparingLong(File::lastModified).reversed());
            for (File old : Arrays.asList(entries).subList(KEPT, entries.length))
                if (!used.contains(old.getName()))
                    for (File f : all) if (f.getName().startsWith(old.getName())) f.delete();
        }
        for (File f : all) {
            Matcher m = part.matcher(f.getName());
            if (m.matches() && ProcessHandle.of(Long.parseLong(m.group(1))).isEmpty()) f.delete();   // its writer was killed
        }
    }

    /** The code that components' names mean now. */
    private static Set<String> used() throws IOException {
        Set<String> used = new HashSet<String>();
        File[] names = new File(ProjectProperties.BYTECODE_CACHE_DIR).listFiles();
        if (names != null)
            for (File f : names)
                if (Files.isSymbolicLink(f.toPath())) used.add(Files.readSymbolicLink(f.toPath()).getFileName().toString());
        return used;
    }
}
