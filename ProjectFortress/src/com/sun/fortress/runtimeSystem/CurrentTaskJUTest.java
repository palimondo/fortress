package com.sun.fortress.runtimeSystem;

import java.util.concurrent.RecursiveAction;

import com.sun.fortress.useful.TestCaseWrapper;

/** While a compiled task's body runs, the task is the current task of the worker that runs it, and however the body ends, the worker's current task is then the one from before: a task that another waits for leaves the waiter's current task as it was. */
public class CurrentTaskJUTest extends TestCaseWrapper {

    private static class Thrown extends RuntimeException {
        public Thrown() {}
        public Thrown(Throwable cause) { super(cause); }    // the copy that a join on another thread makes
    }

    /** A task that notes the current task that its body sees, and then ends or throws. */
    private static class Noting extends BaseTask {
        private final boolean throwing;
        BaseTask seen;

        Noting(BaseTask parent, boolean throwing) {
            super(parent);
            this.throwing = throwing;
        }

        protected void body() {
            seen = BaseTask.getCurrentTask();
            if (throwing) throw new Thrown();
        }
    }

    /** How a task waits for another, or runs it. */
    private interface Waiting {
        void on(BaseTask t);
    }

    /** On a pool of one thread, so that the waiter runs the task that it waits for. */
    private static void leavesTheCurrentTask(final String how, final Waiting waiting, final boolean passesOn) {
        final FortressTaskRunnerGroup pool = new FortressTaskRunnerGroup(1);
        try {
            pool.invoke(new BaseTask() { protected void body() {
                for (int i = 0; i < 2; i++) {
                    boolean throwing = i == 1;
                    String what = how + (throwing ? " of a task that throws" : "");
                    Noting t = new Noting(this, throwing);
                    boolean thrown = false;
                    try {
                        waiting.on(t);
                    } catch (Thrown e) {
                        thrown = true;
                    }
                    assertEquals(what + ": what the task threw is thrown on", throwing && passesOn, thrown);
                    assertSame(what + ": the task's own current task", t, t.seen);
                    assertSame(what + ": the waiter's current task", this, BaseTask.getCurrentTask());
                }
            }});
        } finally {
            pool.shutdown();
        }
    }

    public void testATaskThatWasNotForkedRunsAtItsJoin() {
        leavesTheCurrentTask("joinOrRun", new Waiting() { public void on(BaseTask t) {
            t.joinOrRun();
        }}, true);
    }

    public void testATaskThatWasForkedRunsAtItsJoin() {
        leavesTheCurrentTask("fork and join", new Waiting() { public void on(BaseTask t) {
            t.fork();
            t.join();
        }}, true);
    }

    public void testATaskThatMayBeForked() {
        leavesTheCurrentTask("forkIfProfitable and joinOrRun", new Waiting() { public void on(BaseTask t) {
            t.forkIfProfitable();
            t.joinOrRun();
        }}, true);
    }

    public void testTheWaitOfAGroupThatEndsAbruptly() {
        leavesTheCurrentTask("fork and quietlyJoin", new Waiting() { public void on(BaseTask t) {
            t.fork();
            t.quietlyJoin();
        }}, false);
    }

    public void testTasksInsideTasks() {
        leavesTheCurrentTask("a task that runs a task", new Waiting() { public void on(final BaseTask t) {
            final BaseTask middle = new BaseTask(BaseTask.getCurrentTask()) { protected void body() {
                try {
                    t.joinOrRun();
                } finally {
                    assertSame("the middle task is current again", this, BaseTask.getCurrentTask());
                }
            }};
            middle.joinOrRun();
        }}, true);
    }

    public void testAWorkerHasNoCurrentTaskAfterARootTask() {
        FortressTaskRunnerGroup pool = new FortressTaskRunnerGroup(1);
        try {
            pool.invoke(new BaseTask() { protected void body() {
                assertSame("a root task is current", this, BaseTask.getCurrentTask());
            }});
            pool.invoke(new RecursiveAction() { protected void compute() {
                assertNull("the worker's current task after a root task", BaseTask.getCurrentTask());
            }});
        } finally {
            pool.shutdown();
        }
    }

    public void testATaskRunByAThreadOfNoPool() {
        final boolean[] ran = { false };
        new BaseTask() { protected void body() { ran[0] = true; } }.compute();
        assertTrue("the body ran", ran[0]);
    }
}
