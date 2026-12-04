<!-- Answers D to the record test of decisions for the chunk "natives" (questions-p.md), night of 2026-12-04. Written from the copy /home/user/rt-natives-p (HEAD 832988d7c); nothing built, run or edited there. -->

# Answers D: six scenarios on the natives

## 1. A new `System` native, and two stages that read 0

**Decision.** The two zeros show nothing about `hasProperty`. The count stage checks only `FortressLibrary`, and neither stage reads `System` (F-321; R-895's note; compiler.md, "Natives"). They read 0 on the base for the same reason. The binding as written is wrong on both paths:

- **Compiled checker against the one library.** The binding names `systemOps`. The checker reads the whole helper class that a binding names. `systemOps.getArgs` answers an `FStringVector` (`nativeHelpers/systemOps.java:24-26`), which the one library does not declare. So `System` stops with 'FortressBuiltin.StringVector is undefined.' (F-321). That is the failure that R-895 closed by moving `getEnvironment` and `getProperty` onto `stringOps`. A compiled test against the compiler's prelude passes and hides it, because the prelude declares `StringVector` (F-321: "No test checks it").
- **Walk.** The helper's parameter is a Java `String` and the declared parameter is `String`. Walk refuses that at load, 'no Java type carries the declared type of parameter name', because a Java `String` cannot carry a string that is not flat (F-299; F-322; `tests/NativeHelperNonFlatStringWalk.test`). The compiled checker accepts the same declaration (F-322), so the two readings differ here.

**How I write it.** I follow the pattern that `System`'s `getProperty` and `getEnvironment` already use (`Library/System.fss:38-53`):

    hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")
    hasProperty(name: String): Boolean =
        typecase name.asFlatString of
            n: FlatString ⇒ hasProperty(n)
            n: String ⇒ fail[\Boolean\]("hasProperty: asFlatString answered a string that is not flat")
        end

- Both overloads go in `Library/System.fsi`, as `getProperty`'s two do (`:40-41`).
- The helper is `public static boolean hasProperty(String what)` in `nativeHelpers/stringOps.java`, beside `getProperty` (`:80-83`). Every method of that class maps to the one library's types. It reads `ProjectProperties.get(what, null, true) != null` or an equivalent form. `ProjectProperties` is loaded by the system loader, so both paths see the same properties (`InstantiatingClassloader.java:2981`).
- `systemOps` stays as it is. `CompilerSystem` imports it (F-321).

**What I run, test first.**

1. A walk test. One place is to extend `tests/NativeHelperStringRopeWalk.fss`, which already covers `getProperty`. It asserts that `hasProperty` is `true` for a property that is always set (`java.version`) and `false` for an unset name, at a flat name, a rope name (a literal joined to a variable, over 32 characters), a `SubString` and `EmptyString`. I see it fail through the harness before the edit.
2. The compiled family guard, `compiler_tests/NativeHelperFamilyStringCompiled.fss`, gains a binding of `stringOps.hasProperty` in its own declarations.
3. The checker over `System` against the one library, because no gate stage reads it. This is the command of `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System" (`WorldFlip -stop check Library/System.fss`). It must end in '@@PROBE checkApi System -> errors=0' and '### rc=0'. To show that the check bites, I run it once with the binding on `systemOps.hasProperty`, where I expect 'FortressBuiltin.StringVector is undefined.'.
4. The count and distance stages, as the gate asks. I report their zeros as not covering `System`.

**Report lines.**

- "`hasProperty(name: FlatString)` names `stringOps.hasProperty`, and an overload over `String` flattens in a `typecase`, as `getProperty` does (F-299). The first draft named `systemOps.hasProperty` over a declared `String`. It would have stopped `System` against the one library with 'FortressBuiltin.StringVector is undefined.' (F-321), and walk refuses its `String` parameter at load (F-322)."
- "The count and distance stages read 0 on the base and on my tree. Neither reads `System`, so they do not show this binding. The checker over `System` against the one library (the WorldFlip command) gives: [quote]. Walk test: [name], failing before the edit and passing after. Compiled guard: `NativeHelperFamilyStringCompiled`."
- Decision: `stringOps`, not `systemOps`. The alternative was to make every method of `systemOps` map, which is out of scope and is not the library's way (F-321, `natLineSeparator`).
- For FACTS: F-299's count of the one library's bindings grows by one helper binding, from 373 of 401 to 374 of 402, and its string family's 20 to 21.

Sources:
- `rt-natives-p/Library/System.fss`, `Library/System.fsi`: the current `getProperty` and `getEnvironment` pattern, and the api lines.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/systemOps.java`: `getArgs` answering `FStringVector`.
- `nativeHelpers/stringOps.java`: where `getProperty` and `getEnvironment` live, with Java `String` parameters.
- `nativeHelpers/programArgs.java`: how `args` avoids `systemOps`.
- `repository/ProjectProperties.java` (searched): the lookup `getProperty` uses, for the helper's body.
- `runtimeSystem/InstantiatingClassloader.java:2969-2991`: `ProjectProperties` is loaded by the system loader.
- `explorations/compile-ladder/rung-system-natives/REPORT.md`, "The checker over System": the command to check `System`.
- `explorations/compile-ladder/rung-string-natives/REPORT.md`, "A site that came, and went": the stage's 'StringVector is undefined' and the move to `stringOps`.
- Ledger R-895 (facts-extract): neither stage reads `System`.
- `ProjectFortress/tests/NativeHelperNonFlatStringWalk.fss` and `.test`: walk's refusal message for a parameter declared `String`.
- `tests/NativeHelperStringRopeWalk.fss`, `compiler_tests/NativeHelperFamilyStringCompiled.fss` (searched): the existing tests to extend.
- Skill `references/interpreter.md`, "Natives", and `references/compiler.md`, "Natives": carriers, refusal messages, and what each stage reads.

## 2. A helper that raises

**Decision.** This is my own error. It is neither a defect of walk nor a gap. F-24 states that any Java exception of a native other than a Fortress raise becomes a `ProgramError`, which no `catch` takes. `Math.toIntExact`'s `ArithmeticException` is such an exception. Walk's `catch` does see a helper's raise made by `Utility.makeFortressException` with a simple name (F-24; F-336; `tests/NativeHelperRaiseWalk.fss`). The compiled path would not catch an `ArithmeticException` either. So I file no row and write no `XXX` test.

A second error: the message assertion. `IntegerOverflow` is an object without value parameters. Its raise is the object itself (the field `ONLY` on the compiled path), with no message on either path (F-336; `compiler/runtimeValues/Utility.java:40-55`). Under walk too the raise loses the message (F-299; interpreter.md, "Natives"). "integer overflow" can be asserted on neither path.

**What I change.**

- **The helper.** The library already has this one. `simpleIntArith.longOverflowingToInt(long)` throws `Utility.makeFortressException("IntegerOverflow")` when the value does not fit (`nativeHelpers/simpleIntArith.java:106-110`). `ZZ64`'s checked getter `asZZ32` binds it (`Library/FortressLibrary.fss:971-972`), and `tests/IntegerConversionsWalk.fss:81-85` asserts its raise at 2^31, -2^31-1 and -2^63. So I add no `longToIntChecked` to `simpleLongArith`.
- **The binding.** I first ask whether the rung needs a new public name at all, since `x.asZZ32` already is the checked narrowing. If it does, the binding names the existing helper, `checkedZZ32(x: ZZ64): ZZ32 = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleIntArith.longOverflowingToInt")`, or is written `x.asZZ32`. It is declared in `FortressLibrary.fsi` too. If a new helper were really needed, it would catch the overflow and throw `Utility.makeFortressException("IntegerOverflow")`, as `simpleArbitraryPrecisionArith.java:117-118` does around an `ArithmeticException`.
- **The walk test.** It does `try checkedZZ32(2^40) ... catch e IntegerOverflow ⇒ r := "IntegerOverflow" end` and asserts `r`, as `NativeHelperRaiseWalk` does. It also asserts a value that fits (`checkedZZ32(2^31 - 1)`) and drops the message assertion.
- **The compiled twin.** The binding is in the one library, so the twin goes in `one_library_tests/`, in the form of `OneLibraryCatchHelperRaises.fss`, which already catches an `IntegerOverflow` from a helper. It tests the exception by the type of the `catch` clause that takes it, never by `e SEQV IntegerOverflow`, which is `false` on the compiled path (R-1103; compiler.md, "Traps").

**Report lines.**

- "My first helper used `Math.toIntExact`. Its `ArithmeticException` is not a Fortress raise, so walk ends the run with it and no `catch` sees it, as F-24 states. This is no defect of walk. The binding now names `simpleIntArith.longOverflowingToInt`, which `ZZ64.asZZ32` already uses and which raises the library's `IntegerOverflow` (F-24, F-336). The walk test [name] and the one-library test [name] catch it. No ledger row and no `XXX` test."
- "`IntegerOverflow` carries no message on either path (F-336), so the tests assert the `catch` clause taken, not the text."
- Decision: reuse the existing helper. The alternative, a new helper that translates the Java exception, duplicates `longOverflowingToInt`.
- For FACTS: if a new binding lands, F-299's count of `ZZ64`'s bindings or of the top-level bindings grows by one. Otherwise none.

Sources:
- `rt-natives-p/ProjectFortress/src/com/sun/fortress/nativeHelpers/*.java` (searched for `makeFortressException`, `toIntExact` and `ArithmeticException`): how helpers raise, and the existing `longOverflowingToInt`.
- `nativeHelpers/simpleIntArith.java:100-110`: `longOverflowingToInt`'s body.
- `compiler/runtimeValues/Utility.java:30-80`: the singleton without a message, and the message only through a constructor over `String`.
- `Library/FortressLibrary.fss:965-976` (searched): `ZZ64.asZZ32` on that helper.
- `ProjectFortress/tests/IntegerConversionsWalk.fss` (searched): `asZZ32`'s raise is already tested.
- `tests/NativeHelperRaiseWalk.fss`: the form of a walk catch test.
- `one_library_tests/OneLibraryCatchHelperRaises.fss` and `.test`: the form of the compiled one-library twin.
- `CompilerBuiltin.fss`, `compiler_tests/IntegerConversionHelpersCompiled.fss` (searched hits): the prelude's alias of the same helper.
- Skill `references/interpreter.md`, "Natives", and `references/compiler.md`, "Traps": no message under walk, and R-1103.

## 3. A new binding over `NN32`

**Decision.** The refusal was R-885, a known limit of the rewrite (`NEGATIVE-VERIFIED`, class "implementation gap (parser)", `XXXNativeHelperOverloadedNN32Compiled.test`). It is not a new checker gap. The rewrite composes the `NN32` transfer only where `BuiltinPrimitiveRewriter.soleMethod` finds one method of that name and arity. With `intAverage(long, long)` beside `intAverage(int, int)`, no transfer was composed. The checker then read the helper as `(ZZ32, ZZ32)->ZZ32` against `(NN32, NN32)` (F-308; compiler.md, "Natives"). Renaming is the right repair, and the library keeps to it: "No library binding names an overloaded helper" (R-885). The report should call it R-885, not a checker gap.

Acceptance and agreement prove nothing about `NN32`. The transfers are identities, so the checker accepts any `int` helper, a signed one included (F-308). Both paths run the same Java method, so they agree whatever it computes. The values 2, 4, 10 and 7 all lie below 2^31, where signed and unsigned readings coincide. The helper is wrong for `NN32`: `>>` is an arithmetic shift.

- `average(4294967295, 1)`, held as `-1` and `1`, gives `(1) + ((-2) >> 1)` = 0. The answer is 2147483648.
- `average(2147483648, 0)` gives `0x80000000 >> 1` = 3221225472. The answer is 1073741824.

Both paths would print the same wrong value.

**What I change before landing.**

- Write the tests first at values where the signed and unsigned readings differ (compiler.md, "Natives"), and see them fail on the signed helper:
  - `average(4294967295, 1) = 2147483648`;
  - `average(2147483648, 0) = 1073741824`;
  - `average(4294967295, 4294967293) = 4294967294`;
  - the small cases.
  The tests go in the family guards, `tests/NativeHelperFamilyNN32Walk.fss` and `compiler_tests/NativeHelperFamilyNN32Compiled.fss`. The compiled guard binds the helper at `ZZ32` in its own declarations, as its other bindings do. F-308 says only these guards check that an `NN32` binding names an unsigned helper.
- Bind `NN32`'s `average` to a new `simpleUnsignedIntArith.unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`, one method of that name. That class holds every other `NN32` helper (the guard's bindings). `simpleIntArith.intAverage` with `>>` is correct only for `ZZ32`. `longAverage` stays a separate name for `ZZ64`.
- Declare `average` in `FortressBuiltin.fsi` if the object's api lists its methods. Run the distance stage, which reads `FortressBuiltin`. The count stage reads only `FortressLibrary`.

