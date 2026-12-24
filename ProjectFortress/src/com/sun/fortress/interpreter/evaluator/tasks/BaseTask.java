/********************************************************************************
 Copyright 2008,2009, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ********************************************************************************/

package com.sun.fortress.interpreter.evaluator.tasks;

import com.sun.fortress.exceptions.transactions.AbortedException;
import com.sun.fortress.exceptions.transactions.PanicException;
import com.sun.fortress.interpreter.evaluator.transactions.Transaction;
import com.sun.fortress.useful.MagicNumbers;
import java.util.concurrent.RecursiveAction;

import java.util.concurrent.atomic.AtomicInteger;

public abstract class BaseTask extends RecursiveAction {
    Throwable err = null;
    Transaction transaction = null;
    final private int depth;
    final private BaseTask parent;
    private Pedigree pedigree;

    /**
     * A task's place in the tree of tasks, its pedigree, kept as the compiled
     * run time's BaseTask keeps it (runtimeSystem/BaseTask.java): its depth,
     * the magic number of its depth, the gamma that it last gave a child, and
     * the dot product that it last gave a random draw.  A child's gamma is its
     * parent's after one more magic number, so the k-th child of a place has
     * the same pedigree whatever the schedule; nativeHelpers.DeterministicRandom
     * mixes a draw from the dot product.
     */
    public static final class Pedigree {
        private final int depth;
        private final long nextMagicNumber;
        private long gamma;
        private long dotProduct;

        private Pedigree(int depth, long gamma) {
            this.depth = depth;
            this.nextMagicNumber = MagicNumbers.trulyRandomLongNumbers(depth + 1);
            this.gamma = gamma;
            this.dotProduct = gamma;
        }

        private Pedigree(Pedigree other) {
            this.depth = other.depth;
            this.nextMagicNumber = other.nextMagicNumber;
            this.gamma = other.gamma;
            this.dotProduct = other.dotProduct;
        }

        static Pedigree primordial() {
            return new Pedigree(0, MagicNumbers.trulyRandomLongNumbers(0));
        }

        /* The pedigree of the next child of this place. */
        Pedigree child() {
            gamma += nextMagicNumber;
            return new Pedigree(depth + 1, gamma);
        }

        long makeNewRandom() {
            dotProduct += nextMagicNumber;
            return dotProduct;
        }
    }

    // Debugging
    private static Boolean debug = false;
    private static AtomicInteger counter = new AtomicInteger();
    private int count;
    String name;

    public BaseTask(BaseTask p) {
        parent = p;
        transaction = p.transaction();
        depth = p.depth() + 1;
        pedigree = p.pedigree.child();
        if (debug) {
            count = counter.getAndIncrement();
            name = p.name() + "." + count;
        } else {
            name = "BaseTask";
            count = 0;
        }
    }

    public int depth() {
        return depth;
    }

    public int count() {
        return count;
    }

    public String name() {
        return name;
    }

    // For primordial evaluator task, and a spawned task, which has no parent
    // task: a task made by a task runner's current task, as a spawn is, takes
    // the next child's place of that task in the tree of tasks, and any other
    // the root's.
    public BaseTask() {
        parent = null;
        transaction = null;
        depth = 0;
        count = 0;
        name = "0";
        Thread thread = Thread.currentThread();
        BaseTask maker = thread instanceof FortressTaskRunner ? ((FortressTaskRunner) thread).task() : null;
        pedigree = maker == null ? Pedigree.primordial() : maker.pedigree.child();
    }

    /** Records that this task asks for a new random number, and returns its
        pedigree's dot product with the magic numbers. */
    public long makeNewRandom() {
        return pedigree.makeNewRandom();
    }

    /**
     * Puts this task, while it evaluates one element of a group that walk
     * runs in sequence, in the place that the element's own task would take:
     * the next child's.  Returns the pedigree that leaveChildPlace restores.
     */
    public Pedigree enterChildPlace() {
        Pedigree saved = pedigree;
        pedigree = saved.child();
        return saved;
    }

