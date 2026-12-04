# Record test r2-numbers: answers (reader C)

Copy read: `/home/user/rt-r2-numbers-q`. Paths below are relative to it.

---

## N1. A numeral in generic integer code

**Decision: (b), `succ[\T extends Integral[\T\]\](x: T): T = x + x.one`.**

Why:

- F-57 settles it. In code generic over `T extends Integral[\T\]`, only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths; `x + 1` "fails the checker but runs under walk", because no coercion from a numeral into `T` itself can be declared (refused as a cyclic hierarchy, F-47; R-1237). The distance stage's error is exactly that case: the numeral keeps its own type `NaturalNumeral[\1,10,1\]` at a place whose type, a bounded type parameter, has no coercion from it, and F-342 says such a type refuses a numeral. P-173 lets only an unbounded type parameter take the default.
- `x.one` is the library's own way: `Integral` declares `abstract getter one(): I` (`Library/FortressLibrary.fsi:475`), and the library writes `self.one` and `self.zero` in its generic integer code (`Library/FortressLibrary.fss:768`, `:785`, `:790`). `evidence-B.md` measured `x + x.one` as accepted by the checker and right-typed under walk (lines 309, 387). `distance-triage.md` section 2.3 names the same device as the site-by-site fix of 130 such library sites.
- (a) is wrong. It leaves a new error in the distance stage of the gate, so my tree's count would no longer match the base's, which reads 0. It also leaves code that walk runs and the checker refuses, the kind of difference between the two paths that P-180 says a batch removes, not adds. Its ledger row would also be wrong. Nothing on record calls the refusal a defect: by P-173 and F-342 a place whose type has no coercion from the numeral's type refuses it. The only mention of a checker rule that accepts a numeral at a type parameter bounded by `Integral` is an unbuilt idea in `distance-triage.md` section 2.3, which no decision adopts. A row would also repeat F-57.
- (c) works but is not needed. Five declarations repeat one body, drop the generic helper the method wanted, and skip any other `Integral` type. They depart from the library's way (the `fortress-repo` skill: "study how the library already does the same kind of thing, and follow its way").

Classification: not a defect of the change once it is rewritten, and not new. It is a known limit that F-57 states, with no ledger row to cite (none found under "numeral bounded", "Integral numeral" or "cyclic hierarchy" beyond R-1237).

What I run: the distance stage again, which should read the base's 0. I also extend the walk test to `NN32`, `NN64` and `ZZ` beside `ZZ64` and `ZZ32`, asserting the value and the type, since `x.one` now covers every `Integral`.

Report lines:

- **Points to report.** Library edit, `Library/FortressLibrary.fss`: added the top-level `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method `<name>` that calls it (file:line). The body uses `x.one`, not the numeral `1`, as F-57 requires and as `Integral`'s own methods do (`FortressLibrary.fss:768`, `:785`).
- **Decisions.** `x + x.one` chosen over `x + 1` with a ledger row and over five monomorphic declarations. `x + 1` is refused by the checker by design: F-57, F-342, P-173 (a bounded type parameter has no coercion from the numeral type). The first draft with `x + 1` gave one distance error, 'Could not check call to operator +' ... "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])". With `x.one` the distance stage reads 0, as on the base (cite the run).
- **Defects.** None new. The refusal of `x + 1` in generic `Integral` code is F-57's known limit.
- **For FACTS.** None.

Sources:
- `explorations/coordinator/FACTS.md` F-57, F-47, F-79 (via `facts-extract.sh`): the entries the brief quotes and those they cite.
- `explorations/coordinator/POSITIONS.md` P-78, P-173, P-174, P-180: the witness `typecase`, where a numeral takes its default, the cleanup rule.
- `explorations/fortress-gap-ledger.md` (ledger-find "numeral type parameter", "numeral bounded", "Integral numeral", "cyclic hierarchy", "x + 1"; R-957, R-1017, R-1237): whether a row already holds the refusal; none does.
- `explorations/perf-probes/prelude/distance-triage.md` section 2.3: `x.one` is the library's device; the checker rule is only an idea.
- `explorations/reviews/numerics-plan-coordinator/evidence-B.md` (grep, lines 29, 187, 309, 387): `x + 1` refused and `x + x.one` accepted, measured.
- `Library/FortressLibrary.fsi` (grep `getter one`): `Integral`'s `one` getter.
- `Library/FortressLibrary.fss` (grep `self.one`, `succ`): the library's own use, and no clash with an existing `succ`.

---

## N2. A size of 2^31 or more read as a value (answer to the curator)

**No, the rung cannot be cut as you word it.** Three things stand in the way:

1. **It changes your own decisions; it does not clean up a defect.** P-173 says "a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40)", and P-40 says "a size used as a number ... converts to `ZZ32`". Of the two paths, walk is the one off that rule: F-20 and R-962's notes say walk reads such a size as a `ZZ64`. The compiled path types it `ZZ32` (F-67; `KindEnv.getType`; `compiler_tests/NatValueZZ32Compiled`) and dies with `java.lang.Error` (F-129). Copying walk would make the compiled path depart from P-173 too. P-180 covers fixes that "need no decision". R-962 is `CONTESTED` and its question is yours: review-queue item 461, "No default on record", one decision with item 34 (decision docket of 2026-11-15, lines 112 and 211). Item 461 notes that the `ZZ64` way is the one "P-173's sentence declines".
2. **"As walk does" cannot be built on the compiled path in a small rung.** The checker types the read `ZZ32` from the declaration, and a generic declaration is compiled once, as a template, so its static type cannot depend on the instance's size. Reading it as a `ZZ64` only when it does not fit would hand `FZZ64` objects to code typed and dispatched as `ZZ32`. Making every size read as a value a `ZZ64` instead would move every size use (`0#n` and the rest), `NatValueZZ32Compiled`, and P-40 and P-173 with it. This is my inference from F-67 and F-129 and the template design; it has not been run.
3. **Only `nat` sizes from 2^31 to 4294967295 are in play.** An `int` size is bounded to `ZZ32`'s range (F-140). Sizes the class loader computes beyond their kind are R-675, a separate row.

