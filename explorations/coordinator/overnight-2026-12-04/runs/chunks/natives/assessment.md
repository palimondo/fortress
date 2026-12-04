<!-- The assessor's settlements for the re-sort's chunk "natives" (30 entries), by resort.md, "The assessor's part": for each entry, each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, settled by a bounded read with its source; each check that fails, with its quoted passage; each claim where the map and the rules differ. Written 2026-12-04 against main's working tree; nothing run but greps, counts and reads of the code, the tests, the rows and the reports. -->

# Assessment: chunk "natives"

## Summary

| Entry | Disposition | Why it goes to rewrite, in short |
|---|---|---|
| F-24 | reword | closed row R-347 named; bare pointer list |
| F-301 | reorganize | split (6, 7 to F-11, kept until runtime lands); history 4 cut; line numbers; opening states an unmeasured property |
| F-395 | reword | line numbers |
| F-32 | reorganize | takes F-299's count; history 3, 4 cut against live PLAN citations |
| F-293 | reorganize | takes F-321's claim 5 |
| F-298 | reword | R-849 is CONTESTED; claim 7 restates R-882; R-865 lacks the object expression |
| F-299 | reorganize | split; claim 9 cut loses the string family, which live files cite; R-551 pointer wrong |
| F-303 | reword | claim 5 cut; line numbers; opening holds three claims |
| F-306 | reorganize | split (3, 6 to F-312); line numbers |
| F-307 | reword | claim 6 cut; line numbers |
| F-308 | reorganize | split; NN64 count stale by one; claim 6 does two jobs; moves to F-323 against its opening |
| F-309 | reword | opening holds a second claim |
| F-310 | reword | claim 4 cut; line number; count pointer to F-299 |
| F-311 | reword | claims 4, 5 cut; `numbers.tex:61`; evidence kind |
| F-312 | reorganize | split; takes from F-306 and F-308; line numbers |
| F-314 | reword | opening holds a limit; bare P list; R-75 sentence misleads |
| F-321 | reorganize | split (5 to F-293); line numbers; claim 2 settled as a limit |
| F-322 | reword | claim 3 settled as a limit; claim 4 vague, cited by the review queue |
| F-323 | reorganize | takes claims from F-308 and F-312; opening holds two claims |
| F-327 | reword | line numbers; history in claim 4; bare P list; count pointer |
| F-328 | reorganize | split (3, 4 to F-123, kept); claim 5 serves claim 4; line number |
| F-330 | reorganize | merged into F-332 |
| F-332 | reorganize | takes F-330; line numbers; batch handle |
| F-333 | reorganize | split (4 to F-351, kept); bare P pointer; state word |
| F-336 | reword | line number |
| F-337 | reword | line number |
| F-106 | reword | opening is two sentences, one a defect |
| F-421 | reorganize | split (1 to F-92, 4 to F-21, both kept); opening joins three subjects |
| F-180 | reword | patch gone from the tree; line numbers; claims 6, 9 cut; claim 1's row is R-845 |
| F-183 | reword | opening false under the one library's selection |

Counts: keep 0, reword 16, reorganize 14, investigate 0. No entry meets resort.md's bar for keep: every entry either has a claim that comes or leaves, or holds a line number, a closed row, a bare pointer list, or an opening with a second claim or a limit. Each open point found was settled by a bounded read (below). No narrow question is left that needs a run.

## Points for the whole chunk