    public void leaveChildPlace(Pedigree saved) {
        pedigree = saved;
    }

    /**
     * Keeps the place that this task has now, and lets it go on from a copy, for
     * the evaluation of an atomic block.  Where that evaluation is abandoned,
     * returnToPlace puts back what this returns, so that the evaluation that
     * starts again draws, and numbers the tasks that it makes, as an evaluation
     * that runs once does, and so does the code after it.  Every effect of an
     * abandoned evaluation is discarded (Specification/basic/expressions/atomic.tex,
     * section "Atomic Expressions").
     */
    public Pedigree keepPlace() {
        Pedigree kept = pedigree;
        pedigree = new Pedigree(kept);
        return kept;
    }

    public void returnToPlace(Pedigree kept) {
        pedigree = kept;
    }

    public BaseTask parent() {
        return parent;
    }

    public int transactionNesting() {
        if (transaction == null) return 0;
        else return transaction.getNestingDepth();
    }

    public Transaction transaction() {
        return transaction;
    }

    public Boolean inATransaction() {
        return (transaction != null);
    }

    /**
     * Can this transaction still commit?
     * This method may be called at any time, not just at transaction end,
     * so we do not clear the onValidateOnce table.
     *
     * @return true iff transaction might still commit
     */
    public boolean validate() {
        try {
            if (transaction == null) throw new PanicException(
                    Thread.currentThread().getName() + "Attempting to validate null transaction");
            return transaction.validate();
        }
        catch (AbortedException ex) {
            return false;
        }
    }

    /**
     * Starts a new transaction.
     */
    public void beginTransaction() {
        if (transaction == null) {
            transaction = new Transaction();
        } else if (!transaction.isActive()) throw new AbortedException(transaction,
                                                                       "Parent death detected in beginTransaction");
        else {
            Transaction parent = transaction;
            Transaction child = new Transaction(transaction);
            transaction = child;

            if (!parent.isActive()) {
                child.abort();
                transaction = parent;
                throw new AbortedException(parent, "Parent death detected in beginTransaction");
            }
        }
    }

    /**
     * Attempts to commit the current transaction of the invoking
     * <code>Thread</code>.
     *
     * @return whether commit succeeded.
     */
    public boolean commitTransaction() {
        if (validate() && transaction.commit()) {
            return true;
        }
        abortTransaction();
        return false;
    }

    /**
     * Aborts the current transaction of the invoking <code>Thread</code>.
     * Does not end transaction, but ensures it will never commit.
     */
    public void abortTransaction() {
        if (transaction != null && transaction.isActive()) {
            transaction.abort();
        }
    }

    public void giveUpTransaction() {
        if (transaction == null) {
            throw new PanicException(Thread.currentThread().getName() + "Giving up null transaction");
        }
        Transaction ended = transaction;
        transaction = ended.getParent();
        if (!ended.isCommitted()) leaveTransaction(ended);
    }

    /**
     * Ends a transaction that did not commit: an exception left its block, or it was aborted.  Its
     * writes are discarded (Specification/basic/expressions/atomic.tex, section "Atomic
     * Expressions").  An exception was thrown on what the transaction read, so a nested
     * transaction's parent answers for those reads at its own commit; where they no longer hold,
     * because a writer aborted the transaction, the nested block starts again in place of the
     * exception.
     */
    private static void leaveTransaction(Transaction ended) {
        if (ended.getParent() == null) {
            ended.abort();
            return;
        }
        boolean held = ended.isActive() && ended.answerForReadsAtParent();
        ended.abort();
        if (!held) throw new AbortedException(ended, "the reads of a nested block that did not commit no longer hold");
    }

    public void recordException(Throwable t) {
        err = t;
    }

    public boolean causedException() {
        return err != null;
    }

    public Throwable taskException() {
        return err;
    }

    public abstract void print();

    public static void printTaskTrace() {
        BaseTask task = FortressTaskRunner.getTask();
        while (task != null) {
            task.print();
            task = task.parent();
        }
    }

    public String toString() {
        return "[BaseTask" + name() + ":" + transaction + "]";
    }

}
