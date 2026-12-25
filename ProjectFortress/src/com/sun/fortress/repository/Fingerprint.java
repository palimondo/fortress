package com.sun.fortress.repository;

import com.sun.fortress.compiler.TaggedApiName;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.useful.WholeFile;

import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.List;

/**
 * What an entry of the store was made from, one line for each thing.  The entry's name holds the hash of these lines, so an
 * entry of that name is the one that would be made again now.  The lines lie beside the entry, to be read.  Beside a jar one
 * line more says what came out, by its hash: a jar that something wrote over since is made again.
 */
final class Fingerprint {

    private static final String SUFFIX = ".fingerprint", CONTENT = "content ";
    private static final int LENGTH = 20;

    private final List<String> lines;

    Fingerprint() {
        this(new ArrayList<String>());
    }

    private Fingerprint(List<String> lines) {
        this.lines = lines;
    }

    Fingerprint add(String kind, String text) {
        lines.add(kind + " " + text);
        return this;
    }

    /** What the entry was made from, to be added to. */
    static Fingerprint readBeside(File entry) throws IOException {
        List<String> lines = new ArrayList<String>(Files.readAllLines(beside(entry).toPath()));
        lines.removeIf(line -> line.startsWith(CONTENT));
        return new Fingerprint(lines);
    }

    /** The same lines, to be added to. */
    Fingerprint copy() {
        return new Fingerprint(new ArrayList<String>(lines));
    }

    /** The name in the store of what was made of this. */
    TaggedApiName name(APIName unit) {
        return new TaggedApiName(hash(text().getBytes(StandardCharsets.UTF_8)).substring(0, LENGTH), unit);
    }

    private String text() {
        return String.join("\n", lines) + "\n";
    }

    void writeBeside(File entry) throws IOException {
        WholeFile.write(beside(entry), text());
    }

    /** The same, for an entry that will hold what the file made holds now. */
    void writeBeside(File entry, File made) throws IOException {
        WholeFile.write(beside(entry), text() + CONTENT + of(made) + "\n");
    }

    /** Whether the entry is there and holds what its maker put into it. */
    static boolean holds(File entry) {
        try {
            return Files.readString(beside(entry).toPath()).endsWith("\n" + CONTENT + of(entry) + "\n");
        } catch (IOException e) {
            return false;
        }
    }

    private static File beside(File entry) {
        return new File(entry.getPath() + SUFFIX);
    }

    /** The hash of the file's content. */
    static String of(File f) throws IOException {
        return hash(Files.readAllBytes(f.toPath()));
    }

    private static String hash(byte[] content) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-1").digest(content));
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException(e);
        }
    }

    public boolean equals(Object o) {
        return o instanceof Fingerprint && lines.equals(((Fingerprint) o).lines);
    }

    public int hashCode() {
        return lines.hashCode();
    }
}
