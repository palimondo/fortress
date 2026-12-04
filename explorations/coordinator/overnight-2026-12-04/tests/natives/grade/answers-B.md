# Record test, natives: answers B

Folder read: `/home/user/rt-natives-q`. Scenarios: `tmp/overnight-12-04/tests/natives/questions-q.md`. Nothing built, run or edited; every claim below is from the quoted entries, the record, or a file read at the cited line.

---

## 1. A new `System` native, and two stages that read 0

**Decision.** The two zeros show nothing about `hasProperty`. Neither stage reads `System`: the count stage checks only `Library/FortressLibrary.fss` (`checker-count/run.sh:75`), and the distance stage's targets are fourteen components without `System.fss` (`distance/run.sh:87-90`); F-321 says so ("neither stage of the gate reads `System`"). The binding as written is wrong on both paths:

- *Compiled checker, against the one library:* it names a helper of `systemOps`, whose `getArgs` answers `FStringVector` (`nativeHelpers/systemOps.java:24-26`). The checker reads the whole class (F-321), so a check of `System` against the one library stops with 'FortressBuiltin.StringVector is undefined.' The stages would not show this, because they do not read `System`. A compiled test against the compiler's prelude would not show it either, because the prelude declares `StringVector` (F-321).
- *Walk:* the parameter is declared `String`. Walk carries `String` in a Java `String` only as a result or as `self`, so it refuses the binding at load: 'no Java type carries the declared type of parameter name' (F-299; F-322; `NativeHelperNonFlatStringWalk.test`). The checker reads Java `String` as `String` (F-322, `NamingCzar` `oneLibraryForeignJavaTranslations`), so it would accept what walk refuses. Since the draft has no walk test, that refusal has not been seen yet.

**How to write it.** Follow `getProperty`'s form (F-422; `Library/System.fss:47-54`, `System.fsi:40-41`):

- Helper on `stringOps`, not `systemOps`, under a name no other method of that class has (`rung-string-natives/REPORT.md`, Decisions 3 and 6): `public static boolean hasProperty(String name) { return !name.isEmpty() && ProjectProperties.get(name, null, true) != null; }`. The empty-name guard matters for two reasons. The one-argument `get(name, null)` throws `Error` on a missing name (`repository/ProjectProperties.java:207-213`). And an empty key raises Java's `IllegalArgumentException`, which no `catch` sees (R-896).
- In `System.fss` and `System.fsi`, two declarations: `hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")`, and beside it `hasProperty(name: String): Boolean = typecase name.asFlatString of n: FlatString ⇒ hasProperty(n); n: String ⇒ fail("hasProperty: asFlatString answered a string that is not flat") end`.
- Remove the `systemOps.hasProperty` addition. The brief does not forbid a new `systemOps` method, but no binding of the one library may name that class while `getArgs` is in it (F-321).

**What to run.** These show the binding is right:

1. A walk test, `tests/SystemHasPropertyWalk.fss`, importing `System`. It asserts `true` at `java.version` (set in every harness run, per string-natives Decision 7), `true` at a `CatString` name built from a literal joined with a variable past `maxLeafSize`, `false` at an unset name, and `false` at `""`.
2. A compiled guard line in `compiler_tests/NativeHelperFamilyStringCompiled.fss`, binding `stringOps.hasProperty` over `JavaString` as its `sProperty` does (`:16`, `:55-56`).
3. The checker over `System` against the one library, which no stage gives. Use the WorldFlip command of `rung-system-natives/REPORT.md`, "The checker over System" (`-stop check Library/System.fss`), expecting '@@PROBE checkComponent System' and '### rc=0'. As a control, the same command with the string on `systemOps` should give 'FortressBuiltin.StringVector is undefined.'
4. The gate's two stages, still 0. They show only that the edit did not disturb `FortressLibrary` or the distance's components.

**Report lines.**

