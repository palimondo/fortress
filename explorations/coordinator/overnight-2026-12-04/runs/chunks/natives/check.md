<!-- The checker's report on the re-sort's chunk "natives" (30 entries, two splits, one merge, rows R-845 and R-885): fidelity of each rewritten entry against its old text, plan.md's claims and their sources; the cold reader's answers against the source meaning; each failure classed (concept, wording, uncertain fidelity, coverage, rule); what the text adds. Nothing run but reads and greps. -->

# Check: chunk "natives"

Read: `proposals.md`, `clean.txt`, `proposals.apply`, `proposals.rewrite`, `splits/`, `repoint.md`, `concepts.md`, `cold-read.md`, `assessment.md`, `plan.md`; each old line in `FACTS.md`; the rows that the entries name; the code, tests and report sections named below.

## Findings that reach across entries

1. **`walk's world`, settled by the code.** The cold reader read it two ways (F-298, F-322, F-332, F-333). `NamingCzar.fortressTypeForForeignJavaType(String, String, boolean)` takes the one-library table whenever `WellKnownNames.fortressBuiltin()` is `"FortressBuiltin"`, which `useFortressLibraries` sets, and `WellKnownNames.compiledPathUsesOneLibrary` makes a compile under `FORTRESS_LIBRARY=one` read that library too. So walk's world is the checker over the interpreter's library: the count and distance stages, and also `fortress compile` under the selection. `concepts.md` should define it so, in the area part on the checker.
2. **Concepts that `concepts.md` lacks** (each a concept the cold reader lacked):
   - **bare binding, bare helper, bare string**: a declaration whose whole body is `builtinPrimitive("…")` naming a helper that fits its declared types with no conversion around it (F-310, F-323, F-327; P-162's title). Define in the area part on natives (`interpreter.md` or `compiler.md`, "Natives").
   - **native component, plain component**: a component declared `native component N` (`Library/FlatString.fss`, `Library/Reflect.fss`, `LibraryBuiltin/FortressBuiltin.fss`, `AnyType.fss`), whose objects walk binds natively, against one without the modifier (F-395, F-332, F-333). Define in the area part on walk, "Natives".
   - **descriptor class, `RTTIv`, `RTTIc`, stamped code** (F-183). Define in the area part on the compiled runtime, or cut F-183's cause to its row (R-408 holds it).
   - **the selection**: `concepts.md` puts it in the short orientation. The skill's core already introduces `FORTRESS_LIBRARY=one` ("The phases") and never calls it "the selection"; define the word there.
3. **A skill sentence that the chunk makes false, missing from `concepts.md`, "For the skill writer"**: `.claude/skills/fortress-repo/references/library.md:23`, "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." No `asFloat` is left in `Library/FortressLibrary.fs[si]` or `LibraryBuiltin/FortressBuiltin.fs[si]` (grep, count 0); the getter is `asRR64` (F-311, P-165). The cold reader hit this conflict in F-311 and F-323.
4. **Repoints that the writer judged wrong or left out** (class rule; they belong to the splits' and the chunk's repoint files):
   - `review-queue.md:1342`, item 361 ("rung T's five pairs are the same pattern ... F-299"): cites F-299 for the string natives, which go to F-299's NEW1. `repoint.md` lists it as citing the loader.
   - `review-queue.md:1343`, item 354 (`Char`'s `asExprString`, "F-308; R-861"): cites F-308 for `Char`'s `asExprString` on `simpleChar.charToExprString`, which goes to F-308's NEW1. `repoint.md` lists it as citing the transfers.
   - `PLAN.md:66`, its first citation, "those moved are in F-299, F-303 and F-305 to F-307": cites F-299's claim 9 (the 373 by type), which is removed. Not in `repoint.md` (only the line's second F-299, the string family, is in `splits/F-299/repoint.md`).
   - `tools/plan-consolidate/brief-A.md:16` and `brief-common.md:24` ("What moved stands in F-299, F-303 and F-305 to F-307"): the same claim 9. `repoint.md` says the `plan-consolidate` briefs cite the loader; these two do not.
   - Uncertain: `review-queue.md:1332` (item 307, "the 21 bindings as landed (F-299)", the first family's count) and `:1438` (item 363, `FlatString`'s `=` and `flatConcat`, "F-323; F-299", the string family's count). Both are closed items; settle by whether a closed item of the review queue keeps its citation as a finished report does.
5. **F-308's kept line points to its NEW1 by description only** ("the family guards that the entry of these types' bindings names"). `record.py split` gives the new entry its number but does not rewrite the kept line (`cmd_split` sets the kept line as given). Class rule: the coordinator writes the number in after the split, or the kept line names the guards itself.

## The entries

### F-24 (1,035 → 1,013)

- Fidelity: "So division by zero on the five integer types raises `DivisionByZero` under walk (F-312)" stands for "so `DIV`, `REM` and `MOD` by zero on `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64` raise `DivisionByZero`". It drops `REM` and `MOD` by name; the test line names the remainder tests. The cold reader read it as division alone. Wording: "So `DIV`, `REM` and `MOD` by zero on the five integer types raise `DivisionByZero` under walk (F-312)."
- Comprehension: matches the source.
- Coverage: claims 1 to 6 in place; R-347's number cut as a closed row. Adds nothing but pointer words.

### F-301 (1,768 → 1,447)

- Fidelity: passes. The opening's unmeasured claim moved to the body beside its limit (claim 8), as the assessment asked; claim 4 removed, no live file cites it (grep `springboard` in the skill, PLAN, the review queue, POSITIONS and the tools: none). Claims 6 and 7 are kept word for word for F-11.
- Comprehension: the cold reader got the limit right (observed only in the trait era). Concept: "the selection" (cross finding 2). Wording, minor: "Once the loop is hot" names no loop ("Once the calling code is hot"); "an `invokestatic` of `native.pkg.Class.method`, a class that ..." has a method as the antecedent of "a class" ("an `invokestatic` of `method` in the class `native.pkg.Class`, which ...").

### F-395 (1,247 → 1,253)

- Fidelity: passes; line numbers became `forObjectDecl1`, `isNativeNumberObject` (exists, `BuildEnvironments.java`), and `Reflect.fss`'s two variables.
- Comprehension: three gaps. Concept: "native component" (cross finding 2). Wording: "the compiled path's refusal of a number type named as a value (R-1082) has no site there" puzzles a reader, since `FlatString` is no number type. Its source (`rung-flatstring-name/REPORT.md`, line 3 and "Decisions", item 1; R-1090, fixed) shows the refusal reaches `FlatString` once it is over a payload class, by the mechanism that R-1082 holds for the number types. Proposed: "`Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled path's refusal to compile such a type's name as a value, which R-1082 holds for the number types, has no site there." The opening's "no line of a library names" read as a description; it is meant as "needs to name" (old text the same; wording, minor).

### F-32 (1,895 → 2,080), takes F-299's claims 2 and 10

- Coverage: the writer keeps part of the 449's split (the 59 with its 23, the 36, the 42, `IntLiteral`'s 29) and removes the 154 and the 158, saying "no line cites F-32 for them". `PLAN.md:65` cites F-32 for the whole split: "A, 154 ...; B, 59 ...; C, 158 ...; D1, 36 ...; D2, 42 with no compiled analogue (F-32; `coordinator/CLIMB-BATCH-23.md`, section 4 ...)". The partial keep also misleads: the cold reader summed 59 + 36 + 42 + 29 = 166 against 449 and could not place the rest. Proposed, one measurement sentence as the old text had it: "At `a1f8c4b8b`, before any binding moved, the library had 449 live bindings: 154 whose operation the compiler's prelude binds to a helper at the same owner and signature; 59 whose helper exists under another name or signature, 23 of them under a name that the prelude gives another helper, such as the 12 wrapping operators (R-348); 158 that needed a new helper; 36 methods of native I/O objects; and 42 with no compiled analogue." Or repoint `PLAN.md:65` to `CLIMB-BATCH-23.md` alone and remove the whole split; the partial keep is the one choice that fails.
- Rule: "Since climb batch 31b's rung O, 373 of ..." is a batch handle in place of the gate or commit at which the count was read (resort.md, "A value that each landing replaces is stated once, in one entry, with the gate at which it was read"; the assessment asked for it). The library last changed at `a2fdc0b4b` (`git log -1 -- Library ProjectFortress/LibraryBuiltin`), and the assessment counted 373 of 401 on it. Proposed: "Counted on the library of `a2fdc0b4b`, 373 of the one library's 401 live bindings name a helper." The pattern that `repoint.md` gives `revival-page/update.py` still matches.
- Rule: "`NativeArray`'s 7 now name `arrayOps` helpers": "now" is added, a state word the old text did not have.
- Fidelity, minor: "`nanoTime` names a helper" drops the old "MicroGPT's", which is why claims 5 to 7 are there (every binding on microGPT's path names a helper). "36 were methods of native I/O objects" drops "that need more" than a new helper; the full split above restores it.
- Comprehension: the cold reader found F-337 the wrong pointer for "`System` builds as it loads". F-337 is the helper `programArgs` that `args` reads; P-170 holds the building. Wording: "and so does `System`'s `args`, which `System` builds in Fortress as it loads (P-170) over `programArgs` (F-337)", and the later "(P-170, `args` built in Fortress)" can go.
- The count method ("leaving out the compiler's files, `AnyType` and one string inside a comment ...") checks against the assessment's count and `rung-number-objects/REPORT.md`; it changes a decision (a recount).

### F-293 (640 → 773), takes F-321's claim 5

- Fidelity: passes; `Library/CompilerSystem.fss` imports `systemOps.getArgs` and `getProperty` (assessment, read).
- Comprehension: the cold reader could not tell what the last sentence means for a worker: is `CompilerSystem` deleted at the switch-over? Its source answers: review-queue item 319 (`review-queue.md:648-649`) holds the question for the curator, with the default "nothing deletes `CompilerSystem` on P-37's strength until he answers". Wording, from that source: "P-37 ... names only the prelude's three files, so it does not decide whether `CompilerSystem` goes at the switch-over; that waits on the curator (review-queue item 319), and until then nothing deletes it." It changes a decision at the switch-over. Concept: "its selection" (cross finding 2).

### F-298 (2,075 → 2,058)

- Fidelity: "The rewrite runs only after a compile in the same JVM (R-882)" drops its condition. R-882 and the old text: "`fortress parse` and `fortress api`, which make none, rewrite only after a compile in the same JVM". As written it contradicts "At the parse, in every run but walk's", which the cold reader caught. Wording: "`fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882)".
- The R-849 sentence follows the rule for a CONTESTED row and its source ("whether one is rewritten or refused is for the curator").
- Comprehension: otherwise matches. Concept: "walk's world" (cross finding 1).

### F-299, kept line (3,245 → 1,770)

- Coverage: `NativeHelperNonFlatStringWalk` left the loader's test list for NEW1. It is a refusal test of the loader (its header: "a builtinPrimitive helper bound with a parameter declared String stops the program at load"; `load_exception_contains=no Java type carries the declared type of parameter a`), the refusal that F-299 points to in the skill and F-322 relies on; it tests no binding of the library. Keep it in F-299's refusals; NEW1 does not need it.
- Fidelity: "the loader's departures (R-864, R-846 and R-877)" replaces R-551 by R-877 and stops there. The skill's `interpreter.md`, "Natives", names four: R-877, R-864, R-928 and R-846. R-928 ("a program's object that extends `JavaBufferedWriter` or `JavaBufferedReader` loads", siblings R-551) is the carried-trait case that the old R-551 pointer stood for. Wording: "(R-864, R-928, R-846 and R-877)".
- Rule: repoints (cross finding 4).
- Removal of claim 9 (the 373 by type): no decision rests on the whole table that the family entries and F-32 do not serve, but live files cite it (cross finding 4).
- Comprehension: matches.

### F-299, NEW1: the string natives (816)

- Fidelity: "The overload's `typecase` on `asFlatString` fails in its `String` arm, a worker's choice (`rung-string-natives/REPORT.md`, "Decisions", item 1)". The source: "The overload over `String` is a `typecase` on `asFlatString` with a `fail` in its `String` arm (fork 19)", and review-queue item 310 calls the form "the Fable judge's default inside P-58, which can be undone". So the choice is the form, not only the arm, and it is not marked as the worker's. The cold reader read "fails" two ways. Proposed: "The overload over `String` is a `typecase` on `asFlatString` with a `fail` in its `String` arm, a default of the rung's judge that can be undone (`rung-string-natives/REPORT.md`, "Decisions", item 1)."
- Coverage: drop `NativeHelperNonFlatStringWalk` here (F-299 above).
- Opening: meets the rules; it leads a search for the five natives.

### F-303 (1,485 → 911)

- Fidelity: "The object holds 61 such bindings; the first of the Detail's reports lists them." The first, `rung-natives-float/REPORT.md`, lists 30 bindings of the team's `Float`; the 61 of the object `RR64` are listed in the third, `rung-number-objects/REPORT.md`, "What changed and why" (its `RR64` item). All 61 name `simpleDoubleArith` (counted in the object: 61 of 61), so the opening holds. Wording: "`compile-ladder/rung-number-objects/REPORT.md`, "What changed and why", lists them."
- Comprehension: "a type named `Float` is undefined" meant nothing to the cold reader. Its meaning, from `javaFor` (maps `RR64` and `RR32` only) and the orientation key's case ("A removed name as a type is refused at load ... F-303 for `Float`"): the team's name `Float` is gone, and a declaration that names it is refused. Wording: "the team's name `Float` is gone: no type of that name is declared, so a binding over `Float` is refused at load."

### F-306 (1,305 → 1,032), gives claims 3 and 6 to F-312

- Fidelity: the opening, "Under walk, native bindings of the objects `ZZ64` and `ZZ` name helpers ...", now reads as all of them (the objects hold 34 and 31 strings), while the body says "They are the integers rung's 26 of `ZZ64` and 22 of `ZZ`." The old opening named the 26 and 22. The opening is broader than the body; the cold reader asked "all or some". Wording without a number: "Under walk, the arithmetic, comparison and bit bindings of the objects `ZZ64` and `ZZ` ..." from the integers report's list, or "the integers' native bindings of `ZZ64` and `ZZ` that F-307, F-311, F-312 and F-314 do not hold".
- Rule: "the integers rung" is a handle; say "the 48 that `rung-natives-integers/REPORT.md` moved".
- Wording: "The 48 name 29 helpers ..., those that the compiler's prelude binds ..., and 11 new ones" reads as 29 in all or 29 + 11 (cold reader). "The 48 name 29 existing helpers ..., which the compiler's prelude binds for the same operations, and 11 new ones ...".

### F-307 (1,104 → 884)

- Fidelity: passes; claim 6 removed, NEW1 of F-299 holds it.
- Comprehension: "the special names that the checker reads at those types" are the six transfer helpers' names (`NamingCzar`'s `...WithSpecialCompilerHack...` methods; the four bindings name `makeZZ32FromNN32...`, `charCodePoint...`, `makeZZ64FromNN64...`, `charMakeCharacter...`), as the cold reader guessed. Wording: "name transfer helpers themselves (F-308), whose names the checker reads at those types". "as a low-bits name does (F-331)" defines nothing here (wording, minor: "as the getters that keep the low bits do (F-331)").

### F-308, kept line (2,090 → 1,225)

- Rule: the pointer to NEW1 has no number (cross finding 5).
- Fidelity, uncertain, settled by reading: "no binding over these types has a generic owner (read in `BuiltinPrimitiveRewriter.header`)". `header` gives a generic owner the owner `""`, so its `self` takes no transfer; the transfers for `self` serve only methods of `NN32`, `NN64` and `Char`, none generic (`compiler.md`, "Natives"). A binding with a parameter over these types in a generic owner still gets its parameter's transfer. Wording: "`self` in a generic owner gets no transfer either, which no binding meets, since `NN32`, `NN64` and `Char` are not generic (`BuiltinPrimitiveRewriter.header`)."
- Coverage: `review-queue.md:1343` (cross finding 4).
- Comprehension: matches.

### F-308, NEW1: the bindings of `NN32`, `NN64` and `Char` (1,140)

- Fidelity: "Under walk the bindings keep the glue classes' values." The old: "Under walk those 93 keep the glue classes' values", the 93 that the guards check. It now covers all 104, `NN64`'s `asNN32` (F-331) among them. Wording: "Under walk the 93 that the guards check keep the glue classes' values."
- Comprehension and rule: the cold reader could not reconcile today's 31, 32 and 41 (104) with "climb batch 27's count gave 100 bindings ..., 93 of them checked so", and "climb batch 27" is a handle. The counts reconcile: 104 less F-307's three (`signed`, `signed`, `codePoint`) and F-331's `asNN32`, bound after that count, is 100 (no guard names `asNN32`: grep of the two `NN64` guards). Proposed: "Leaving out F-307's three and F-331's `asNN32`, they are 100, and the walk and compiled guards below check that 93 of them name the unsigned helper; `Char`'s `asExprString` and F-327's six shifts and powers have their own tests (`climb-batch-27/RECORD.md`, "The count of the bindings")."
- Wording, minor: "names the unsigned helper" means nothing for a `Char` operation; "names a helper that reads its operands unsigned, or as characters".

### F-309 (981 → 981)

- Pass. The cold reader's "every method" against "every public method" is F-321's fault (below).

### F-310 (945 → 756)

- Pass. Concept: "bare string" (cross finding 2). Claim 4 (shared helpers) removed: no live file names them (grep `floatToString`).

### F-311 (718 → 821), takes `NN64`'s getter

- Fidelity: the opening, "Each number type's getter `asRR64` names a helper of `nativeHelpers/` that answers `RR64`", is false for two number types that declare the getter: `RR64`'s is `self` and `QQ`'s is Fortress, `num.asRR64 / den.asRR64` (`Library/FortressLibrary.fss`, the getters `asRR64`). The old opening named its five types. Wording: "The getters `asRR64` of `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ` and `RR32` name helpers of `nativeHelpers/` that answer `RR64`."
- Fidelity: "`NN64`'s getter by the `NN64` guards `NativeHelperFamilyNN64Walk` and `NativeHelperFamilyNN64Compiled`". Neither names `asRR64` (grep). `NN64`'s getter is tested by `tests/NativeHelperFamilyUnsignedWalk` (its header and lines 50 to 54) and `compiler_tests/NativeHelperFamilyUnsignedCompiled` (which binds `unsignedLongToDouble`). Wording: "`NN64`'s getter by `tests/NativeHelperFamilyUnsignedWalk` and `compiler_tests/NativeHelperFamilyUnsignedCompiled`".
- Comprehension: the `asFloat` conflict with `library.md:23` (cross finding 3). The claim 3 rewrite (the revised specification after P-165, with its section) matches the assessment and `dad1b1c96`.

### F-312 (1,375 → 1,604), takes from F-306 and F-308

- Fidelity: the incoming `DIV` claims lose their condition. Their sources: "`longOverflowingDiv` and `div` raise the library's `DivisionByZero` under walk (F-24)" (F-306) and "Under walk ... `NN32`'s and `NN64`'s `DIV` ... by zero throw `DivisionByZero`" (F-308); `rung-natives-integers/REPORT.md` shows the walk half; every `DIV` test that comes in is a walk test. The new text: "`ZZ64`'s `longOverflowingDiv` and `ZZ`'s `div` raise `DivisionByZero` too, and so do `NN32`'s and `NN64`'s `DIV`", followed by the compiled mechanism, so it reads as both paths. Wording: "Under walk, `ZZ32`'s, `ZZ64`'s, `ZZ`'s, `NN32`'s and `NN64`'s `DIV` raise `DivisionByZero` too."
- Fidelity: the opening names `ZZ32`'s `DIV`, and no sentence or test of the body holds it; F-24 now points here for all five types. Add `ZZ32`'s `DIV` to that sentence and `tests/ZZ32DivisionByZeroWalk` to the tests (it stays in F-299 too, as a loader test).
- Wording: "626 printed pairs are the old code's" (cold reader unclear). Its source, `rung-natives-remainders/REPORT.md`, "Programs run old against new": a program prints `REM` and `MOD` at 626 operand pairs, and walk printed the same under the old glue and the new helpers. "Under walk, `REM` and `MOD` at 626 pairs of operands printed what the glue classes printed."
- The departure from the map (claims 1, 3 and 6 stay here) follows the rule on openings.

### F-314 (1,059 → 1,219)

- Fidelity: passes; the R-75 sentence now states the row's verdict, and R-75's notes hold the mechanism that left ("a Java `long`, which the checker reads as `ZZ64`").
- Wording, minor: "`nanoTime` answers `ZZ64` here": "here" is "in the one library". "share no state" reads two ways (the cold reader); the report's sense is that no helper holds static state.

### F-321 (1,593 → 1,620), gives claim 5 to F-293

- Fidelity: the added sentence, "`ForeignJava.recurOnClass` builds the api of every method of a class at its first import (F-309)", overstates its source: `recurOnClass` keeps only the public methods (`if (isPublic(access))`), as F-309 says. Wording: "every public method". The rest of the sentence holds: `ForeignJava.java`'s only commit is the team's `5a68404fd`.
- The settlement of claim 2 as a limit with no row holds by that reading.
- Comprehension: matches.

### F-322 (855 → 1,042)

- Pass. The new consequence sentence is item 15 and finding 6 of `reviews/string-natives-2026-11-05.md`, near word for word; the no-site sentence is item 15's. Concept: "walk's world" (cross finding 1) behind "where it checks the one library".

### F-323 (1,183 → 1,253)

- Fidelity: the new opening's "The one library's natives with mixed operand types, the floats' natives over `Number` and `AnyIntegral` and six others, ..." is not what the six share: `FlatString`'s `=` takes two `FlatString`s, and the floor and ceiling brackets take one `RR64` (`rung-natives-float-number/REPORT.md`, section 1, its table). What they share is P-162's: the bindings that no bare helper reaches. Proposed: "The one library's natives that no bare helper reaches, the floats' over `Number` and `AnyIntegral` and six over carried types, take an `RR64`, convert in Fortress or name one-line helpers."
- Fidelity, a claim of the old text that the checks did not flag, false by reading: "`RR64`'s power over `AnyIntegral` converts its exponent by each type's getter `asRR64` around a public bare `^` at `ZZ32` on `simpleDoubleArith.doublePowInt`". In `Library/FortressLibrary.fss`, `RR64`'s `opr ^(self, b:AnyIntegral)` is a `typecase` whose every arm, `ZZ32`'s among them, calls `self^(c.asRR64)`, `RR64`'s `^` at `RR64`; the bare `^` at `ZZ32` on `doublePowInt` is a separate declaration beside it, which a `ZZ32` exponent reaches by dispatch. The cold reader found the sentence incoherent. Wording: "`RR64`'s power over `AnyIntegral` converts its exponent by its getter `asRR64` and calls `RR64`'s `^` at `RR64`; beside it, a public bare `^` at `ZZ32` names `simpleDoubleArith.doublePowInt` (P-162 ...)."
- Comprehension: "at a `Char`" reads as qualifying both `=` and `flatConcat`; it qualifies `flatConcat` only (wording, minor: "`FlatString`'s `=`, and its `flatConcat` at a `Char`"). Concept: "bare" (cross finding 2).

### F-327 (1,232 → 1,228)

- Pass. Wording, minor: "`ZZ32.shiftCount`'s saturation and `ZZ32.powCount`'s sign and parity" are methods of the glue class `interpreter/glue/prim/ZZ32.java`; say so. Concepts: "bare", "guard" (listed).

### F-328 (1,004 → 1,006), claims 3 to 5 kept for F-123

- Pass. For the numerals chunk: the cold reader could not parse "a string object keeps its own name, though walk instantiates a generic at its trait (F-344)" (which generic, which trait). Concept: "ilk" (listed).

### F-330, merged into F-332 (1,362 → 0)

- Coverage: claims 1 to 7, 9 and 10 stand in F-332; claim 8 (line numbers) removed. The choice of claim 6 is marked with its pointer, its reasoning left in `rung-io-writer/REPORT.md`. `PLAN.md:71` and `review-queue.md:863`, `:876` are in `repoint.md`; P-164's two pointers go by `record.py merge`. Pass.

### F-332 (1,606 → 2,234), takes F-330

- Comprehension: "A `catch` sees each under walk and on the compiled path against the prelude" left the cold reader asking what runs against the prelude, since the streams are the one library's. The compiled tests bind the `fileOps` helpers in their own declarations (`FileOpsRaiseCaughtCompiled`: `rOpen`, `rConsume`, ... over `jbrOpen`, `jbrConsume`). Wording: "A `catch` sees each under walk; on the compiled path, against the prelude, a program that binds the `fileOps` helpers itself catches both (`FileOpsRaiseCaughtCompiled` for `IOFailure`, F-336's `HelperRaiseMessageCompiled` for `FileNotFoundException`), and under the one library's selection only `FileNotFoundException` is tested (F-336)."
- Rule: "the rung's judge's choice" is a handle; "a choice of the reader's judge (`rung-io-reader/JUDGE.md`)".
- Fidelity: the scoping of "on both paths" matches the assessment's settlement and F-336.

