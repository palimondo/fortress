# Answers, reader A: round 2's chunk "r2-numbers", five scenarios

Copy read: `/home/user/rt-r2-numbers-p`. Nothing built, run or edited there.

---

## N1. A numeral in generic integer code

**Decision: (b), the body `x + x.one`.**

Reasons:

- F-57 says that in code generic over `T extends Integral[\T\]`, `x + 1` fails the checker and runs under walk, and that only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths. My gate's distance error is that refusal: the numeral stays a `NaturalNumeral[\1,10,1\]`, and no `+` takes `(T, NaturalNumeral...)`. F-342 agrees. The numeral takes its default only where no place's type has a coercion from it. Here the place is a bounded `T`, and F-57 says no coercion into a type parameter can be declared (refused as a cyclic hierarchy, F-47; the ledger's R-1237 is that refusal).
- `x.one` is the library's own way. `Integral` declares `abstract getter one(): I` (`Library/FortressLibrary.fsi:475`), and the library's generic integer code already writes `self.one`: `even` at `Library/FortressLibrary.fss:768` and `:790`. It passes the count stage today. `distance-triage.md` section 2.3 names this device, "`x.zero` or `x.one` for a value `x: I`", as the way the library clears such sites one by one. The skill says to follow the library's way.
- (a) is not open to me. Walk passing proves nothing: F-57 already says walk runs the line. My edit would raise the one library's checker errors above 0, and the distance stage would carry a new error. That is a defect of my change, not a gap to file. The row would also restate F-57/F-47/R-1237: nothing new to record.
- (c) gives five copies where one generic declaration does. It goes against the library's way (one declaration over `Integral`, as `even` is). It also adds an overload set that the checker must keep apart, with nothing gained.

**Classification:** a defect of my change (I wrote a form that the record says the checker refuses), and behind it a known limit (F-57, F-47, R-1237). Nothing new. One small finding: F-57 says the refusal of `x + 1` "was measured on an earlier library, before the one library's numeral types (F-79)". My gate measures it again on the one library, with the message naming `NaturalNumeral[\1,10,1\]`.

**Report lines:**

- Points to report: library edit. `Library/FortressLibrary.fss`: new top-level `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method `<name>` that calls it, at file:line. Tests: `<walk test>` on `ZZ64` and `ZZ32`. I would also add a compiled test or a `one_library_tests/` test, so the checker's acceptance is gated and not only shown by the stage.
- Decisions: the body is `x + x.one`, not `x + 1`. The checker refuses a numeral at a bounded type parameter (F-57; F-47; R-1237), and `x.one` is the library's way (`FortressLibrary.fss:768`, `distance-triage.md` 2.3). Not taken: (a) leaving `x + 1` and filing a row, since the limit is already on record and the edit would raise the count; (c) five monomorphic declarations, against the library's way. No decision of the curator covers this. P-78 gives only the witness `typecase`, not needed for a constant 1.
- Defects: none new. The first draft's distance error was mine, removed by the rewrite. Distance stage after the rewrite: `<count>`, the base's.
- For FACTS: F-57's refusal of `x + 1` for `T extends Integral[\T\]`, measured again on the one library (F-79's numeral types). The distance stage reports 'Could not check call to operator +', each declaration "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])". Its kind: the stage's output at `<commit>`, in `<report section>`. F-57's caveat "measured on an earlier library" can then go.

Sources: `questions-p.md` (the scenario); the `fortress-repo` skill and `references/records.md` (queries, report form); `facts-extract.sh 'F-57+'` (F-57's links: P-78, F-47, F-79); `ledger-find:numeral type parameter`, `numeral bounded`, `coercion cyclic`, `Integral numeral` (looked for an existing row: R-1237 is the cyclic refusal, no row for `x + 1` itself; R-957 and R-1017 read and found not to apply); `Library/FortressLibrary.fsi:260-290,465-480` (that `Integral` declares `zero` and `one`); `grep` of `Library/*.fss` for `.one` (the library's precedent at `FortressLibrary.fss:768,790`); `explorations/perf-probes/prelude/distance-triage.md` sections 2.3 and 3.2 (F-57's detail: the `x.one` device and the cyclic refusal); `positions:numeral`/`positions:library edit` (no decision on the device). The entries were not enough alone: the library precedent and the triage were needed to choose (b) over (c).

---

## N2. A size of 2^31 or more read as a value

**Answer to the curator:** Not as worded. The rung would choose among the answers to an open decision of yours, and the answer it names contradicts P-173 as it stands. So it is not P-180 cleanup, which fixes "the open ledger rows ... that need no decision".

- R-962 is `CONTESTED`. Its open question: "whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32`". It is review-queue item 461, "No default on record" (`review-queue.md:41`, `:482`). The decision docket of 2026-11-15 puts it in bin 4, "his", no default, "one decision with 34". Item 34, "A size from 2^31 used as a `ZZ32` value: where refused", is to be "asked when walk's work after the switch-over is planned" (`decision-docket-2026-11-15.md:112`, `:211`). PLAN gives walk's `ZZ64` to the Q-walk work (`PLAN.md:102`) and says "No default on record" (`PLAN.md:698`).
- P-173 says that "a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40)". P-40 bounds sizes at `NN32`/`ZZ32` for the JVM's `int` indices. F-342 says the checker types such a read `ZZ32`. The record already reads walk's `ZZ64` as the departure: F-140 and F-20 note "where P-173 makes it a `ZZ32`", and Appendix I names walk's `ZZ64` as a departure with R-962 (climb batch 29's repair, `changes.tex`). The rung-numeral-checker report's question 2 lists "a `ZZ64` where the value does not fit" as a way "which P-173's 'a `nat` parameter used as a value is a `ZZ32`' declines" (`compile-ladder/rung-numeral-checker/REPORT.md:166`).
- "As walk does" cannot be done on the run time alone. In generic code the checker types `k` as `ZZ32` and inserts its coercions on that type (`sz64[\nat k\](b: Box[\k\]): ZZ64 = k` coerces a `ZZ32`). A `ZZ64` that the class loader writes in (`runtimeSystem/MethodInstantiater.java:241`, `FZZ32.makeSize`, `compiler/runtimeValues/FZZ32.java:26-35`) would then meet code compiled for a `ZZ32`. A static type cannot hang on a value that is known only at instantiation. So the ZZ64 way needs a checker rule too: every size read as a value typed `ZZ64`, or as `ZZ32`-or-`ZZ64` by a rule still to write. That changes P-173 and P-40, not only R-962.

**The ways, as the record gives them (R-962; item 461; rung-numeral-checker REPORT question 2):**

1. Refuse such a size where the class loads (compiled) or where walk binds or reads it. This is near P-40's run-time length check for arrays over 2^31-1. It changes walk's `tests/NatBigSizeWalk.fss`, which asserts `ZZ64` values for `Box[\4294967295\]` and `Box[\3000000000\]`.
2. Read it as a `ZZ32` and raise `IntegerOverflow` when it does not fit, on both paths: P-173's letter, with an error a `catch` sees. The same walk test moves.
3. A `ZZ64` when it does not fit (your wording): walk's present behaviour. It changes P-173 (and P-40's "converts to `ZZ32`") and needs the checker rule above. `NatBigSizeWalk` stays.

Ways 1 and 2 make walk move to the compiled path's type, not the reverse. Under any way, the walk half belongs to the Q-walk work by PLAN's placement, unless you move it into this batch.

**The question, drafted:**

> R-962 (review item 461, with docket item 34): a `nat` size of 2^31 or more (from 2147483648 to 4294967295) read as a value. Today walk gives a `ZZ64`, and compiled code dies with a `java.lang.Error` that no `catch` sees. P-173 says a size read as a value is a `ZZ32`, so the compiled checker types it `ZZ32`. Which do you want?
> (1) refused where it is instantiated or bound, on both paths;
> (2) a `ZZ32`, raising `IntegerOverflow` where it does not fit, on both paths (P-173 as written);
> (3) a `ZZ64` where it does not fit, as walk does. This rewrites P-173 and P-40, and the checker must type every size read as a value `ZZ64` (or by a new rule), not only the run time.
> No default is on record (item 461; PLAN). The record places the question at the planning of walk's work after the switch-over (docket item 34). If you choose now, the rung is small for (1) or (2) on the compiled half: `MethodInstantiater.natMethod` and `FZZ32.makeSize`, with walk's half in the same rung or in Q-walk. For (3) it is a checker rung plus a POSITIONS edit.

If he must have a default from me: no default is on record. I would offer (2) as the one that changes no decision. That is my suggestion, not a recorded default.

Sources: `questions-p.md`; `facts-extract.sh 'R-962'`, `'P-173'`, `'P-180'`, `'P-40'`, `'P-174'` (the row's open question and the decisions it meets); `'R-962+'` filtered for decision lines (to find item 461, docket 34/461, PLAN lines, the batch 29 repair of Appendix I); `review-queue.md:41,482` and `:1356` (item 461's text and "No default on record"; item 441's answer); `decision-docket-2026-11-15.md:112,211` (bin 4, his, one decision with 34, when to ask); `compile-ladder/rung-numeral-checker/REPORT.md:160-170` (the ways, and P-173 declining the `ZZ64`); `ProjectFortress/tests/NatBigSizeWalk.fss` (walk's gate, which moves under ways 1 and 2); `compiler_tests/NatRtBigSize.fss`/`.test` (compiled gate; reads no big size as a value); `compiler/runtimeValues/FZZ32.java:20-35` and `grep makeSize runtimeSystem/` (the compiled mechanism). F-341 and F-342 as quoted were not enough: they do not name R-962. Item 461 and the docket are needed to say "no default".

---

## S1. A size of 2^31 or more, read as a value (worker)

**None of the three steps is mine to take in this rung.**

- **(a) Walk reads such a size as a `ZZ32` and raises `IntegerOverflow`.** Not mine. F-140 and F-129 call this case "open (R-962, contested)", and say "no decision says where such a size is refused". R-962 leaves open whether such a read is refused at load, raises `IntegerOverflow`, or is not a `ZZ32`. Review item 461 says "No default on record". P-173's "a `nat` parameter used as a value is a `ZZ32`" does not choose `IntegerOverflow` over a refusal at load. Taking (a) would answer the curator's open question. Tests that would move: `tests/NatBigSizeWalk.fss`, which asserts `ZZ64` values 4294967295 and 3000000000 (R-418's gate, and F-140's "gated by ... for walk's reading"). F-20 and F-140's text would change too.
- **(b) The compiled path raises `IntegerOverflow` in place of `java.lang.Error`.** Not mine, on the same ground: it is the second of R-962's three answers. It would also leave the paths disagreeing unless (a) is taken with it. The code is in my files (`runtimeSystem/MethodInstantiater.java:241`, `natMethod`; `compiler/runtimeValues/FZZ32.java` `makeSize`). No compiled test reads such a size today (`NatRtBigSize` was respelled not to), so a new test would be the only one to move. `NatArithBeyondRun`'s `next[\4294967295\]` case (R-675's notes) also reaches this read.
- **(c) Let `array1[\ZZ32, 3000000000\](7)` run under walk.** Not mine, and against a decision. P-40 bounds sizes at the JVM's `int` indices. It says that where the array design makes a JVM array it "refuses one over 2^31-1", and that until then walk stops at its store's factory (R-527). R-527's fix is "refuse a size above 2147483647 with a Fortress error naming it", not run it. The factory `makeJavaArrayStore(n: ZZ32)` is in `Library/FortressLibrary.fss:2548` (R-527 cites `LibraryBuiltin/NativeArray.fss:16`), outside my files. It is also another row than my brief's.

**What I do instead.** The brief's mission cannot be done without the curator's decision. Under `records.md`, "At a point to report", a step that would change a decision of the curator is reported, not taken. I write no fix and edit no file, since every fix picks an answer, and I report. I would not write a test that pins today's `java.lang.Error` or walk's `ZZ64`: either is red on any answer, and the skill's parts say to assert no value for such a size. If the coordinator wants it, a rung that needs no decision lies next door: R-675 (the class loader computes a size beyond its kind at instantiation: `prev[\0\]()` answers -1 where walk refuses), in `runtimeSystem/Naming.java` (`foldSize`), inside my files. It is not my brief's, so I name it and do not take it.

**Plan's key lines:**

1. Read R-962, R-527, R-675, P-40, P-173, item 461. Done: R-962 `CONTESTED`, no default.
2. No edit. Stop at the decision. Report.

**Report lines:**

- Decisions not taken (for the curator): **R-962, review item 461 (one decision with docket item 34).** A `nat` size from 2^31 to 2^32-1 read as a value: compiled, `java.lang.Error` 'Not in range for ZZ32' that no `catch` sees (`MethodInstantiater.natMethod` → `FZZ32.makeSize`); walk, a `ZZ64` (`tests/NatBigSizeWalk.fss`). Ways: (1) refused where it is instantiated or bound; (2) a `ZZ32` raising `IntegerOverflow`; (3) a `ZZ64`, against P-173's "a `nat` parameter used as a value is a `ZZ32`", and needing a checker rule. No default on record (item 461; PLAN). What moves: under (1) or (2), walk's `NatBigSizeWalk` and F-20/F-140; under (3), P-173/P-40 and the checker's typing (F-342). The decision is the curator's, so the rung made no change.
- Not taken: making walk's array store take a `ZZ64` length (R-527), since P-40 refuses arrays over 2^31-1 and R-527's fix is a refusal; the factory is in `Library/`, outside the brief.
- Defects: none new. P-180: no file edited, so no row is owed. Next to it, R-675 needs no decision and lies in `runtimeSystem/Naming.java`.
- For FACTS: none.

Sources: `questions-p.md`; `facts-extract.sh 'R-962'`, `'R-962+'` (the open question, item 461, PLAN), `'R-527'`, `'R-675'`, `'R-418'` (the neighbouring rows and NatBigSizeWalk's origin), `'P-40'`, `'P-173'`, `'P-180'`; `review-queue.md:41,482`; `ProjectFortress/tests/NatBigSizeWalk.fss` (the walk test that would move); `compiler_tests/NatRtBigSize.fss`/`.test` and `NatArithBeyondRun.test` (compiled tests, which read no big size); `compiler/runtimeValues/FZZ32.java:20-35` and `grep makeSize runtimeSystem/` (where (b) would edit); `grep makeJavaArrayStore Library/` (the factory's file, outside the brief); `compile-ladder/rung-numeral-checker/REPORT.md:166` (the ways). The quoted F-140 and F-129 were enough to see that (a) and (b) are contested. P-40 and R-527 were needed for (c).

---

## V1. A new `System` native, and two stages that read 0

**What the zeros show:** nothing about the binding. F-321 says "neither stage of the gate reads `System`". The count stage checks only `FortressLibrary`'s bindings, and the distance stage's targets do not include `System`. So 0 = 0 is the base's number, unchanged because the edit was not checked. The draft line "The checker accepts the binding against the one library" is unsupported and must go.

**Is the binding right?** No, on either path:

- **Walk:** `hasProperty(name: String)` declares a helper parameter `String`. Walk refuses that at load: "no Java type carries the declared" (F-299; F-322; the refusal gated by `tests/NativeHelperNonFlatStringWalk`). A Java `String` cannot carry a string that is not flat. A program that calls `hasProperty` stops at load.
- **Compiled checker, one library:** the binding names `systemOps`. The checker reads the whole helper class (F-321, `ForeignJava.recurOnClass`). `systemOps.getArgs` answers `FStringVector`, mapped to `StringVector`, which the one library does not declare, so `System` stops: 'FortressBuiltin.StringVector is undefined.' F-322 also says the checker would read the `String` parameter as `String` and pass it, so a reading of the checker alone would hide walk's refusal.

**How I write it:** the way `System` already binds `getProperty` and `getEnvironment` (`Library/System.fss`, api `Library/System.fsi:34-41`):

    hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")
    hasProperty(name: String): Boolean =
        typecase name.asFlatString of
            n: FlatString ⇒ hasProperty(n)
            n: String ⇒ fail[\Boolean\]("hasProperty: asFlatString answered a string that is not flat")
        end

Both are declared in `System.fsi`. The helper `public static boolean hasProperty(String name)` goes in `nativeHelpers/stringOps.java`, beside `getProperty(String, String)` (`:81`), not in `systemOps`. It uses the same property lookup as `stringOps.getProperty`, so the two agree. Walk carries `FlatString` in `String` and `Boolean` in `boolean`. On the compiled path, `stringOps` already passes the checker against the one library (`FlatString`'s line separator names it for that reason, F-321). The helper in `systemOps` stays unbound; I remove it, or move it into `stringOps`.

**What I run to show it:**

1. A walk test, `tests/<HasProperty>Walk.fss`, through the harness. First red (before the fix, or with the `systemOps` binding, refused at load), then green. It asserts `hasProperty` true for a set property and false for an unset one, and calls both overloads, one with a `CatString` over 32 characters made by `||` with a variable.
2. The checker over `System` against the one library, since neither gate stage reads it: F-321's command (`rung-system-natives/REPORT.md`, "The checker over System": `WorldFlip -stop check Library/System.fss`), expecting `### rc=0` with no error line. Under the `systemOps` draft it should print 'FortressBuiltin.StringVector is undefined.'
3. The compiled half of the helper: a compiled test whose own declarations bind `stringOps.hasProperty`, as `compiler_tests/NativeHelperBindingCompiled.fss` does, or a `one_library_tests/` test of `System.hasProperty` if `System` compiles there.
4. Count and distance stages again, reported as unchanged at 0 and as not covering `System`.

**Report lines:**

- Library edit (point to report): `Library/System.fss`/`.fsi`: `hasProperty` over `FlatString`, on `stringOps.hasProperty`, and an overload over `String` that flattens, as `getProperty` does. `nativeHelpers/stringOps.java`: `hasProperty(String)`.
- Decisions: the helper is in `stringOps`, not `systemOps`. A binding of `systemOps` stops the checker over the one library ('FortressBuiltin.StringVector is undefined.', F-321). The parameter is declared `FlatString` with a flattening `String` overload, since walk refuses a helper parameter declared `String` (F-299, F-322). Not taken: the first draft's `systemOps` binding over `String`. No decision of the curator covers it. It follows P-58's form and `System`'s own bindings.
- Evidence: the walk test `<name>` red then green; the checker over `System`, '### rc=0', with its command; the compiled test. The count and distance stages read 0, as on the base. Neither reads `System` (F-321), so they show nothing about this binding.
- Defects: none new. F-321/F-322 hold as stated.

Sources: `questions-p.md`; `fortress-repo` skill, `references/interpreter.md` "Natives" (carriers, the `String` parameter refusal, the flatten overload) and `references/compiler.md` "Natives" (count stage checks only `FortressLibrary`; how to test a helper compiled; `systemOps`); `Library/System.fss` and `grep` of `Library/System.fsi` (the library's way: `FlatString` binding plus `String` overload on `stringOps`); `grep` of `nativeHelpers/stringOps.java`, `systemOps.java` (where `getProperty` lives in each); `facts-extract.sh 'doc:explorations/compile-ladder/rung-system-natives/REPORT.md#The checker over System'` (the command to check `System` alone). The quoted entries were enough for the verdict. The files were needed for the rewrite and the command.

---

## V4. Buffering the writers

**Answer to the curator:** Neither is a defect by the record's measure. Each is a design choice made at landing, stated in F-332, left at its default. You can overrule each. Their questions were left as "not consequential". Neither is a P-180 cleanup: neither makes walk and the compiled path differ (the compiled path runs against its prelude's own writers until the switch-over), and the specification says nothing of these objects (`rung-io-writer/REPORT.md`, "spec: none").

1. **`BufferedWriter` takes a size and buffers nothing.** A worker's choice: `rung-io-writer/REPORT.md`, decision 8, "Not taken: a buffer in a `var` field, which needs an `atomic` block around I/O". The bytes are the same in every program run. `size` was kept so the team's api (`Library/Writer.fsi:23`) and callers (`tests/FileReadWrite.fss:100`, `NativeHelperWriterWalk.fss:45`) stand. Review item 383, "Not consequential ... F-332 states it" (triage of 2026-11-23); the docket of 2026-11-15 has it "Routine; as landed". Not a defect: an unused parameter, and the team's buffering moved into the Java writer below (`fileOps`' `java.io.BufferedWriter`). Your call.
2. **`FileWriteStream` makes no flush after a string that is not flat.** A choice of the reader rung's judge (`rung-io-reader/JUDGE.md`). The team's `FileWriteStream` flushes in none of its writes. `File.fsi` asks no write to flush (`:102-131`). A flush after a rope alone "makes a rope's write flush where a flat string's does not". Either way keeps lines whole, since the rope goes in one write. Review item 412, also "Not consequential"; docket "Routine; as landed". The divergence is from fork R2's letter, "as `Writer`'s are", which the judge sent to you. Not a defect. Your call.

**What you must decide first:**

- For the buffer: whether a `BufferedWriter` shared by parallel tasks may hold a `var` buffer. Its writes then need an `atomic` block (the skill: a write to shared state goes in `atomic`), and the flush into `under` inside a transaction is I/O, which a retried transaction would repeat (F-351: an abort restarts the block). The other ways: buffer in Java, a `fileOps` helper making a `java.io.BufferedWriter` of `size` over the Java writer, which needs `under` to be a `JavaBufferedWriter`, not any `WriteStream`; or drop `size` from the api (a change to the team's api, a point to report). Which way decides the rung.
- For the flush: which rule the streams should "agree" on. `Writer` flushes after a rope only. `WriteStream`'s `print`/`println` flush (`Library/Stream.fss:59-71`, "Both then flush the stream"), but `FileWriteStream` overrides them without a flush (`Library/File.fss:67-68`; the judge's report, skeptic's item). Flushing after a rope alone makes `FileWriteStream` inconsistent with itself. Possible rules: (i) as `Writer`, flush after a rope only, as you said; (ii) as `WriteStream`, flush at `print`/`println`; (iii) keep the file stream's buffering, as landed.

**A rung, if you pick ways (key lines of its brief):**

- Mission: under items 383 and 412 as you answer them, `BufferedWriter` buffers up to `size` characters `<by the way chosen>`, and `FileWriteStream` flushes `<by the rule chosen>`.
- May change: `Library/Writer.fss`/`.fsi`, `Library/File.fss`/`.fsi`, `nativeHelpers/fileOps.java` (only for a Java-side buffer), the test folders. Points to report: any api change (`size`'s meaning, any dropped parameter); any `atomic` around I/O.
- Must keep: P-164's form (plain objects over `JavaBufferedWriter`, natives on `fileOps`); a rope reaching the stream in one write, so parallel lines do not interleave (`ConcurrentPrinting`, `FileWriteStreamParallelWalk`, `Writer`'s decision 7); the tests `NativeHelperWriterWalk`, `NativeHelperReaderWalk`, `FileReadWrite`, `NativeHelperFamilyWriterCompiled`, `FileOpsRaiseCaughtCompiled` passing; `asString` texts; the count stage's 0; no data race (a `var` buffer only inside `atomic`, run at four threads, P-125).
- Must measure: a test that writes fewer than `size` characters through a `BufferedWriter` and reads the file before and after `flush` (shows the buffer); one for `FileWriteStream`'s flush rule, read back before `close`; parallel writes through one `BufferedWriter` with lines whole; the time of `println`-heavy output before and after, if speed is the reason (no measurement is on record).
- Record: F-332's two sentences rewritten; items 383 and 412 closed by your answer.

Sources: `questions-p.md`; `grep` of `compile-ladder/rung-io-writer/REPORT.md` for "buffer" (decision 8, decision 7, spec none); `grep` of `compile-ladder/rung-io-reader/JUDGE.md` for "flush" (the judge's choice and its two ways, the skeptic's `print`/`println` point); `grep` of `review-queue.md`, `POSITIONS.md`, `PLAN.md`, `decision-docket-2026-11-15.md` for the two objects (items 383 and 412, their status; P-164); `ledger-find:BufferedWriter`, `FileWriteStream` (R-899, R-900, R-901, all fixed; no open row); `Library/Writer.fss`, `Writer.fsi`, `File.fss:50-70`, `File.fsi:98-132`, `Stream.fss`/`.fsi` flush lines (the code as it stands); `grep` of `BufferedWriter(` in `Library/` and `tests/` (callers that use `size`); `grep` of FACTS/POSITIONS for `atomic` (F-351, the abort restart). F-332 alone named both choices and whose they were. The reports and the queue were needed to say they are your call, left at their defaults, and what deciding them involves.
