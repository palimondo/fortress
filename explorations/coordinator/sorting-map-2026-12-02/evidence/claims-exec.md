<!-- The claims of the 4 FACTS entries of the section "Execution model" that the sorting map's refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort's rules of 2026-12-01. -->

# Claims refreshed: the section "Execution model"

Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files' (property, defect, history, plan, choice, detail, tests, pointer), the claim's kind at the base; where it was another on 2026-11-24, both are given. The role is the job the sentence does for its entry, one of the experiment's six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare verdict with its row's number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.

## F-19, "By the specification, the iterations of a `for` loop, the elements of a tuple, and the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-exec.md): F-19 · rewritten in place: "the code generator: forking and the range grain" (owner F-350) · out: detail 13 · defects: R-982, R-987 (6) · check: unsettled.
- Now: F-19 · split: keeps "the specification: implicit parallelism" (owner) · parts: "the code generator: forking and the range grain" (4, 5, 7 with 6, 8-11) to F-350 · defects: R-982, R-987 (6) · check: unsettled, to investigate · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the specification: implicit parallelism · By the specification, `for` iterations, tuple elements and call or operator arguments may run in parallel, and a program must assume they do. → stays
  - c2 · property · condition of c1 · the specification: implicit parallelism · A `for` loop is sequential only if every generator is `seq` or `sequential`. → stays
  - c3 · property · condition of c1 · the specification: implicit parallelism · An implementation may also run them one after another, so a program cannot count on parallel runs. → stays
  - c4 · property · claim · the code generator: forking and the range grain · Walk starts a task for tuple elements and arguments only where `TupleTask.worthSpawning` judges it worth it. → moves to F-350
  - c5 · property · claim · the code generator: forking and the range grain · Compiled, arguments of function and dotted calls fork where `ParallelismAnalyzer` marked the argument tuple (joins: F-350). → moves to F-350
  - c6 · defect · condition of c5 · the code generator: forking and the range grain · The analyzer counts no call in the prelude's files (R-982) or of a function declared later in the file (R-987). → moves to F-350; description to R-982, R-987
  - c7 · property · claim · the code generator: forking and the range grain · A `for` over a range without `seq` runs by splitting the range into `also do` blocks. → moves to F-350
  - c8 · property · condition of c7 · the code generator: forking and the range grain · Under walk every such block is a task. → moves to F-350
  - c9 · property · condition of c7 · the code generator: forking and the range grain · Walk's library splits a `ZZ32` range into chunks of at most 16, and a strided range down to single elements. → moves to F-350
  - c10 · property · condition of c7 · the code generator: forking and the range grain · Compiled, the first block runs in place, others fork where `BaseTask.forkIfProfitable` judges; the prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK`, 1 by default. → moves to F-350
  - c11 · pointer · mechanism of c7 · the code generator: forking and the range grain · `FORTRESS_THREADS` sizes the pool. → moves to F-350
  - c12 · property · requirement of c1 · the specification: implicit parallelism · By grep, no program under `explorations/` writes `spawn` or `also do`; the revival's tests write both. → stays
  - c13 · detail · evidence of c1 · the specification: implicit parallelism · Sources: four `.tex` passages. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-exec.md`, F-19; a claim new at the base names its overlaps in its sentence.
- Checks: unsettled, to investigate
- Shape: several subjects. Title: the specification's implicit parallelism (c1); the body's c4 to c11 state how each path forks, which is F-350's subject, not a condition of the specification's rule.
- Verdict on the seven: split. The specification's rule (c1 to c3, its sources c13 and what it means for the programs, c12) stays as the owner of a new subject, "the specification: implicit parallelism"; how each path forks and splits a range (c4 to c11) is a claim of its own on "the code generator: forking and the range grain" and moves to its owner F-350, with its R-982 and R-987