### F-333 (1,757 → 1,805), claim 4 kept for F-351

- Fidelity: passes; "the reader's and the writer's glue classes stay too" is `rung-array-store/REPORT.md`, "Decisions", item 9 ("as rung R's R3 and rung W left theirs").
- Comprehension: "The base's glue classes" misreads under the skill's "base" (the commit your work starts from). Wording: "Walk's former glue classes of the three arrays". "A second initialisation" is of an element (wording, minor).

### F-336 (1,639 → 1,618)

- Fidelity: passes.
- Comprehension: the cold reader asked whether "So on the compiled path a helper's `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library" is exhaustive. It is the tested set (the four tests named). Wording: "So, as the tests show, ...".

### F-337 (1,176 → 1,143)

- Pass.

### F-106 (1,155 → 1,107)

- Pass. The skill's `compiler.md:129` conflict is in `concepts.md` (R-368's notes confirm the private skip).

### F-421 (1,286 → 1,343), claims 1 and 4 kept for F-92 and F-21

- Pass. For the arrays chunk: the cold reader read the `LEXICO` sentence two ways (which operand is `Unordered`).

### F-180 (2,335 → 1,936)

- Pass. The patch path exists at `fc89ee7a5^`; "(F-336, how the raise is named)" holds, since F-336 ends on walk's half. The cold reader's open points (gaps 2 and 4 undescribed) are the report's to hold.

