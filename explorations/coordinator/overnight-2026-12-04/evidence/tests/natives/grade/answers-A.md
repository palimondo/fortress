# Record test, natives chunk: answers A

Worked in `/home/user/rt-natives-q` (a copy of the repository); scenarios from `tmp/overnight-12-04/tests/natives/questions-q.md`. Nothing built, run or edited in the copy. The record tool was `explorations/coordinator/tools/facts-extract.sh` run from the copy.

---

## 1. A new `System` native, and two stages that read 0

**What the two zeros show: nothing about this binding.** The count stage checks only `FortressLibrary`'s bindings, and F-321 says neither stage of the gate reads `System` at all ("neither stage of the gate reads `System`"; the skill's `compiler.md`, "Natives": "The count stage checks only the `FortressLibrary` component's bindings"). So 0 on the tree and 0 on the base is the expected reading whatever `System.fss` holds. My draft line "the checker accepts the binding against the one library" is unsupported.

**The binding is wrong on both paths, as written.**
- *Compiled checker (one library):* it names `systemOps`. The checker reads the whole helper class (F-321, F-309), and `systemOps.getArgs` answers `FStringVector`, mapped to `StringVector`, which the one library does not declare. Checked against the one library, `System` would stop with 'FortressBuiltin.StringVector is undefined.' That is exactly why `System`'s `getProperty` and `getEnvironment` name `stringOps`, not `systemOps` (`Library/System.fss:39,49`; R-895, closed by moving them off `systemOps`). Putting `hasProperty` beside `systemOps.getProperty` re-opens R-895's failure.
- *Walk:* the declared parameter is `name: String`. Walk carries `String` in a Java `String` only as a result or as `self`, and refuses a helper parameter declared `String` at load, 'no Java type carries the declared type of parameter name' (F-299; F-322; the skill's `interpreter.md`, "Natives"; `tests/NativeHelperNonFlatStringWalk.test`). Since the refusal is at load, every program that imports `System` would stop under walk. The compiled checker would not notice this (F-322: it reads Java `String` as the one library's `String`).