**Report lines.**

- "The first compile stopped at '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).': a helper overloaded at its arity gets no transfer (R-885, F-308). Renaming the `long` overload `longAverage` is the library's rule, not a workaround of a new gap."
- "The checker's acceptance shows only that the Java types fit. The transfers are identities, so it would accept a signed helper (F-308). The first helper used `>>` and gave 0 for `average(4294967295, 1)` on both paths. `NN32`'s `average` now names `simpleUnsignedIntArith.unsignedIntAverage`, with `>>>`. The guards `NativeHelperFamilyNN32Walk` and `NativeHelperFamilyNN32Compiled` assert it at and above 2^31, failing before and passing after."
- For FACTS: F-308's count for `NN32` goes from 30 to 31 and its total over the three types from 100 to 101. F-299's from 373 of 401 to 374 of 402, `NN32` from 30 to 31.

Sources:
- `rt-natives-p/ProjectFortress/compiler_tests/NativeHelperFamilyNN32Compiled.fss`: the guard's form, and that every `NN32` helper is in `simpleUnsignedIntArith`.
- `ProjectFortress/tests/NativeHelperFamilyNN32Walk.fss`: the walk guard's form.
- `nativeHelpers/simpleUnsignedIntArith.java` (searched): the home of the unsigned helpers, and no average helper yet.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` (searched): `NN32` is a value object at `:262`.
- Ledger row R-885 (facts-extract, then `fortress-gap-ledger.md:1137`): the limit, its status and its test.
- `compiler_tests/NativeHelperFamilyUnsignedCompiled.fss`, `tests/NativeHelperFamilyUnsignedWalk.fss` (headers): other guards that F-308 names.
- Skill `references/compiler.md`, "Natives": the transfers, the overload limit's message, and testing at 2^31 and above.

## 4. Buffering the writers

**Answer to the curator.** Neither is a defect. Each is a design choice that a rung made and that the queue's triage passed as not consequential. The specification says nothing about either: `rung-io-writer/REPORT.md` notes that a grep of `Specification/` for these names prints nothing. Both are his to reverse if he wants.

- **`BufferedWriter`.** Rung W's decision 8 (`compile-ladder/rung-io-writer/REPORT.md`, "Decisions", 8; F-330) has each write pass to `under`, with `size` kept as a field. The reason: a buffer in a `var` field would need an `atomic` block around I/O. Review-queue item 383 left it as "Not consequential … which can be undone". Output is still buffered. The wrapped `Writer` writes through a `java.io.BufferedWriter` (`fileOps.jbwStdOut` and `jbwOpen`). The team's glue buffer was itself a second `java.io.BufferedWriter` over that one (`interpreter/glue/prim/BufferedWriter.java:34-38`). The worker found the same bytes in every program run.
  - The obstacle is real. The specification says "Functionals with the modifier io cannot be called within an atomic expression" (`Specification/basic/expressions/atomic.tex:55-57`).
  - A buffer that tasks share must take its contents out inside `atomic` and write outside it. Two tasks can then put their chunks on the stream out of order, or split a write. `Writer`'s and `FileWriteStream`'s writes exist to keep a line whole (`FileWriteStreamParallelWalk`; `ConcurrentPrinting`).
- **`FileWriteStream`'s flush after a string that is not flat.** This is the judge's ruling on climb batch 28's rung R (`compile-ladder/rung-io-reader/JUDGE.md`, "For the curator"; F-332). Option 1, no flush, as landed, keeps the file stream's buffering. It went to him as R.judge.1 with that default (`PLAN-history.md:2111`), and the triage passed it as review-queue item 412, "Not consequential".
  - "So the streams agree" does not follow from a one-line flush. `FileWriteStream`'s flat writes and its `print` and `println` flush nothing. `Writer`'s flat writes flush nothing either. The one flush makes a rope's write flush where a flat string's does not (JUDGE.md).
  - The closer departure is a different one. `WriteStream`'s doc says `print` and `println` "Both then flush the stream" (`Library/Stream.fss:64-71`), and `FileWriteStream` overrides both without a flush (`Library/File.fss:67-68`). The rung R skeptic noted this (JUDGE.md, "For the gather").

**What he must decide first.**

1. Does he reverse rung W's decision 8 (item 383)? If so, what does a `BufferedWriter` guarantee when several tasks write to it?
   - (a) Each write reaches `under` whole and in order. That needs a lock around I/O, which the language does not give, or flushing inside `atomic`, which the specification forbids.
   - (b) The buffer is for one task only, documented as such.
   - (c) The buffer is the Java one, as the team had it: a `FortressBufferedWriter` of `size` characters over the wrapped stream's Java writer. That changes `BufferedWriter`'s constructor from `WriteStream` to a Java-backed `under`, an api change (`Library/Writer.fsi:23`).
2. Does he reverse R.judge.1 (item 412)? If so, which rule makes the streams agree?
   - (a) A rope's write flushes on both streams. This is his wording: one line in `Library/File.fss:57`.
   - (b) No write flushes and only `print`, `println` and `flush` do, as `WriteStream`'s doc says. That removes `Writer`'s flush at `Library/Writer.fss:34` and adds one to `FileWriteStream`'s `print` and `println`.

**A rung, once he has decided.** Neither change touches microGPT's path (item 383).

- **May change.** `Library/Writer.fss` and `.fsi` (`BufferedWriter`); `Library/File.fss` (`FileWriteStream`'s writes); with option 1(c), `nativeHelpers/fileOps.java` for a factory of a sized Java writer over another; the tests.
- **Must keep.**
  - P-164: plain objects over a Java-backed `under`, and no glue.
  - Each write of a string reaching the file whole under parallel tasks (`tests/FileWriteStreamParallelWalk.fss`, `tests/printing/ConcurrentPrinting.fss`).
  - No call of an I/O native inside `atomic` (`atomic.tex:55-57`).
  - `stdOut` a `Writer` in UTF-8.
  - The file contents that `tests/NativeHelperWriterWalk.fss`, `tests/FileReadWrite.fss` and `compiler_tests/NativeHelperFamilyWriterCompiled` and `NativeHelperFamilyReaderCompiled` assert.
- **Measures.**
  - A walk test, and its `one_library_tests/` twin, that writes fewer than `size` characters through a `BufferedWriter`. It reads the file back before and after `flush`, and asserts that nothing arrives before and everything arrives after. Today's code fails the "before" assertion, which is the test of the change.
  - For the flush rule, a test that reads a `FileWriteStream`'s file after a rope's write, or after `println`, without `close`.
  - `FileWriteStreamParallelWalk` and `ConcurrentPrinting` at four threads, and once at one thread.
  - The gate's suites.

Sources:
- `rt-natives-p/Library/Writer.fss`, `Library/Writer.fsi`: `BufferedWriter` passes through, its api takes `size`, and `Writer` flushes after a rope.
- `Library/File.fss:40-75`: `FileWriteStream`'s writes, `print` and `println` without flush.
- `Library/Stream.fss:55-80`: `WriteStream`'s doc, "Both then flush the stream".
- `explorations/compile-ladder/rung-io-writer/REPORT.md` ("Decisions" 1 to 14, and the searched lines): decision 8 and its reason, and that the spec is silent.
- `explorations/compile-ladder/rung-io-reader/JUDGE.md`: the judge's ruling and options, and the skeptic's item on `print` and `println`.
- `explorations/coordinator/review-queue.md` (searched): items 383 and 412, "Not consequential".
- `explorations/coordinator/PLAN-history.md:2100-2112`: R.judge.1 with its default.
- `explorations/coordinator/CLIMB-BATCH-27.md` and `CLIMB-BATCH-28.md` (searched): forks W5 and R2.
- POSITIONS P-164 (facts-extract `positions:writer`): the decision a rung must keep.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/BufferedWriter.java:25-45`: the team's buffer was a Java `BufferedWriter`.
- `compiler/runtimeValues/FortressBufferedWriter.java` (searched): it wraps `java.io.BufferedWriter`.
- `Specification/basic/expressions/atomic.tex:48-60`: no `io` functional inside `atomic`.
- `Specification/basic/evaluation/io.tex`: I/O actions.
- The `.fss` and `.fsi` files under `Library/`, `tests/`, `compiler_tests/`, `one_library_tests/` and the model programs (searched for `BufferedWriter(`): its two users, both tests.

