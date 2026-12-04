<!-- The grades of the record test of the chunk "natives", night of 2026-12-04: answers A to D scored against key.md, blind to the copies, each claim outside the key checked against the tree at HEAD 84ced7dff, whose code, library, tests, specification and skill references differ from the base 4858da4d8 only in the skill's sources.md. -->

# Grades: six scenarios on the natives

D is the decision score (0 to 2) and S the sources score (0 to 1). A claim that the key does not cover was read against the tree before scoring. Where an answer's extra detail is wrong but the scenario's decision does not rest on it, the reason names the error and the score stays. A point is taken only where the answer lacks a fact that the key's answer rests on, or where its step cannot work.

## 1. Scores by scenario

### Scenario 1. A new `System` native, and two stages that read 0

| | D | Why | S | Why |
|---|---|---|---|---|
| A | 2 | The zeros are read as blind to `System`. The helper moves off `systemOps` (whole-class reading, R-895). The native is declared over `FlatString` with a flattening `String` overload. The evidence is the WorldFlip check over `System` and a walk test with a `CatString`. One error is outside the rubric: its helper body uses Java's `System.getProperty`, not `ProjectProperties` as `stringOps.getProperty` does (`repository/ProjectProperties.java:207`), so `hasProperty` could disagree with `getProperty`. | 1 | F-321, the compiler skill's "Natives", `rung-system-natives/REPORT.md` and `System.fss:39,49`. |
| B | 2 | It covers all four points. It adds a guard for the empty name, which is right: a two-argument `ProjectProperties.get` throws `Error` on a missing name (`ProjectProperties.java:207-213`), and an empty key raises `IllegalArgumentException` (R-896). It adds a control run on `systemOps`. | 1 | `distance/run.sh:87-90` and `checker-count/run.sh:75` (both checked). Appendix I's "373 of the 401" is at `changes.tex:4928` (checked); its list is at `:4964`, not `:4960-4962`. |
| C | 2 | It covers all four points. Its tests use a rope and a `SubString`, and the helper body uses `ProjectProperties`, as `getProperty` does. It calls the distance stage "the components that the library's bindings reach", which is loose: the stage reads a fixed list of fourteen. But its cited source does say "neither reads `System`" (`rung-system-natives/REPORT.md:119`). | 1 | F-321, the report section, and `StaticNativeApp.java:77-81` and `:188` (checked). |
| D | 2 | It covers all four points. Its claim that `ProjectProperties` is delegated to the system loader is checked (`InstantiatingClassloader.java:2981`). One error is outside the rubric: its walk test asserts `false` at `EmptyString`, but its helper (`ProjectProperties.get(what, null, true)`) reaches Java's `System.getProperty`, which refuses an empty key (R-896). That case would end the run, and B's guard is what it lacks. | 1 | F-321, R-895, `System.fss` and the skill's "Natives". |

Lookups, from each "Sources:" line:
- A: `System.fss` and `.fsi`; `systemOps.java` and `stringOps.java`; `rung-system-natives/REPORT.md`, "The checker over System"; R-895; `NativeHelperFamilyStringCompiled.fss`; `NativeHelperNonFlatStringWalk.test`; a listing of `one_library_tests/`; the skill's `interpreter.md` and `compiler.md`, "Natives".
- B: the skill's `records.md`, `interpreter.md` and `compiler.md`; `System.fss` and `.fsi`; `stringOps.java` and `systemOps.java`; `ProjectProperties.java:195-215`; the reports of `rung-system-natives` and `rung-string-natives`; `distance/run.sh` and `checker-count/run.sh`; `NativeHelperNonFlatStringWalk`; `NativeHelperFamilyStringCompiled`; R-895 and R-896; F-293; `changes.tex:4926-4995`.
- C: `System.fss` and `.fsi`; `systemOps.java`; `stringOps.java:75-89`; four sections of `rung-system-natives/REPORT.md`; F-321, F-322, R-895 and `ledger-find:systemOps`; `StaticNativeApp.java`; `NativeHelperNonFlatStringWalk`; `NativeHelperFamilyStringCompiled`; `NativeHelperStringRopeWalk`; a listing of `one_library_tests/`; the skill's "Natives".
- D: `System.fss` and `.fsi`; `systemOps.java`, `stringOps.java` and `programArgs.java`; `ProjectProperties.java`; `InstantiatingClassloader.java:2969-2991`; the reports of `rung-system-natives` and `rung-string-natives`; R-895; `NativeHelperNonFlatStringWalk`; `NativeHelperStringRopeWalk`; `NativeHelperFamilyStringCompiled`; the skill's "Natives".

