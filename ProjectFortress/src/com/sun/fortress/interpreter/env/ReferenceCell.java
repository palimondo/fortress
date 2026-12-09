/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.env;

import static com.sun.fortress.exceptions.InterpreterBug.bug;
import com.sun.fortress.exceptions.transactions.AbortedException;
import com.sun.fortress.exceptions.transactions.OrphanedException;
import com.sun.fortress.interpreter.evaluator.tasks.FortressTaskRunner;
import com.sun.fortress.interpreter.evaluator.transactions.Transaction;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.interpreter.evaluator.values.FValue;

import java.util.concurrent.atomic.AtomicInteger;

/**
 * What the interpreter stores mutable things (fields, variables)
 * in.  It will eventually acquire transactional semantics.
 */

public class ReferenceCell extends IndirectionCell {
    private FType theType;
    ValueNode node;

    // for debugging
    static final AtomicInteger counter = new AtomicInteger(0);
    final int id;

    public ReferenceCell() {
        super();
        node = ValueNode.nullValueNode;
        id = counter.getAndIncrement();
    }

    public ReferenceCell(FType t) {
        super();
        theType = t;
        node = ValueNode.nullValueNode;
        id = counter.getAndIncrement();
    }

    public ReferenceCell(FType t, FValue v) {
        super();
        theType = t;
        node = new ValueNode(v, FortressTaskRunner.getTransaction(), null, ValueNode.nullValueNode);
        id = counter.getAndIncrement();
    }

    public FType getType() {
        return theType;
    }

    public String toString() {
        return "ReferenceCell" + id;
    }

    private boolean transactionIsCommitted(Transaction w) {
        if (w == null) return true;
        else if (w.isCommitted()) return true;
        return false;
    }

    private boolean transactionIsAbortedOrOrphaned(Transaction w) {
        if (w == null) return false;
        else if (w.isAborted()) return true;
        else if (w.isOrphaned()) return true;
        else return false;
    }

    private boolean transactionIsNotActive(Transaction w) {
        if (w == null) return false;
        else if (w.isAborted()) return true;
        else if (w.isOrphaned()) return true;
        else if (w.isCommitted()) return true;
        else return false;
    }


    synchronized void cleanup() {
        Transaction w = node.getWriter();
        if (Transaction.debug) FortressTaskRunner.debugPrintln("Cleanup:" + this + " start with node = " + node);
        while (w != null && transactionIsNotActive(w)) {
            if (transactionIsAbortedOrOrphaned(w)) {
                node = node.getOld();
            } else {
                assert (transactionIsCommitted(w));
                Transaction p = w.getParent();
                ValueNode old = node.getOld();
                if (p == null && old == null) {
                    // Committed to top level, with no previous value.
                    node = new ValueNode(node.getValue(), null, null, null);
                } else if (p == null) {
                    // Committed to top level.  Any readers of the committed transaction
                    // must be preserved.
                    node = new ValueNode(node.getValue(), null, old.getReaders(), null);
                } else if (old != null) {
                    // Committed to a parent transaction, must preserve readers and
                    // old transaction.
                    node = new ValueNode(node.getValue(), p, old.getReaders(), old);
                } else {
                    node = new ValueNode(node.getValue(), p, null, null);
                }
            }
            if (node != null) {
                w = node.getWriter();
            } else {
                node = ValueNode.nullValueNode;
                if (Transaction.debug) FortressTaskRunner.debugPrintln("Cleanup:" + this + " end with " + node);
                return;
            }
        }
        if (Transaction.debug) FortressTaskRunner.debugPrintln("Cleanup:" + this + " end with " + node);
    }

    public synchronized void assignValue(FValue f2) {
        Transaction me = FortressTaskRunner.getTransaction();
        cleanup();
        if (Transaction.debug) FortressTaskRunner.debugPrintln(
                this + " assignValue start = " + node + " value = " + f2);

        if (node == ValueNode.nullValueNode) {
            node = new ValueNode(f2, me, null, null);
        }

        // writer is either active, or null
        if (me == null) { // top level assignment
            if (node == ValueNode.nullValueNode) node = new ValueNode(f2, me, null, null);
            else {
                ValueNode temp = node;
                node = new ValueNode(f2, null, null, null);
                temp.abortAllReadersAndWriters();
            }
        } else if (!me.isActive()) {
            throw new AbortedException(me, "Somebody killed me ");
        } else {
            node.resolveReadWriteConflicts();
            cleanup();
            if (!me.isActive()) throw new AbortedException(me, "Somebody killed me ");

            Transaction w = node.getWriter();
            //ValueNode old = node.getOld();

            if (w == null || w.isAncestorOf(me)) {
                node = new ValueNode(f2, me, node.getReaders(), node);
                if (Transaction.debug) me.addWrite(this, f2);

            } else if (w.isActive()) {
                // Cleanup got us to a parent node with an active writer
                assignValue(f2);
            }
        }
        if (Transaction.debug) FortressTaskRunner.debugPrintln(this + " assignValue finish = " + node);
    }