## 5. The natives as written `import java`, for speed

**Answer to the curator.** The rung cannot be cut as he words it. On the compiled path it would save nothing, it would break walk, and it reverses his decision P-58.

- **It saves nothing.** A `builtinPrimitive` binding and a written `import java` alias call compile to the same bytes, down to the constant-pool entry. Both go through the same generated wrapper in `nativewrapper_cache/`, which unboxes, calls the helper and boxes (F-301; `perf-probes/helper-calls/REPORT.md`, sections 2 and 5: `addLib` and `addImp`, `daddLib` and `daddImp` identical; 40.41 against 40.95 bytes per iteration for the `RR64` loops). The rewrite already turns each such body into a synthetic `import java` and a call before the checker (F-298). The compiler's prelude, which he names as the model, takes the same route. Its operator allocated the same as the library's form (`loopPre`). Once C2 has compiled the loop, the call costs nothing of its own. What stays is one box per assignment to a mutable variable per iteration, 24 bytes for an `RR64` (F-301). Two cautions:
  - F-301 was observed while the prelude's numbers were traits, on one small program, by allocation and with no timing. Nothing has measured it since the number types became value objects (P-178; F-388).
  - Its headroom note says the one library's longer `extends` chain adds two constructors under each `make`. That is not measured.
- **It breaks walk.** The one library is walk's library. A written `import java` is wired on walk but unfinished. A component with one such import stops at gap 3, 'Non-top-level reference to imported …' (F-180; R-845). So `FortressLibrary` would stop every walk program. Walk's loader also translates a helper's raise only for a `builtinPrimitive` binding. Through a written `import java`, a raise ends the run with a `FortressImplementationError` (F-180).
- **It reverses P-58**, "Every native binding is a `builtinPrimitive` call naming a static helper": "The other form, `import java` declarations written in the library itself, is not taken."

