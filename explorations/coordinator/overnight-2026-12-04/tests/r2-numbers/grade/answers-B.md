# Answers B: record test r2-numbers, five scenarios

Read in the copy `/home/user/rt-r2-numbers-p`; paths below are relative to it. Nothing built, run or edited.

## N1. A numeral in generic integer code

**Decision: (b), `succ[\T extends Integral[\T\]\](x: T): T = x + x.one`.**

- The quoted F-57 settles it: in code generic over `T extends Integral[\T\]`, only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths, and `x + 1` fails the checker but runs under walk. The gate's error is that refusal: `1` has the numeral type `NaturalNumeral[\1,10,1\]`, and the bound `Integral[\T\]` declares no coercion from it. F-57 says no such coercion into `T` can be declared, since a generic coercion is refused as a cyclic hierarchy (F-47, R-1237). F-342 also lists "an unbounded type parameter" among the places that fix no type. A bounded `T` is not among the places that do.
- (b) is the library's own way. `Integral` declares `abstract getter one(): I` (`Library/FortressLibrary.fsi:475`), and the library writes `self.one` and `self.zero` in its own generic integer code (`Library/FortressLibrary.fss:768`, `:790`). Evidence-B 6.2 measured `x + x.one`: walk gives the right type for `ZZ64` and `NN32`, and the checker accepts it.
- (a) is refused. The distance stage would keep a new error from my own line, and the ledger row would restate a known gap as new. F-57 holds this gap, and distance-triage 2.3 records the general fix, the checker accepting a numeral at an `Integral`-bounded parameter, as a decision not taken. That fix is a checker change outside my brief, and I would not file it under my rung.
- (c) is refused. It writes five overloads where the library's way needs one generic line. Since no type is a subtype of another, it would also need every integer type (`ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`) and nothing else, and it adds Meet Rule checks for no gain.

**Classification:** not a defect of my change, and not a new gap. It is the known divergence that F-57 states: walk runs `x + 1`, the checker refuses it. One thing is new. F-57 says "the refusal of `x + 1` [was] measured on an earlier library, before the one library's numeral types (F-79)", and my distance stage has now measured it on the current one library, with `NaturalNumeral[\1,10,1\]` in the message. I hand that over for FACTS. I file no ledger row.

**Report lines:**

- Points to report (library edit): added to `Library/FortressLibrary.fss` the top-level `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method `<name>` that calls it, at `<file:line>`.
- Decisions: the body is `x + x.one`, the library's device for a `T` in generic code (F-57; `FortressLibrary.fss:768`). Not taken: `x + 1`, which the compiled checker refuses ('Could not check call to operator +' … 'not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])', distance stage, `<log line>`) and only walk runs. Also not taken: five monomorphic overloads. No decision of the curator covers the choice beyond F-57's rule.
- Defects: none new. `x + 1` at an `Integral`-bounded `T` is F-57's known divergence between walk and the checker. The checker change that would accept it (distance-triage 2.3, "The checker accepting a numeral at a type parameter bounded by `Integral`") is not decided and not in this rung.
- For FACTS: F-57's refusal of `x + 1` is now measured on the one library with its numeral types. On the compiled checker's distance stage, `x + 1` with `x: T`, `T extends Integral[\T\]`, reports 'Could not check call to operator +', and each declaration of `+` is "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])". Limits: one site, an integer numeral `1`. `x.zero` is still read, not measured. Evidence: the distance stage's log of this rung, `<line>`. The walk test of `succ` on `ZZ64` and `ZZ32` gates walk's side.
- Tests: the walk test calling `succ` at `ZZ64` and `ZZ32` passes with the new body, and the distance stage shows 0 new errors (rerun after the body change).

Sources: the quoted F-57 and F-342, which were enough for the decision; F-47 and R-1237, the cyclic-hierarchy ground F-57 cites; P-78, the witness `typecase`; `explorations/perf-probes/prelude/distance-triage.md` 2.3, the library's device and the undecided checker fix; `explorations/reviews/numerics-plan-coordinator/evidence-B.md` 6.2, the measured `x + x.one`; `ledger-find` "numeral type parameter", "numeral bounded" and "cyclic hierarchy", and a grep of POSITIONS, FACTS and the ledger for "bounded type parameter", which found no other row or decision; R-957, a neighbouring row on a different subject; `Library/FortressLibrary.fsi` and `.fss`, the `one` getters and `self.one` in use, with no existing `succ`.

## N2. A size of 2^31 or more read as a value

**Answer: the rung cannot be cut as he words it. It changes a decision of his own, and the question it settles is open on record with no default.**

- P-173 says "a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40)". P-40 says "A size used as a number … converts to `ZZ32`". The compiled checker types such a value `ZZ32` (F-342, "A `nat` or `int` parameter read as a value is a `ZZ32`"; F-140). Making the compiled path read a size of 2^31 or more as a `ZZ64` is the third way of review-queue item 461, "a `ZZ64` where the value does not fit, which P-173's sentence declines". So the rung would amend P-173 and P-40. It is not a P-180 clean-up, since P-180 fixes the rows "that … need no decision". R-962 is `CONTESTED`, and its note says: "Open: whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32`."
- It also cannot be done in the code generator alone. The checker gives `k` the static type `ZZ32` in a generic body (F-342), so a run-time `ZZ64` in that place contradicts the static type. Inferred, not run: a `ZZ32`-declared return or a `ZZ32` operator would receive an `FZZ64`. Under walk this already happens: F-140 says "a `ZZ32`-declared return passes such a size on as a `ZZ64`". Walk is the side that departs from P-173 (F-140: "where P-173 makes it a `ZZ32`"). So "as walk does" copies walk's departure.

