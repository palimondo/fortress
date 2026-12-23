package com.sun.fortress.useful;

import java.io.BufferedOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.StandardCopyOption;

/**
 * An output stream to a file that is there whole or not at all: it writes to a file of its own in the same folder, which
 * takes the file's name when the stream is closed. A stream that is given up leaves the file as it was.
 */
public final class WholeFile extends BufferedOutputStream {

    private final File file;
    private final File part;
    private boolean open = true;

    public WholeFile(File file) throws IOException {
        this(file, new File(file.getPath() + "." + ProcessHandle.current().pid() + ".part"));
    }

    private WholeFile(File file, File part) throws IOException {
        super(new FileOutputStream(part));
        this.file = file;
        this.part = part;
    }

    @Override
    public void close() throws IOException {
        if (!open) return;
        open = false;
        super.close();
        Files.move(part.toPath(), file.toPath(), StandardCopyOption.REPLACE_EXISTING, StandardCopyOption.ATOMIC_MOVE);
    }

    /** Ends the stream without its file; nothing where the stream was closed. */
    public void giveUp() throws IOException {
        if (!open) return;
        open = false;
        super.close();
        part.delete();
    }

    /** Writes the text as the file's content. */
    public static void write(File file, String text) throws IOException {
        WholeFile out = new WholeFile(file);
        try {
            out.write(text.getBytes(StandardCharsets.UTF_8));
            out.close();
        } finally {
            out.giveUp();
        }
    }
}