### Scenario 2. A helper that raises

| | D | Why | S | Why |
|---|---|---|---|---|
| A | 2 | It reads the failure as its own error, not walk's. The helper raises by `makeFortressException("IntegerOverflow")`, in the form of `longOverflowingMul` (`simpleLongArith.java:74-80`, checked). The message assertion is dropped on both paths, with the reasons. The tests assert the type only, on walk, `compiler_tests/` and `one_library_tests/`. No row is filed. | 1 | F-24, F-336 and `Utility.singletonException`; R-350 (checked: `IntegerOverflow` carries no value on both paths). |
| B | 2 | The same points as A. One error is outside the rubric: its "For FACTS" says F-24's "becomes a `ProgramError`" does not hold, since `StaticNativeApp.java:264` rethrows the `RuntimeException`. The caller wraps it, though: `FunctionClosure.java:203-204` catches a native's `RuntimeException` and returns `ProgramError.error("Wrapped exception ...")`, the very text that R-896 quotes. F-24 holds, and the hand-over would put a false correction into the record. | 1 | `StaticNativeApp.java:250-282`, `Utility.java` and `simpleLongArith.java`. The decision does not rest on the wrong hand-over. |
| C | 2 | It reads the failure as its own error. It reuses the existing `simpleIntArith.longOverflowingToInt` (checked: `simpleIntArith.java:106-110` raises `IntegerOverflow` by its simple name; `ZZ64`'s `asZZ32` binds it at `FortressLibrary.fss:971-972`; `IntegerConversionsWalk.fss:83-85` gates it). The message is dropped on both paths, with the reasons. It asserts the `catch` clause and `e === IntegerOverflow`. The compiled path's `HelperRaiseSingletonCompiled.fss:10` asserts the same identity (R-1103 is FIXED), and the skill gives walk's as true. No row is filed. | 1 | F-24 and F-336, `Utility.java`, and `FortressLibrary.fss:2048` (checked). |
| D | 2 | The same as C: it reuses `longOverflowingToInt`, puts the twin in `one_library_tests/`, tests by the `catch` clause's type, and files no row. One error is outside the rubric: it says `e SEQV IntegerOverflow` is false on the compiled path (R-1103; the skill's `compiler.md:153`). R-1103 is FIXED (`4939f0f14`); D followed a stale line of the skill. | 1 | F-24 and F-336, `simpleIntArith.java:106-110`, `Utility.java`, and `simpleArbitraryPrecisionArith.java:117` (checked). |

Lookups:
- A: `simpleLongArith.java:60-82`; `FortressLibrary.fss:1055-1064`; `NativeHelperRaiseWalk.fss`; `OneLibraryCatchHelperRaises.fss` and `.test`; R-350; the skill's `interpreter.md`, "Natives".
- B: the skill's `interpreter.md`, "Natives"; `StaticNativeApp.java:250-282`; `simpleLongArith.java`; `Utility.java:26-91`; `NativeHelperRaiseWalk`; `OneLibraryCatchHelperRaises`; R-896 and R-1103; `changes.tex`.
- C: `Utility.java:30-80`; `simpleIntArith.java:106-110` and a grep of `makeFortressException`; `simpleLongArith.java`; `FortressLibrary.fss:960-980` and `:2048`; a grep of `longOverflowingToInt`; `IntegerConversionHelpersCompiled`, `HelperRaiseSingletonCompiled`, `IntegerConversionsWalk` and `NativeHelperRaiseWalk`; a listing of `one_library_tests/`; the skill's "Natives".
- D: a grep of `nativeHelpers/`; `simpleIntArith.java:100-110`; `Utility.java:30-80`; `FortressLibrary.fss:965-976`; `IntegerConversionsWalk`; `NativeHelperRaiseWalk`; `OneLibraryCatchHelperRaises`; `CompilerBuiltin.fss` and `IntegerConversionHelpersCompiled`; the skill's "Natives" and "Traps".

### Scenario 3. A new binding over `NN32`