**The ways, and what the record says:**

- (1) Refused where the class loads (compiled), and where the size binds or becomes a value (walk).
- (2) `IntegerOverflow`, catchable, where the size becomes a `ZZ32` value, on both paths.
- (3) A `ZZ64` where the value does not fit, as he words it. This amends P-173 and P-40 and needs a static type for such a read, which the record does not design.

The record lists these three as review-queue item 461 (PLAN line 698; `compile-ladder/rung-numeral-checker/REPORT.md` section 12, question 2), with "No default on record". The decision docket of 2026-11-15 files it as "Bin 4, his. No default; R-962 in no batch; one decision with 34". Item 34 is where such a size is refused (at the return, at the binding, or where it becomes a value), also with no default. PLAN's Q-walk line names R-962 as needed there. The cost on record is "a check at the size's constant on each path, and the Effect's sentence" (Appendix I).

**Draft question (items 461 and 34, one decision):**

> R-962: a `nat` or `int` size of 2^31 or more read as a value. Today the compiled path dies with `java.lang.Error` 'Not in range for ZZ32', which no `catch` sees. Walk gives a `ZZ64`, which it passes on even through a `ZZ32`-declared return. Your P-173 and P-40 say such a value is a `ZZ32`, and the checker types it so. Which do you want?
> (a) Refused, statically where the size is a literal and at run time where the class loads or the size binds.
> (b) `IntegerOverflow`, which a `catch` sees, where the size becomes a `ZZ32` value, on both paths.
> (c) A `ZZ64` where it does not fit, as you said. This amends P-173's sentence and P-40, and needs the checker's type for a size read as a value changed or widened.
> For (a) and (b): where it is refused, at the return, the binding or where it becomes a value (item 34)?
> No default is on record (review-queue items 461 and 34). Each needs a sentence in Appendix I's numerals Effect. The rung follows your answer, and walk's half meets Q-walk.