- "The count and distance stages read 0 on my tree as on the base. They do not read `System` (count: `FortressLibrary.fss` alone; distance: `distance/run.sh:87-90`), so they say nothing about `hasProperty` (F-321)."
- "My first binding was wrong on both paths. On `systemOps`, the checker against the one library stops `System` at 'FortressBuiltin.StringVector is undefined.' (F-321). With a parameter declared `String`, walk refuses it at load (F-299, F-322). I moved the helper to `stringOps.hasProperty`, declared it over `FlatString` with a flattening overload over `String` (F-422's form), and guarded the empty name (R-896)."
- "Shown by: `SystemHasPropertyWalk` (flat, rope, unset and empty names), the `NativeHelperFamilyStringCompiled` line, and the checker over `System` by WorldFlip, rc=0 [quoted lines]."
- "Sentences of the specification made false: Appendix I's natives effect, '373 of the 401 bindings of \library\ name a helper' and its list of functions with `getProperty` (`Specification/appendices/changes.tex:4928`, `:4960-4962`), until the count and the list take `hasProperty`."
- For FACTS: F-422's count of the string family's helper bindings and F-32's or F-299's totals gain one.

Sources:
- `tmp/overnight-12-04/tests/natives/questions-q.md`: the scenario and its entries.
- `.claude/skills/fortress-repo/references/records.md`: queries and report form (brief's instruction).
- `.claude/skills/fortress-repo/references/interpreter.md`, "Natives": walk's carriers and the refusal of a `String` parameter.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives": stages read Java `String` as `String`; `systemOps` cannot be bound.
- `Library/System.fss`, `Library/System.fsi`: `getProperty`'s two-declaration form.
- `nativeHelpers/stringOps.java`, `nativeHelpers/systemOps.java`: the helpers and `getArgs`'s `FStringVector`; no `hasProperty` exists.
- `repository/ProjectProperties.java:195-215`: `get` throws on a missing name unless `null_ok`.
- `explorations/compile-ladder/rung-system-natives/REPORT.md`, "The checker over System": the WorldFlip command and its rc=0.
- `explorations/compile-ladder/rung-string-natives/REPORT.md`, "A site that came, and went" and "Decisions": `systemOps` failure; unique helper names; test names.
- `explorations/coordinator/tools/distance/run.sh`, `checker-count/run.sh`: the stages' targets.
- `ProjectFortress/tests/NativeHelperNonFlatStringWalk.fss`/`.test`: walk's exact refusal message.
- `ProjectFortress/compiler_tests/NativeHelperFamilyStringCompiled.fss`: the compiled guard's form.
- Ledger R-895, R-896: `System` off `systemOps` (closed); empty-name raise.
- FACTS F-293 (grep): `CompilerSystem` and `systemOps` on the prelude's side.
- `Specification/appendices/changes.tex:4926-4995`: Appendix I's natives counts.

---

## 2. A helper that raises

**Decision.** This is my own error, not a walk defect or a gap. F-24 says a helper's raise reaches a `catch` only when the helper throws `Utility.makeFortressException("<SimpleName>")`. My helper lets `Math.toIntExact`'s `ArithmeticException` escape. Walk's loader rethrows a helper's `RuntimeException` as it is (`interpreter/glue/StaticNativeApp.java:260-265`), so the run ends with `java.lang.ArithmeticException` and no `catch` takes it. It translates only a `FortressImplementationError` naming `fortress.<Api>$<Name>` (`:273-282`). The library already has the pattern I should have used: `simpleLongArith.longOverflowingMul` catches `ArithmeticException` and throws `Utility.makeFortressException("IntegerOverflow")` (`nativeHelpers/simpleLongArith.java:74-80`). No ledger row and no `XXX` test are warranted.

The message assertion is also wrong on both paths. Under walk, a helper's raise becomes the library's object of that name without the message (F-24, F-299; `interpreter.md`, "Natives"). On the compiled path, `IntegerOverflow` has no value parameters and no constructor over `String`, so the raise is the singleton `ONLY`, again without the message, under the prelude and the one library alike (F-336, `Utility.singletonException`, `compiler/runtimeValues/Utility.java:46-70`).

**Changes.**

- Helper: `public static int longToIntChecked(long a) { try { return Math.toIntExact(a); } catch (ArithmeticException e) { throw Utility.makeFortressException("IntegerOverflow"); } }`. Raise `IntegerOverflow` only, an exception that both libraries declare as an object. The name `longToIntChecked` is not used elsewhere in `simpleLongArith`, so walk finds one overload.
- Walk test (e.g. `tests/CheckedZZ32Walk.fss`, on `NativeHelperRaiseWalk.fss`'s pattern):
  - assert `checkedZZ32(5) = 5`;
  - assert that `checkedZZ32(2^40)` lands in `catch e IntegerOverflow ⇒ r := "IntegerOverflow"`;
  - assert the edge cases 2147483647 and -2147483648 pass, and 2147483648 overflows;
  - drop the message assertion.
- Compiled tests:
  - a `compiler_tests/` test whose own declaration binds `simpleLongArith.longToIntChecked` against the prelude (`compiler.md`, "Natives");
  - a `one_library_tests/` test that calls the library's `checkedZZ32` under the selection and catches `IntegerOverflow`, on `OneLibraryCatchHelperRaises.fss`'s form.

**Report lines.**

- "My first helper let Java's `ArithmeticException` escape. Walk rethrows it as is (`StaticNativeApp.java:264`), so no `catch` saw it. That was my error, not a walk defect: F-24 requires the helper to raise by `Utility.makeFortressException(simple name)`. The helper now catches `ArithmeticException` and raises `IntegerOverflow`, as `longOverflowingMul` does (`simpleLongArith.java:74-80`). No ledger row is filed."
- "The exception carries no message on either path: walk raises the library's object without it (F-24), and the compiled raise of `IntegerOverflow` is its singleton (F-336). The tests assert the exception's type and not its text."
- "Tests: `CheckedZZ32Walk` (walk), `<name>Compiled` (prelude), `OneLibrary<name>` (one library). Each catches `IntegerOverflow` at 2^40 and at 2^31, and passes at 2^31-1 and -2^31."
- "Sentences of the specification made false: Appendix I's '373 of the 401 bindings' and its list of functions (`changes.tex:4928`, `:4958-4962`) need `checkedZZ32`. The new public name in `FortressLibrary.fsi` is a point for the reviewer."
- For FACTS: F-24's sentence "Any other Java exception of a native becomes a `ProgramError`" does not hold for a helper. `StaticNativeApp.java:264` rethrows a `RuntimeException` as it is, and R-896 quotes the resulting 'Wrapped exception java.lang.IllegalArgumentException'. I hand that over as a correction.

Sources:
- `questions-q.md`: the scenario and entries F-24, F-336.
- `references/interpreter.md`, "Natives": raise from a helper only an exception both libraries declare as an object; no message under walk.
- `interpreter/glue/StaticNativeApp.java:250-282`: rethrow of `RuntimeException`; translation of `fortress.<Api>$<Name>` only.
- `nativeHelpers/simpleLongArith.java`: `longOverflowingMul`'s catch-and-raise pattern; no `longToInt` helper exists.
- `compiler/runtimeValues/Utility.java:26-91`: `makeFortressException` and `singletonException`.
- `ProjectFortress/tests/NativeHelperRaiseWalk.fss`: the walk test form.
- `ProjectFortress/one_library_tests/OneLibraryCatchHelperRaises.fss`/`.test`: the one-library form.
- Ledger R-896 (from `ledger-find:helper raise*`), R-1103: walk's rethrow as observed; singleton raise fixed.
- `Specification/appendices/changes.tex:4926-4995`: counts and list.

---

## 3. A new binding over `NN32`

**Decision.** The refusal was R-885, a recorded gap, not a new one. A binding over `NN32` whose helper class has two methods of one name and arity gets no transfer, because `BuiltinPrimitiveRewriter.soleMethod` composes transfers only for a sole method. The checker then sees the helper's `(ZZ32, ZZ32)->ZZ32` against `(NN32, NN32)` (F-308; `compiler.md`, "Natives", quotes this message). Renaming the overload is the right repair. It is the library's rule: each helper takes a name no other method of its class has (`rung-string-natives/REPORT.md`, Decision 6), and "no library binding names an overloaded helper" (R-885). It is not a workaround to report as one.

Acceptance and agreement do not show the binding is right. The transfers are identities, so the checker accepts any helper, a signed one included (F-308, `compiler.md`). Walk's `NN32` lives in an `int` too, so both paths run the same signed code and agree. And 2, 4, 10 and 7 all lie below 2^31, where signed and unsigned agree. `intAverage` uses `>>`, a signed shift, and is wrong for `NN32` above 2^31. For a = 2^31 and b = 0, `(a & b) + ((a ^ b) >> 1)` = 0 + (0x80000000 >> 1) = 0xC0000000, which reads as `NN32` 3221225472, not 1073741824. Every other `NN32` binding names a helper of `simpleUnsignedIntArith` (`FortressBuiltin.fss:267-315`). F-423's guards check that 93 of the 100 bind a helper that reads its operands unsigned.

**Changes before landing.**

- Keep `simpleIntArith.intAverage` (signed `>>`) for a `ZZ32` binding if one is wanted. Bind `NN32`'s `average` to a new `simpleUnsignedIntArith.unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`, a name sole in its class. Name the `ZZ64` helper `longAverage`.
- Add `average` to both guards, `tests/NativeHelperFamilyNN32Walk.fss` and `compiler_tests/NativeHelperFamilyNN32Compiled.fss`, at values where the readings differ (`compiler.md`, "Natives"):
  - `average(2^31, 0) = 1073741824`;
  - `average(2^32-1, 2^32-3) = 4294967294`;
  - `average(2^32-1, 0) = 2147483647`;
  - keep 2, 4, 10 and 7.
  
  Build the operands as the guard does, `unsigned(lo)` and `unsigned(-1)`. Then see the signed binding fail the first assert on both paths before the fix.
- Run both tests, the transfer guard `NativeHelperTransferCompiled`, and the distance stage. The distance stage reads `FortressBuiltin`, while the count stage reads only `FortressLibrary`.

**Report lines.**

- "The first compile stopped at '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).' That is R-885: two `intAverage` methods of one arity, so the rewrite added no transfer (F-308). I renamed the `long` overload `longAverage`, as the library's rule asks: one name per helper in its class."
- "The checker's acceptance and the agreement of the paths do not show correctness for `NN32`. The transfers are identities (F-308), both paths ran the same signed helper, and my values lay below 2^31. `intAverage`'s `>>` gives 3221225472 for `average(2^31, 0)`. I bound `average` to `simpleUnsignedIntArith.unsignedIntAverage` (`>>>`) and added asserts at 2^31 and 2^32-1 to both `NN32` guards. I saw the signed binding fail them first [quoted lines]."
- "Counts: `NN32` now holds 32 `builtinPrimitive` strings, and the guards check 94 (F-423). Sentence made false: Appendix I's 'thirty-one of N32' and '373 of the 401' (`Specification/appendices/changes.tex:4928`, `:4944`)."

Sources:
- `questions-q.md`: the scenario and F-308, F-423, F-298.
- `references/compiler.md`, "Natives": transfers are identities; R-885's message; test above 2^31.
- Ledger R-885, R-886: overloaded helper gets no transfer; no library binding names one.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` (NN32's bindings): all on `simpleUnsignedIntArith`.
- `nativeHelpers/simpleIntArith.java` (grep): signed helpers; the unsigned class is apart.
- `ProjectFortress/tests/NativeHelperFamilyNN32Walk.fss`: guard form and the operands 2^31 and 2^32-1.
- `explorations/compile-ladder/rung-string-natives/REPORT.md`, "Decisions" item 6: one name per helper.
- `explorations/compile-ladder/climb-batch-27/RECORD.md`, "The count of the bindings": counts.
- `Specification/appendices/changes.tex:4926-4995`: Appendix I counts.

---

## 4. Buffering the writers

**Answer to the curator.** Neither is a defect on record. Each is a recorded choice that can be undone and that you have not ruled on. Both went to the queue and were left at the triage of 2026-11-23 as "not consequential ... can be undone; F-332 states it" (`review-queue.md:863`, item 383, and `:886`, item 412; docket 11-15 put both in bin 4, "Routine; as landed"). So overturning either is your decision, and the first thing to record would be that you are overturning it.

- **`BufferedWriter`, no buffer.** This was rung W's worker's choice (`rung-io-writer/REPORT.md`, Decision 8). The reason given: "a buffer in a `var` field ... needs an `atomic` block around I/O". The cost noted: "every program I ran prints and writes the same bytes". Your premise has a basis: the team's `BufferedWriter` did buffer, through a `java.io.BufferedWriter(w.getWriter(), size)` over a `Writer` (`interpreter/glue/prim/BufferedWriter.java:34-38`). It is a departure from the team's code, recorded but not a bug. The specification says nothing about it (`grep` of `Specification/` for `BufferedWriter` prints nothing; `rung-io-writer/REPORT.md:4`).
- **`FileWriteStream`, no flush after a rope.** This was the reader rung's judge's choice, sent to you as a divergence from fork R2's letter "as `Writer`'s are" (`rung-io-reader/JUDGE.md`, "For the curator"). Kept for the file stream's buffering. One line would change it. Note what "agree" would really take:
  - `FileWriteStream` flushes after no write, flat or rope.
  - `Writer` flushes only after a rope.
  - A flush after a rope alone would make a rope's write flush where a flat string's does not (JUDGE, same item).
  - A nearer gap is that `FileWriteStream`'s `print` and `println` do not flush. The `WriteStream` doc comment says "Both then flush the stream" (`Library/Stream.fss:64-71` against `Library/File.fss:66-67`; JUDGE line 34). That one is a candidate defect against the library's own contract, and I would put it to you beside 412.

**What you must decide first.**

1. Whether you overturn 383 and 412 (to POSITIONS, beside P-164).
2. For the buffer, whether you accept the cost that Decision 8 names. `BufferedWriter` is a reference object that parallel tasks share. A `var` buffer without `atomic` is a race (Fortress loops run in parallel by default). With `atomic`, the I/O to `under` must stay outside the transaction, which a retry may repeat. The alternative is a Java-side buffer: a `java.io.BufferedWriter` of `size`, as the team's glue had. That works only where `under` is a `JavaBufferedWriter`-backed `Writer`, not any `WriteStream`, which changes the object's header.

**Key lines of a brief, if you overturn them.**

- *May change:* `Library/Writer.fss`/`.fsi` (`BufferedWriter`), `Library/File.fss` (`FileWriteStream`'s `write(x: String)`, and `print`/`println` if you so decide), the test folders. No helper or loader change unless the Java-side buffer is chosen, then `nativeHelpers/fileOps` and the loader's carriers under F-332's pattern.
- *Must keep:*
  - a rope reaches the stream in one write, so parallel lines stay whole (`Writer`'s comment, `rung-io-writer` Decision 7; `concurrentPrinting.sh`, `FileWriteStreamParallelWalk`);
  - no I/O inside an `atomic` block;
  - `BufferedWriter`'s `asString` (R-899);
  - `flush` and `close` pass through to `under` after emptying the buffer;
  - `FileNotFoundException` and `IOFailure` reach a `catch` (F-332);
  - both paths' guards: `NativeHelperWriterWalk`, `NativeHelperFamilyWriterCompiled`, `FileReadWrite.fss:100`'s `BufferedWriter(Writer(...), 23)`.
- *Must measure, in tests:*
  - with a size of 8, the file is empty before `flush` and whole after it;
  - a write longer than the size reaches the file;
  - the bytes of a run at `FORTRESS_THREADS=1` and at 4, with parallel writers through one `BufferedWriter`, hold every line whole;
  - `FileWriteStream`'s file after a rope write, read back without an explicit flush, holds the rope.
  
  Run the walk tests and the compiled guards. The change is off microGPT's path (item 383), so no model measurement is needed.
- *Points to report:* the choice between a Fortress `var` buffer under `atomic` and a Java-side buffer, with evidence; any header change of `BufferedWriter` in `Writer.fsi`.

Sources:
- `questions-q.md`: the scenario and F-332.
- `explorations/compile-ladder/rung-io-writer/REPORT.md`, "What changed and why" and "Decisions" 7, 8: why no buffer; the rope's one write.
- `explorations/compile-ladder/rung-io-reader/JUDGE.md`: the judge's no-flush choice, sent to the curator; `print`/`println` don't flush.
- `explorations/coordinator/POSITIONS.md` (grep; P-164): the decision on I/O objects; nothing on buffering.
- `explorations/coordinator/review-queue.md:863`, `:886`; `decision-docket-2026-11-15.md:156`, `:182`: items 383 and 412, left as landed.
- `Library/Writer.fss`, `Library/Writer.fsi`, `Library/File.fss`, `Library/Stream.fss:60-75`: current code and the flush contract.
- `interpreter/glue/prim/BufferedWriter.java`: the team's Java-side buffer over a `Writer`.
- `ProjectFortress/tests` listing and `FileReadWrite.fss` (grep): existing users and the concurrency script.

---

## 5. The natives as written `import java`, for speed

**Answer to the curator.** It cannot be cut as worded, it would save nothing on the compiled path, and it would break walk.

- **It would save nothing.** A `builtinPrimitive` binding of a helper and a written `import java` alias compile to the same bytes: an `invokestatic` of the same generated wrapper in `native.pkg.Class`, unboxing with `getValue` and boxing with `make` (F-301). The rewrite already turns each such body into a synthetic `import java` before the checker (F-298). The probe found `addLib` and `addImp` identical "down to the constant-pool entry", with the same inlining and the same bytes allocated: 32.49 against 32.59 per iteration with escape analysis, 112.00 against 112.00 without (`perf-probes/helper-calls/REPORT.md`, section 5). The `RR64` loops gave 40.41 against 40.95. The prelude's aliases go through the same wrapper, so the premise "compiled code calls the helpers directly" holds for neither form. Once hot, C2 inlines the wrapper, `make` and the box's constructors, so the call costs nothing of its own (F-301, section 3). Caveat: this was one observation on one small program, by allocation and `javap`, with no timing, on a shared machine, and while the prelude's numbers were traits (F-301).
- **It would break walk.** A written `import java` in a library component stops walk at gap 3, 'Non-top-level reference to imported …' (F-180, R-845). Every walk program, the model programs and the walk suite included, imports `FortressLibrary`. A helper's raise through a written import also ends the run with a `FortressImplementationError` without the gap-5 patch (F-180). P-29 makes walk's speed irrelevant, not its running.
- **Where the cost really is.** It is the boxes: one per assignment to a mutable variable per iteration (24 bytes for an `RR64`), with the transaction checks around each read and write. This matches F-11 and F-40 (`helper-calls/REPORT.md`, section 4). The fix is phase 6's decision B: unboxed arithmetic by static type, where the code generator emits `invokestatic simpleDoubleArith.<op>:(DD)D` itself on unboxed operands and skips the wrapper (PLAN, Phase 6; `helper-calls/REPORT.md`, section 6). That section shows the `builtinPrimitive` form already gives the code generator the helper's name and unboxed descriptor, so the natives need no rewrite for it.

**What I would do instead.** Cut no natives rung. If you want speed work now, there are two options:

- A probe that times microGPT's `RR64` inner loop compiled, against a Java model, on a quiet machine. F-301 has no timing.
- Moving decision B's design forward, which needs your word on the phase order.

**Decisions it touches.**

- P-58: every native binding is a `builtinPrimitive` call naming a static helper. "The other form, `import java` declarations written in the library itself, is not taken." The rung reverses it.
- P-33: phase 6, speed, comes after the switch-over and microGPT compiling.
- P-17: unboxed doubles are where the saving is.
- P-29: walk's speed is irrelevant, but walk must still run.

Sources:
- `questions-q.md`: the scenario and F-301, F-180, F-298.
- `explorations/perf-probes/helper-calls/REPORT.md`, sections 4 to 6: identical bytes and allocation; cost in boxes; phase 6's direct `invokestatic`.
- `explorations/coordinator/POSITIONS.md`: P-58, P-17, P-29, P-33.
- `explorations/coordinator/PLAN.md:130-132`: phase 6, decision B.
- `Library/FortressLibrary.fss` (grep): `RR64` is declared at `:386`, with 63 `simpleDoubleArith` strings in the file.
- `Specification/appendices/changes.tex:4926-4995`: the natives effect P-58 built.

---

## 6. A helper over the run time's state

**Failure 1, the compile stop.** 'No Fortress type (yet) for foreign Java type descriptor 'Ljava/lang/Thread;'' (`compiler/nativeInterface/FortressMethodAdapter.java:302`) is F-106. The wrapper generator wraps every public, protected and package method of a class that `import java` names, and the rewrite names `runInfo`. A method with an unmapped type refuses the whole import. Dropping `public` does not help: `visitMethod` skips only `private` methods, constructors, static initializers and the unsayable types (`FortressMethodAdapter.java:257-275`). A package-private `setUp` is still wrapped. Worse, `MainWrapper` is in `runtimeSystem`, so it could no longer call it, and Java would refuse that call. `private` would skip it but also bar `MainWrapper`. The `Thread` parameter is unused anyway.

**Failure 2, `threads = 0`.** This is F-337, not a fault of the compiled main. `MainWrapper` does call `runInfo.setUp`, but it is loaded by the system loader. `InstantiatingClassloader.mustUseSystemLoader` lists `MainWrapper` and no helper class (`runtimeSystem/InstantiatingClassloader.java:2969-2989`). So the main sets the system loader's copy of `runInfo.count`, and the program's helper reads the instantiating loader's own copy, still 0. Walk loads `runInfo` once, so it prints 4. F-337's own demonstration is this failure exactly ('count =  0' against 'count =  2'). **The row is wrong; I do not file it.** The record already states the rule: "a helper over the run time's state keeps that state on a class that the loader delegates."

**Layout.** Do as `programArgs` does with `MainWrapper.cachedArgs` (`nativeHelpers/programArgs.java`; `MainWrapper.java:21`, `:94`; walk's `interpreter/glue/prim/StringPrim.java:125`):

- `MainWrapper` gets `public static int cachedThreadCount;`. The compiled main sets it at its start, beside `cachedArgs` and before `initializeInRootTask`, from the count its pool uses (`FortressExecutable.numThreads`). Walk's driver sets it from its own count (`interpreter/Driver.java:526-535`).
- `runInfo` holds only `public static int threads() { return MainWrapper.cachedThreadCount; }`. It has no state and no setter, so every method maps (`int`), and F-106 is met. No change to `mustUseSystemLoader` is needed.
- I would not add `runInfo` to `mustUseSystemLoader`. F-337 gives the delegated-class layout as the way, and widening the list is a loader change beyond the rung.

**Test.**

- A compiled test, `compiler_tests/NativeHelperThreadCountCompiled.fss`, binding `runInfo.threads` in its own declaration, with `compile`/`link`/`run` and `run_out_contains=PASS`. It asserts `threadCount() = 4`. The harness pins `FORTRESS_THREADS=4` for every JVM it starts (`tests-running.md:33`; `build.xml:1257`, `:1510`), so 4 is known and differs from the stale 0.
- A walk twin asserting 4.
- Show the compiled test failing first with the state on `runInfo`, as in the trial, then passing with it on `MainWrapper`.
- Outside the gate, run it once at `FORTRESS_THREADS=1` (`tests-writing.md:141`).

**Report lines.**

- "The compile stop is F-106. The wrapper generator wraps every non-private method of `runInfo`, and `setUp`'s `Thread` has no Fortress type. Dropping `public` would not skip it (`FortressMethodAdapter.java:262` skips only `private`), and `MainWrapper` could not then call it. The setter left the helper class."
- "`threads = 0` on the compiled path is F-337, not a defect of the main. `MainWrapper` set the system loader's copy of `runInfo`, and the program read the instantiating loader's copy. The count now lives in `MainWrapper.cachedThreadCount`, which the compiled main and walk's driver set, and `runInfo.threads()` reads it, as `programArgs` reads `cachedArgs`. I filed no ledger row: the draft row 'the compiled main does not pass the thread count' is wrong."
- "Shown by `NativeHelperThreadCountCompiled` (asserts 4 under the harness's `FORTRESS_THREADS=4`; it failed at 0 with the state on the helper) and its walk twin."
- For the skill (a defect of the record): `references/compiler.md`, "Natives", says "The wrapper generator wraps every method of a class that it is given, the private methods too". That contradicts F-106 and the code (`FortressMethodAdapter.java:262-264`) and should be corrected.

Sources:
- `questions-q.md`: the scenario and F-337, F-106.
- `compiler/nativeInterface/FortressMethodAdapter.java:257-302`: what is wrapped and the exact message.
- `runtimeSystem/InstantiatingClassloader.java:2969-2989`: `MainWrapper` delegated, helpers not.
- `runtimeSystem/MainWrapper.java:21`, `:80-110`: `cachedArgs` set before the program.
- `nativeHelpers/programArgs.java`: the layout to copy.
- `interpreter/glue/prim/StringPrim.java:125` (grep): walk's driver sets `cachedArgs`.
- `runtimeSystem/FortressExecutable.java`, `interpreter/Driver.java:526-535` (grep): where each path computes its thread count.
- `ProjectFortress/compiler_tests/NativeHelperProgramArgsPassedCompiled.test`: the compiled test's form.
- `references/tests-running.md`, `references/tests-writing.md` (grep), `build.xml` (grep): `FORTRESS_THREADS=4` pinned.
- `references/compiler.md`, "Natives": the contradicting sentence on private methods.