- **The count of 373 of 401 holds today** (MAP.md section 8 and stale-claims F-299 say "false today (372 and 402)"). Settled by a count over the one library's `.fss` files (`Library/*.fss` and `ProjectFortress/LibraryBuiltin/*.fss`, the `Compiler` files and `AnyType` left out): 402 `builtinPrimitive(` strings. One is inside a comment, `throwError`, under "time to get rid of this" (`Library/FortressLibrary.fss`, near its end). 372 strings name `com.sun.fortress.nativeHelpers.` on one line, and `FlatString`'s `natLineSeparator` puts its string on the next line, which makes 373. The other 28 name glue classes, all `Reflect`'s. The check's 372 and 402 come from a raw grep. This is the method of `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why", which gives the same 373 of 401. The entry that owns the count (F-32 after the re-sort) must say what it counts, as `record.md` asks ("Name the kind of each count"), and give the gate or commit at which it was read.
- **The count pointers move.** F-303, F-310, F-323, F-327, F-332 and F-333 (and F-331, outside the chunk) say "F-299 counts the bindings" or "F-299's 373". The count leaves F-299 for F-32, so each pointer inside the chunk is repointed to F-32 or cut by the decision test. F-331's goes to `repoint.md`'s part for the applier.
- **`facts-extract.sh 'F-N+'` does not list every backlink in this chunk.** It shows F-24 "pointed to by 0", but F-306 and F-312 cite F-24 (`FACTS.md` lines of F-306 and F-312). F-299's list leaves out F-32, F-303, F-307, F-310, F-323, F-327, F-331, F-332 and F-333. Before a removal or a repoint, the writer runs `git grep -n -w F-N` as well.
- **Rows that name an entry of this chunk**, which the writer must rewrite (resort.md, "Defects and ledger rows"): R-845 ("F-180's gap 3") and R-885 ("(F-299)", "as F-308 states it"). No other row names an entry of the chunk.
- **A sentence of the skill that is false today** (for `concepts.md`, "For the skill writer"): `.claude/skills/fortress-repo/references/compiler.md:129`, "The wrapper generator wraps every method of a class that it is given, the private methods too. … So give every method of a helper class a signature that maps to Fortress, also a private method." F-106 and R-368 make it false: `FortressMethodAdapter.visitMethod` skips a method whose access has `ACC_PRIVATE`, as it skips `<init>`, `<clinit>` and unsayable descriptors (read in the code). `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates the skip.
- **Moves to F-323 against its opening.** The map sends F-308's claims 2, 5 and 7 (the `NN32`, `NN64` and `Char` family's bindings) and F-312's claims 1, 3 and 6 (`REM` and `MOD` name helpers and keep the glue's values) to F-323. F-323's opening is "The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in Fortress, and six others name one-line helpers". A reader who looks for `NN32`'s bindings or `REM`'s helpers is not led there by that opening. The rule allows the moves only if F-323's new opening states what all of its claims share, in the subject's own words, for example "The one library's number types' native bindings name helpers of `nativeHelpers/`, and their values under walk are the glue classes'". That opening still leaves the per-family entries F-303, F-306, F-307, F-310, F-311, F-314 and F-327 standing beside it. If the writer keeps a narrower opening for F-323, the `NN32`/`NN64`/`Char` family claims need a family entry of their own, as `RR32` (F-310) and `RR64` (F-303) have. The `REM` and `MOD` binding claim can stay in F-312, whose opening already names `REM` and `MOD`. `proposals.md` says which way was taken, and why.

## The entries

### F-24 — reword

- Settled: the tests exist (`tests/IntSemanticsRungI.fss`, `NativeHelperRaiseWalk.fss`, and the ten `<type>DivisionByZeroWalk.fss` and `<type>RemainderByZeroWalk.fss`). `ZZ32.overflow()` exists (`interpreter/glue/prim/ZZ32.java`, which returns `new FortressError(f)`). Walk translates a helper's raise in `StaticNativeApp.raised`: a `FortressImplementationError` whose message is `fortress.<Api>$<Name>` becomes the library's object `<Name>`. `Utility.exceptionClass` names that class through `LibraryNames` and raises `FortressImplementationError` when the class is not found. So claim 3 agrees with F-299 and F-336 (read in the code).
- Fails ownership: "(F-132; R-347, fixed)". R-347 is FIXED and is not the entry's evidence (its tests are), so its number is cut and the property stays (resort.md, "A closed row's number is cut").
- Fails comprehension: "(F-299, F-306, F-308, F-312)" is a bare list of numbers. After the re-sort F-312 owns division by zero on the five types, so claim 4 is one pointer with its subject, for example "division by zero on the five integer types (F-312)".
- No claim leaves. Claims 1, 3 and 5 change a decision: how a native that must raise a catchable exception has to throw, and that any other Java exception is a `ProgramError` that no `catch` takes.

### F-301 — reorganize

- Settled ("cites a thing that is gone"): the wrapper is `FortressMethodAdapter.generateNewBody`, which the code still holds. `FZZ32.make` calls `Make.MAKE.invokeExact`, a `MethodHandle` from `LibraryNames.factory`, so claim 3 holds (read in the code). The line numbers `FortressMethodAdapter.java:318` and `FZZ32.java:40-48` are cut. The method names stay.
- Fails scope: the opening says "once the loop is hot C2 inlines the whole path, so the call costs nothing of its own" as a property of the tree today. The body says "Observed once, while the prelude declared them as traits, and not since they are value objects", and F-302 says "The depth of the value-object form is not measured." The opening is claim 1 (the wrapper). Claim 5 keeps its limit beside it in the body. P-162 and F-40 rely on claim 5, so the limit must not be dropped.
- Fails ownership: claim 4 is history ("When the prelude declared its number types as traits, … through the dispatcher, an interface call, the springboard and the trait's static body") and is cut, as the map says. No live file cites it.
- Receiver: claims 6 and 7 go to F-11 (chunk runtime) and stay in F-301 as their own sentences until that chunk lands. Claim 8 is copied. F-40 (`FACTS.md`, "the boxes of its mutable variables stay (F-301)") and F-11 cite F-301 for claim 6. They are repointed when the runtime chunk lands, and listed for the applier.
- Fails present meaning: "where `make` now calls …". "now" is a state word.

### F-395 — reword