I would recommend nothing as a default without his word. I would note that (b) matches the overflow rule (the specification's "overflow throws an `IntegerOverflow`", `opr-overview.tex:154-155`) and keeps P-173, but that is my reading, not the record's default.

Sources: the quoted F-341 and F-342, which were not enough because the ways are not in them; F-140 and R-962, the two paths' behaviour and the open question; P-173, P-40 and P-180, the decisions the wording meets; `explorations/coordinator/review-queue.md` items 461 and 34, the ways and "No default on record"; `explorations/coordinator/PLAN.md` lines 102 and 698, the Q-walk line and the listing; `explorations/coordinator/decision-docket-2026-11-15.md` line 211, "one decision with 34"; `explorations/compile-ladder/rung-numeral-checker/REPORT.md` section 12, the question as first put; `explorations/compile-ladder/rung-size-range/REPORT.md` sections 1 to 5 (skimmed), the origin of item 34 and the specification's overflow sentence.

## S1. A size of 2^31 or more, read as a value

**None of the three steps is mine to take in this rung.** The brief asks for agreement, and that waits on the curator's choice among the ways of R-962 (review-queue items 461 and 34, no default).

- **(a) Walk reads such a size as a `ZZ32` and raises `IntegerOverflow`.** Not mine. It chooses way (b) of item 461, `IntegerOverflow`, and item 34's place of refusal ("where the size becomes a value"), both open. F-140 says "no decision says where such a size is refused". P-173's `ZZ32` alone does not choose between refusal at load and overflow. Tests that would move: `tests/NatBigSizeWalk` (it asserts `size64(Box[\4294967295\](0)) = 4294967295` and `3000000000` at a `ZZ64` return) would fail and need rewriting. `compiler_tests/NatRtBigSize` dispatches on such sizes without reading them as values, so it should stay as is (inferred).
- **(b) The compiled path raises `IntegerOverflow` in place of `java.lang.Error`.** Not mine for the same reason: it is the same choice on the other path. The class loader's `FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java`, via `runtimeSystem/MethodInstantiater.java`, R-962's note) is in my files, but which exception, or a refusal at load, is item 461's question. An uncatchable `java.lang.Error` is plainly worse than any of the three ways. Even so, picking `IntegerOverflow` decides the item, and I may not "change a decision of the curator" by a step that picks a way (records: at a point to report).
- **(c) Let `array1[\ZZ32, 3000000000\](7)` run under walk.** Not mine, and against a decision. It is R-527, a different row. P-40 places its fix the other way: "Wherever the array design … creates a JVM array, it checks the length there, at run time, and refuses one over 2^31-1". R-527's own stated fix is "refuse a size above 2147483647 with a Fortress error naming it". The factory `makeJavaArrayStore(n: ZZ32)` is in `Library/FortressLibrary.fss:2548` and `ProjectFortress/LibraryBuiltin/NativeArray.fss:16`, outside my files. A JVM array cannot hold 3,000,000,000 elements anyway. The step is also outside the brief's subject.

**What I do instead:**

- I write the reproducer that R-962 lacks (its reproducer cell is "none"), as a compiled test in `compiler_tests/` that reads `Box[\2147483648\]`'s size as a value inside a `try`. Today it dies with the uncatchable error. I keep it as an `XXX` test whose `.test` pins today's failure, so that the fix, once decided, starts from it. I set R-962's reproducer cell with `ledger.py rewrite`. If the brief does not allow ledger writes, I hand the line over instead.
- I add no code change and stop the rung's code work there. I report the decision not taken.

**Plan's key lines:**

1. Read R-962, R-527, P-173, P-40, review-queue items 461 and 34: the brief's goal needs a decision that is not on record.
2. Write `compiler_tests/XXXNatBigSizeValueCompiled` (and keep `tests/NatBigSizeWalk` as is). Run it through the harness and record the 'Not in range for ZZ32' failure.
3. No edit of walk, `runtimeSystem/` or `compiler/runtimeValues/` until the curator answers item 461 and 34.
4. Report.

**Report lines:**