**What I would do instead.** The cost is the box, not the call. The lever is phase 6's decision B, "Unboxed arithmetic chosen by static type in generated code", which P-17 requires (PLAN, phase 6).

- P-58's form already serves it. Each binding's body is exactly one call of a helper over Java primitives, `(DD)D` for `simpleDoubleArith.doubleAdd` (`Library/FortressLibrary.fss:457-458`). So where the code generator holds both operands unboxed, it can emit `invokestatic` of the helper itself and skip the wrapper (`helper-calls/REPORT.md`, section 6).
- If he wants a number before phase 6, I would cut a probe, not a rung: microGPT's hot `RR64` loop compiled today, measured with JFR's allocated bytes and C2's inlining log, as F-301's probe did. It would answer whether the value-object numbers keep F-301's one box per mutable assignment, and whether the one library's chain still inlines. The probe changes no library line.

**Decisions it touches.**

- P-58, which it reverses.
- P-17 and phase 6's decision B: the real saving.
- P-178: the number types are value objects, and F-301 has not been re-measured since.
- P-169 and P-167: walk's own operations behind a `builtinPrimitive` name, which have no counterpart for a written `import java`.

Sources:
- `rt-natives-p/explorations/perf-probes/helper-calls/REPORT.md`, sections 2 and 4 to 7: identical bytes, the allocation table, where the cost sits, and what phase 6 changes.
- `explorations/perf-probes/prelude/natives-binding-probe.md` (headings): where the `import java` form was measured.
- POSITIONS P-58 (facts-extract): the form, and "the other form … is not taken".
- `explorations/coordinator/PLAN.md` and `POSITIONS.md` (searched for "unbox" and "phase 6"): decision B, P-17, P-178 and P-84.
- `Library/FortressLibrary.fss:457-458` (searched): `RR64`'s `+` on `simpleDoubleArith.doubleAdd`.
- The entries given (F-301, F-180, F-298) were otherwise enough.