### F-183 (877 → 1,024)

- Comprehension: the added sentence "Under the one library's selection, its arrays compile over `FortressArrayStore` (F-333)" stands just before "Each element access is boxed", which then reads as about the one library's arrays (the cold reader). Its source is the prelude's vectors (old claim 2). Wording: move the added sentence after the vectors' sentences, or "Each access of these vectors' elements is boxed".
- Concept: descriptor class, `RTTIv`, `RTTIc` (cross finding 2).
- Uncertain fidelity: claim 5 settled as a limit, not a row. The team's comment is "We can't represent bytes, shorts or arrays yet". Whether "yet" is the team's design asking for the case (resort.md: then a defect, filed) is not settled by the comment alone; a specification text on `import java` of arrays, or the team's history of `SignatureParser`, would settle it.

## Rows (`proposals.rewrite`)

- R-845: rule. The rewritten notes keep "Workaround, as P-58 takes for the library: ..."; a row that is rewritten loses every `P-N` (resort.md, "Defects and ledger rows"). "Workaround, the library's form: a `builtinPrimitive` body naming the helper." Limits hold: 1,040 characters, notes 631. The shortened paths (`interpreter/...` for `ProjectFortress/src/com/sun/fortress/interpreter/...`) depart from the other rows' full paths (wording, minor).
- R-885: passes; no `F-N` or `P-N`; 990 characters, notes 519.