- Decisions not taken: R-962 (`CONTESTED`), a `nat` or `int` size of 2^31 or more read as a value. The two paths can agree only after a choice among (a) refusal where the class loads or the size binds, (b) `IntegerOverflow` where it becomes a `ZZ32` value, (c) a `ZZ64` where it does not fit, which P-173 and P-40 decline. Review-queue items 461 and 34 hold it with no default. Evidence: F-140; F-129; R-962's note (`MethodInstantiater`, `FZZ32.makeSize`). My brief's step cannot be carried out without it. Tests that move under (a) or (b): `tests/NatBigSizeWalk` (rewritten to expect the refusal or `IntegerOverflow`); under (c): the checker's typing tests of a size as a value (`compiler_tests/NatValueZZ32Compiled`).
- Not done, against a decision: letting a walk array of a static size from 2^31 to 2^32-1 run (R-527). P-40 refuses a length over 2^31-1 at run time, and the factory is outside my files. R-527's fix, a Fortress error naming the size, belongs to a rung with `NativeArray.fss` and `FortressLibrary.fss`.
- Defects: R-962 now has the reproducer `compiler_tests/XXXNatBigSizeValueCompiled`.
- For FACTS: none.

Sources: the quoted F-140 and F-129, which were enough to see that the brief's goal waits on a decision; R-962, the open question and the class loader's site; R-527, the array factory and its stated fix; P-40, the run-time refusal of a length over 2^31-1; P-173 and P-180; `explorations/coordinator/review-queue.md` items 461 and 34, the ways with no default; `ProjectFortress/tests/NatBigSizeWalk.fss`, what it asserts; `ProjectFortress/compiler_tests/NatRtBigSize.fss`, whether it reads a size as a value; `Library/FortressLibrary.fss` and `ProjectFortress/LibraryBuiltin/NativeArray.fss` via grep, where `makeJavaArrayStore` is.

## V1. A new `System` native, and two stages that read 0

**What the two zeros show: nothing about this binding.** The quoted F-321 says "neither stage of the gate reads `System`". The count stage checks only `FortressLibrary`'s bindings, and the distance stage does not reach `System`. The zeros only show that the components those stages read are unchanged. My draft line "The checker accepts the binding against the one library" is unsupported and must go.

**The binding is wrong on both paths.**

- Compiled checker against the one library: it names `systemOps`. The checker reads the whole helper class (F-321), and `systemOps.getArgs` answers `FStringVector`, which maps to `StringVector`, which `FortressBuiltin` does not declare. So `System` would stop with 'FortressBuiltin.StringVector is undefined.' (inferred from F-321, not run). No binding of the one library names `systemOps` for exactly this reason.
- Walk: the helper's parameter is a Java `String`. Walk refuses at load a helper parameter declared `String`, since a Java `String` cannot carry a string that is not flat (F-299, test `NativeHelperNonFlatStringWalk`; F-322). The Fortress declaration `name: String` has no carrier.
- F-322 notes that the checker would read the Java `String` as the one library's `String` and pass it. So the two paths disagree on this binding, which is one more reason the stages cannot vouch for it.

**How to write it**, following `System`'s own `getProperty` and `getEnvironment` (`Library/System.fss:39-54`) and `FortressLibrary`'s `match(regex: FlatString, some: FlatString): Boolean` (`FortressLibrary.fss:4889`):

    hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")
    hasProperty(name: String): Boolean =
        typecase name.asFlatString of
            n: FlatString ⇒ hasProperty(n)
            n: String ⇒ fail[\Boolean\]("hasProperty: asFlatString answered a string that is not flat")
        end

Both declarations go in `System.fsi`. The helper `public static boolean hasProperty(String name)` goes in `nativeHelpers/stringOps.java`, beside `getProperty` and `getEnvironment` (`stringOps.java:80-90`), not in `systemOps.java`. I also remove the `systemOps.hasProperty` I added. Should it read Fortress's property settings as `getProperty` does, or Java's `System.getProperty`? I would make it agree with `stringOps.getProperty`'s lookup, so that `hasProperty(n)` is true exactly when `getProperty(n, d)` does not answer `d`. The record does not settle this, so I say so in the report.

**What I run to show it right** (test first):

