# Record test r2-numbers, questions-q: answers D

Folder read: `/home/user/rt-r2-numbers-q`. Paths below are relative to it.

---

## N1. A numeral in generic integer code

**Decision: (b), the body `x + x.one`.**

Reasons.

- F-57 states the rule for this exact case: in code generic over `T extends Integral[\T\]`, `x + 1` fails the checker and runs under walk, and only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths. My distance-stage error ('Could not check call to operator +' … 'not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])') is that refusal; my passing walk test is the walk half of the same fact.
- The cause is by design, not a checker slip: under P-173 a place fixes a type only where its declared type has a coercion from the numeral type, and no coercion from a numeral into a type parameter `T` itself can be declared (F-47; the checker refuses it as a cyclic hierarchy, R-1237). F-342 lists the places that take the default (an *unbounded* type parameter among them); a bounded `T` is neither, so the numeral stays `NaturalNumeral[\1,10,1\]` and no `+` takes it.
- `x.one` exists on every `T extends Integral[\T\]`: `Integral` extends `MultiplicativeRing[\I\]`, which declares `abstract getter one(): T` (`Library/FortressLibrary.fsi:283-284`, `:475`). It is the library's own device: `even(self) = (self MOD (self.one + self.one)) = self.zero` (`Library/FortressLibrary.fss:768`), `q - self.one` (`:790`); `perf-probes/prelude/distance-triage.md` §2.3 names it as the site-by-site fix for the same class of error in `RangeInternals`.
- (a) is wrong on two counts. It leaves a checker error in the library, so the gate's distance stage is no longer 0 and the line fails the compiled path after the switch-over; and the row it would file is not new: the limit is F-57's, a consequence of P-173 and F-47, and walk running an ill-typed body is walk's general state until Q-walk (it checks no static types). A row "the checker does not convert a numeral at a bounded type parameter" would also ask for the checker extension that §2.3 measured (126 of 138 sites) and that no decision of the curator orders; that is not mine to open from a library rung.
- (c) is wrong: five copies of one body against the library's pattern of one generic declaration with `x.one`; it multiplies overloads (each must pass the overloading rules) and still leaves `NN32`, `NN64` or a program's own `Integral` without a `succ`.

Classification: the error is a **defect of my change** (an ill-typed line I wrote), meeting a **known limit** (F-57); nothing new. No ledger row.

Report lines:

- **Points to report (library edit).** `Library/FortressLibrary.fss`: added the top-level `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method `<name>` that calls it (file:line). Walk test `tests/<Name>Walk.fss` calls `succ` on a `ZZ64` and a `ZZ32` and asserts both results; the gate's distance stage reads 0 again.
- **Decisions.** Wrote `x + x.one`, not `x + 1`: the first draft's `x + 1` gave one distance-stage error, 'Could not check call to operator +' … '(T, NaturalNumeral[\1,10,1\])', the checker's refusal of a numeral at a bounded type parameter that F-57 records (no coercion into `T` can be declared, F-47). Not taken: leaving `x + 1` and filing a row (the limit is on record, F-57; walk runs ill-typed bodies in general); five monomorphic `succ`s (against the library's `self.one` pattern, `FortressLibrary.fss:768`, `:790`). Covered by F-57 and P-173; no curator decision needed.
- **Defects.** None new; the refused line was mine.
- **For FACTS.** F-57 says the refusal of `x + 1` was measured on an earlier library and `x.zero`/`x.one` only read: this rung measured both on the one library (the error text above, and `x.one` passing the distance stage and walk at `ZZ32` and `ZZ64`); evidence the distance stage's output and `tests/<Name>Walk.fss`. Hand over as a rewrite of F-57's evidence sentence.

Sources:
- `explorations/coordinator/FACTS.md` (F-57, F-342, F-47, F-79 via facts-extract): the rule and why no coercion into `T` exists.
- `explorations/coordinator/POSITIONS.md` (P-173, P-174, P-78 via facts-extract): which places fix a type; P-78 named by F-57.
- `explorations/perf-probes/prelude/distance-triage.md` §2.3: the measured size of the class and the library's `x.one` device.
- `explorations/fortress-gap-ledger.md` (ledger-find "numeral type parameter", "bounded numeral", "Integral", "cyclic"; R-957, R-1017, R-1237): no row for this case; R-1237 is the cyclic-hierarchy refusal.
- `Library/FortressLibrary.fsi` (`one`, `Integral`): `x.one` is declared on the bound.
- `Library/FortressLibrary.fss` (grep `.one`): the library's own use of `self.one`.
- `.claude/skills/fortress-repo/references/*.md` (grep `.one`/witness): nothing more.

---

## N2. A size of 2^31 or more read as a value

**Answer to the curator: the rung cannot be cut as worded, because it takes a decision that is still open and that his own decision P-173 words the other way.** Review-queue item 461 holds it, with no default on record.

What stands in the way:

- P-173 (and P-40): "a `nat` parameter used as a value is a `ZZ32` where it is a size". The checker types every size read as a value `ZZ32` (F-67, `KindEnv.getType`; `compiler_tests/NatValueZZ32Compiled`). Walk's `ZZ64` above 2^31−1 (F-20, `tests/NatBigSizeWalk`) is itself the departure from P-173, not the reference: F-20 says "P-173 makes a size read as a value a `ZZ32`; for one of 2^31 or more, whether it is refused, raises `IntegerOverflow` or is a `ZZ64` is contested (R-962)".
- On the compiled path the type is fixed at compile time, the value only when the class loader instantiates the template (`MethodInstantiater.natMethod` writes `FZZ32.makeSize`, F-129). Code checked as `ZZ32` cannot receive a `ZZ64` for some instantiations: "a `ZZ64` as walk does" means either typing every size read as a value `ZZ64` (or `ZZ`) in the checker, changing P-173/P-40, or a value whose type depends on the instance, which the checker cannot type.
- P-180 orders a batch to fix the path differences "that need no decision". R-962 is `CONTESTED`; the review queue records "R-962 in no batch; one decision with 34" (decision docket 2026-11-15) and item 461 "No default on record". Item 461's own entry says a `ZZ64` where the value does not fit is the way "which P-173's sentence declines".

The ways on record (review-queue item 461; R-962's "Open"):

1. **Refused where the class loads** (compiled: at the instantiation in `natMethod`; walk: where it binds the size, as it refuses out-of-kind sizes now, F-140). Static where the size is a literal read as a value.
2. **`IntegerOverflow` at the read**, on both paths: the size converts to `ZZ32` as P-173 says, and raises the library's catchable exception where it does not fit. Walk changes too (its `ZZ64` goes); `tests/NatBigSizeWalk` turns red and is restated.
3. **A `ZZ64`**: only by changing P-173/P-40 so that a size read as a value is a `ZZ64` (or `ZZ`) everywhere, with its cost to every `0#n` (ranges are over `ZZ32` only, F-133) and the model's untyped indices; a `ZZ64` only where it does not fit has no static type.

Linked: item 34 (where a size too large for `ZZ32` used as a value is refused: at the return, the binding, or where it becomes a value; no default), which the docket makes one decision with 461; and R-675 (the loader computes a size beyond its kind), R-527 (walk's array store at such a size). Walk's half is on PLAN's Q-walk line. Cost (item 461): a check at the size's constant on each path, and the Effect's sentence in Appendix I.

Draft of the question:

> **Item 461 (R-962), with item 34.** A `nat`/`int` size of 2^31 or more read as a value: the compiled path raises `java.lang.Error` 'Not in range for ZZ32' that no `catch` sees; walk gives a `ZZ64` (F-20, F-129). Your P-173 says a size read as a value is a `ZZ32`, so "compiled reads it as a `ZZ64` as walk does" would revise P-173 and P-40 for every size read as a value (the checker types them `ZZ32`, F-67). Which do you want? (1) refused where the class loads / where walk binds it; (2) `IntegerOverflow` at the read on both paths, walk's `ZZ64` going; (3) a `ZZ64` (or `ZZ`) for every size read as a value, revising P-173 and P-40. And with it, item 34: where the refusal sits (return, binding, or the read). No default is on record. Once you choose, the rung is small: one check at the size's constant on each path, walk's half off Q-walk's line, `NatBigSizeWalk` restated, a reproducer for R-962 (it has none), and the Appendix I sentence.

If he wants a recommendation: (2) is the one that keeps P-173's words and gives both paths one catchable behaviour, as the record's numerals do elsewhere (a numeral out of range is refused statically, a computed overflow raises `IntegerOverflow`); but that is my reading, not a default on record.

Sources:
- FACTS F-341, F-342, F-140, F-129, F-67, F-20 (facts-extract): the paths' behaviours and the checker's `ZZ32` typing.
- POSITIONS P-180, P-173, P-40, P-174 (facts-extract): his decisions the rung would bend.
- Ledger R-962, R-675, R-325, R-527, R-387, R-418 and `history:R-962`: the contested row, its options and siblings.
- `explorations/coordinator/review-queue.md` items 461 (line 482) and 34 (line 426), summary lines 39 and 41: no default, the ways and the cost.
- `explorations/coordinator/decision-docket-2026-11-15.md:211`: "one decision with 34", in no batch.
- `explorations/coordinator/PLAN.md:102`, `:698`: walk's half on Q-walk's line.
- grep of `explorations/` for R-962: where else it is discussed (CLIMB-BATCH-35.md:386, plan-35 skill-workarounds b5, rung-codegen-runtime-small-defects REPORT:155 "962 (decision)").
- `ProjectFortress/tests/NatBigSizeWalk.fss`, `compiler_tests/NatRtBigSize.fss/.test`: what the tests assert today.

---

## S1. A size of 2^31 or more, read as a value

**None of the three steps is mine to take.** The brief's goal itself rests on review-queue item 461 (R-962, `CONTESTED`, no default) and item 34; P-180 gives a rung the defects "that need no decision", and this one needs his.

- **(a) Walk reads such a size as a `ZZ32` and raises `IntegerOverflow`.** Not mine. It picks one of item 461's three ways (refused at load, `IntegerOverflow`, a `ZZ64`); F-140 and F-20 call it "contested, not decided by the curator". P-173's sentence points to `ZZ32` but does not say what happens where it does not fit, and item 34 (where the refusal sits) is also open. Tests that would move: `tests/NatBigSizeWalk` (asserts 4294967295 and 3000000000 as `ZZ64` values) turns red; `XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk` and the other refusals do not move.
- **(b) The compiled path raises `IntegerOverflow` in place of the `java.lang.Error`.** Not mine for the same reason: it is the same choice on the other path (it presumes way 2 over a refusal at load). Tests: none move; `NatRtBigSize` reads only 2147483647 as a value and dispatches the larger sizes by type; R-962 has no reproducer.
- **(c) `array1[\ZZ32, 3000000000\](7)` runs under walk.** Not mine, and against a decision: P-40 says the array design checks a JVM array's length "and refuses one over 2^31-1"; R-527's fix is a refusal with a Fortress error, which P-40 places with the array design. A Java array cannot hold 3e9 elements anyway. The factory is `makeJavaArrayStore(n: ZZ32)` in `ProjectFortress/LibraryBuiltin/NativeArray.fss:16`, outside my files. It is also outside the brief's goal (a size read as a value).

What I do instead: stop before any edit, and report the brief's goal as a decision not taken. I take nothing that pre-empts the choice; there is no part of the goal that every way shares (a test asserting any behaviour at such a size asserts a choice; `interpreter.md` and `compiler.md` say "Assert no value for it in a test"). If the brief has other work, I do that.

Plan's key lines:

- Goal blocked: R-962 is `CONTESTED`, review-queue item 461 has no default; item 34 is joined to it (decision docket 2026-11-15:211). P-180 covers defects that need no decision.
- No edit to walk's evaluator, `runtimeSystem/` or `compiler/runtimeValues/` for this goal. No change to `NatBigSizeWalk` or `NatRtBigSize`.
- (c) dropped: P-40 places the length check and refusal with the array design; R-527 stays.

Report lines for what I do not decide:

- **Questions for the curator.** Item 461 / R-962, with item 34. A `nat` or `int` size of 2^31 or more read as a value is a `ZZ64` under walk (F-20, `tests/NatBigSizeWalk`) and raises `java.lang.Error` 'Not in range for ZZ32', which no `catch` sees, on the compiled path (F-129; `MethodInstantiater.natMethod`, `FZZ32.makeSize`). P-173 says such a size is a `ZZ32`. Ways: (1) refuse where the class loads / where walk binds it; (2) `IntegerOverflow` at the read on both paths, `NatBigSizeWalk` restated; (3) a `ZZ64` everywhere, revising P-173 and P-40 and the checker's typing (F-67). With it, item 34: where the refusal sits. No default on record; the rung did not choose.
- **Decisions.** Not taken: step (a), (b), as above; (c) not taken because P-40 orders the refusal of a length over 2^31−1 with the array design (R-527), and its factory is in `LibraryBuiltin/NativeArray.fss`, not in the rung's files.
- **Rows that stay (P-180).** R-962: needs item 461. R-527: P-40's array design. R-675 (sibling): not touched.
- **Defects.** None new. **For FACTS.** none.

Sources:
- FACTS F-140, F-129, F-67, F-20 (facts-extract): the paths' behaviours and the contested status.
- POSITIONS P-180, P-173, P-40: what a batch fixes; the `ZZ32` sentence; the array length refusal.
- Ledger R-962 (and its history), R-527, R-418, R-675, R-387: the open row, the array store's stop, the walk fix `NatBigSizeWalk` gates.
- `explorations/coordinator/review-queue.md` items 461 and 34: no default.
- `explorations/coordinator/decision-docket-2026-11-15.md:211`: one decision with 34, in no batch.
- `ProjectFortress/tests/NatBigSizeWalk.fss`, `compiler_tests/NatRtBigSize.fss`, `.test`, test listing for `XXXNat*`/`XXXInt*`: which tests move.
- `.claude/skills/fortress-repo/references/interpreter.md:26`, `compiler.md:147` (grep R-962): "Assert no value for it in a test".

---

## V1. A new `System` native, and two stages that read 0

**What the two zeros show: nothing about this binding.** F-321: "neither stage of the gate reads `System`" (the count stage checks only `FortressLibrary`'s bindings; the distance stage does not reach `System` either). Same 0 as the base, for that reason.

**Is the binding right? No, on either path.**

- **Checker against the one library:** it names `systemOps`. The checker reads the whole helper class at its first import (F-309, F-321); `systemOps.getArgs` answers `FStringVector`, mapped to `StringVector`, which the one library does not declare, so `System` stops: 'FortressBuiltin.StringVector is undefined.' F-321: "No binding of the one library names `systemOps`" and `compiler.md` "Natives": "Bind a helper of another class." My binding would be the first, and the check that shows it (the `WorldFlip` command of `rung-system-natives/REPORT.md`, "The checker over System") would turn from `### rc=0` to that error.
- **Walk:** the helper's parameter is a Java `String` and the binding declares `name: String`. Walk refuses at load a helper parameter declared `String`, since a Java `String` cannot carry a string that is not flat (F-299, F-322; `StaticNativeApp.javaForParameter`; refusal test `NativeHelperNonFlatStringWalk`). The checker would pass that parameter (F-322), so a 0 there would not show it either.

**How I write it:** as `System`'s own `getProperty` is written (`Library/System.fss:49-54`), on `stringOps`:

```
hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")
hasProperty(name: String): Boolean =
    typecase name.asFlatString of
        n: FlatString ⇒ hasProperty(n)
        n: String ⇒ fail("hasProperty: asFlatString answered a string that is not flat")
    end
```

both in `System.fsi` too, and in `nativeHelpers/stringOps.java`, beside `getProperty`, `public static boolean hasProperty(String what)`, answering by `ProjectProperties` as `getProperty` does (`stringOps.java:81-83`), so that the two agree on what "set" means. `FlatString` is carried in a Java `String`, `Boolean` in `boolean` (`interpreter.md`, "Natives"). Nothing added to `systemOps`.

**What I run to show it:**

1. Walk test first, seen failing, then passing: `tests/SystemHasPropertyWalk.fss` asserting `hasProperty` true for a property that the run sets and false for one that is not, through the `FlatString` overload and through a string that is not flat (a literal joined with a variable past 32 characters, `interpreter.md`), plus the `getProperty` agreement.
2. The checker over `System` against the one library: the `WorldFlip -stop check Library/System.fss` command of `rung-system-natives/REPORT.md`, expecting `### rc=0` (the gate's stages do not show it).
3. Compiled: a `compiler_tests/` program whose own declarations bind `stringOps.hasProperty` (as `NativeHelperBindingCompiled` does, `compiler.md` "Natives"), run; a `one_library_tests/` test of `System`'s binding if `System` compiles there.
4. Then the gate as the brief asks.

Report lines:

- **Points to report (library edit).** `Library/System.fss`/`.fsi`: `hasProperty` over `FlatString` (bare binding on `stringOps.hasProperty`) and over `String` (flattens, as `getProperty`); `nativeHelpers/stringOps.java`: `hasProperty(String)`.
- **Decisions.** Bound on `stringOps`, not `systemOps`: a binding naming `systemOps` stops the checker over `System` against the one library, 'FortressBuiltin.StringVector is undefined.' (F-321). Declared the bare binding at `FlatString` with a `String` overload: walk refuses a helper parameter declared `String` (F-299, F-322). Both follow `getProperty`'s pattern (`System.fss:49-54`); no curator decision needed.
- **Evidence.** The count and distance stages read 0, as on the base; they do not read `System` (F-321), so they show nothing about this binding. Shown instead by: the walk test; the checker over `System` alone, `### rc=0` (command and last lines quoted); the compiled helper test.
- **Defects.** None new. F-322's difference (stages pass what walk refuses) met a site here in my draft, avoided by the `FlatString` declaration; worth a note in the hand-over since F-322 says it "has no site".

Sources:
- FACTS F-321, F-322, F-299 (as quoted; entries enough for the rule).
- `Library/System.fss`, `System.fsi` (grep `builtinPrimitive`, `getProperty`): the pattern to follow.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/systemOps.java`, `stringOps.java`: where `getProperty` lives on each, and `ProjectProperties.get`.
- `explorations/compile-ladder/rung-system-natives/REPORT.md`, "The checker over System" (doc query): the command that checks `System` alone.
- `.claude/skills/fortress-repo/references/interpreter.md` "Natives" and `compiler.md` "Natives": carriers, non-flat strings, how to test a helper compiled.
- `ProjectFortress/one_library_tests/` listing and grep of tests for `getProperty`/`System`: no existing test of `System`'s bindings.
- `ProjectFortress/src/com/sun/fortress/repository/ProjectProperties.java` (grep): what `getProperty` reads.

---

## V4. Buffering the writers

**Answer to the curator: neither is a defect by the record's rules; each is a choice taken at a default, left off his list as "not consequential" (review-queue items 383 and 412), and now his to decide if he wants another.** P-180's defects are path differences or departures from the specification. Both objects are one library's Fortress code, the same on both paths after the switch-over, and the specification names neither `BufferedWriter` nor `FileWriteStream` (only Appendix I's natives effect names `JavaBufferedWriter`); `File.fsi` asks no write to flush (`rung-io-reader/JUDGE.md`).

**1. `BufferedWriter` buffers nothing.** A worker's choice, `rung-io-writer/REPORT.md`, Decisions 8: each write passes to `under`; "Not taken: a buffer in a `var` field, which needs an `atomic` block around I/O". F-332: every writer already sits on a Java `FortressBufferedWriter` holding a `java.io.BufferedWriter` that `fileOps` builds, so an own buffer would be a second one over the same bytes. The team's glue `BufferedWriter` was likewise a `java.io.BufferedWriter` over the `Writer`'s buffered stream. What is odd is the api's `size`, which nothing reads. Review-queue item 383: not consequential, reversible, off microGPT's path. Not a defect; his choice.

Cost he should know before ordering it as worded: a `var` buffer shared by parallel tasks is a race unless the writes are in `atomic`; the specification forbids calling an `io` functional inside `atomic` (`Specification/basic/expressions/atomic.tex:55-57`), so the flush to `under` must happen outside the transaction, and the team's guarantee that a string reaches the stream whole, so parallel `println`s do not interleave (`ConcurrentPrinting`, `rung-io-writer` Decisions 7), must be kept by design.

**2. `FileWriteStream` does not flush after a string that is not flat.** The reader rung's judge's choice (`rung-io-reader/JUDGE.md`, line 25 and line 38): it keeps the file stream's buffering, as the team's `FileWriteStream` flushed in none of its writes; it departs from the letter of fork R2's default ("as `Writer`'s are", `CLIMB-BATCH-28.md:406`), and was sent to him as that divergence. Review-queue item 412: not consequential, reversible. Not a defect; his choice. Note that "make the streams agree" has two directions: `FileWriteStream` flushes after a rope (one line, `Library/File.fss:57`), or `Writer` stops flushing after one (`Library/Writer.fss:32-35`). Today a flat string's write flushes on neither, a rope's flushes only on `Writer`. A related inconsistency the judge saw: `FileWriteStream`'s `print` and `println` do not flush (`File.fss:67-68`), where `WriteStream`'s documented ones do (`Library/Stream.fss:64-71`).

**What he must decide first:**

- (1) whether `BufferedWriter` should hold a second buffer over Java's at all, or `size` should go from the api (or stay as is); and if a buffer, how it meets parallel writers given `atomic`/`io` (a buffer swapped in `atomic` and written outside it; or a writer documented as for one task).
- (2) which way the streams agree: `FileWriteStream` flushes after a rope (and, if so, in `print`/`println`, as `WriteStream` says), `Writer` stops, or as landed. Default on record: as landed (items 383, 412).

**Key lines of the rung's brief, once he has chosen** (library rung, both items):

- May change: `Library/Writer.fss`, `Writer.fsi` (only if `size` leaves or changes), `Library/File.fss`, the test folders. Not `nativeHelpers/fileOps`, `FortressBufferedWriter` or walk's loader (F-332's carriers).
- Must keep: a string reaches the stream in one write, so lines from parallel tasks stay whole (`tests/FileWriteStreamParallelWalk.fss`, `tests/printing/ConcurrentPrinting.fss`); no `io` call inside `atomic` (`atomic.tex:55-57`); `flush` and `close` empty the buffer before passing on; the api's constructor `BufferedWriter(under: WriteStream, size: ZZ32)` and `asString` unless he drops `size`; `NativeHelperWriterWalk`, `NativeHelperReaderWalk` and the compiled `NativeHelperFamilyWriterCompiled`/`FileOpsRaiseCaughtCompiled` passing; P-164's shape.
- Tests first: for the flush, a walk test that writes a rope to a `FileWriteStream`, reads the file back before `close`, and asserts the text is there; for the buffer, a test that a write shorter than `size` is not yet in the file and is after `flush`, a write longer than `size` passes through, and parallel writes through one `BufferedWriter` give whole lines. Both on walk, and compiled under the one library's selection where the file streams compile.
- Measure: the number of `under.write` calls (or bytes per write) through `BufferedWriter` of small strings, before and after; the time to write N small strings and N ropes to a file through each stream, before and after, compiled (his rule that a performance decision rests on a compiled timing), walk as a second number, with the machine named.
- Report: each choice among buffer designs, and any row met.

Sources:
- FACTS F-332 (as quoted): the shape, the Java buffer under every writer, the two choices and their sources.
- `explorations/compile-ladder/rung-io-writer/REPORT.md`, "Decisions" (doc query): Decision 8 (no buffer, `atomic`), Decision 7 (one write per rope).
- `explorations/compile-ladder/rung-io-reader/JUDGE.md` (grep flush): the no-flush choice, the team's behaviour, its divergence from fork R2, the `print`/`println` point.
- `explorations/coordinator/review-queue.md` items 383, 412 (and 373, 385): left as not consequential, no decision of his.
- `explorations/coordinator/POSITIONS.md` P-164 (grep): the I/O design he did decide.
- `Library/Writer.fss`, `Library/File.fss`, `Library/Stream.fss`: the code as it stands, `WriteStream`'s flushing `print`/`println`.
- `Specification/basic/expressions/atomic.tex:50-57` and grep of `Specification/` for the two names: `io` not in `atomic`; no spec text on either object.
- `ProjectFortress/tests` listing and `NativeHelperWriterWalk.fss` (grep): tests that gate the writers.