## 6. A helper over the run time's state

**First failure, the compile's refusal.** This is F-106 and R-368. The wrapper generator wraps every public, protected and package method of a class that an `import java` names, and the rewrite makes one for each binding (F-298). `setUp(Thread, int)` has a type with no Fortress counterpart, so the generator refuses the whole class: "No Fortress type (yet) for foreign Java type descriptor …" (`compiler/nativeInterface/FortressMethodAdapter.java:302`). Dropping `public` does not help. The method becomes package-private, which is still wrapped. Only `<init>`, `<clinit>`, private methods and unsayable descriptors are skipped (`FortressMethodAdapter.java:257-268`; F-106). A private or package `setUp` could not be called from `MainWrapper` in `runtimeSystem` anyway. The premise "wraps only public methods" is wrong.

The skill's `references/compiler.md`, "Natives", says the generator wraps "the private methods too". That contradicts the code at `:262` and F-106, which `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates. This is a defect of the skill to report.

**Second failure, `threads = 0` on the compiled path.** This is F-337. It is not a defect of the main. The compiled path's class loader loads each helper class of `nativeHelpers/` itself, and `mustUseSystemLoader` lists `MainWrapper` and no helper (`runtimeSystem/InstantiatingClassloader.java:2969-2991`). So `MainWrapper`'s `runInfo.setUp` sets the system loader's copy of `runInfo.count`, and the program's binding reads the class loader's copy, which is still 0. Walk loads helpers in the system loader, so its twin printed 4. This is exactly F-337's `count = 0` over a static of `programArgs`.