## F-301, "On the compiled path a native helper is called through a generated wrapper over the box ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-exec.md): F-301 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the compiled runtime: boxing and the cost of loops" (3, 6, 7) to F-11 · out: history 4; detail 8 · check: cites a thing that is gone.
- Now: F-301 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the compiled runtime: boxing and the cost of loops" (6 with 7) to F-11, copying 8 · cut: history 4 · check: cites a thing that is gone · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · On the compiled path a native helper is called through a generated wrapper that unboxes with `getValue`, calls, and boxes with `make`. → stays
  - c2 · property · condition of c1 · the code generator: builtinPrimitive bodies and native wrappers · A `builtinPrimitive` binding and an `import java` alias call compile to the same bytes, an `invokestatic` of `native.pkg.Class.method` in `nativewrapper_cache/`. → stays
  - c3 · property · mechanism of c1 · the code generator: builtinPrimitive bodies and native wrappers · `make` now calls the value object's `make` through a method handle (F-388). → stays
  - c4 · history · history · the code generator: builtinPrimitive bodies and native wrappers · When the prelude's numbers were traits, `+` reached the wrapper through dispatcher, interface call, springboard and trait body. → cut
  - c5 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · Once hot, C2 inlines all these frames, and the call costs nothing of its own. → stays
  - c6 · property · claim · the compiled runtime: boxing and the cost of loops · Escape analysis removes every temporary box; one box stays per assignment to a mutable variable per iteration, 16 bytes for `ZZ32`, 24 for `RR64`. → moves to F-11
  - c7 · property · condition of c6 · the compiled runtime: boxing and the cost of loops · The library's form and the prelude's allocate the same. → moves to F-11
  - c8 · detail · evidence of c5, c6 · the code generator: builtinPrimitive bodies and native wrappers · Observed once, while numbers were traits, not since, on one small program at load 20 to 25; no test. → stays; copied to F-11
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-exec.md`, F-301; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; settled at the base: the wrapper is cited at `FortressMethodAdapter.generateNewBody`.
- Shape: several subjects. Title: the wrapper call and its inlining (c1, c5); the body serves it, with the allocation of boxes (c6, c7) F-11's.

## F-356, "In the fork/join shape that the library and the compiled runtime give parallel work, a ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-exec.md): F-356 · rewritten in place: "the code generator: forking and the range grain" (owner F-350) · out: detail 2, 5, 7.
- Now: F-356 · stays as it is: "the code generator: forking and the range grain" (owner F-350) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the code generator: forking and the range grain · In the library's fork/join shape, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains. → stays
  - c2 · detail · claim · the code generator: forking and the range grain · With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. → stays
  - c3 · property · condition of c1 · the code generator: forking and the range grain · The range stops its split at 16 (P-175), and the matrix product splits to single elements. → stays
  - c4 · property · requirement of c1 · the code generator: forking and the range grain · The model's times are a floor for compiled Fortress with this structure. → stays
  - c5 · detail · condition of c6 · the code generator: forking and the range grain · Per-thread counts: 19 to 32 times on one thread, 55 on two, 80 on four; gains only at large products and dot products. → stays
  - c6 · property · requirement of c1 · the code generator: forking and the range grain · So at microGPT's sizes the library's parallel shape costs time at any thread count, and the product's missing grain is the largest part. → stays
  - c7 · detail · evidence of c1, c2 · the code generator: forking and the range grain · Measured once; commands `run.sh steps`, `kernels`, `scale`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-exec.md`, F-356; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the Java model's fork/join cost at microGPT's sizes, at both grains (c1, c2); the body serves it.

## F-418, "Under walk a spawned thread that completes abruptly defers its exception"

- Base: new since 2026-11-24.
- Now: F-418 · stays as it is: "walk: spawned threads and their exceptions" (owner) · defects: R-82 (3) · check: see its claims file · new since 2026-11-24.
- Claims:
  - c1 · property · claim · walk: spawned threads and their exceptions · Under walk a spawned thread that completes abruptly defers its exception: its `ready` answers `true`, its `wait` returns and its `val` throws, as the specification gives. → stays
  - c2 · detail · mechanism of c1 · walk: spawned threads and their exceptions · `SpawnTask.compute` keeps the body's exception and marks the result ready, and `result()` throws it. → stays
  - c3 · defect · condition of c1 · walk: spawned threads and their exceptions · On the compiled path `spawn` does not compile, and `Thread`'s four methods raise `FailCalled` until it does (F-335, R-82). → stays; description to R-82
  - c4 · tests · evidence of c1 · walk: spawned threads and their exceptions · Test `tests/SpawnAbruptCompletionWalk.fss`, which ends at one thread and at four. → stays
  - c5 · pointer · evidence of c1 · walk: spawned threads and their exceptions · Detail in `rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why". → stays
- Overlap:
  - c1: none found (searched `SpawnTask`, "abruptly", "defers"); F-19 states the specification's parallelism, F-335 the compiled `Thread` (c3). c3: F-335 ("`Thread`'s four raise `FailCalled` ... until `spawn` compiles (R-82)").
- Checks: R-82's claim (a thread handle with no methods) disagrees with its own notes and with c3 (`FailCalled`), as found on 2026-11-30; c3 is sound by F-335.
- Shape: one subject. Title: walk's deferral of a spawned thread's exception (c1); the body serves it.
