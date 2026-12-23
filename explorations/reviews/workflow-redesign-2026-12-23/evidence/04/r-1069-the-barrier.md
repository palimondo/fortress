<!-- The one test that was written down as "only under load", came back nine batches later, and was no matter of load. -->
- Climb batch 33, rung Q, under a load of 9 to 12: `ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic` timed out at its barrier of four. Recorded as R-1069, a timeout under load, and left.
- 2026-12-20, climb batch 42c, the first gate, at a load of 1.66 to 4.91: red again, with one other test (`explorations/reviews/batch-42c-review.md:168-173`). A ruling, a repair and a second whole gate: 0.62M and 2 h 6 min (`:308`), of which this test was one half of the cause.
- The cause (F-613): the test needs four tasks at once on a pool of four threads, and a thread that joins a stolen task blocks with no thread added. The pool's order decides, not the load: a probe forced it 7 times of 7.
- Fixed 7263291eb, climb batch 42d, rung J.
- By P-125 a test that fails or varies when it runs in parallel is written wrong or shows a defect; so "it fails only under load" settles nothing.