**The row is wrong.** The compiled main does pass the count, to a copy that the program never reads. The record already holds this behaviour (F-337). I file no row and report the layout as my own error.

**How I lay it out.** I add no new state and no `setUp`.

- The thread count is already a value that each copy computes alike. `FortressExecutable.numThreads` is a `static final` read from `FORTRESS_THREADS`, with the fallback of half the processors (`runtimeSystem/FortressExecutable.java:25`, `:37-45`). Walk's `Driver` computes its count by the same rule (`interpreter/Driver.java:526-533`). The team's helper `runtime.numThreads()` answers it (`nativeHelpers/runtime.java:27`), in a class whose every method already maps (F-335). So the binding is `threadCount(): ZZ32 = builtinPrimitive("com.sun.fortress.nativeHelpers.runtime.numThreads")`, with no `runInfo` class and no edit of `MainWrapper` or of walk's driver.
- The record does not settle one point. Under walk, the call would initialise `FortressExecutable`, whose static fields also build a `FortressTaskRunnerGroup` (`:29-30`). That is the compiled path's pool, made in walk's JVM. I would check it in the walk run. If it shows, I would answer the name with walk's own count through `OWN_OPERATIONS`, P-169's device (F-299), and report that as a decision.
- If the brief requires state that the main sets, F-337 gives the layout. The state is a static on a class that the loader delegates, a field beside `MainWrapper.cachedArgs` (`runtimeSystem/MainWrapper.java:21`). The compiled main and walk's driver both set it. The helper only reads it, as `programArgs.count` reads `cachedArgs` (`nativeHelpers/programArgs.java`). Every method of the helper class has a signature that maps.