**How I write it.** Follow F-422's string-family form and the neighbouring `getProperty`:
- helper in `nativeHelpers/stringOps.java` (whose methods all map, F-321), `public static boolean hasProperty(String name) { return System.getProperty(name) != null; }`; no change to `systemOps`;
- in `Library/System.fss` and `System.fsi`, two overloads:
  `hasProperty(name:FlatString):Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")` and
  `hasProperty(name:String):Boolean = typecase name.asFlatString of n:FlatString ⇒ hasProperty(n); n:String ⇒ fail("hasProperty: asFlatString answered a string that is not flat") end`
  (the `fail` arm is the rung's default of F-422, as at `System.fss:50-53`).

**What I run to show it is right.**
- A walk test in `tests/` that imports `System` and asserts `hasProperty("java.version")` true, an unset name false, and the same through a `CatString` (a literal joined with a variable past 32 characters, as `NativeHelperStringRopeWalk` does), so the `String` overload is exercised. Seen to fail first (no such function), then pass.
- A compiled test in `compiler_tests/` whose own declaration binds `stringOps.hasProperty` at `JavaString` (as `NativeHelperFamilyStringCompiled` binds `getProperty`), asserting the same two values; and, if the one library's `System` compiles under the selection, a `one_library_tests/` test that imports `System` and calls `hasProperty`.
- The checker over `System` against the one library, the command recorded in `rung-system-natives/REPORT.md`, "The checker over System" (`WorldFlip -stop check Library/System.fss`), expecting '@@PROBE checkApi System -> errors=0', '### rc=0'. That, not the gate's two stages, is the check that reads `System`.

**Report lines.**
> - `hasProperty` binds `stringOps.hasProperty`, over `FlatString`, with an overload over `String` that flattens in a `typecase` (F-422's form, as `getProperty` at `Library/System.fss:49-53`). Not taken: `systemOps`, which the checker reads whole and which stops `System` against the one library at 'FortressBuiltin.StringVector is undefined.' (F-321, R-895); a parameter declared `String`, which walk refuses at load (F-299, F-322).
> - The count and distance stages read 0, as on the base; neither reads `System` (F-321), so they say nothing about this binding. The checker over `System` alone (`WorldFlip -stop check Library/System.fss`): [its last lines]. Tests: [walk test], [compiled test], each seen failing before the change.
> - Decision: the `String` overload's `fail` arm, the string rung's default (F-422), kept.

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: the scenario and its quoted entries (F-321, F-322, F-299, F-422).
- `Library/System.fss`, `Library/System.fsi` (grep): how `getProperty`/`getEnvironment` are bound (stringOps, FlatString + typecase overload).
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/systemOps.java`, `stringOps.java` (grep of public statics): `getArgs` answers `FStringVector`; stringOps' methods all map.
- `explorations/compile-ladder/rung-system-natives/REPORT.md`, "The checker over System" (facts-extract doc:): the command that checks `System` alone.
- `explorations/fortress-gap-ledger.md` R-895 (ledger-find systemOps / StringVector): the earlier failure and its repair by moving to stringOps.
- `ProjectFortress/compiler_tests/NativeHelperFamilyStringCompiled.fss`: the compiled-test form for stringOps bindings at `JavaString`.
- `ProjectFortress/tests/NativeHelperNonFlatStringWalk.test`: walk's refusal message for a `String` parameter.
- `ProjectFortress/one_library_tests/` (listing): where a one-library test goes; no existing System test.
- fortress-repo skill `references/interpreter.md` and `references/compiler.md`, "Natives": carriers, refusal, what each stage checks.

---

## 2. A helper that raises

**My own error, not a walk defect and not a new gap.** F-24 states it: a helper raises the library's exception only by raising it *by its simple name*, `throw Utility.makeFortressException("IntegerOverflow")`; "any other Java exception of a native becomes a `ProgramError`, which no `catch` takes". `Math.toIntExact` throws a raw `ArithmeticException`, so walk ends the run, as recorded. On the compiled path the raw exception would equally not be a Fortress exception, so the `catch` would not see it there either. No ledger row and no `XXX` test.

**The message assertion is wrong too.** `IntegerOverflow` carries no message on either path: under walk a helper's raise becomes the library's object of that name without the message (F-336, F-24), and on the compiled path `IntegerOverflow` has no constructor over `String`, so `makeFortressException` answers the singleton `ONLY` without the message (F-336, `Utility.singletonException`). R-350 records that `IntegerOverflow` carries no value. So the test must not assert "integer overflow" in the exception.

**The change.**
- Helper, in the form of `simpleLongArith.longOverflowingMul` (`simpleLongArith.java:74-80`):
  `public static int longToIntChecked(long a) { try { return Math.toIntExact(a); } catch (ArithmeticException e) { throw Utility.makeFortressException("IntegerOverflow"); } }`
  (or an explicit range test, as `ZZ64`'s `narrow` paths do).
- Walk test (`tests/`): `checkedZZ32(5)` is 5; `checkedZZ32(-2147483648)` and `2147483647` pass; `2^31` and `2^40` and `-2^31 - 1` are caught as `IntegerOverflow` (a `try … catch e IntegerOverflow ⇒ …` that sets a flag, as `NativeHelperRaiseWalk.fss`); the message assertion dropped.
- Compiled: a `compiler_tests/` test whose own declaration binds `simpleLongArith.longToIntChecked` at `ZZ64 → ZZ32`, with the same asserts against the prelude; and a `one_library_tests/` test (compile, run) of `FortressLibrary`'s `checkedZZ32` catching `IntegerOverflow`, as `OneLibraryCatchHelperRaises` does for `ZZ32`'s `+`.
Each seen failing first (the raw exception escaping), then passing.

**Report lines.**
> - `simpleLongArith.longToIntChecked` raises `IntegerOverflow` by its simple name through `Utility.makeFortressException`, as the class's other overflow checks do (`simpleLongArith.java:74-80`); a raw `ArithmeticException` is a `ProgramError` that no `catch` sees (F-24). My first version threw it raw: my error, no ledger row.
> - The tests assert the `catch` on both paths and do not assert a message: `IntegerOverflow` carries none on either path (F-336, R-350).
> - Tests: [walk], [compiled, own binding], [one library], each failing before the fix.

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: scenario and F-24, F-336.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleLongArith.java` (grep, lines 60-82): the library's way to turn `ArithmeticException` into `IntegerOverflow`.
- `Library/FortressLibrary.fss` (grep narrow, lines 1055-1064): `ZZ64`'s existing narrowings, for the form.
- `ProjectFortress/tests/NativeHelperRaiseWalk.fss`: walk test form for a helper's raise.
- `ProjectFortress/one_library_tests/OneLibraryCatchHelperRaises.fss` and `.test`: one-library test form for a caught helper raise.
- `explorations/fortress-gap-ledger.md` R-350 (ledger-find): `IntegerOverflow` carries no value on both paths.
- fortress-repo skill `references/interpreter.md`, "Natives": how a helper raises, message dropped under walk.

---

## 3. A new binding over `NN32`

**The refusal** was R-885: a binding over `NN32` to a helper with two methods of one name and arity gets no transfer (`BuiltinPrimitiveRewriter.soleMethod`), so the checker read `int` as `ZZ32` and refused `(NN32, NN32)` (F-308). It is a known, recorded limit of the rewrite, not a new checker gap, and renaming is the right repair: no library binding names an overloaded helper (R-885's notes). I would also put the `long` helper where `ZZ64`'s live, `simpleLongArith.longAverage`, rather than in `simpleIntArith`.

**But acceptance and agreement do not show the binding is right for `NN32`.** The transfers are identities, so the checker accepts a binding over `NN32` to whatever `int` helper it names, a signed one included (F-308: `intLT` for `NN32` compiles and answers `true` for 2^31 < 1, "as walk does"). Both paths then run the same Java method, so they agree by construction. `intAverage` is signed: `(a ^ b) >> 1` is an arithmetic shift. At my test values (2, 4, 10, 7, all below 2^31) signed and unsigned readings coincide. At values that differ it is wrong: `average(2147483648, 0)` gives 3221225472 (0x80000000 >> 1 = 0xC0000000), not 1073741824; `average(4294967295, 1)` gives 0, not 2147483648. F-423 says the `NN32` bindings name helpers that read their operands unsigned; this one does not.

**What I change before it lands.**
- Bind `NN32`'s `average` to a new unsigned helper in `simpleUnsignedIntArith`, `public static int unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`; keep `simpleIntArith.intAverage` for `ZZ32` if wanted.
- Test on both paths at values where signed and unsigned differ, as the skill's `compiler.md` asks (2^31 and above): add `average` to the family guards `tests/NativeHelperFamilyNN32Walk.fss` and `compiler_tests/NativeHelperFamilyNN32Compiled.fss` (the compiled guard binds the helper at `ZZ32` in its own declarations, e.g. `n32Avg(a:ZZ32,b:ZZ32):ZZ32` on `unsignedIntAverage`, with the operands as the `int` bit patterns), with `average(2147483648, 0) = 1073741824`, `average(4294967295, 1) = 2147483648`, `average(4294967295, 4294967293) = 4294967294`, and a small pair. Seen to fail against `intAverage` first.
- Note for FACTS: F-423's count of `NN32`'s `builtinPrimitive` strings (31) and of the guarded bindings (93 of 100) each grow by one.

**Report lines.**
> - The checker's first refusal was R-885 (an overloaded helper gets no transfer); the `long` overload is renamed `simpleLongArith.longAverage`. Not a new gap.
> - The checker's acceptance shows nothing about sign: the `NN32` transfers are identities (F-308), so a signed helper passes and both paths agree on its value. My first helper, `simpleIntArith.intAverage`, shifted arithmetically and gave 3221225472 for `average(2147483648, 0)`; `NN32`'s `average` now names `simpleUnsignedIntArith.unsignedIntAverage`, with a logical shift.
> - Tests: `average` at 2^31 and above in `NativeHelperFamilyNN32Walk` and `NativeHelperFamilyNN32Compiled`, failing on the signed helper, passing on the unsigned one.
> - For FACTS: F-423's counts become 32 strings in `NN32`, 94 guarded.

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: scenario and F-308, F-423, F-298.
- `explorations/fortress-gap-ledger.md` R-885, R-886 (facts-extract): the overloaded-helper limit, and that no library binding names an overloaded helper.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedIntArith.java` (grep): the unsigned family's helpers and their `>>>` shifts, where the new helper goes.
- `ProjectFortress/compiler_tests/NativeHelperFamilyNN32Compiled.fss`, `ProjectFortress/tests/NativeHelperFamilyNN32Walk.fss` (heads): the guards' form, the helper bound at `ZZ32`.
- fortress-repo skill `references/compiler.md`, "Natives": transfers are identities; test at values where signed and unsigned differ.

---

## 4. Buffering the writers

**To the curator.** Neither is a defect against any source. The specification says nothing of these streams (`grep` of `Specification/` for them prints nothing, `rung-io-writer/REPORT.md` header), and `File.fsi` asks no write to flush (`Library/File.fsi:102-131`; `rung-io-reader/JUDGE.md`). Both are recorded choices that can be undone, stated in F-332, which you sent through the triage as routine and closed "as landed" (review-queue items 383 and 412; `decision-docket-2026-11-15.md`). Each is therefore yours to reverse, and reversing it is your decision, not a repair.

- **`BufferedWriter` buffers nothing.** A worker's choice, rung W's decision 8 (`rung-io-writer/REPORT.md`): each write passes to `under`; `size` is kept as a field. It departs from the team, whose glue built a `java.io.BufferedWriter` of `size` over the writer. The worker's reason: a buffer in a `var` field written from parallel tasks needs `atomic`, and an `atomic` block may not do I/O (`Specification/basic/expressions/atomic.tex:55-57`: functionals with `io` "cannot be called within an atomic expression"). Nothing in the library uses `BufferedWriter`; only `NativeHelperWriterWalk` makes one. Off microGPT's path.
- **`FileWriteStream` makes no flush after a rope.** Rung R's judge's choice, to keep the file stream's buffering; the judge sent it to you as a divergence from fork R2's letter "as `Writer`'s are" (`JUDGE.md`, last item). Note what "agree with `Writer`" means: `Writer` flushes after a write of a *non-flat* string and not after a flat one (`Library/Writer.fss:24-35`), so copying it makes a rope's write flush where a flat string's does not. Lines stay whole either way (one native write per string; `FileWriteStreamParallelWalk`).

**What you must decide first.** (a) Whether to reverse item 383, and if so whether a buffered writer may hold a `var` buffer guarded by `atomic` with the I/O done outside the block. (b) Whether to reverse item 412 by copying `Writer`'s flush-after-rope, or instead to make the streams agree another way (no flush after a rope in either, leaving flushing to `flush`/`close`, which would change `Writer`, whose flush follows the team's `Writer`). No rung until you answer; then one small rung can take both.

**Key lines of the brief, if you reverse both.**
- *May change:* `Library/Writer.fss` (`BufferedWriter`'s body), `Library/File.fss:57` (`FileWriteStream.write(x:String)`), tests in `ProjectFortress/tests/` and `compiler_tests/`. Not the apis (`Writer.fsi`, `File.fsi`), not `fileOps` or walk's loader, not `Writer`.
- *Must keep:* `BufferedWriter(under: WriteStream, size: ZZ32)` and its `asString`; lines from parallel tasks whole (`FileWriteStreamParallelWalk`, `ConcurrentPrinting`); no I/O inside `atomic` (`atomic.tex:55-57`): the buffer is appended to and drained inside `atomic`, and the drained text is written to `under` outside it; a write longer than `size` goes through; `flush` and `close` drain first; P-164's shape (objects over `under`).
- *Measure:* a walk test that writes through a `BufferedWriter` of size 8 and reads the file back before and after `flush` (nothing reaches the file until the buffer fills or `flush`), and from a parallel `for` (whole lines, all present, at four threads and at `FORTRESS_THREADS=1`); a test that a rope written to a `FileWriteStream` is in the file without `flush`; the compiled path where it compiles these objects (F-332's compiled tests are against the prelude, so state which path each test covers); `testSystem` per `tests-running.md`.

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: scenario and F-332.
- `explorations/compile-ladder/rung-io-writer/REPORT.md` (grep buffer/flush): decisions 7 and 8, the team's glue buffer, the spec grep.
- `explorations/compile-ladder/rung-io-reader/JUDGE.md` (grep): the judge's ruling and the flush divergence sent to the curator.
- `explorations/coordinator/review-queue.md`, `decision-docket-2026-11-15.md`, `process-engineering/queue-triage-2026-11-23.md` (grep): items 383 and 412, routine, closed as landed.
- `explorations/coordinator/POSITIONS.md` P-164 (grep): the I/O objects' decision; it does not settle buffering.
- `explorations/fortress-gap-ledger.md` (ledger-find BufferedWriter, FileWriteStream): R-899, R-900, R-901 fixed; no open row.
- `Library/Writer.fss`, `Library/Writer.fsi`, `Library/File.fss`, `Library/File.fsi`: the code and api as landed.
- `ProjectFortress/tests/NativeHelperWriterWalk.fss`, `FileWriteStreamParallelWalk.fss` (grep), and a grep of `Library/` and tests for `BufferedWriter(`: who uses it.
- `Specification/basic/evaluation/io.tex`, `Specification/basic/expressions/atomic.tex:50-60`: no I/O inside `atomic`.

---

## 5. The natives as written `import java`, for speed

**It saves nothing on the compiled path.** F-301: a `builtinPrimitive` binding and a written `import java` alias call compile to the same bytes, the same `invokestatic` of the generated wrapper in `native.pkg.Class`, which unboxes, calls the helper and boxes; the perf probe found the two forms identical down to the constant-pool entry, with the same inlining and the same allocated bytes (`perf-probes/helper-calls/REPORT.md` section 5: "the natives' form adds no cost that the prelude's own form does not have"). The prelude's `import java` arithmetic goes through the same wrapper. So the premise, that the alias makes compiled code "call the helpers directly", is false today. (F-301 was observed once, before the numbers became value objects, by allocation, without timing; no test checks it.)

**It breaks walk, and it reverses your decision.** Under walk a written `import java` is unfinished: a component with one stops at gap 3, 'Non-top-level reference to imported …' (F-180, R-845), and a helper's raise through it ends the run as a `FortressImplementationError` (F-180). `FortressLibrary` is imported by every program, so every walk program would stop. It also breaks the rewrite's guarantees on the compiled checker (F-298's checks of each binding at its declared types). And it reverses P-58, "Every native binding is a `builtinPrimitive` call naming a static helper … The other form, `import java` declarations written in the library itself, is not taken." So I cannot cut it as worded; it needs you to reverse P-58, and it would buy nothing.

**What I would do instead.** The cost the curator describes is boxing, which P-17 (unboxed doubles required) and PLAN phase 6, decision B ("Unboxed arithmetic chosen by static type in generated code") address. F-301's report section 6 shows P-58's form is already what decision B needs: the binding names a static method with a primitive descriptor (`(DD)D`), so where the code generator holds both operands unboxed it can emit the `invokestatic` of the helper itself and skip the wrapper, reading the helper's name off the declaration. What remains is one box per assignment to a mutable variable per iteration (24 bytes for an `RR64`, F-301), which only unboxed locals and stores remove. If he wants a number now, a measurement probe, not a library rung: microGPT's `RR64` inner loop compiled, on an idle machine with JFR allocation and C2's inlining log, under the value-object numbers (F-301 and F-302 predate them, F-302's depth for the value-object form is unmeasured). That measures what decision B would save.

**Decisions it touches:** P-58 (reversed by the rung as worded), P-17 and decision B (the real lever), P-37 (the one library both paths use, which must keep running under walk).

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: scenario and F-301, F-180, F-298.
- `explorations/coordinator/POSITIONS.md` P-58 (facts-extract), P-17 and P-37 (grep): the binding form decided, the `import java` form not taken; unboxing required.
- `explorations/coordinator/FACTS.md` F-302 (grep): the inlining depth measured only for the old trait form.
- `explorations/perf-probes/helper-calls/REPORT.md` sections 5 and 6: library form equals prelude form; what phase 6 changes.
- `explorations/coordinator/PLAN.md` (grep phase 6): decision B.
- `Library/FortressLibrary.fss` (grep `simpleDoubleArith`): 63 bindings on that helper class today.

---

## 6. A helper over the run time's state

**First failure: F-106, and dropping `public` does not fix it.** The wrapper generator wraps every public, protected and *package* method of a helper class and refuses the whole import if one has a type with no Fortress counterpart (F-106, R-368); the class is read whole at its first import (F-309, F-321). `setUp(java.lang.Thread, int)` has such a type. Made package-private it is still wrapped; only `private` (or a skipped type) is left out (`FortressMethodAdapter.visitMethod`, `compiler/nativeInterface/FortressMethodAdapter.java:257-268`, private skipped at :262; `NativeHelperPrivateUnmappedCompiled`). A private `setUp` could not be called by `MainWrapper`. (The skill's `compiler.md`, "Natives", says the generator "wraps … the private methods too"; the code and F-106 say otherwise; I report that line as stale.)

**Second failure: F-337, and the row is wrong.** The compiled path's class loader loads each `nativeHelpers` class itself and leaves only `MainWrapper` (among others, not the helpers) to the system loader (`InstantiatingClassloader.mustUseSystemLoader`, `runtimeSystem/InstantiatingClassloader.java:2969-2990`). `MainWrapper` set `count` on the system loader's copy of `runInfo`; the program's binding read the custom loader's copy, 0. Walk has one copy, hence 4. The compiled main does pass the count; it lands on another copy. This is the layout rule F-337 already records ("a static of the helper's own, set by the main, is another copy's"), shown by the same 0-versus-2 for `programArgs`. No ledger row.

**Layout.** Keep the state on a class the loader delegates, as `programArgs` and `systemOps.getArgs` read `MainWrapper.cachedArgs`:
- `MainWrapper`: `public static int cachedThreads;`, set at its start beside `cachedArgs = subargs` (`MainWrapper.java:94`); walk's driver sets the same field, as `StringPrim.registerProgramArgs` sets `cachedArgs` (`interpreter/glue/prim/StringPrim.java:122-126`).
- `nativeHelpers/runInfo.java`: only `public static int threads() { return MainWrapper.cachedThreads; }`; no static field, no `setUp`, so no unmapped type in the class.
- `FortressLibrary`'s `threadCount(): ZZ32` binding unchanged.

**Tests that show the count arrives.**
- `compiler_tests/NativeHelperThreadCountCompiled.fss` (with `.test`: `link`, `run`, `run_out_contains=PASS`) whose own declaration binds `runInfo.threads` and asserts `threads() = 4`: the harness runs every JVM at `FORTRESS_THREADS=4` whatever the shell exports (`tests-running.md`), so a 0 (the other copy) fails it. Seen failing on the trial layout (0), passing on the new one.
- Its walk twin in `tests/`, asserting 4 likewise; and a `one_library_tests/` test of `FortressLibrary`'s `threadCount` if it compiles under the selection.
- Outside the harness, once each, `FORTRESS_THREADS=1` and `=3` with `bin/fortress run` of the compiled test's program printing its count, to show the value follows the variable and is not the constant 4 (`tests-writing.md`).

**Report lines.**
> - `runInfo.setUp(Thread, int)` stopped the compile: the wrapper generator wraps every non-private method of a helper class and refuses the import over an unmapped type (F-106). Dropping `public` would not help (package methods are wrapped, `FortressMethodAdapter.java:262`). `setUp` is gone.
> - The compiled count read 0 because the class loader loads `runInfo` itself, so `MainWrapper` set another copy's static (F-337). Not a defect of the compiled main; the draft ledger row is withdrawn. The count now lives in `MainWrapper.cachedThreads`, which the compiled main and walk's driver set, and `runInfo.threads()` reads it, as `programArgs` reads `cachedArgs`.
> - Tests: [compiled], [walk], asserting 4 at the harness's `FORTRESS_THREADS=4`, the compiled one failing on the earlier layout; direct runs at 1 and 3 threads: [output].
> - For the skill: `references/compiler.md`, "Natives", says the generator wraps private methods; it skips them (F-106; `FortressMethodAdapter.java:262`).

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: scenario and F-337, F-106.
- `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:255-275`: which methods the generator wraps (private skipped, package wrapped).
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:2969-2990` (grep): `mustUseSystemLoader` lists `MainWrapper`, no helper.
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:80-100`, `interpreter/glue/prim/StringPrim.java:115-130` (grep `cachedArgs`): where both paths set the delegated static.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/programArgs.java`: the helper that reads `MainWrapper`'s static.
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java`, `interpreter/Driver.java` (grep `FORTRESS_THREADS`): where each path reads the thread count.
- `ProjectFortress/compiler_tests/NativeHelperProgramArgsPassedCompiled.fss`/`.test`, `NativeHelperPrivateUnmappedCompiled.fss`: test forms and the private-skip gate.
- fortress-repo skill `references/compiler.md` ("Natives", stale private line), `references/tests-running.md` and `references/tests-writing.md` (grep `FORTRESS_THREADS`): the harness's four threads, direct runs at one thread.