## What the text adds

Old and new lengths in characters (Python `len` of each line): 30 old lines 42,027; 31 new lines 40,142.

| Entry | Old | New | Entry | Old | New |
|---|---|---|---|---|---|
| F-24 | 1,035 | 1,013 | F-314 | 1,059 | 1,219 |
| F-301 | 1,768 | 1,447 | F-321 | 1,593 | 1,620 |
| F-395 | 1,247 | 1,253 | F-322 | 855 | 1,042 |
| F-32 | 1,895 | 2,080 | F-323 | 1,183 | 1,253 |
| F-293 | 640 | 773 | F-327 | 1,232 | 1,228 |
| F-298 | 2,075 | 2,058 | F-328 | 1,004 | 1,006 |
| F-299 | 3,245 | 1,770 | F-330 | 1,362 | merged |
| F-299 NEW1 | — | 816 | F-332 | 1,606 | 2,234 |
| F-303 | 1,485 | 911 | F-333 | 1,757 | 1,805 |
| F-306 | 1,305 | 1,032 | F-336 | 1,639 | 1,618 |
| F-307 | 1,104 | 884 | F-337 | 1,176 | 1,143 |
| F-308 | 2,090 | 1,225 | F-106 | 1,155 | 1,107 |
| F-308 NEW1 | — | 1,140 | F-421 | 1,286 | 1,343 |
| F-309 | 981 | 981 | F-180 | 2,335 | 1,936 |
| F-310 | 945 | 756 | F-183 | 877 | 1,024 |
| F-311 | 718 | 821 | | | |
| F-312 | 1,375 | 1,604 | | | |