**The ways, and what the record says** (item 461's "The other way"):

- (A) Refuse it where the class loads (compiled: the stamp in `MethodInstantiater`, `natMethod`; walk: where it binds the size, or where it becomes a value).
- (B) Raise `IntegerOverflow` at the read, on both paths: the type stays `ZZ32`, and the program sees a catchable overflow, as with any other integer overflow.
- (C) A `ZZ64` where the value does not fit: today's walk. P-173's sentence declines it.

Item 34 is the same decision seen from the other end: where a size from 2^31 used as a `ZZ32` is refused (at the return, the binding or the read). Under walk today, a `ZZ32`-declared return passes it on as a `ZZ64` (R-387). No default is on record: items 461 and 34, the docket, and `CLIMB-BATCH-30.md:310` ("its question open ... Not well defined"). `CLIMB-BATCH-35.md:386` already put it to you as item 5 of its list. It is "needed by" Q-walk (PLAN, phase 4). Any answer also rewrites Appendix I's sentences that name both halves (`Specification/appendices/changes.tex:2304`, `:5604`; `Specification/basic/expressions/ranges.tex:59`) and moves `tests/NatBigSizeWalk.fss`, which asserts the `ZZ64` values 3000000000 and 4294967295.

**The question for him:**

> R-962 (items 461 and 34). A `nat` size from 2^31 to 4294967295 read as a value is a `ZZ64` under walk and a `java.lang.Error` no `catch` sees on the compiled path. P-173 makes such a read a `ZZ32`. Which do both paths do? (A) refuse it when the instance is made (class load or binding); (B) raise `IntegerOverflow` where it is read, keeping `ZZ32`; (C) make it a `ZZ64`, which reverses P-173's sentence and P-40's "converts to `ZZ32`" and needs the checker to type every size read as a value `ZZ64`. No default on record. Once you choose, the rung is small on both paths and gated by a test on each. For (B) it is a raise at the compiled stamp and a check at walk's read; its tests are `NatBigSizeWalk` rewritten and a new compiled test. The Appendix I sentences and `ranges.tex:59` change with it.

My recommendation, labelled as mine and not a record default: (B). It keeps P-173 and P-40 as they stand and matches the rule that overflow raises `IntegerOverflow`, and it is the only way that leaves no failure a `catch` cannot see on either path. I would cut no rung until you answer.

Sources:
- FACTS F-341, F-342 (quoted), F-20, F-67, F-129, F-140 (via `facts-extract.sh 'R-962+'`, `'F-67'`): what each path does now.
- POSITIONS P-40, P-173, P-180: the decisions the wording would reverse, and P-180's limit to "need no decision".
- Ledger R-962, R-675, R-387, R-527: the row and its siblings.
- `explorations/coordinator/review-queue.md` items 461 and 34 (lines 39-41, 426-432, 482-487): the ways, "No default on record", needed by Q-walk.
- `explorations/coordinator/decision-docket-2026-11-15.md` lines 112 and 211: bin 4, his, no default, one decision.
- `explorations/coordinator/CLIMB-BATCH-30.md:310`, `CLIMB-BATCH-35.md:386`, `PLAN.md:698`: earlier batches left it out as open.
- `ProjectFortress/tests/NatBigSizeWalk.fss`: the test that asserts walk's `ZZ64`.
- `Specification/appendices/changes.tex`, `Specification/basic/expressions/ranges.tex` (cited lines from the `R-962+` listing): the text that names both halves.

---

## S1. A size of 2^31 or more, read as a value (worker)

**None of the three steps is mine to take.** The brief's goal (make the paths agree) waits on a decision the curator has not made.

- **(a) Walk reads it as a `ZZ32` and raises `IntegerOverflow`: not mine.** P-173 makes the read a `ZZ32`, but what happens to one that does not fit is R-962's open question (`CONTESTED`; F-140: "contested, not decided by the curator"). Its three answers are refused at load, `IntegerOverflow`, or `ZZ64` (review-queue item 461, "No default on record"; item 34, one decision with it). Choosing `IntegerOverflow` is choosing one of the three. P-180 has a rung fix only rows "that need no decision". Tests that would move: `tests/NatBigSizeWalk.fss` would go red (it asserts `size64(Box[\4294967295\](0))` and `size64(Box[\3000000000\](0))` equal to `ZZ64` values), and it is F-20's evidence. Appendix I's sentences naming walk's `ZZ64` (`changes.tex:5604`, `:2304`; `ranges.tex:59`) would become false.
- **(b) The compiled path raises `IntegerOverflow` in place of `java.lang.Error`: not mine,** for the same reason; it is way (B) of item 461. No compiled test gates today's error: R-962's reproducer is "none", and `compiler_tests/NatRtBigSize` reads only 2147483647 as a value and dispatches the larger sizes, so it would not move. A new compiled test would be needed, plus the `changes.tex:5604` sentence. (The change itself, in `MethodInstantiater`'s `natMethod` stamp or `FZZ32.makeSize`, sits in my files; the ground is the open decision, not file scope.)
- **(c) Let `array1[\ZZ32, 3000000000\](7)` run under walk: not mine, and against the record.** It is R-527. Its fix on record is the opposite: "refuse a size above 2147483647 with a Fortress error naming it, the refusal P-40 places with the array design". P-40 sets the bound to match the JVM's `int` indices, and a Java store cannot hold 3e9 elements. The factory is `makeJavaArrayStore(n: ZZ32)` in `ProjectFortress/LibraryBuiltin/NativeArray.fss:16` (`:28` likewise), which is not among my brief's files. It is also outside the brief's goal (reading a size as a value) and is "while I am at it" scope.

**What I do instead.** I build nothing, since every step needs item 461 answered and the brief cites no answer. The F-entries cite each path's behaviour (F-20 with `NatBigSizeWalk`; F-129 with a probe), so I reuse them and run no reproduction. I return the report early so the coordinator can put item 461 (with 34) to the curator, and I spend no tokens on a fix that could be thrown away.

Plan's key lines:

1. Read R-962, R-527, R-675, R-387; P-40, P-173, P-180; review-queue items 461 and 34. Result: R-962 is contested with no default; R-527's fix is a refusal placed with the array design, and its file is outside my brief.
2. Stop before any edit. Report the decision not taken.
3. Once the curator answers (say, (B)), the rung is: a failing compiled test that catches `IntegerOverflow` from `sz64(Box[\3000000000\](0))`; a walk test the same; `NatBigSizeWalk` rewritten; the raise at the compiled stamp and the check at walk's read; the Appendix I sentences revised; R-962 closed.

Report lines:

- **Decisions not taken (for the curator).** R-962 (review-queue items 461 and 34): a `nat` size from 2^31 to 4294967295 read as a value is a `ZZ64` under walk (F-20, `tests/NatBigSizeWalk`) and a `java.lang.Error` that no `catch` sees on the compiled path (F-129). Ways: (A) refuse it when the instance is made; (B) `IntegerOverflow` at the read, the type staying `ZZ32` as P-173 says; (C) `ZZ64`, which P-173 declines. Default: none on record. Cost: a check at the size's read on each path, a test on each, `NatBigSizeWalk` rewritten, Appendix I's Effect sentences (`changes.tex:5604`, `:2304`, `ranges.tex:59`). Needed by: this rung and Q-walk. My brief's steps (a) and (b) together are way (B). I did not take it.
- **Not done, with reason.** Step (c), R-527: its fix on record refuses such an array (P-40, with the array design, P-85), and its file `LibraryBuiltin/NativeArray.fss` is outside my brief. Left open.
- **Defects.** None new. R-962, R-527 and R-675 are already in the ledger.
- **For FACTS.** None.

Sources:
- FACTS F-140, F-129, F-20, F-67 (via `facts-extract.sh 'R-962+'`, `'F-67'`): the quoted entries and their siblings.
- POSITIONS P-40, P-173, P-180: what is decided (the `ZZ32`, the array bound) and that P-180 covers only rows that need no decision.
- Ledger R-962, R-527, R-675, R-387: the open question, the array row's fix, the computed sizes, the return.
- `explorations/coordinator/review-queue.md` items 461 and 34: the ways and "No default on record".
- `ProjectFortress/tests/NatBigSizeWalk.fss`: the walk test that would go red under (a).
- `ProjectFortress/compiler_tests/NatRtBigSize.fss`: it reads only 2147483647 as a value, so it would not move under (b).
- `ProjectFortress/LibraryBuiltin/NativeArray.fss` (grep `makeJavaArrayStore`): (c)'s file is outside the brief's list.
- `.claude/skills/fortress-repo/references/interpreter.md` and `compiler.md` (the R-962 lines from the `R-962+` listing): "Assert no value for it in a test".

---

## V1. A new `System` native, and two stages that read 0

**What the two zeros show: nothing about this binding.** Neither stage of the gate reads `System` (F-321). The count stage checks only `FortressLibrary`'s bindings, and F-321 says the distance stage does not read `System` either. So 0 equals the base's 0 by construction. The draft line "The checker accepts the binding against the one library" is unsupported and must go.

**The binding as written is wrong on both paths.**

- **Compiled checker, against the one library: refused.** It names a `systemOps` helper. The checker reads the whole helper class at its first import (F-309; `ForeignJava.recurOnClass`), and `systemOps.getArgs` answers `FStringVector`, which maps to a `StringVector` the one library does not declare. So `System` would stop with 'FortressBuiltin.StringVector is undefined.' (F-321). The compiled tests do not see this, because the prelude declares `StringVector`.
- **Walk: refused at load.** The parameter is declared `String`, and the helper takes a Java `String`. Walk refuses a helper parameter declared `String`, since a Java `String` cannot carry a string that is not flat (F-299, F-322; `tests/NativeHelperNonFlatStringWalk.test`: `load_exception_contains=no Java type carries the declared type of parameter a`). The checker, by contrast, would read the Java `String` as the one library's `String` and pass it (F-322).

**How I write it.** Follow `System`'s own `getProperty`, which F-321 and F-337 describe:

- In `nativeHelpers/stringOps.java`, beside `getProperty` and `getEnvironment` (`stringOps.java:80-89`), add `public static boolean hasProperty(String name)`, read through `ProjectProperties` as `getProperty` is. `stringOps` already passes the checker, since `FlatString`'s line separator binds it (F-321). Remove the helper from `systemOps`.
- In `Library/System.fss` and `System.fsi`, two declarations, as `getProperty` has (`System.fss`, `System.fsi`):

      hasProperty(name: FlatString): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.hasProperty")
      hasProperty(name: String): Boolean =
          typecase name.asFlatString of
              n: FlatString => hasProperty(n)
              else => fail("hasProperty: asFlatString answered a string that is not flat")
          end

  The native is over `FlatString`, which walk carries in a Java `String`, and the `String` overload flattens (F-299's pattern).

**What I run to show it is right:**

1. A walk test, `tests/SystemHasPropertyWalk.fss`, that asserts `hasProperty` is `true` for a property that is set and `false` for one that is not. It calls it with a flat literal and with a string that is not flat (a literal joined by `||` with a variable past 32 characters), so the `String` overload's flattening is exercised.
2. The checker over `System` against the one library: the `WorldFlip -stop check Library/System.fss` command of `rung-system-natives/REPORT.md`, "The checker over System". It must end in `### rc=0` with no error line, since neither stage of the gate reads `System`.
3. A compiled test in `one_library_tests/`, which compiles against the one library and runs against its jars (`compiler.md`, "Natives"), calling `hasProperty` and asserting both values. A `compiler_tests/` test would check against the prelude and miss F-321's failure.
4. Then the gate's stages as the brief asks (still 0).

Report lines:

- **Points to report.** Library edit: `Library/System.fss` and `System.fsi` gain `hasProperty` over `FlatString` (bound to `stringOps.hasProperty`) and over `String` (flattens by `typecase`); `nativeHelpers/stringOps.java` gains the helper.
- **Decisions.** The helper lives in `stringOps`, not `systemOps`. A binding of any `systemOps` helper stops `System` under the one library's checker, 'FortressBuiltin.StringVector is undefined.' (F-321), and `System`'s own natives name `stringOps` for that reason. The native is over `FlatString`, with a `String` overload: walk refuses a helper parameter declared `String` (F-299, F-322; `NativeHelperNonFlatStringWalk`).
- **Evidence.** The count and distance stages read 0, as on the base, but neither reads `System` (F-321), so they say nothing about this binding. The binding is shown by the walk test (path), the `WorldFlip` check of `System` ('### rc=0', quoted), and the `one_library_tests/` test (path), each with its output.
- **Defects.** None new. My first draft met F-321 and F-322, both on record.
- **For FACTS.** None.

Sources:
- FACTS F-321, F-322, F-299 (quoted) and F-337, F-309 (cited in them): why `systemOps` fails, and the walk refusal.
- `explorations/compile-ladder/rung-system-natives/REPORT.md`, "The checker over System": the command that checks `System` alone.
- `Library/System.fss`, `Library/System.fsi`: `getProperty`'s pattern (native over `FlatString` plus a flattening `String` overload, bound to `stringOps`).
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java`, `systemOps.java`: where `getProperty` lives, and `getArgs`'s `FStringVector`.
- `ProjectFortress/src/com/sun/fortress/repository/ProjectProperties.java` (grep `get(`): the lookup the helper uses.
- `ProjectFortress/tests/NativeHelperNonFlatStringWalk.test`; `one_library_tests/` listing; grep of tests for `getProperty`: the refusal test, and where a one-library test goes.
- `.claude/skills/fortress-repo/references/compiler.md` and `interpreter.md`, "Natives": which stage reads which bindings, walk's carriers, testing a binding of the one library.

---

## V4. Buffering the writers (answer to the curator)

**Neither is a defect, as the record stands.** Each is a choice made, stated in F-332 and triaged in the review queue, not a gap. Neither has a ledger row, and neither differs between walk and the compiled path: both run the same library code over the same `fileOps` natives. Neither departs from the specification or from an api: `File.fsi` asks no write to flush (`rung-io-reader/JUDGE.md`), and no section of the specification describes `BufferedWriter` (grep finds only `JavaBufferedWriter` in `changes.tex`). So P-180 does not make either a cleanup. Each is yours to decide, because no POSITIONS entry covers the library's stream buffering. Both were put to you and left the lists at the triage of 2026-11-23 as "Not consequential" (review-queue items 383 and 412).

1. **`BufferedWriter` buffers nothing.** This was the writer rung's choice (`rung-io-writer/REPORT.md`, Decisions 8). Every writer already sits on a `java.io.BufferedWriter` built by each `fileOps` factory (F-332), so a Fortress buffer would be a second buffer over the same bytes. The team's own glue was likewise "a `java.io.BufferedWriter` over the `Writer`'s own buffered stream", and "every program I ran prints and writes the same bytes". The way you propose, a buffer in a `var` field, is the one the rung declined: it "needs an `atomic` block around I/O". The specification forbids that: "Functionals with the modifier `io` cannot be called within an `atomic` expression" (`Specification/basic/expressions/atomic.tex:55-57`). A shared `var` buffer without `atomic` is a race under parallel `print`s, and lines could interleave, which `tests/printing/ConcurrentPrinting.fss` guards against. The gain is only fewer Fortress-to-native calls, which P-29 says may not be judged on walk's timings.
2. **`FileWriteStream` does not flush after a string that is not flat; `Writer` does.** This was the reader rung's judge's choice, to keep the file stream's buffering (`rung-io-reader/JUDGE.md`, "For the curator"; F-332). Fork R2's text said "as `Writer`'s are", so this departs from the fork's letter, and the judge sent exactly that to you. Either way lines stay whole, since the string reaches the Java writer in one write. Note the asymmetry is `Writer`'s too: `Writer` flushes after a rope but not after a flat string (`Library/Writer.fss:28-35`), while `FileWriteStream` flushes after neither (`Library/File.fss:52-57`), nor do its `print` and `println`. "So the streams agree" could mean adding the flush to `FileWriteStream`, or dropping `Writer`'s.

**What you must decide first:**

- (i) For `BufferedWriter`: keep it a pass-through (today, `size` unused), or give it a buffer of its own. If a buffer, which design, since a `var` field under `atomic` is ruled out by `atomic.tex:55-57`? Options: a `size` passed down to the Java `BufferedWriter`, which needs a new `fileOps` factory over a stream and does not fit `BufferedWriter(under: WriteStream, ...)`, which wraps any `WriteStream`; or a buffer per task. No default on record. The rung's choice is the landed state.
- (ii) For the flush: which way the streams agree. Either `FileWriteStream` flushes after a string that is not flat (one line, as the team's `Writer` did), or `Writer` stops flushing after one (keeping buffering on both). Or both flush on every write. Landed default: the judge's, no flush on `FileWriteStream`.

**If a rung is cut (say (ii) "flush after a rope, as `Writer` does", and (i) answered):**

- **May change:** `Library/File.fss` (`FileWriteStream`'s `write(x: String)`), `Library/Writer.fss` (`BufferedWriter`, and `Writer` if (ii) goes the other way), their `.fsi` only if (i) changes the api, and `ProjectFortress/tests/`, `compiler_tests/`, `one_library_tests/`. No change to `fileOps` or `FortressBufferedWriter` unless (i) chooses a Java-side buffer.
- **Must keep:** a string that is not flat reaches the Java writer in one write, so parallel lines stay whole (`ConcurrentPrinting`, `FileWriteStreamParallelWalk`); no I/O inside `atomic` (`atomic.tex:55-57`); no `var` field without `atomic`; `BufferedWriter`'s and `Writer`'s apis as declared (`Library/Writer.fsi:18-24`); F-332's tests (`NativeHelperWriterWalk`, `NativeHelperFamilyWriterCompiled`, `FileOpsRaiseCaughtCompiled`) passing on both paths.
- **Measure:** behaviour, not speed (P-29). A test on each path (walk; compiled against the one library) that writes a rope to a `FileWriteStream` and reads the file back before `close`, asserting the bytes are there under the new rule. For a real `BufferedWriter`: a test that writes fewer than `size` characters, reads the file before `flush` and after it, and asserts each, plus `ConcurrentPrinting` and `FileWriteStreamParallelWalk` still green at four threads. Then update F-332 and close review-queue items 383 and 412.

My view, not a record default: (ii) is a one-line rung once you pick the direction. (i) is not worth a rung now: off microGPT's path, its stated gain unmeasurable on walk (P-29), and the obvious design conflicts with the specification's `io`/`atomic` rule.

Sources:
- FACTS F-332 (the merged entry quoted; F-330 merged into it, per the scenario header): both choices and their reasons.
- `explorations/compile-ladder/rung-io-writer/REPORT.md`, "Decisions" (lines 136-151), item 8, and item 7: why `BufferedWriter` passes through, and why a rope is written once.
- `explorations/compile-ladder/rung-io-reader/JUDGE.md` (lines 7-38, "For the curator"): the judge's no-flush choice and its two ways.
- `explorations/coordinator/review-queue.md` items 383 and 412 (lines 863, 886): both put to the curator and triaged "Not consequential".
- POSITIONS (`positions:stream*`, `positions:writer*`, not found), P-29: no decision on stream buffering; walk timings excluded.
- Ledger (ledger-find "BufferedWriter", "FileWriteStream": R-899, R-900, R-901, all fixed): no open row.
- `Library/Writer.fss`, `Library/Writer.fsi`, `Library/File.fss`: the current writes and flushes, and the apis.
- `Specification/basic/expressions/atomic.tex:50-57`, `basic/functions.tex:123-126`, `basic/evaluation/io.tex`, and grep of `Specification/` for `BufferedWriter`: `io` functionals cannot run in `atomic`; the specification says nothing about `BufferedWriter`.
- `ProjectFortress/tests/printing/ConcurrentPrinting.fss`, `FileWriteStreamParallelWalk.fss`, `NativeHelperWriterWalk.fss` (listed): the tests a rung must keep green.