- Settled: `BuildNativeEnvironment.forObjectDecl1` applies a native singleton's constructor (`if (cl instanceof NativeConstructor) cl.applyConstructor(...)`). `BuildEnvironments.forObjectDecl1` does the same for `isNativeNumberObject` names. `Library/FlatString.fss` holds no `ignore(FlatString)` (count 0). `Library/Reflect.fss` makes `ReflectCollection()` and `ReflectMethod()` in its top-level `emptyCollection` and `placeholderMethod`, now at its lines 367-368, not the cited 365-367. The test exists. All of this was read in the code.
- Fails the shape: line numbers "`BuildNativeEnvironment.java:161-163`", "`BuildEnvironments.java:531-533`" and "`Library/Reflect.fss:365-367`". Cite the method names (`forObjectDecl1`, `isNativeNumberObject`) and `Reflect.fss`'s two top-level variables instead.
- Note for the writer: claim 4 (no site of R-1082 in `FlatString.fss`) stays by the map. It changes a decision only for a worker who fixes R-1082, so the writer applies the test to it. "still register theirs only when called" uses "still", a state word.

### F-32 — reorganize

- Settled (stale-claims: the headings "On the new base" and "The count" are "NOT FOUND"): they are not headings. They are bold paragraph leads inside `coordinator/CLIMB-BATCH-23.md`, section 4, "### The planner's probes": "**On the new base** (2026-10-30)" and "**The count.**". The citation holds, and is better written as "section 4, 'The planner's probes', its paragraphs 'On the new base' and 'The count'".
- Settled (the count, which comes from F-299's claims 2 and 10): 373 of 401 at today's tree. See "Points for the whole chunk".
- Map against the rules: the map cuts claims 3 and 4 as history. A live file cites them: `explorations/coordinator/PLAN.md` line 65 ("The one library's 449 live bindings, sorted at `a1f8c4b8b` … D2, 42 with no compiled analogue (F-32; …)"), line 66 ("B's 23 with a name the prelude gives another helper are in R-348 and F-32"), line 72 ("It holds no numeral binding since climb batch 29 (F-32)") and line 73 ("D2's 42, the bindings with no compiled analogue (F-32)"). By resort.md they are not removed. Either they stay, or the writer lists those PLAN lines in `repoint.md` with the report that holds the numbers (`CLIMB-BATCH-23.md` section 4 for the 449; `climb-batch-29/RECORD.md`, "The count of the bindings", or P-169 for `IntLiteral`'s bindings).
- Fails comprehension: with claim 3 gone, claim 7's "Of the 42 with no compiled analogue" has no referent. Claims 5 to 7 together establish one conclusion: every binding on microGPT's path names a helper, and only `Reflect`'s 28, off that path, name glue classes. The writer states that conclusion with its pointers, not each binding's fate.
- Fails ownership: "the 449 were: 154 … 59 … 158 … 78" and "Of the 449, 29 were the object `IntLiteral`'s" are history beside a current count.
- The opening becomes the count's subject: what the one library's live bindings name, and why the compiled path cannot use a glue class. It holds no number (resort.md, "The shape of an entry"). P-58 already points here for both ("which the compiled path cannot use (F-32)"; "F-32 counts the bindings that still name a glue class").
- Pointer to repoint: "(F-330)" in claim 5 goes to F-332 when the merge applies.

### F-293 — reorganize

- Takes F-321's claim 5, "`CompilerSystem` still imports `systemOps`' `getArgs` and `getProperty`". Confirmed: `Library/CompilerSystem.fss` imports `systemOps.getArgs => jGetArgs` and `systemOps.getProperty => jGetProperty`. Drop "still". The opening names `CompilerSystem`, so it leads a reader to the claim. The claim bears on review-queue item 319, whether `CompilerSystem` goes at the switch-over: F-321 says a `systemOps` binding fails the checker against the one library, since its `getArgs` answers a `StringVector` that the one library does not declare. That bearing is the writer's inference and is not checked. Keep it out of the entry unless a source states it.
- Settled ("F-292 gives 23 for claim 3's count"): the two count different things. 27 `.fss` programs of `compiler_tests/` and one of `other_compiler_tests/` import `CompilerSystem` today (grep `import +CompilerSystem`), and so does `ProjectFortress/hello.fss`. F-292's 23 are `.test` files, measured on rung B's tree. They do not conflict. F-293 can say "programs", as it does. `WellKnownNames.useCompilerLibraries` exists.
- The checks pass otherwise.

### F-298 — reword

- Settled (MAP section 8): `NamingCzarJUTest.testForeignOneLibrary` exists (`compiler/NamingCzarJUTest.java`). Every compiled test the entry names exists.
- Fails evidence (a row's status disagrees): "a declaration with a varargs parameter (R-849)" is listed among the refusals with no status. R-849 is CONTESTED, class `deliberate (parser)`: "whether one is rewritten or refused is for the curator". By resort.md its behaviour stays as a limit, with its row and the words that the choice is open.
- Fails ownership (a restated row): "The rewrite is switched by one static flag that the JVM's newest repository sets, so `fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882)". That is R-882's claim almost word for word. Cut it to a bare verdict and the row. R-883 is a cost, not a wrong answer ("design limit"), and stays a bare verdict.
- Settled (R-865 against the entry): R-865's claim names "a local function" only. F-298 and `compiler.md` add "an object expression's method". `BuiltinPrimitiveRewriter.decl` handles `FnDecl`, `TraitDecl` and `ObjectDecl` and no `ObjectExpr` (read in the code), so the object expression's case holds. If that sentence leaves the entry, R-865's new line must take it.
- Fails comprehension: "It builds P-58, "Every native binding is a ..."" is a pointer cut off mid-quote. Give its subject in a few words. F-299 has the same pointer.
- Remains section 6: the 2026-11-24 check is settled above (R-849).

### F-299 — reorganize

- Settled (false today): the count holds; see "Points for the whole chunk". Claims 2 and 10 go to F-32 (inside the chunk). Claim 12 is copied.
- Settled: `OWN_OPERATIONS` in `interpreter/glue/NativeApp.java` holds eight names: `stringOps.typeName`, `equality.sEquiv` and `runtime`'s six. `ARRAY_HELPERS` gives the `arrayOps` rule. `StaticNativeApp.javaForParameter` refuses a parameter declared `String`. All read in the code.
- Fails evidence: "the loader's departures (R-864, R-551 and R-846)". The skill's `interpreter.md`, "Natives", names R-864, R-846 and R-877, and not R-551. R-551 came from an older text ("a program's object that extends a carried trait against its `comprises` clause, which walk loads (row 551)"; `FACTS-history.md`, F-299). Today that route has no carried type: the number types are objects, and `JavaBufferedWriter`, `JavaBufferedReader`, `JavaArrayStore` and `JavaRR64ArrayStore` declare no `comprises` clause (`Library/FortressLibrary.fss`). The pointer becomes R-864, R-846 and R-877.
- Map against the rules (coverage): the map cuts claim 9, the 373 by type. Its string-family part, "`printThreadInfo`, `printWithThread`, `printlnWithThread`, `getEnvironment` and `getProperty`, each a native over `FlatString` beside an overload over `String` that flattens in a `typecase`", is held by no other entry. The map also cuts F-307's claim 6 as "repeats F-299's string family", so both copies would go. Live files cite it: `review-queue.md` line 842 (item 310: "F-299 states it (the five natives over `FlatString`, each beside an overload over `String` that flattens in a `typecase`)"), line 848 (item 364: "F-299 the string family's helpers") and `PLAN.md` line 66 ("the string family's 18 … (F-299)"). It is not removed. It needs an owner whose opening names it. F-299's opening (walk's loader) and F-32's (the count) do not, so the claim needs a new entry, "the library: native bindings of strings": the string natives are bound over `FlatString`, each beside an overload over `String` that flattens in a `typecase`. Its tests are `tests/NativeHelperStringRopeWalk`, `compiler_tests/NativeHelperFamilyStringCompiled` and `NativeHelperNonFlatStringWalk`, and its report is `rung-string-natives/REPORT.md`, "What changed and why" and "Decisions" item 1. Otherwise it stays in F-299. The rest of claim 9 (the per-family counts with their pointers) can be cut, as each family's entry gives its own count.
- Fails comprehension: the truncated P-58 pointer, as in F-298.
- Pointers to repoint after the split: F-24, F-322, F-336, F-111, F-180, P-162 and P-169 cite F-299. Check each for the claim it means. Most cite the loader (claims 1, 4, 5 and 8), which stays.

### F-303 — reword

- Settled: `StaticNativeApp.javaFor` maps `"RR64"` to `double.class`. `RR64`'s object holds 61 `builtinPrimitive` strings (counted in `value object RR64`). The tests and the three reports exist.
- Fails the shape: line numbers "`StaticNativeApp.java:64`", "`FortressLibrary.fss:386-578`" and "`:4802`".
- Fails the shape: the opening holds three claims (the carrier, the 61 bindings, the values unchanged) and a number.
- Claim 5 (the 61, named) is cut, as the map says. The report keeps them.
- Claim 6, "F-299 counts the bindings that name a helper", goes to F-32 or is cut.

### F-306 — reorganize

- Split: claims 3 and 6 go to F-312, with claims 8 and 9 copied (inside the chunk).
- Settled: `ZZ64`'s object holds 34 strings and `ZZ`'s 31. With the getters `asRR64` (F-311) and `asString` and `asExprString` (F-307) taken out, that gives F-299's 31 and 28. The 26 and 22 here are the rung's own subset; the writer keeps them as stated, with their report.
- Fails the shape: line numbers "`Library/FortressLibrary.fss:959-1069` and `:1170-1279`".
- Claim 5 (R-348): not a defect of the one library. It names helpers by the prelude's spelling, and R-348 holds the prelude's inversion. Keep it as a pointer, with words on what R-348 holds.

### F-307 — reword

- Settled ("cites a thing that is gone"): the special names are read in `NamingCzar.fortressTypeForForeignJavaType`, the three-argument form, by method name (`…WithSpecialCompilerHackFor…`), and in its one-library branch. The four bindings are `FortressBuiltin.fss`'s `NN32` `signed` (`makeZZ32FromNN32…`) and `Char` `codePoint` (`charCodePoint…`), and `FortressLibrary.fss`'s `NN64` `signed` (`makeZZ64FromNN64…`) and top-level `char` (`charMakeCharacter…`). Read in the library. Cite the method, not "`NamingCzar.java:372-383`".
- Fails the shape: line numbers "`:951`, `:1170`, `:1063`" and "`compiler/NamingCzar.java:372-383`".
- Claim 6 is cut as the map says, but see F-299: the string family needs one home.
- Claim 5 (R-857) is a bare verdict and holds (R-857 NEGATIVE-VERIFIED). `review-queue.md` line 328 cites F-307 with R-857. That sentence stays.

### F-308 — reorganize

- Settled (MAP section 8: "the counts 30, 30, 40, 93 and 100 … were not counted again"): counted in the objects today. `NN32` has 31 strings, `signed` and 30 others. `Char` has 41, `codePoint` and 40 others. `NN64` has 32, `signed` and 31 others. So `NN32`'s 30 and `Char`'s 40 hold. `NN64`'s 30 is one short: F-299's 31 is today's. The extra binding is `NN64`'s getter `asNN32` (`simpleUnsignedIntArith.longOverflowingToUnsignedInt`), which climb batch 28's rung V bound after batch 27's count (`climb-batch-28/RECORD.md`, "The count of the bindings", "NN64's `asNN32`"). That getter is F-331's. By the same count, "All 100" and "those 93" are batch 27's figures. Wherever these counts land, state them with the batch at which they were read, or count them again.
- Fails comprehension: "`NN64`'s 30 (by this entry's count; F-299 counts 31 of the object's 32)" flags a disagreement and does not resolve it. The settlement above resolves it.
- Map against the rules: claim 6, "Under walk those 93 keep the glue classes' values, but `NN32`'s and `NN64`'s `DIV`, `REM` and `MOD` by zero throw `DivisionByZero`", does two jobs. The map sends it whole to F-312. Its first half is on the number types' bindings (it goes with claim 2). Only its second half is division by zero (F-312).
- Map against the rules: claims 2, 5 and 7 go to F-323, against F-323's opening (see "Points for the whole chunk"). In claim 7, "`NN64`'s getter `asRR64` among them" names a getter `asRR64`, which a reader looks for in F-311 (`asRR64` getters), not in F-323.
- Settled (claim 3, "nor does `self` in a generic owner", which names no row): `BuiltinPrimitiveRewriter.header` gives a generic owner the owner name `""`, so its `self` takes no transfer. The transfers serve `self` of `NN32`, `NN64` or `Char`, none of them generic, so no binding needs one there. It is a limit with no row, not a defect (read in the code).
- Claims 1, 3 (R-885 and R-886, bare verdicts) and 4 stay. R-885's notes name F-299 and F-308, so its row line is rewritten without them.

### F-309 — reword

- Settled (MAP section 8: "no test; its design rule rests on one probe with a prototype"): the entry already says so ("Observed in the hard-set probe, with a prototype …", "No test checks it"). `plan-24/probes/hard-set.md`, section 4.2, "2a", gives the measurement ("`ForeignJava` reads every public method of a helper class once per JVM … `javap` shows `unsignedIntOverflowingAdd(FZZ32, FZZ32)` before, `(FNN32, FNN32)` after"). `ForeignJava` is the team's code: its only commit is `5a68404fd` of 2012. `recurOnClass` visits every method of a class at its first import and returns early after that (`itemsFromClasses`). Claim 4, "every reader of a helper reads it alike", holds today by reading: the tree took way 2b, the transfers at the rewrite (F-308), and `NamingCzar` reads a special type by the helper's method name and the world, never by the binding.
- Fails the shape: the opening holds a second claim after its semicolon, "each compile that builds the foreign api writes the class's wrapper in `nativewrapper_cache/` anew from that compile's reading".

### F-310 — reword

- Settled: `StaticNativeApp.javaFor` maps `"RR32"` to `float.class`. `RR32`'s object holds 51 strings. No compiler prelude file names `simpleFloatArith` (grep). Read in the code.
- Fails the shape: line number "`interpreter/glue/StaticNativeApp.java:65`".
- Claim 4 (the shared helpers) is cut, as the map says. Claim 7 ("F-299 counts …") is repointed to F-32 or cut.

### F-311 — reword

- Settled (MAP section 8, row 942): each number type declares the getter `asRR64` (P-165). Each of the five names its helper: `intToDouble`, `floatToDouble`, `unsignedIntToDouble`, `longToDouble` and `toDouble`.
- Fails evidence (its kind): "The specification writes the conversion `x.asRR64` (`numbers.tex:61`)". That line of `Specification/basic-lib/numbers.tex` is the revival's text, written by `dad1b1c96` on 2026-11-29 ("Convert each number type into RR64 by its own getter asRR64") after P-165. It is not the team's word. Name it as the revised specification that follows P-165, and give its section, not its line: it is in `basic-lib/numbers.tex`, section "Rational Numbers", the chapter's only section.
- Fails consistency (scope): the opening names five types. `NN64`'s getter `asRR64` also names a helper (`simpleUnsignedLongArith.unsignedLongToDouble`, in `NN64`'s object) and is stated only in F-308's claim 7, which the map sends to F-323. A reader who looks for the `asRR64` getters finds F-311 and misses `NN64`'s. F-311 is the owner a reader's search reaches. See F-308.
- Claims 4 and 5 are cut as the map says. "a name that is gone" and "are new" are history.

### F-312 — reorganize

- Split: claims 1, 3 and 6 go to F-323 by the map (see "Points for the whole chunk" for the option of keeping them here). It takes F-306's claims 3 and 6 and the second half of F-308's claim 6.
- Fails the shape: line numbers "`Library/FortressLibrary.fss:918-921`, `:1022-1025`, `:1130-1133`, `:1248-1251`; `…FortressBuiltin.fss:328-331`".
- Fails comprehension: "maps to the compiled library's class (F-336)". F-336 says "the prelude's class, or under the selection the one library's". "the compiled library" is not a term of the record.
- The opening becomes the subject that DIV, REM and MOD at a zero divisor share. F-421 stays as an entry on the same subject (`DIVREM`, `DIVMOD`), as the map says.

### F-314 — reword

- Settled (MAP section 8): R-75 is `nanoTime`'s type on the two paths, NEGATIVE-VERIFIED. The prelude declares `nanoTime(): RR64`, and the one library declares `ZZ64` over `simpleLongArith.longNanoTime`.
- Fails comprehension: "`nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (R-75)". This states the half that works and cites the row as if that half were the defect. The row's verdict is that the compiler's prelude declares `nanoTime` at `RR64`, so its type differs between the paths until the switch-over. Write the bare verdict.
- Fails the shape: the opening holds a limit, "except that of `ZZ`'s `CHOOSE` out of range", and a count ("18").
- Fails comprehension: "It builds P-58, P-70 and P-73." is a bare list of numbers. Give each a few words on its subject.

### F-321 — reorganize

- Split: claim 5 goes to F-293 (inside the chunk).
- Settled (MAP section 8, row 962: "Whether that reading is the team's design or a defect is open"). The whole-class reading is the team's design. `ForeignJava.recurOnClass` builds the api of every method of a class at its first import, and that code is unchanged since the team's commit `5a68404fd`. The checker reads that api. `systemOps.getArgs` answers `FStringVector`, which `NamingCzar` maps to `<library>.StringVector` (its `FStringVector` case). The interpreter's `FortressBuiltin.fss` declares no `StringVector` (grep). No binding of the one library names `systemOps`. Claim 2 is therefore a limit of the team's whole-class reading, with no site in the library: no new row, against the map's "no row named → new row". R-368 (the generator's whole-import refusal) is the nearest row, if the writer wants a pointer.
- Fails the shape: line numbers "`nativeHelpers/systemOps.java:24`", "`compiler/NamingCzar.java:340-341`" and "`Library/CompilerSystem.fss:13-14`".
- Fails comprehension: the opening says "Against the interpreter's prelude", and the body says "the one library's types". These name one library here. Use the record's term, as F-298 and F-322 do ("where it checks the one library" or "in walk's world").
- `review-queue.md` line 848 (item 364) cites F-321 for claim 3 (why the line separator names `stringOps`). Claim 3 stays. `compiler.md:129` cites F-321 and stays true.

### F-322 — reword

- Settled: `NamingCzar`'s `oneLibraryForeignJavaTranslations` maps `String` to the one library's `String`. `StaticNativeApp.javaForParameter` answers `null` for `"String"`. Read in the code.
- Settled (claim 3, "no row named", remains section 3): it is a limit, not a defect. Both tables are the revival's own. No binding of the one library declares a helper parameter `String` (`reviews/string-natives-2026-11-05.md`, item 15: "no binding over `String` names a helper yet"). No decision or team design asks for one. This departs from the map's new row.
- Fails present meaning: claim 4, "this bears on the design of the switch-over", names no decision. Its source says what it is: "After the switch-over, the compiled code needs a Java string out of the one library's values", and "At the switch-over the compiled path must flatten too … It is neither designed nor probed" (`reviews/string-natives-2026-11-05.md`, item 15 and finding 6). `review-queue.md` line 847 (item 360) cites F-322 for "they bear on the switch-over's design", so the sentence is not removed. State the concrete consequence from that source.

### F-323 — reorganize

- Settled (MAP section 8, row 942; plan claims 4 and 7, "gone at the base"): P-165's getter exists, and R-872's low bits are F-420's fix. The entry's text already says so.
- Takes F-308's claims 2, 5 and 7 and F-312's claims 1, 3 and 6, by the map. See "Points for the whole chunk" on its opening.
- Fails the shape: the opening holds two claims joined by "and".
- "F-299 and F-32 give the library's counts of bindings" becomes F-32 alone, or is cut.

### F-327 — reword

- Fails the shape: line numbers "`Library/FortressLibrary.fss:808-853`" and "`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:234-260`". Cite the private functions by name.
- Fails ownership: "Ten new helpers and five existing" is history. Its second half, "every value of the walk guard is the glue's", is evidence and stays (plan's note).
- Fails comprehension: "P-69 and P-153 hold on both paths at these declarations" is a bare pair of numbers. "the 16 bindings count among F-299's 373" points to the count's old owner.

### F-328 — reorganize

- Receiver: claims 3 and 4 go to F-123 (chunk numerals) and stay in F-328 until that chunk lands.
- Settled (remains section 1, which tests and pointers go with the part): `tests/AnyNativesIntrinsicWalk.fss` asserts the ilk text of claims 3 and 4. Its lines say "an object with no asString of its own prints its type name", "`Box[\ZZ32\]`" for a written and an inferred static argument, and the ilks of `ZZ32`, `ZZ64`, `ZZ`, `RR64` and `NN64`. So that test and `rung-any-carrier/REPORT.md`, "What changed and why", are copied with claims 3 and 4.
- Map against the rules: claim 5, "`ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of those names (F-379), and a string object keeps its own name …", is a condition of claim 4 (what walk's ilk names). The map keeps it in F-328, but resort.md says "A claim takes its own conditions … with it". It goes to F-123 with claim 4, kept here until then, unless F-328's own claim (walk's own operations) needs it, and it does not.
- Fails the shape: line number "`interpreter/glue/prim/ObjectPrims.java:48-52`".
- Settled: `OWN_OPERATIONS` maps the two names (see F-299).

### F-330 — reorganize (merged into F-332)

- Every claim goes to F-332, and claim 8 (line cites) is cut, as the map says. Confirmed in the code: `javaFor` maps `JavaBufferedWriter` to `FortressBufferedWriter`, and the one-library table maps both carriers to the traits.
- Fails the shape: line numbers "`Library/FortressLibrary.fss:2081-2090`, `:2094-2099`", "`StaticNativeApp.java:70`", "`NamingCzar.java:492-493`", "`Library/Writer.fss:38-44`" and "`Library/Writer.fsi:24`".
- Fails the shape (a worker's choice): "a worker chose it, since a buffer in a `var` field would need `atomic` around I/O" gives the reasoning. resort.md wants the few words and the pointer (`rung-io-writer/REPORT.md`). No `deliberate` row holds this choice (ledger search: `BufferedWriter` and `FileWriteStream` find only FIXED rows R-899, R-900 and R-901).
- `repoint.md`: `PLAN.md` line 71 ("the writer rung in climb batch 27 (F-330)") → F-332. F-32 and P-164 point to F-330; `record.py merge` repoints them.

### F-332 — reorganize

- Takes F-330 whole. The new opening states what the reader and the writer share: the one library's I/O streams are plain Fortress objects over the Java-backed traits `JavaBufferedReader` and `JavaBufferedWriter`, which walk carries in Java `FortressBufferedReader` and `FortressBufferedWriter`.
- Settled: `compiler_tests/FileOpsRaiseCaughtCompiled` asserts `IOFailure` after `consume`. `tests/NativeHelperReaderWalk` asserts `IOFailure` and `FileNotFoundException`. Under the one library's selection, only `FileNotFoundException` is tested (`one_library_tests/OneLibraryCatchHelperRaises.test`, F-336). "A `catch` sees each on both paths" means walk and the compiled path against the prelude. Keep that scope when the reason "(F-336)" is given.
- Fails the shape: line numbers "`Library/FortressLibrary.fss:2092-2112`", "`StaticNativeApp.java:71`", "`Library/File.fss:57`" and "`Library/Writer.fss:32-35`".
- Fails ownership: "(climb batch 28's rung R, …)" is a batch handle. The judge's choice keeps its pointer, `rung-io-reader/JUDGE.md`.
- "F-299 counts the bindings" becomes F-32, or is cut.

### F-333 — reorganize

- Receiver: claim 4 goes to F-351 (chunk runtime) and stays here until then.
- Settled (remains section 1): `compiler/runtimeValues/ArrayStoreJUTest` runs the store inside compiled `atomic` blocks (its `atomic(Runnable)`, with two tasks that each initialise one empty element), and `compiler.md`'s "The runtime" names it as the test of `FortressArrayStore`. So it is copied with claim 4, together with `rung-array-store/REPORT.md`.
- Settled: R-466 is NEGATIVE-VERIFIED and agrees. The three array glue classes, and the reader's and writer's glue (`BufferedWriter`, `FileReadStream`, `FileWriteStream`, `Reader` and `Writer` under `interpreter/glue/prim/`), stay in the tree, and no Java or library file names `glue.prim.PrimitiveArray` and its siblings (grep).
- Fails comprehension: "(P-84, P-85)" is a bare pair. Fails present meaning: "now in the api with no factory choosing it": "now" is a state word.
- "(F-299 holds the count)" becomes F-32, or is cut. "as fork R3 of that batch leaves the reader's glue classes" is a batch handle: say what is left, with a pointer.

### F-336 — reword

- Settled (MAP section 8, row 919): R-1103 is FIXED. `Utility.singletonException` takes the class's static field `ONLY`, and `makeFortressException` falls back to it where no constructor over `LibraryNames.stringClass()` exists (read in the code). Claim 3 holds under either library.
- Fails the shape: line number "`compiler/runtimeValues/Utility.java:40-70`". Cite `Utility.makeFortressException` and `singletonException`.
- Note: "under walk a helper's raise still becomes …": "still" is a state word.

### F-337 — reword

- Settled (MAP section 8: "`mustUseSystemLoader` … not checked"): `InstantiatingClassloader.mustUseSystemLoader` lists `com.sun.fortress.runtimeSystem.MainWrapper` and some run-time, `useful.` and ASM prefixes, and no `nativeHelpers` class. `programArgs.count` and `at`, and `systemOps.getArgs`, read `MainWrapper.cachedArgs` (read in the code). Claims 1 to 3 hold.
- Fails the shape: line number "`runtimeSystem/InstantiatingClassloader.java:2969-2991`". Cite the method.

### F-106 — reword

- Settled: `FortressMethodAdapter.visitMethod` skips `<init>`, `<clinit>`, `ACC_PRIVATE` methods, and descriptors that `SignatureParser.unsayable` refuses (`B`, `S`, `[`, under the team's comment "We can't represent bytes, shorts or arrays yet"). R-368 holds the whole-import refusal of a public method (NEGATIVE-VERIFIED). All read in the code.
- Fails the shape: the opening is two sentences, and the second is the defect, "A wrapped method with a type that has no Fortress counterpart makes the generator refuse the whole import." The defect goes in the body as a bare verdict with R-368.
- The skill's `compiler.md:129` contradicts this entry (see "Points for the whole chunk").

### F-421 — reorganize

- Receivers: claim 1 (`CMP`, `LEXICO`) goes to F-92 (chunk arrays), and claim 4 (`isNothing`) to F-21 (chunk comprises). Both stay here until those chunks land. Claims 7 to 9 are copied as the plan says.
- Map against the rules (for the comprises chunk's judge): F-21's opening, "The February 2011 Working Draft's bare `Nothing`, one object for every `T`, is accepted on neither path …", does not lead a reader who looks for `Maybe`'s getter `isNothing` to it. Its opening could cover the claim only by holding a second claim. So claim 4 needs a new entry there, or a removal by the decision test (the api declares the getter and `tests/MaybeIsNothingWalk.fss` gates it). F-92's opening is to be rewritten by its chunk to "the library: order on tuples and comparison values", as the plan names it.
- Fails the shape: the opening "The one library's `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the specification" joins three subjects by the rung that repaired them. The new opening states `DIVREM` and `DIVMOD`.

### F-180 — reword

- Settled (stale-claims: "`gap5-helper-raise.patch` NOT FOUND"): the patch was added by `4a46fb83a` at `explorations/perf-probes/prelude/natives-shape/patches/gap5-helper-raise.patch` and removed by the cleaning commit `fc89ee7a5`. Cite it as `git show fc89ee7a5^:explorations/perf-probes/prelude/natives-shape/patches/gap5-helper-raise.patch`, as R-884 cites its shims. `nativeHelpers/simpleIntLiteralArith.java` was deleted by `a26e74f5c`, as the entry says, and claim 9, which holds it, is cut.
- Settled (claim 6, MAP section 8, row 940, cut by the map): a helper passes the simple name, and `Utility.exceptionClass` maps it through `LibraryNames`. Under walk without the selection that is the compiled prelude's class, so claim 6 is imprecise, not false. Its cut is right, since F-336 holds the subject. Claim 7 still holds by reading: `StaticNativeApp.raised` translates the raise only on the `builtinPrimitive` path, and `ClosureMaker` catches no such error (its only `catch` is `NotFound`). With claim 6 gone, claim 7 keeps a pointer to F-336 for how the raise is named.
- Settled (claim 1, "no row named", remains section 3): R-845 holds the verdict ("under walk, a component that writes `import java` of a `nativeHelpers` method does not run"). Its notes name gap 3 and say "No library, test or demo component under walk writes one". No walk test holds `import java`; only the `Compiler*` library files do (grep). Claim 1 cites R-845, not a new row. R-845's own line names "F-180's gap 3" and is rewritten to "gap 3 of `perf-probes/prelude/natives-shape.md`, section 1".
- Fails the shape: line numbers "`repository/GraphRepository.java:957`" and "`compiler/NamingCzar.java:368-371`".

### F-183 — reword

- Fails scope (MAP section 8, row 941): the opening, "The compiled path's only array-like types are `ZZ32Vector` and `StringVector` …", is false under `FORTRESS_LIBRARY=one`. There the one library's arrays compile over `FortressArrayStore` (F-333), and a program that calls a varargs declaration, built on `PrimitiveArray` (P-169), runs (F-396). Scope it to the compiler's prelude.
- Settled (claim 5, "no row named", remains section 3): the skip of a Java array is `SignatureParser.unsayable`, the team's code ("We can't represent bytes, shorts or arrays yet"). F-106 owns it. Claim 5 is a pointer to F-106's skip, a limit, not a new row. The team's "yet" is recorded as a known limit, and no specification text asks for it.
- Settled (claim 4): R-408's claim names `ZZ32Vector` only. Its notes speak of "the hand-written vector classes". The `StringVector` case is the probe's (`compiler-probes/vectors/vectors.md`). If that case leaves the entry, R-408's new line must take it.
- Settled (claim 3): only `XXXVecCtorLoad` names `ZZ32Vector` among the compiled tests, and only `DefaultRenderRungS` names `StringVector` (grep). Claim 3 holds.