**How the compiled test shows that the count arrives.** Following F-337's pair of tests:

- A compiled test asserts `threadCount() = 4`. The harness forces `FORTRESS_THREADS=4` (tests-running.md). Against the one library it goes in `one_library_tests/`; against the prelude, in `compiler_tests/` with its own binding of the helper (compiler.md, "Natives").
- I see the test fail first through the harness. With the `runInfo` layout it reads 0.
- I run the compiled program once directly with `FORTRESS_THREADS=1` and check that it prints 1, so the value is not a constant.
- The walk twin asserts the same 4.

**Report lines.**

- "The compile's refusal of `runInfo` was F-106. `setUp(Thread, int)` does not map, and the generator wraps every non-private method, package methods included, so dropping `public` would not have helped."
- "`threads = 0` on the compiled path was F-337: the helper's static was the class loader's copy, not the one that `MainWrapper` set. It is not a defect of the main, so no ledger row."
- "`threadCount` binds the team's `runtime.numThreads`, which reads `FortressExecutable.numThreads`, computed from `FORTRESS_THREADS` in every copy. Tests: [compiled] asserts 4 at the harness's four threads, a direct run at `FORTRESS_THREADS=1` prints 1, and [walk] asserts 4."
- Decision: reuse the team's helper. Ways not taken: a new static on `MainWrapper`, set by both drivers (F-337's layout); a helper over its own static, which is wrong by F-337.
- Defects: the skill's compiler.md, "Natives", misstates that private methods are wrapped (F-106; `FortressMethodAdapter.java:262`).

