package com.sun.fortress.nativeHelpers;

/**
 * A thread whose current task keeps a pedigree: its place in the tree of
 * tasks, as the compiled run time's BaseTask keeps it.  Walk's task runner
 * is one, and DeterministicRandom reads walk's pedigree through it, so that
 * nativeHelpers names none of walk's classes.
 */
public interface TaskPedigree {
    /** Records that the current task asks for a new random number, and
        returns its pedigree's dot product with the magic numbers. */
    long makeNewRandom();
}
