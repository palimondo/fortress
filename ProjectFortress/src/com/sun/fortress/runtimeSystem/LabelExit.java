package com.sun.fortress.runtimeSystem;

import com.sun.fortress.compiler.runtimeValues.FValue;
import com.sun.fortress.compiler.runtimeValues.Utility;

/**
 * The abrupt completion of a compiled exit expression
 * (Specification/basic/expressions/label.tex, section "Label and Exit").
 * It names the evaluation of the label block that it leaves, and carries
 * the value of its with clause.  It is no FException, so that no catch
 * clause of a try takes it.  It has no constructor of no argument or of one
 * Throwable, so that a join of a forked task throws this object itself, and
 * not a copy made by reflection.
 */
public final class LabelExit extends Error {

    /** One evaluation of a label block.  A function expression or a task
     *  made in the block holds it as it holds an immutable variable of
     *  the block, so it is a Fortress value.  It records whether the
     *  evaluation has completed, by any way out of the block. */
    public static final class Target extends FValue {
        private volatile boolean completed;
        public Target() { super(); }
    }

    /** The library's exception of an exit whose label block has completed. */
    private static final String LABEL_EXCEPTION = "LabelException";

    private final Object target;
    private final Object value;

    private LabelExit(Object value, Object target) {
        // Control flow: no cause and no stack trace.
        super("exit from a label block", null, false, false);
        this.value = value;
        this.target = target;
    }

    /** What an exit with value from the evaluation target throws: while the
     *  evaluation runs, the exit that leaves it; once it has completed, the
     *  library's LabelException, an exception that a catch clause may take
     *  and that discards an enclosing atomic block's writes
     *  (Specification/basic/expressions/atomic.tex, section "Atomic
     *  Expressions"). */
    public static Error of(Object value, Object target) {
        if (((Target) target).completed)
            return Utility.makeFortressException(LABEL_EXCEPTION);
        return new LabelExit(value, target);
    }

    /** Where the evaluation target of a label block completes normally. */
    public static void completed(Object target) {
        ((Target) target).completed = true;
    }

    /** Where the evaluation target of a label block completes abruptly by t:
     *  the value of t where t is an exit that leaves target; anything else is
     *  thrown on.  Either way the evaluation has completed. */
    public static Object leave(Throwable t, Object target) {
        ((Target) target).completed = true;
        if (t instanceof LabelExit && ((LabelExit) t).target == target)
            return ((LabelExit) t).value;
        throw LabelExit.<RuntimeException>throwOn(t);
    }

    /** Throws t as it is, checked or not, as generated code throws. */
    @SuppressWarnings("unchecked")
    private static <T extends Throwable> T throwOn(Throwable t) throws T {
        throw (T) t;
    }
}