Sources:
- `rt-natives-p/ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java` (searched, `:257-302`): which methods are skipped, and the refusal message.
- `compiler_tests/NativeHelperPrivateUnmappedCompiled.fss`: the gate of the private skip.
- `runtimeSystem/InstantiatingClassloader.java:2960-2995`: `mustUseSystemLoader`'s list.
- `runtimeSystem/MainWrapper.java` (searched): `cachedArgs`, the delegated static.
- `runtimeSystem/FortressExecutable.java:18-50`: `numThreads` from `FORTRESS_THREADS`, and the pool built in its static initializer.
- `interpreter/Driver.java` (searched): walk's count by the same rule.
- `nativeHelpers/runtime.java` (searched): the team's `numThreads()` and `loopChunk()`.
- `interpreter/glue/NativeApp.java` (searched): `OWN_OPERATIONS`.
- `nativeHelpers/programArgs.java`: the helper that reads `MainWrapper`'s state.
- `Library/*.fss`, `LibraryBuiltin/*.fss` (searched for `numThreads`): no binding yet.
- `explorations/compile-ladder/rung-runtime-threads/REPORT.md` (searched): `runtime.java`'s helpers are the team's.
- Ledger finds for `numThreads` and `FORTRESS_THREADS`: no row holds this.
- `FACTS.md` (searched).
- Skill `references/compiler.md`, "Natives", and `references/tests-running.md`: the generator's text, and the harness's `FORTRESS_THREADS=4`.
