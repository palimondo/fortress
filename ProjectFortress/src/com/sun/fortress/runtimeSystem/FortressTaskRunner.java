/********************************************************************************
 Copyright 2008,2013, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ********************************************************************************/

package com.sun.fortress.runtimeSystem;

import java.util.concurrent.ForkJoinWorkerThread;
import java.util.concurrent.Callable;

public class FortressTaskRunner extends ForkJoinWorkerThread {

    public volatile BaseTask task;
    private int retries;
    private long elapsedTime = 0;
    private static long startTime = System.currentTimeMillis();

    public int retries() {
        return retries;
    }

    public long elapsedTime() {
        return elapsedTime;
    }

    public static void incRetries() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        runner.retries += 1;
    }

    public static void resetRetries() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        runner.retries = 0;
    }

    public static void incElapsedTime(long elapsedTime) {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        runner.elapsedTime += elapsedTime;
    }

    public static void resetElapsedTime() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        runner.elapsedTime = 0;
    }

    public static void recordEndTransaction() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();        
        // When retries are reset, add the number of retries to a
        // tally in the group as well
        FortressTaskRunnerGroup ftrg = (FortressTaskRunnerGroup) runner.getPool();
        ftrg.addRetries(runner.retries());
        ftrg.addElapsedTime(runner.elapsedTime());
        resetRetries();
        resetElapsedTime();
    }

    public static int getRetries() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        return runner.retries;
    }

    public BaseTask task() {
        return task;
    }

    /* The stand-ins of the arms that run in line on this thread, one for each depth
       (BaseTask.enterArmInLine), and the depth now. */
    private BaseTask.ArmInLine[] armsInLine = new BaseTask.ArmInLine[16];
    private int armsInLineDepth = 0;

    BaseTask.ArmInLine pushArmInLine() {
        if (armsInLineDepth == armsInLine.length)
            armsInLine = java.util.Arrays.copyOf(armsInLine, 2 * armsInLine.length);
        BaseTask.ArmInLine arm = armsInLine[armsInLineDepth];
        if (arm == null) {
            arm = new BaseTask.ArmInLine();
            armsInLine[armsInLineDepth] = arm;
        }
        armsInLineDepth++;
        return arm;
    }

    void popArmInLine() {
        armsInLineDepth--;
    }

    public static BaseTask getTask() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        return runner.task;
    }

    public static Transaction transaction() {
        return getTask().transaction();
    }

    public static boolean inATransaction() {
        return transaction() != null;
    }

    public void setTask(BaseTask t) {
        task = t;
    }

    public static void setCurrentTask(BaseTask task) {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        runner.setTask(task);
    }


    public FortressTaskRunner(FortressTaskRunnerGroup group) {
        super(group);
        retries = 0;
    }

    /**
     * Tests whether the current transaction can still commit.  Does not
     * actually end the transaction (either <code>commitTransaction</code> or
     * <code>abortTransaction</code> must still be called).  The contention
     * manager of the invoking thread is notified if the onValidate fails
     * because a <code>TMObject</code> opened for reading was invalidated.
     *
     * @return whether the current transaction may commit successfully.
     */

    public static void debugPrintln(String msg) {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        long t = System.currentTimeMillis() - startTime;
        System.out.println(runner.getName() + ":" + runner.getTask() + ":" + t + "ms " + msg);
    }

    /**
     * get thread ID for debugging
     *
     * @return unique id
     */
    public static int getID() {
        FortressTaskRunner runner = (FortressTaskRunner) Thread.currentThread();
        return runner.hashCode();
    }
}