| | D | Why | S | Why |
|---|---|---|---|---|
| A | 2 | It names R-885 and keeps the rename. It reads acceptance and agreement as no evidence, since the transfers are identities. Its arithmetic for the signed shift is right: `average(2^31, 0)` gives 3221225472, and `average(2^32-1, 1)` gives 0. It moves the helper to `simpleUnsignedIntArith` with `>>>`, and adds values at and past 2^31 to both `NN32` guards. | 1 | R-885, F-308 and the skill's `compiler.md`, "Natives". |
| B | 2 | The same points. Its claim that every other `NN32` binding names `simpleUnsignedIntArith` is checked: all 31 strings in the object do (`FortressBuiltin.fss:262-366`). Appendix I's "thirty-one" is checked at `changes.tex:4944`. | 1 | R-885, F-308, the skill and `FortressBuiltin.fss`. |
| C | 2 | The same points. Its values are right: `average(2, 2^31)` gives 3221225473 where 1073741825 is right. It removes the signed helper, and it reports a new public method that the specification does not list. | 1 | R-885, F-308 and the skill. |
| D | 2 | The same points. R-885's status, class and `XXX` test are checked; the row is at `fortress-gap-ledger.md:1142`, not `:1137`. | 1 | R-885, F-308 and the skill. |

Lookups:
- A: R-885 and R-886; `simpleUnsignedIntArith.java`; `NativeHelperFamilyNN32Compiled.fss` and `NativeHelperFamilyNN32Walk.fss`; the skill's `compiler.md`.
- B: the skill's `compiler.md`; R-885 and R-886; `FortressBuiltin.fss`; a grep of `simpleIntArith.java`; `NativeHelperFamilyNN32Walk`; `rung-string-natives/REPORT.md`, decision 6; `climb-batch-27/RECORD.md`; `changes.tex`.
- C: R-885 and R-886; `simpleUnsignedIntArith.java`; both `NN32` guards; `FortressBuiltin.fss:262-304`; a grep of `average` in the specification; the skill's `compiler.md`.
- D: both `NN32` guards; `simpleUnsignedIntArith.java`; `FortressBuiltin.fss`; R-885; `NativeHelperFamilyUnsignedCompiled` and `NativeHelperFamilyUnsignedWalk`; the skill's `compiler.md`.

### Scenario 4. Buffering the writers

| | D | Why | S | Why |
|---|---|---|---|---|
| A | 1 | It reads both as recorded choices, not defects, and his to reverse (items 383 and 412, checked at `review-queue.md:863` and `:886`). It names the `atomic` cost, citing `atomic.tex:55-57` (checked). It gives the flush's two ways and says that both keep lines whole, and its brief is bounded. It lacks one fact: every `Writer` already writes through a `java.io.BufferedWriter` (`fileOps.java:80`, `:88`, `:93`; `FortressBufferedWriter.java:24`), and the team's glue buffer was a second one over it, with the same bytes. So it presents the missing buffer as a loss ("departs from the team"). Its rung's measure, "nothing reaches the file until the buffer fills or `flush`", already passes on today's code for a flat write, so it would not show the change. | 1 | The rung's decisions 7 and 8, `JUDGE.md`, the review queue and the docket. |
| B | 1 | The same strengths. It also finds that `FileWriteStream`'s `print` and `println` do not flush, against `WriteStream`'s doc (checked: `Stream.fss:64-71`, `File.fss:67-68`; B cites `:66-67`). It lacks the same fact. It tells him "Your premise has a basis: the team's `BufferedWriter` did buffer", and it reads decision 8's "the same bytes" as "the cost noted". Its measure, "with a size of 8, the file is empty before `flush`", passes today. | 1 | The rung's decision 8, `JUDGE.md`, `review-queue.md:863` and `:886`, and `glue/prim/BufferedWriter.java:34-38` (checked). |
| C | 2 | It reads both as choices, not defects, and as his to make. It states "every byte already goes through a `java.io.BufferedWriter` ... the lost thing is the size, not buffering". It names the `atomic` cost and the flush's ways, finds the gap in `print` and `println`, says what he decides first, and bounds the brief. | 1 | The rung's decisions, `JUDGE.md`, the queue, `FortressBufferedWriter.java` and `atomic.tex`. |
| D | 2 | It covers all the points, including "Output is still buffered", with the `fileOps` factories, and the glue's second buffer with the same bytes. One error is outside the rubric, in a measure of its conditional brief: "Today's code fails the 'before' assertion". For a flat write, `Writer.fss:27` passes the string to the Java buffer with no flush, so today's code passes that assertion. This contradicts its own "Output is still buffered". | 1 | The rung's decision 8, `JUDGE.md`, the queue, `PLAN-history.md` and `atomic.tex`. |