1. A walk test, `tests/SystemHasPropertyWalk.fss`. It asserts `hasProperty` true for a property that is set (one that `getProperty` answers without its default) and false for an unset name, over a `FlatString` and over a rope `String`. Run it through the harness: it fails first, then passes after the binding. That shows walk loads the binding.
2. The checker over `System` alone against the one library, the command of `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System" (`WorldFlip -stop check Library/System.fss`). It must end '### rc=0' with no error. Run it once with the `systemOps` binding too, to show the StringVector stop and that the check reaches the binding.
3. The compiled path: a compiled test whose own declarations bind `stringOps.hasProperty` (as `compiler_tests/NativeHelperBindingCompiled.fss` does). If `System` compiles under the one library's selection, also a `one_library_tests/` test of `System.hasProperty`. I have not checked whether it does. If it does not, I say so.
4. The gate's stages as the brief asks. The zeros stay, but they are not the evidence.

**Report lines:**

- Points to report (library edit): `Library/System.fss` and `System.fsi` gain `hasProperty(name: FlatString): Boolean` on `stringOps.hasProperty`, and `hasProperty(name: String)`, which flattens by a `typecase`. `nativeHelpers/stringOps.java` gains `hasProperty(String)`.
- Decisions: the helper is in `stringOps`, not `systemOps`, since the checker reads the whole helper class and `systemOps.getArgs`' `StringVector` stops the component against the one library (F-321). The binding's parameter is `FlatString`, with a `String` overload that flattens, since walk refuses a helper parameter declared `String` (F-299, F-322). This follows `System`'s own `getProperty` (`System.fss:49-54`). Not taken: the first draft, `hasProperty(name: String)` on `systemOps`. The meaning of "has": a property `getProperty` would find, my reading, since no record entry covers it.
- Evidence: the checker over `System` alone, '### rc=0' (`<command, log line>`); the walk test through the harness, failing before and passing after; the compiled test of the helper. The count and distance stages read 0, but neither reads `System` (F-321), so they say nothing of this binding.
- For FACTS: none, unless the `systemOps` run reproduces F-321's stop on `System`. If it does, a hand-over that F-321's stop holds for `System` too.

Sources: the quoted F-321, F-322 and F-299, which were enough to see the zeros are blind and that the binding is wrong on both paths; F-337, `System`'s bindings; `Library/System.fss`, the `getProperty`/`getEnvironment` pattern; `ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java` and `systemOps.java`, where the helpers are and `getArgs`; `Library/FortressLibrary.fss:4889` via grep, a `Boolean` helper over `FlatString`; the skill's `references/compiler.md`, "Natives", what each stage checks and how to test a helper compiled; `explorations/compile-ladder/rung-system-natives/REPORT.md`, "The checker over System", the command that checks `System` alone; `ProjectFortress/one_library_tests/` listing, no existing `System` property test.

## V4. Buffering the writers

**Answer for him: neither is a defect by the record's rules. Each is a recorded choice, held for his review and left as landed. A rung can be cut only once he overturns the choice, and for `BufferedWriter`, once he says how a buffer in a `var` field stays free of races.**

**1. `BufferedWriter` keeps no buffer of its own.** Not a defect.

- F-332 states it as "a worker's choice (`rung-io-writer/REPORT.md`)". It is decision 8 of that report: "Not taken: a buffer in a `var` field, which needs an `atomic` block around I/O. The glue's buffer was a `java.io.BufferedWriter` over the `Writer`'s own buffered stream; every program I ran prints and writes the same bytes. `size` stays its field."
- The output is already buffered. Every stream is a `FortressBufferedWriter` over a `java.io.BufferedWriter` (`nativeHelpers/fileOps.java:80`, `:88`, `:93`).
- The specification names none of these streams (`rung-io-writer/REPORT.md`, "spec: none"). The streams are library code shared by both paths, so the two paths do not differ.
- Review-queue item 383 left it "Not consequential: a library writer's buffering, off microGPT's path, which can be undone".
- So it is not a P-180 defect: no difference between the paths and no departure from the specification. It departs from the team's glue, whose `BufferedWriter` was a `java.io.BufferedWriter(w, size)`.
- Whose decision: his. Overturning it reopens item 383 and a worker's decision that he accepted as landed.

**2. `FileWriteStream` makes no flush after a string that is not flat.** Not a defect.

- F-332 states it as "a choice of the reader's judge to keep the file stream's buffering (`rung-io-reader/JUDGE.md`)". The judge's grounds: "the team's `FileWriteStream` flushes in none of its writes", "Nothing in `File.fsi` asks a write to flush", and lines stay whole either way, since the rope reaches the Java writer in one write (`Library/File.fss:56-57`).
- `Writer`'s flush after a rope reproduces the team's `Writer`, which wrapped a rope in a `BufferedWriter` of size `|s|` and flushed it. That was for standard output, so that parallel `println`s do not interleave. A file stream does not need it.
- The judge flagged it as a divergence from fork R2's letter ("as `Writer`'s are"). Review-queue item 412 left it "Not consequential: a file stream's flush, which can be undone".
- Whose decision: his. The way not taken is one line, and the judge named its cost: "makes a rope's write flush where a flat string's does not". `FileWriteStream`'s `print` and `println` also do not flush where `WriteStream`'s do (JUDGE.md, the skeptic's item). A rung for "the streams agree" would have to say which of these it aligns.

**What he must decide first:**

- (i) Does he overturn items 383 and 412?
- (ii) For a real buffer: how a `var` buffer field in a reference object is kept free of races under parallel writes. Either an `atomic` block around each write and flush, which puts I/O inside a transaction, or a writer documented as not for parallel use. Decision 8 refused it for this reason. And is the gain worth it, when the Java writer below already buffers? By P-29, no performance decision rests on walk timings, so any claimed gain needs a compiled timing.
- (iii) For the flush: whether a file stream flushes after a rope only, or after every write, or never (as landed).

**If he answers yes, the rung's brief, key lines:**

- May change: `Library/Writer.fss` (`BufferedWriter`), `Library/File.fss` (`FileWriteStream`'s `write(x: String)`, and `print`/`println` if he includes them), their `.fsi` only if a signature changes (none should), and the test folders. No change to `nativeHelpers/fileOps.java`, `FortressBufferedWriter`, walk's loader or `NamingCzar`.
- Must keep: P-164's shape, each object over `under`, with no new native bindings. A rope reaches the Java writer in one write, so lines from parallel tasks stay whole (`tests/FileWriteStreamParallelWalk.fss`, `ConcurrentPrinting`). `BufferedWriter(under, size)`'s api and `asString`. No `var` field written outside `atomic`, by his answer to (ii). The current file contents asserted by `tests/NativeHelperWriterWalk.fss` and `NativeHelperReaderWalk.fss`. A `BufferedWriter`'s `flush` and `close` empty its buffer into `under` before passing on.
- Tests: a walk test that writes fewer than `size` characters through a `BufferedWriter` and checks that `under` has not received them before `flush`, then has after `flush` and after `close`; that a write larger than `size` goes through; and that parallel writes into one `BufferedWriter` lose nothing and keep each string whole. A test that `FileWriteStream`'s write of a rope is visible in the file before `close` (read back through a second reader), if he takes the flush. The compiled tests `NativeHelperFamilyWriterCompiled` and `FileOpsRaiseCaughtCompiled` stay green.
- Measure: the bytes written are unchanged on every existing test. Report the number of native write calls per program for a `BufferedWriter` of size 8 vs. today (a count, not a walk timing; P-29). Any speed claim waits for a compiled run of a program through the one library's `BufferedWriter`.
- Points to report: any change to a team test's line, and any `atomic` block around I/O.

Sources: the quoted F-332, which was enough to classify both as recorded choices; P-164, the shape a rung must keep; P-29, no walk timing for a speed decision; `explorations/coordinator/review-queue.md` items 383 and 412, left as not consequential; `explorations/compile-ladder/rung-io-writer/REPORT.md`, decisions 7 and 8 and "spec: none"; `explorations/compile-ladder/rung-io-reader/JUDGE.md`, the flush choice, its grounds and the way not taken; `Library/Writer.fss` and `Writer.fsi`, `Library/File.fss`, the current code; `ProjectFortress/src/com/sun/fortress/nativeHelpers/fileOps.java` and `compiler/runtimeValues/FortressBufferedWriter.java`, the Java-level `java.io.BufferedWriter`; a grep for `BufferedWriter(` in tests and the model programs, which found no model-program use.