    public synchronized FValue getValue() {
        Transaction me = FortressTaskRunner.getTransaction();
        // Top Level transaction
        if (me == null) {
            while (node.getWriter() != null) {
                node.abortWriter();
                cleanup();
            }
            return node.getValue();
        }

        if (!me.isActive()) throw new AbortedException(me, "Somebody killed me");

        cleanup();

        Transaction w = node.getWriter();
        if (w == me) {
            return node.getValue();
        } else if (w == null || w.isAncestorOf(me)) {
            node.addReader();
            me.recordRead(this);
            if (Transaction.debug) me.addRead(this, node.getValue());
            return node.getValue();
        } else if (w.isActive()) {
            node.resolveWriteConflict();
        }
        return getValue();
    }

    /**
     * Makes parent a reader of this cell's value in place of child, a nested transaction that read
     * it and ends.  Returns false where child no longer holds the read: a writer has aborted it, or
     * sealed the value's readers.
     */
    public synchronized boolean addReaderFor(Transaction parent, Transaction child) {
        cleanup();
        if (!child.isActive()) return false;
        if (node == ValueNode.nullValueNode) return true;
        return node.getReaders().add(parent);
    }

    public FValue getValueNull() {
        FValue res = getValue();
        if (res == null) {
            FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
            Transaction t = runner.getTransaction();
            if (t.isAborted()) throw new AbortedException(t, "UhOh Someone aborted me");
            else if (t.isOrphaned()) throw new OrphanedException(t, "UhOh I'm an orphan");
            else throw new RuntimeException(
                        runner.getName() + " getValueNull is about to return a null value ReferenceCell = " + this +
                        " node = " + node + " task = " + runner.getTask());
        }
        return res;
    }


    public void storeValue(FValue f2) {
        if (node.getValue() != null) bug("Internal error, second store of indirection cell");
        assignValue(f2);
    }

    public void storeType(FType f2) {
        if (theType != null) bug("Internal error, second store of type");
        theType = f2;
    }

    public boolean isInitialized() {
        return getValue() != null;
    }

    /**
     * The cell of a mutable local that one thread alone reaches (UncapturedLocals).  An access at
     * the transaction in which the local was declared, outside every atomic block of its scope or
     * inside a block that encloses its declaration, takes no transaction bookkeeping: it reads or
     * replaces the value in place.  An access inside a block that does not enclose the declaration
     * keeps it, so that the local reverts when that block aborts or throws
     * (Specification/basic/expressions/atomic.tex, section "Atomic Expressions").
     */
    public static final class Local extends ReferenceCell {
        private final Transaction declaredIn;

        public Local(FType t) {
            super(t);
            declaredIn = FortressTaskRunner.getTransaction();
        }

        public Local(FType t, FValue v) {
            super(t, v);
            declaredIn = FortressTaskRunner.getTransaction();
        }

        /** The node to read or replace in place, once the blocks nested inside the declaration have ended; null if one has not. */
        private ValueNode settled() {
            Transaction w = node.getWriter();
            if (w != null && w != declaredIn) {
                cleanup();
                w = node.getWriter();
                if (w != null && w != declaredIn) return null;
            }
            return node;
        }

        @Override
        public synchronized FValue getValue() {
            if (FortressTaskRunner.getTransaction() != declaredIn) return super.getValue();
            ValueNode n = settled();
            return n == null ? super.getValue() : n.getValue();
        }

        @Override
        public synchronized void assignValue(FValue f2) {
            if (FortressTaskRunner.getTransaction() != declaredIn) {
                super.assignValue(f2);
                return;
            }
            ValueNode n = settled();
            if (n == null) super.assignValue(f2);
            else if (n == ValueNode.nullValueNode) node = new ValueNode(f2, declaredIn, null, null);
            else n.value = f2;
        }
    }

}