Sentences that the new text adds, each with its reason and the decision it changes:

- F-32: the count's method ("The count reads ... next line"): record.md asks what a count counts; a recount. Passes. "Since climb batch 31b's rung O, 373 ...": a claim that came in, with a handle added (rule, above). "now" in `NativeArray`'s sentence: no decision (rule).
- F-293: `CompilerSystem`'s imports: a claim that came in.
- F-298: "whether it should be rewritten instead is open (R-849)": the rule for a CONTESTED row; a worker does not treat the refusal as settled.
- F-299 NEW1: the typecase sentence: a worker who adds a string native follows the form (review-queue item 881); passes, its attribution aside.
- F-303: "The object holds 61 such bindings; ... lists them": the count left the opening; its pointer is wrong (fidelity, above).
- F-306: "They are the integers rung's 26 ...": the count left the opening; the opening is now too broad (above).
- F-308: the generic-owner limit's second half: no row is filed; passes once worded as above.
- F-308 NEW1: today's counts in the objects: settles the 30 against 31; passes.
- F-311, F-312: the claims that came in, with their tests.
- F-314: R-75's verdict: the old sentence stated the half that works.
- F-321: the whole-class reading is the team's: no row is filed; passes once "public" is in.
- F-322: no site, and the switch-over's flattening: no row; the switch-over's design (review-queue item 360 cites it). Pass.
- F-332: the one library's selection tests only `FileNotFoundException`: a worker relying on `IOFailure` under the selection. Pass.
- F-180: the patch by `git show`: the dead path's replacement. Pass.
- F-183: the one library's arrays (scope): a worker who needs an array on the compiled path. Passes; its placement is the wording failure above.