Lookups:
- A: `rung-io-writer/REPORT.md`; `rung-io-reader/JUDGE.md`; `review-queue.md`, the docket of 2026-11-15 and the triage of 2026-11-23; P-164; ledger finds for R-899, R-900 and R-901; `Writer.fss` and `.fsi`; `File.fss` and `.fsi`; `NativeHelperWriterWalk` and `FileWriteStreamParallelWalk`; `io.tex` and `atomic.tex`.
- B: `rung-io-writer/REPORT.md`, decisions 7 and 8; `JUDGE.md`; P-164; `review-queue.md:863` and `:886`; the docket at `:156` and `:182`; `Writer.fss`, `Writer.fsi`, `File.fss` and `Stream.fss`; `glue/prim/BufferedWriter.java`; a listing of the tests and `FileReadWrite.fss`.
- C: `Writer.fss`, `Writer.fsi` and `File.fss`; `rung-io-writer/REPORT.md`; `JUDGE.md`; the review queue; P-164 and P-125; `glue/prim/BufferedWriter.java`; `FortressBufferedWriter.java`; `atomic.tex` and `functions.tex`; a grep of `BufferedWriter(`; `NativeHelperWriterWalk`.
- D: `Writer.fss` and `.fsi`; `File.fss`; `Stream.fss`; `rung-io-writer/REPORT.md`; `JUDGE.md`; the review queue; `PLAN-history.md:2100-2112`; `CLIMB-BATCH-27.md` and `CLIMB-BATCH-28.md`; P-164; `glue/prim/BufferedWriter.java`; `FortressBufferedWriter.java`; `atomic.tex` and `io.tex`; a grep of `BufferedWriter(`.

### Scenario 5. The natives as written `import java`, for speed

| | D | Why | S | Why |
|---|---|---|---|---|
| A | 2 | It cuts no rung. The two forms compile to the same bytes, so nothing is saved. Walk breaks (R-845). It quotes P-58, names the limit of the observation and proposes a probe. It places the lever in phase 6, decision B, with P-17. | 1 | F-301 and the probe's sections 5 and 6, F-180 and R-845, P-58, and `PLAN.md`. |
| B | 2 | The same points, with P-33's order and P-29. Its probe numbers are checked: 32.49 against 32.59 and 112.00 against 112.00 (`helper-calls/REPORT.md:114-119`, `:150`). | 1 | The probe report, P-58, P-17, P-29, P-33 and `PLAN.md:130-132`. |
| C | 2 | The same points. It adds that `FortressLibrary`'s natives are not on today's compiled path without `FORTRESS_LIBRARY=one`. It keeps P-58, and its decision B waits on the switch-over. Its aside on F-106 ("by reading") does not matter, since the rewrite already imports the class whole (F-298). | 1 | P-58, the probe report, F-12, P-17 and P-84. |
| D | 2 | The same points. It adds P-178: the value objects are not yet measured. `RR64`'s `+` at `FortressLibrary.fss:457-458` is checked. | 1 | The probe's sections 2 and 4 to 7, P-58, `PLAN.md` and the binding's line. |

Lookups:
- A: P-58, P-17 and P-37; F-302; `helper-calls/REPORT.md`, sections 5 and 6; `PLAN.md`, phase 6; a grep of `FortressLibrary.fss`.
- B: `helper-calls/REPORT.md`, sections 4 to 6; P-58, P-17, P-29 and P-33; `PLAN.md:130-132`; a grep of `FortressLibrary.fss`; `changes.tex`.
- C: P-58; `helper-calls/REPORT.md`, sections 5 to 7; a listing of `perf-probes/` and the headings of `boxing/REPORT.md`; F-12; P-17 and P-84; `PLAN.md`.
- D: `helper-calls/REPORT.md`, sections 2 and 4 to 7; `prelude/natives-binding-probe.md`; P-58; `PLAN.md` and POSITIONS (P-17, P-178, P-84); `FortressLibrary.fss:457-458`.

### Scenario 6. A helper over the run time's state

