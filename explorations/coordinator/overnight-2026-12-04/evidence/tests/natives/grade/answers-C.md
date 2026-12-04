<!-- Answers of reader C to the record test "six scenarios on the natives" (tmp/overnight-12-04/tests/natives/questions-p.md), read in the copy /home/user/rt-natives-p (HEAD 832988d7), without building or running anything. -->

# Answers: six scenarios on the natives

## 1. A new `System` native, and two stages that read 0

**Decision.** The two zeros show nothing about `hasProperty`. Neither the count stage nor the distance stage reads `System`: the count reads only `FortressLibrary`'s bindings, the distance reads the components that the library's bindings reach, and rung S measured that "neither reads `System` or `programArgs`" (F-321; `rung-system-natives/REPORT.md`, "The count stage and the distance stage", last line). Both stages read 0 on the base too, so equal zeros are the expected result of a change they never see. My draft's sentence "the checker accepts the binding against the one library" is unsupported and, by the record, false.

The binding is wrong as written, on both paths:

- **The checker (one library, so the compiled path after the switch-over and any `FORTRESS_LIBRARY=one` compile).** It names `systemOps`. The checker reads the whole helper class that a binding names, and `systemOps.getArgs` answers `FStringVector`, which maps to `FortressBuiltin.StringVector`, a type the one library lacks; so `System` stops: 'FortressBuiltin.StringVector is undefined.', 'File System.fss has 1 error.' (F-321; R-895, closed by moving `System`'s strings off `systemOps`). Rung S removed `systemOps` from `System` precisely for this; my binding puts it back. `systemOps` stays only because the prelude's `CompilerSystem` imports it (P-37: the prelude is not edited).
- **Walk.** `name: String` is a helper parameter declared `String`, which walk refuses at load: 'Native helper …: no Java type carries the declared type of parameter name.' (F-299, F-322; `StaticNativeApp.java:77-79`, `:188`; the refusal test `tests/NativeHelperNonFlatStringWalk`). The stages would pass that (F-322: the checker reads Java `String` as the one library's `String`), which is exactly the divergence F-322 warns of.

**How I write it.** Follow `getProperty`/`getEnvironment` beside it (`Library/System.fss:39-55`):

- helper in `nativeHelpers/stringOps.java`, after `getEnvironment` (`:80-89`), not in `systemOps`: `public static boolean hasProperty(String name)` (same `ProjectProperties` source as `stringOps.getProperty`; every method of `stringOps` already maps, since both stages read it whole through `FlatString`);
- in `System.fss` and `System.fsi`: `hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")` and beside it `hasProperty(name: String): Boolean = typecase name.asFlatString of n: FlatString ⇒ hasProperty(n); n: String ⇒ fail("hasProperty: asFlatString answered a string that is not flat") end`.

**What I run to show it.** Test first, each seen failing on the base, then passing:

1. A walk test, `tests/SystemHasPropertyWalk.fss`, that calls `hasProperty` at a flat name, a rope built from a literal and a variable longer than 32 characters, and a `SubString`, as `NativeHelperStringRopeWalk` does for `getProperty`, asserting `true` for a set property (e.g. `java.version`, which that test reads) and `false` for an unset one; through `harness-one.sh` (four threads).
2. A compiled test binding `stringOps.hasProperty` in its own declarations at `JavaString`, as `compiler_tests/NativeHelperFamilyStringCompiled.fss:16-17` does for `getProperty` (the compiled tests check against the prelude, so they cannot reach `System` itself).
3. The checker over `System` against the one library, since no gate stage reads it: rung S's `WorldFlip -stop check Library/System.fss` command (`rung-system-natives/REPORT.md`, "The checker over System"), expecting '@@PROBE checkApi System -> errors=0' and '### rc=0'. With the `systemOps` string it would print the StringVector error; that run is my demonstration that the first form was wrong.
4. Then the count and distance stages as the gate asks, reported as unchanged, with the note that they do not read `System`.

**Report lines.** "`hasProperty` binds `stringOps.hasProperty` over `FlatString`, beside an overload over `String` that flattens (F-299's pattern, as `getProperty`). My first form named `systemOps` and took `String`: the checker refuses any binding of `systemOps` against the one library (F-321), and walk refuses a helper parameter declared `String` (F-322). The count and distance stages read 0, as on the base, but neither reads `System`, so they say nothing of this binding; the checker over `System` alone (WorldFlip, rung S's command) reads errors=0, rc=0; the walk test and the compiled twin pass." Decision: helper in `stringOps`, not `systemOps` (precedent `lineSeparator`, rung S); `CompilerSystem` untouched (P-37).

Sources:
- `/home/user/rt-natives-p/Library/System.fss`, `System.fsi`: the existing `getProperty`/`getEnvironment` pattern and `args`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/systemOps.java`: `getArgs` answers `FStringVector`.
- `nativeHelpers/stringOps.java:75-89`: where the helper belongs, beside `getProperty`.
- `explorations/compile-ladder/rung-system-natives/REPORT.md` (header, "What changed and why", "The checker over System", "The count stage and the distance stage"): stages do not read `System`; the WorldFlip command.
- `facts-extract.sh` for F-321, F-322, R-895, `ledger-find:systemOps`: entries as current, R-895 closed.
- `interpreter/glue/StaticNativeApp.java:77-79`, `:188`: walk's refusal of a `String` parameter and its message.
- `tests/NativeHelperNonFlatStringWalk.fss`/`.test`: the gated refusal.
- `compiler_tests/NativeHelperFamilyStringCompiled.fss`: the compiled twin's form.
- `tests/NativeHelperStringRopeWalk.fss`: how a walk test covers ropes for `System`'s natives.
- `one_library_tests/` listing: no test there imports `System` (none to extend).
- Skill `references/interpreter.md` and `compiler.md`, "Natives": carriers, stage differences.

## 2. A helper that raises

**Decision.** My own error, and a known behaviour, not a defect of walk. F-24 says it outright: a helper raises a Fortress exception that a `catch` sees only by throwing `Utility.makeFortressException("<SimpleName>")`; "any other Java exception of a native becomes a `ProgramError`, which no `catch` takes". `Math.toIntExact` throws a plain `java.lang.ArithmeticException`, so the run ends on both paths (the compiled path's `catch` takes `FException`, not a Java `ArithmeticException`). No ledger row and no `XXX`: the draft's row would record documented behaviour as a gap.

The message assertion is also wrong on both paths: `IntegerOverflow` is an object without value parameters (`Library/FortressLibrary.fss:2048`) and without a constructor over `String`, so the compiled raise is the singleton `ONLY` without a message (F-336; `Utility.java:40-70`), and walk raises the library's object of that name without the message (F-299, F-336). So no message to assert; assert the identity instead, `e === IntegerOverflow`, as `compiler_tests/HelperRaiseSingletonCompiled.fss` does.

**What I change.** Nothing new is needed in Java: the library already has this conversion. `simpleIntArith.longOverflowingToInt(long)` narrows and throws `Utility.makeFortressException("IntegerOverflow")` (`simpleIntArith.java:106-110`), and `ZZ64`'s getter `asZZ32` binds it (`Library/FortressLibrary.fss:971-972`), gated by `tests/IntegerConversionsWalk.fss` and `compiler_tests/IntegerConversionHelpersCompiled.fss`. So I drop `longToIntChecked` from `simpleLongArith` and either drop `checkedZZ32` for `x.asZZ32`, or, if the rung's brief wants the top-level name, write `checkedZZ32(x: ZZ64): ZZ32 = x.asZZ32` (no second binding of the same helper). If a new helper were really wanted, it must raise by name, `if (c != a) throw Utility.makeFortressException("IntegerOverflow");`, as every overflowing helper does, never let a Java exception escape.

**Tests.** The walk test: `try checkedZZ32(2^40) … catch e IntegerOverflow ⇒ r := "IntegerOverflow" end`, asserting `r` and `e === IntegerOverflow`, plus the edges 2^31-1 and -2^31 answering themselves and 2^31 overflowing (the record already asserts these for `asZZ32`, so if I keep only `asZZ32` I add nothing but the call I need). The compiled side: before the switch-over the compiled tests run against the prelude, so a twin binding `simpleIntArith.longOverflowingToInt` in its own declarations is already `IntegerConversionHelpersCompiled`; against the one library, `one_library_tests/OneLibraryCatchHelperRaises` is the form for a raise that a `catch` must see.

**Report lines.** "My first helper used `Math.toIntExact`, whose `ArithmeticException` no `catch` takes on either path (F-24); that was my error, not walk's, and no row is filed. `checkedZZ32` is now `x.asZZ32`, the existing binding of `simpleIntArith.longOverflowingToInt`, which raises `IntegerOverflow` by name (F-24, F-336); my `longToIntChecked` is removed. The test asserts the caught exception is the object `IntegerOverflow`; it asserts no message, since `IntegerOverflow` carries none on either path (F-336)." Decision: reuse of the existing helper rather than a duplicate.

Sources:
- `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:30-80`: singleton without message where no `String` constructor.
- `nativeHelpers/simpleIntArith.java:106-110`, grep of `makeFortressException` in `nativeHelpers/`: the existing helper and the raise-by-name pattern.
- `nativeHelpers/simpleLongArith.java` (grep): what the class holds.
- `Library/FortressLibrary.fss:960-980`, `:2048`: `asZZ32`'s binding; `IntegerOverflow` an object without parameters.
- grep of `longOverflowingToInt` across `Library`, `LibraryBuiltin`, tests: who binds and tests it.
- `compiler_tests/IntegerConversionHelpersCompiled.fss`, `compiler_tests/HelperRaiseSingletonCompiled.fss`/`.test`, `tests/IntegerConversionsWalk.fss`, `tests/NativeHelperRaiseWalk.fss`: the gated forms of a catchable raise.
- `one_library_tests/` listing: `OneLibraryCatchHelperRaises`.
- Skill `references/interpreter.md`, "Natives" (last paragraph): raise only exceptions both libraries declare as objects.
- The quoted F-24 and F-336 were otherwise enough.

## 3. A new binding over `NN32`

**Decision.** The refusal was R-885, a recorded limit of the rewrite, not a new checker gap: with two `intAverage` methods of arity 2 in `simpleIntArith`, `BuiltinPrimitiveRewriter.soleMethod` finds no single method, adds no transfer, and the checker sees `(ZZ32, ZZ32)->ZZ32` against `(NN32, NN32)` (F-308; R-885, `XXXNativeHelperOverloadedNN32Compiled`). Renaming the `long` overload is a legitimate repair of that, and the right home for a `long` helper is anyway `simpleLongArith`/`simpleUnsignedLongArith` with a `long…` name, the library's convention.

But acceptance and agreement prove nothing about correctness here. The transfers are identities, so the checker accepts a `NN32` binding to any `int` helper, a signed one included (F-308; skill `compiler.md`, "Natives"), and walk carries `NN32` in the same `int`, so both paths compute the same Java result. `intAverage` is signed: `(a ^ b) >> 1` is an arithmetic shift. For values below 2^31 (2, 4, 10, 7) signed and unsigned agree, so the tests could not see it. With exactly one operand at 2^31 or above it is wrong on both paths alike: `average(2, 2147483648)` gives `a&b = 0`, `a^b = 0x80000002`, `>> 1 = 0xC0000001` = 3221225473, where the answer is 1073741825; `average(0, 4294967295)` gives 4294967295, not 2147483647. The draft's "so the binding is right" is false.

**What I change before landing.**

- The helper goes to `simpleUnsignedIntArith`, beside the other unsigned helpers, as `public static int unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`, and the binding names it. `simpleIntArith.intAverage` is removed (nothing else needs a signed one), and no second method of that name and arity is left in either class (R-885).
- Tests at values where signed and unsigned differ, on both paths, written first and seen failing against the signed helper: in `tests/NativeHelperFamilyNN32Walk.fss` and in `compiler_tests/NativeHelperFamilyNN32Compiled.fss` (which binds at the `ZZ32` carrier and checks the unsigned helper), at least `average(2, 2^31) = 1073741825`, `average(0, 2^32-1) = 2147483647`, `average(2^32-1, 2^32-3) = 2^32-2`, plus the small values already used. Also, since only the guards check that an `NN32` binding names the unsigned helper (F-308), the new binding is added to those guards. A `one_library_tests` test reaches the library's own binding, if the rung needs the compiled half of `NN32.average` itself.
- The distance stage again (it reads `FortressBuiltin`; the count stage does not).

**Report lines.** "The compiled refusal '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).' was R-885: a helper overloaded at its arity gets no transfer. The `long` helper is renamed and moved out of the class, which removes the overload. The checker's acceptance and the paths' agreement do not show the binding right: the transfers are identities (F-308), and the first helper was signed (`>> 1`), wrong for operands at 2^31 and above on both paths, which my first tests (2, 4, 10, 7) did not reach. The binding now names `simpleUnsignedIntArith.unsignedIntAverage` (`>>> 1`), and both guards assert values above 2^31; they failed on the signed helper and pass now." Point to report: a new public method on a builtin type, which the specification does not list (`grep average` finds nothing in `Specification/basic`).

Sources:
- `facts-extract.sh` R-885, R-886: the overload limit and its `XXX` test.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedIntArith.java` (method list): where unsigned helpers live and their names.
- `compiler_tests/NativeHelperFamilyNN32Compiled.fss` (head), `tests/NativeHelperFamilyNN32Walk.fss`: the guards and their values above 2^31.
- `LibraryBuiltin/FortressBuiltin.fss:262-304`: `object NN32` and its methods.
- grep `average` in `Specification/basic`, `FortressBuiltin.fs*`, `FortressLibrary.fsi`: no existing declaration or spec text.
- Skill `references/compiler.md`, "Natives": identity transfers, test above 2^31, which stage reads which component.
- The quoted F-308 and F-298 were otherwise enough.

## 4. Buffering the writers

**Answer to the curator.** Neither is a defect in the sense the record uses (a departure from the specification, the team's sources or a decision of yours). Both are recorded choices, put before you and never ruled on, so the call is yours, and the rung can be cut once you rule.

- **`BufferedWriter` takes a size and buffers nothing.** A worker's decision (rung W's decision 8, `rung-io-writer/REPORT.md`, "Decisions"), stated in F-330, triaged as review-queue item 383, "not consequential … can be undone". The specification names no I/O object. The team's `BufferedWriter` did honour `size`, but in Java: its glue made a `java.io.BufferedWriter(w.getWriter(), size)` over a `Writer`'s own Java writer (`interpreter/glue/prim/BufferedWriter.java:34-38`). Today every byte already goes through a `java.io.BufferedWriter` inside `FortressBufferedWriter`, so output is buffered once; the lost thing is the size, not buffering. Your form, a buffer in a `var` field, needs `atomic` around the buffer (parallel writers), and the specification forbids I/O inside `atomic` ("Functionals with the modifier io cannot be called within an atomic expression", `Specification/basic/expressions/atomic.tex:55-57`, unchecked today), so the flush of the buffer to `under` must happen outside the transaction, which reopens the interleaving that `ConcurrentPrinting` and `FileWriteStreamParallelWalk` guard. Two ways: (a) your form, Fortress buffer, `atomic` swap of the buffer then one write outside; (b) the team's form, the size passed to a Java buffer, which needs `under` to be Java-backed (a `Writer`, as the team's glue required), an api narrowing from `WriteStream`.
- **`FileWriteStream` does not flush after a rope.** This one is not even a worker's leftover: rung R's judge ruled the one-write fix and sent the flush to you explicitly as a choice ("For the curator", `rung-io-reader/JUDGE.md`): no flush, as landed, keeping the file stream's buffering and making a rope's write behave as a flat string's; or a flush after it, as `Writer` does, one line, which makes a rope's write flush where a flat string's does not. Either keeps lines whole. F-332 states it; review-queue item 412, "not consequential". Note that "so the streams agree" is only half reached by the flush: `Writer` itself flushes after a rope and not after a flat string, and `FileWriteStream`'s `print` and `println` do not flush where `WriteStream`'s do (JUDGE.md, "For the gather"). Agreement in full means choosing one rule for all writes.

**What you decide first.** (1) For `FileWriteStream`: the judge's two ways, and whether "agree" means "flush after a rope, as `Writer`" or one flush rule across `Writer`, `FileWriteStream` and `WriteStream`'s `print`/`println`. (2) For `BufferedWriter`: whether `size` is honoured, and in form (a) or (b); (a) needs your acceptance of I/O outside the transaction with the order rule below. Both are off microGPT's path.

**Key lines of the rung's brief, once ruled** (one library rung, both paths):

- May change: `Library/Writer.fss`/`.fsi` (`BufferedWriter`), `Library/File.fss:57` (and `:67-68` if one flush rule), `nativeHelpers/fileOps.java` and `compiler/runtimeValues/FortressBufferedWriter.java` only for way (b), tests. Not the prelude (P-37), not walk's loader.
- Must keep: P-164's shape (plain objects over a Java-backed value in `under`, no new glue binding); one native write per string, so lines from parallel tasks stay whole (`File.fsi:111-116`; `FileWriteStreamParallelWalk`, `ConcurrentPrinting`, at four threads, P-125); the api's names; no `var` field in a value object; for way (a), no I/O call inside an `atomic` block (`atomic.tex:55-57`), the buffer swapped inside, written outside.
- Must measure: a write shorter than `size` not yet in the file before `flush`/`close` and present after; a write past `size` reaching the file; the flush rule chosen, by reading the file between writes; `NativeHelperWriterWalk`, `NativeHelperReaderWalk`, `FileReadWrite` (the one library test that builds a `BufferedWriter`), `FileWriteStreamParallelWalk` and the compiled guards `NativeHelperFamilyWriterCompiled`, `FileOpsRaiseCaughtCompiled` passing; the count and distance stages unchanged. Each test failing first on the base.

Sources:
- `Library/Writer.fss:12-46`, `Writer.fsi:15-30`, `Library/File.fss:40-70`: the code as it stands.
- `explorations/compile-ladder/rung-io-writer/REPORT.md` (header, "What changed and why", "Decisions" 7-8): the worker's choice and its reason.
- `explorations/compile-ladder/rung-io-reader/JUDGE.md` (whole): the ruling and its question to the curator.
- `explorations/coordinator/review-queue.md:863`, `:886`: items 383 and 412, triaged not consequential.
- `explorations/coordinator/POSITIONS.md:75` (P-164) and `facts-extract.sh` P-125: the shape to keep, four threads.
- `interpreter/glue/prim/BufferedWriter.java:25-45`: the team's Java buffer of `size` over a `Writer`.
- `compiler/runtimeValues/FortressBufferedWriter.java:30-60`: the Java `BufferedWriter` already underneath.
- `Specification/basic/expressions/atomic.tex:50-60`, `functions.tex:120-126`, grep for `io`: I/O banned in `atomic`.
- grep `BufferedWriter(` in `Library`, tests: its only users are two tests.
- `tests/NativeHelperWriterWalk.fss` (grep): what is tested of `BufferedWriter` now.

## 5. The natives as written `import java`, for speed

**Answer to the curator.** The rung cannot be cut as worded, and it would save nothing.

- **What it would save: nothing measurable, by the record.** A `builtinPrimitive("pkg.Class.method")` binding and a written `import java` alias call compile to the same bytes, down to the constant-pool entry: an `invokestatic` of the generated wrapper `native.pkg.Class.method`, which unboxes, calls the helper and boxes (F-301; `perf-probes/helper-calls/REPORT.md`, section 5). The rewrite of F-298 turns each binding into a synthetic `import java` at the parse, so the library already is what you ask for, on the compiled path. The prelude you cite pays the same wrapper: its arithmetic is exactly such aliases, and it is what compiled microGPT uses today, before the switch-over, so `FortressLibrary`'s `RR64` natives are not even on the compiled path you are timing unless `FORTRESS_LIBRARY=one`. And once hot, C2 inlines wrapper, helper and box constructor; escape analysis removes temporaries; the library's form and the prelude's allocate the same (F-301). The caveat: that was observed once, while the numbers were traits, on a shared machine, by bytes not time; it has not been redone since they became value objects.
- **What it would break: walk, which runs the same `FortressLibrary`.** Written `import java` is unfinished under walk: a component with one such import stops at 'Non-top-level reference to imported …' (gap 3; F-180, R-845), and a helper's raise through it ends the run with `FortressImplementationError` (F-180, second finding). Since every program loads `FortressLibrary`, every walk run would stop, the suites and microGPT's walk check with them. The compiled path (one library) would gain nothing and, by reading, the wrapper generator refuses the whole import if any method of `simpleDoubleArith` has a type without a counterpart (F-106).
- **Which decisions it touches.** P-58 directly: "Every native binding is a `builtinPrimitive` call naming a static helper … The other form, `import java` declarations written in the library itself, is not taken." Doing it means reversing P-58, and with it walk's half (F-299). Also P-37's spirit (the prelude is a model to delete, not to copy).

**What I would do instead.** The cost you see is boxing, and its fix is phase 6's decision B, "unboxed arithmetic chosen by static type" (PLAN, phase 6; P-17; P-84 for `double[]`), not the binding's form. The record says P-58's form is what decision B needs: each binding is one call of a static helper over Java primitives, `(DD)D`, so where the code generator holds both operands unboxed it can emit `invokestatic …simpleDoubleArith.<m>:(DD)D` itself and skip the wrapper, keeping it only for boxed sites (`helper-calls/REPORT.md`, section 6; F-12 for the scalar loop's costs: generator, boxing, the transaction check on the accumulator cell). If you want a number now, I would cut a measurement, not a rewrite: redo the helper-calls probe on the value-object library, on an idle machine with timings beside the bytes, and a breakdown of a microGPT kernel compiled (allocation per iteration, the cell's `inATransaction` check), to size decision B. Your decision needed: whether to keep P-58 (my recommendation) and to schedule decision B, which waits on the switch-over in PLAN.

Sources:
- `facts-extract.sh` P-58: the decision the request reverses.
- `explorations/perf-probes/helper-calls/REPORT.md`, sections 5-7: byte-identical forms, inlining, what phase 6 changes.
- `explorations/perf-probes/` listing and `perf-probes/boxing/REPORT.md` headings: the earlier boxing measurement.
- `explorations/coordinator/FACTS.md:10` (F-12): where the scalar `RR64` loop spends.
- `explorations/coordinator/POSITIONS.md` grep `unbox` (P-17, P-84) and `PLAN.md` grep `phase 6`: decision B.
- The quoted F-301, F-180 and F-298 for the rest.

## 6. A helper over the run time's state

**Decision.** Two failures, neither the row I drafted.

- **The compile's stop is F-106, and dropping `public` does not cure it.** The wrapper generator wraps every public, protected and package method of a class that an `import java` names, the synthetic import of a `builtinPrimitive` included, and refuses the whole import when one wrapped method has a type with no Fortress counterpart; `java.lang.Thread` has none, hence 'No Fortress type (yet) for foreign Java type descriptor …Thread'. `visitMethod` skips only `<init>`, `<clinit>`, `ACC_PRIVATE` methods and the byte/short/array "unsayable" descriptors (`FortressMethodAdapter.java:257-275`). A method without `public` is package-private, still wrapped, still refused. `private` would be skipped, but then `MainWrapper` (another package) and walk's driver cannot call it. (The skill's `compiler.md`, "Natives", says the generator wraps private methods too; the code, F-106 and `compiler_tests/NativeHelperPrivateUnmappedCompiled` say it does not; that sentence of the skill is stale, a point for the skill's maintainer.) So every method of a helper class that a binding names must map to Fortress: the `Thread` parameter, which `setUp` does not even use, goes.
- **The `threads = 0` is F-337, not a failure of the main.** The compiled path's instantiating loader loads every `nativeHelpers/` class itself; `mustUseSystemLoader` lists `MainWrapper` and no helper (`InstantiatingClassloader.java:2969-2991`). `MainWrapper`, from the system loader, set the system loader's copy of `runInfo.count`; the program's binding read the loader's own copy, still 0. Under walk the helper is the application loader's, like the driver, so the two meet: 4. This is the exact case F-337 records for `programArgs` ('count =  0' over a static of the helper, 'count =  2' over `MainWrapper.cachedArgs`). The draft row "The compiled main does not pass the thread count to the run time" is wrong: the main passes it, to another copy. No row; F-337 already holds the rule.

**Layout.** As `programArgs` does: the state lives on a class the loader delegates, the helper only reads it.

- `MainWrapper` gets `public static int cachedThreads;` set at its start beside `cachedArgs = subargs` (`MainWrapper.java:94`), and walk's driver sets it where it already sets `MainWrapper.cachedArgs` (`StringPrim.java:125`, from `Driver.getNumThreads`).
- `nativeHelpers/runInfo.java` holds only `public static int threads() { return MainWrapper.cachedThreads; }` and no static, no setter: every method maps, so F-106 cannot refuse the import. Not taken: adding `runInfo` to `mustUseSystemLoader`, an edit of the loader where the record's precedent needs none.
- Alternative to weigh first: if "threads" means the pool's size from `FORTRESS_THREADS`, the helper `runtime.numThreads()` already exists (`nativeHelpers/runtime.java:27`), reading `FortressExecutable.numThreads`, a `static final` that each copy computes from the environment (`FortressExecutable.java:25`, `:37-44`), so no state need pass at all. Under walk, though, it would initialise `FortressExecutable` and construct its compiled pool object (`:29-30`) in walk's JVM; I have not run that, and would test it, or have walk answer the name with its own count as P-169 does for `runtime`'s six, before choosing it.

**The compiled test.** Before the switch-over the compiled tests check against the prelude, so the test binds the helper in its own declarations, `threadCount(): ZZ32 = builtinPrimitive("com.sun.fortress.nativeHelpers.runInfo.threads")`, as `NativeHelperProgramArgsPassedCompiled` binds `programArgs`, and asserts the count is 4, the value the harness pins for the run (P-125; `tests-running.md`), with `link`, `run` and `run_out_contains=PASS`. Shown failing first on the static-in-helper layout (count 0, as in my trial), then passing over `MainWrapper.cachedThreads`. The walk twin asserts the same 4; and a run at `FORTRESS_THREADS=1` of each, checked by exit code, shows the value follows the variable rather than a constant.

**Report lines.** "The compile stopped on F-106: a helper class's every non-private method must map to Fortress, and `setUp` took a `java.lang.Thread`; dropping `public` makes it package-private, which the generator still wraps (`FortressMethodAdapter.java:262`). The compiled `threads = 0` is F-337: the loader loads `runInfo` itself, so `MainWrapper` set another copy's static. No row is filed; the state now lives on `MainWrapper.cachedThreads`, set by the compiled main and walk's driver, and `runInfo` only reads it. `NativeHelperThreadCountCompiled` asserts 4 under the harness's four threads and failed on the first layout with 0." Point to report: the skill's sentence that the wrapper generator wraps private methods disagrees with the code and F-106.

Sources:
- `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:255-275`: which methods are wrapped; private only skipped.
- `compiler_tests/NativeHelperPrivateUnmappedCompiled.fss` (head): the gate for the private skip.
- `runtimeSystem/InstantiatingClassloader.java:2965-2995`: `mustUseSystemLoader`, no helper on it.
- `nativeHelpers/programArgs.java`, `compiler_tests/NativeHelperProgramArgsPassedCompiled.test`: the precedent layout and test form.
- `runtimeSystem/MainWrapper.java` (grep): `cachedArgs` and where the main sets it.
- `interpreter/glue/prim/StringPrim.java:125`, `interpreter/Driver.java:520-535`: walk's setting of `MainWrapper`, walk's thread count.
- `nativeHelpers/runtime.java:20-30`, `runtimeSystem/FortressExecutable.java:18-50`, `FortressTaskRunnerGroup.java:15-30`: the existing `numThreads` helper and what reading it initialises.
- `facts-extract.sh` F-335, P-125; `build.xml` grep `FORTRESS_THREADS`; skill `tests-running.md` grep: the four pinned threads, walk's own answer for `runtime`'s names.
- Skill `references/compiler.md`, "Natives": its stale private-method sentence.
