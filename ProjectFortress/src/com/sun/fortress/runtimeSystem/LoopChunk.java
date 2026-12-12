package com.sun.fortress.runtimeSystem;

/**
 * The run time's grain knob, which the libraries' parallel splits read on
 * walk and on the compiled path: a range of at most this many elements, and a
 * matrix product's block of at most this many in each dimension, runs in
 * sequence.  The environment variable FORTRESS_LOOP_CHUNK sets it, 16 where it
 * is unset; a value below 1 is read as 1.  It is read once, here, and nothing
 * in this class makes a task-runner group, so a read under walk starts no
 * compiled pool.
 */
public final class LoopChunk {
    public static final int DEFAULT = 16;
    public static final int value = read();

    private LoopChunk() {}

    static int read() {
        String s = System.getenv("FORTRESS_LOOP_CHUNK");
        if (s == null) return DEFAULT;
        int n = Integer.parseInt(s.trim());
        return n < 1 ? 1 : n;
    }
}