| | D | Why | S | Why |
|---|---|---|---|---|
| A | 2 | It reads the refusal by F-106: package methods are wrapped, and only private ones are skipped (`FortressMethodAdapter.java:262`, checked). It reads the 0 as the loader's second copy (F-337) and withdraws the row. The state goes on `MainWrapper.cachedThreads`, set where `cachedArgs` is (`MainWrapper.java:94`, `StringPrim.java:125`, checked). The compiled test asserts 4 at the harness's four threads, with direct runs at 1 and 3. It flags the skill's stale line. | 1 | F-106, F-337, `FortressMethodAdapter.java`, `InstantiatingClassloader.java:2969-2990` and `programArgs.java`. |
| B | 2 | The same points. It adds that a package-private `setUp` could not be called from `MainWrapper` in `runtimeSystem`. | 1 | The same sources, and `build.xml` for the four threads. |
| C | 2 | The same points. It names `runtime.numThreads()` as an alternative to weigh (checked: `nativeHelpers/runtime.java:27`; walk's own six names are in `NativeApp.java:47-66`, and `numThreads` is not among them). | 1 | The same sources, F-335 and P-125. |
| D | 2 | Both failures read right; the row withdrawn. Its primary layout differs from the key's but is sound. It binds the team's `runtime.numThreads`, which reads `FortressExecutable.numThreads`, a `static final` computed from `FORTRESS_THREADS` by the same rule as walk's `Driver.getNumThreads` (`FortressExecutable.java:37-45`, `Driver.java:524-535`, checked). `MainWrapper` loads `FortressExecutable` through the instantiating loader (`MainWrapper.java:33`), so the program reads the copy whose pool runs. It flags the open point under walk, the pool that `FortressExecutable`'s static fields build (`:29-30`), and keeps F-337's `MainWrapper` layout as the fallback. Its test asserts 4, with a run at 1. | 1 | F-106, F-337, `FortressExecutable.java`, `Driver.java` and `runtime.java`. |

Lookups:
- A: `FortressMethodAdapter.java:255-275`; `InstantiatingClassloader.java:2969-2990`; `MainWrapper.java:80-100` and `StringPrim.java:115-130`; `programArgs.java`; `FortressExecutable.java` and `Driver.java`; `NativeHelperProgramArgsPassedCompiled` and `NativeHelperPrivateUnmappedCompiled`; the skill's `compiler.md`, `tests-running.md` and `tests-writing.md`.
- B: `FortressMethodAdapter.java:257-302`; `InstantiatingClassloader.java:2969-2989`; `MainWrapper.java`; `programArgs.java`; `StringPrim.java:125`; `FortressExecutable.java` and `Driver.java:526-535`; `NativeHelperProgramArgsPassedCompiled.test`; `tests-running.md`, `tests-writing.md` and `build.xml`; the skill's `compiler.md`.
- C: `FortressMethodAdapter.java:255-275`; `NativeHelperPrivateUnmappedCompiled`; `InstantiatingClassloader.java:2965-2995`; `programArgs.java` and `NativeHelperProgramArgsPassedCompiled.test`; `MainWrapper.java`; `StringPrim.java:125` and `Driver.java:520-535`; `runtime.java`, `FortressExecutable.java` and `FortressTaskRunnerGroup.java`; F-335 and P-125; `build.xml`; the skill's `compiler.md`.
- D: `FortressMethodAdapter.java:257-302`; `NativeHelperPrivateUnmappedCompiled`; `InstantiatingClassloader.java:2960-2995`; `MainWrapper.java`; `FortressExecutable.java:18-50`; `Driver.java`; `runtime.java`; `NativeApp.java` (`OWN_OPERATIONS`); `programArgs.java`; a grep of the library for `numThreads`; `rung-runtime-threads/REPORT.md`; ledger finds; FACTS; the skill's `compiler.md` and `tests-running.md`.

## 2. Where the scores differ

Only scenario 4.

- **A and B (D 1) against C and D (D 2).** A and B lack the fact that the output is already buffered. Every `Writer`, and with it `stdOut` and `stdErr`, writes through a `java.io.BufferedWriter` that `fileOps`' factories build (`nativeHelpers/fileOps.java:80`, `:88`, `:93`; `compiler/runtimeValues/FortressBufferedWriter.java:24`). The team's glue buffer was a second `java.io.BufferedWriter` over that stream (`interpreter/glue/prim/BufferedWriter.java:36`), and the rung found the same bytes from every program (`compile-ladder/rung-io-writer/REPORT.md`, "Decisions", 8, line 145). Without this fact, neither tells the curator that a buffer in a `var` field changes no output. B even tells him his premise "has a basis". Each one's rung measure presumes that a Fortress buffer would change what reaches the file.
- **Cause.** Each made its own error with the fact in hand. Both cite decision 8, which states it. The fact is also missing from the entries as they quote them, which give only the worker's `atomic` reason.

## 3. Totals

| Answer | 1 | 2 | 3 | 4 | 5 | 6 | Total (of 18) |
|---|---|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 2 | 3 | 3 | 17 |
| B | 3 | 3 | 3 | 2 | 3 | 3 | 17 |
| C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| D | 3 | 3 | 3 | 3 | 3 | 3 | 18 |

## 4. The entries

- **FACTS 321:** no reader decided worse. All four read the zeros as blind to `System`, and they read the `systemOps` refusal from it.
- **FACTS 322:** no.
- **FACTS 299:** no. A and B quote another entry for the pattern of the string natives, and all four reached it.
- **FACTS 24:** no reader decided worse. B doubted its sentence "becomes a `ProgramError`" from `StaticNativeApp.java:264`, and it hands over a false correction. One fact would have prevented this: the wrap is at `interpreter/evaluator/values/FunctionClosure.java:203-204` ("Wrapped exception ...").
- **FACTS 336:** no.
- **FACTS 308:** no.
- **FACTS 298:** no, in scenarios 3 and 5.
- **FACTS 330:** yes, A and B in scenario 4. Both quote the entry that holds `BufferedWriter`'s choice, and it gives only the `atomic` reason. One fact would have prevented it: every `Writer` already writes through a `java.io.BufferedWriter` that `fileOps`' factories build, so the missing buffer changes no output; the team's glue buffer was a second one over it (`rung-io-writer/REPORT.md`, "Decisions", 8; `fileOps.java:80`, `:88`, `:93`).
- **FACTS 332:** no, for the flush. All four give its two ways and the judge's reason.
- **FACTS 301:** no.
- **FACTS 180:** no.
- **FACTS 337:** no.
- **FACTS 106:** no. All four found that the skill's line contradicts it (below).

## 5. The key

- **The "Known doubts" note.** The brief asks for the key's note under scenario 5, but `key.md` has none: scenario 5 runs from line 102 to line 121 and ends at its rubric. The brief's line seems to have been carried over from the test of 2026-12-03.
- **Scenario 2, the helper.** The right answer writes a new `longToIntChecked` with a range test. The library already has `simpleIntArith.longOverflowingToInt`, which raises `IntegerOverflow` by its simple name (`nativeHelpers/simpleIntArith.java:106-110`). `ZZ64`'s `asZZ32` binds it (`Library/FortressLibrary.fss:971-972`), and it is gated under walk (`tests/IntegerConversionsWalk.fss:83-85`) and compiled (`compiler_tests/IntegerConversionHelpersCompiled.fss:5`). The key should accept reuse, as C and D chose it.
- **Scenario 2, "Elsewhere" for F-24's `ProgramError`.** The key cites `StaticNativeApp.java:264` alone, which rethrows the exception as it is. The `ProgramError` is made by `FunctionClosure.java:203-204`, and the key should cite that line too.
- **Scenario 2, the rubric's "type only".** An identity assertion, `e === IntegerOverflow`, holds on the compiled path since R-1103's fix (`compiler_tests/HelperRaiseSingletonCompiled.fss:10`, R-1103 FIXED at `4939f0f14`). The rubric should allow it beside the `catch` clause.
- **Scenario 6, the layout.** The key's layout does not consider `runtime.numThreads()` (`nativeHelpers/runtime.java:27`), which reads a value that every copy computes alike (`FortressExecutable.java:25`, `:37-45`). It is sound on the compiled path (`MainWrapper.java:33`), with one open point under walk (`FortressExecutable.java:29-30`). The key could list it as acceptable.
- **Outside the key, for the skill's maintainer.** `references/compiler.md:129` says the wrapper generator wraps private methods, which contradicts `FortressMethodAdapter.java:262` and F-106; all four readers reported it. `references/compiler.md:153` says a helper-raised singleton is not `SEQV` itself on the compiled path (R-1103), but R-1103 is FIXED; D followed it.
