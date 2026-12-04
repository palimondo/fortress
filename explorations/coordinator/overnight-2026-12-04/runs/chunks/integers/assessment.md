<!-- The assessor's report for the re-sort's chunk "integers" (26 entries of FACTS), night of 2026-12-04, at base 832988d7c: the settlement of each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, each check that fails with its passage, each place where the map and the re-sort's rules differ, and a disposition for each entry. -->

# Assessment of the chunk "integers"

Base: `main` at `832988d7c`. Read: `plan.md`; `tools/record-clarity/resort.md`; the rubric of `reviews/revival-record-synthesis.md`; `record.md`, "What an entry is"; `sorting-map-2026-12-02/evidence/remains.md`; the map's section 8 and `stale-claims.md` for each entry; each row that an entry names; the cited tests (all exist but one, below), reports, specification passages and code, by bounded reads. Nothing was run but `git show`, `git log` and searches.

The frame is the six checks of `record.md`. A check that passes has no line. Every entry of the chunk goes to rewrite: none meets every condition that `resort.md` sets for `keep` (each one either holds a line number, restates a row, has an opening with more than one claim or a limit, gives or takes a claim, or holds status words). No entry is marked investigate: each point that the sources raise was settled by a read. The narrow questions that stay open are for the writer's test, and they are listed at the end.

## Summary

| Entry | Disposition | What fails, in short |
|---|---|---|
| F-313 | reword | R-886 sentence stale since the number-object merge; line number; "so" ties `CHOOSE` to printing; "new" |
| F-124 | reorganize | split by the map; takes F-125; "their own rules" unexplained; closed row named |
| F-125 | reorganize | merged into F-124; its no-`shift` sentence is R-383's defect, unnamed |
| F-126 | reword | the compiled path's missing `shift` is R-383, stated as a property with no row; opening holds a limit |
| F-128 | reword | R-1083's message restated; claim 8 needs a row or a stated limit (settled below) |
| F-130 | reword | restates R-700, and disagrees with it on the width (2^64, not 2^width of `N`) |
| F-131 | reorganize | split; claim 7 names no row (R-575); restates F-341 and F-342; the giver's `QQ` claim does not fit its opening |
| F-132 | reorganize | takes F-124's compiled overflow; "Under walk" and "outside this fact" become false; R-1208 misworded; power rows twice |
| F-138 | reword | the check's "row disagrees" settled as a false alarm; opening holds two claims |
| F-139 | reword | restates R-528 |
| F-261 | reorganize | merged into F-331, claim 2 to F-263; evidence kind unstated; "No test checks it" is a limit, not a defect |
| F-263 | reorganize | takes F-261's claim 2; restates R-441 and R-523; names R-523 only where F-132 names R-523, R-524, R-525 |
| F-280 | reword | line numbers (two moved); opening holds two claims; the map's move of F-324's claims 4 and 5 into it not followed |
| F-305 | reword | line numbers (one moved); "no longer corrupt" is repair history; opening holds four claims |
| F-316 | reword | names review-queue item 333; names closed rows as gates |
| F-324 | reword | line numbers (one moved); "the five former listed types" unexplained; the map's split not followed |
| F-326 | reword | strings by `=` cited to R-908, which holds only floats; restates F-341 and F-343 |
| F-331 | reorganize | takes F-124's claim 2 and F-261's claims 1 and 4; opening holds two claims |
| F-388 | reorganize | takes F-359; R-1081's pointer needs its subject, not a status |
| F-403 | reorganize | split; status words; its compiled run is gated by the suite list, not by the test that it names |
| F-411 | reword | status words; the `NOR` sentence needs a row; its compiled run is gated by the suite list, not by the test that it names |
| F-361 | reorganize | merged into F-379; history of a probe; the moved test name |
| F-379 | reorganize | split, takes F-361; line numbers (four moved); closed rows named; "holds" |
| F-168 | reword | line numbers; opening holds two claims |
| F-172 | reword | line numbers |
| F-359 | reorganize | merged into F-388; history whose decision is taken |

Counts: keep 0, reword 14, reorganize 12, investigate 0.

## The entries

### F-313: reword

- **Settled (a finding that the checks did not have).** "a program's own trait `UnsignedLong` takes none (R-886)" no longer means what it meant. Since `f6e24650e` (2026-11-17, the five number types as value objects), `BuiltinPrimitiveRewriter.transfer` gives the `J` transfer to a declared type named `NN64`, not `UnsignedLong`, and the one library declares no `UnsignedLong` (F-379). `XXXNativeHelperOwnUnsignedLongCompiled.test` still holds the refusal, so the sentence is true, but it no longer contrasts with the library's own type. The case that R-886's mechanism (the simple name) now reaches is a program's own type named `NN64`, which is not measured. Source: `compiler/BuiltinPrimitiveRewriter.java`, the `transfer` method; `git log -L` of that line; R-886's notes.
- **Settled.** The opening's "prefix `DOTMINUS`" (the one library's wrapping negation) and the body's "prefix `BOXMINUS`" (the prelude's) agree: the prelude spells wrapping with `BOX` (R-348). Source: `rung-natives-unsigned/REPORT.md` section 1; R-348.
- **Present meaning fails.** "the rewrite reads an argument declared `NN64` through the `NN64` argument transfer (`compiler/BuiltinPrimitiveRewriter.java:189`), and a program's own trait `UnsignedLong` takes none (R-886)": see the first settlement. Also "the new `unsignedLongToDouble`": "new" is history.
- **Comprehension fails.** "so `NN64`'s `asString`, `asExprString`, getter `asRR64` and prefix `DOTMINUS` and `NN32`'s `CHOOSE` name helpers": the "so" holds for printing and negation, but not for `NN32`'s `CHOOSE`, which names `unsignedIntOverflowingChoose` for another reason (report section 1). The two spellings `DOTMINUS` and `BOXMINUS` need R-348 for a reader to see that they agree.
- **Ownership fails.** `NN32`'s `CHOOSE` binding is F-305's subject, and F-305 already states it ("`NN32`'s binding in the one library names `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer (F-313)"). F-313 can point to F-305 for it.
- **Rule.** A line number, `:189` (the method `transfer` takes its place).
- **Map and rules.** The map has it "stays as it is". The line number, the stale R-886 sentence and the restated `CHOOSE` claim bar that.

### F-124: reorganize

- **Settled (remains.md section 1, what goes with each part).** `compiler_tests/IntSemanticsRungB.fss` asserts the shifts (row 335), negation, absolute value and zero at the minimum (row 333), multiplication, `narrow` keeping the low 32 bits (row 346) and `ZZ`'s `<<<`. It serves claims on all three sides, so it is copied to F-331 (claim 2) and F-132 (claims 4 to 6), as is `rung-int-semantics-compiled/REPORT.md` section 1. `library_tests/Integer3.fss` serves only claim 5 (addition and subtraction), so it goes with claim 5 to F-132.
- **Scope fails.** The opening "and `narrow` keeps the low 32 bits" holds a conversion claim (F-331's subject) in a shift entry.
- **Comprehension fails.** "`<<`, `>>` and `<<<` keep their own rules": the rules are not stated. The report says that the prelude's other shifts were left unchanged. "and `asZZ32` throws out of range" is the compiled half of F-331's getters, and a reader does not see why it is here.
- **Ownership fails.** "Negation, absolute value and division overflow only at the minimum value ... Addition and subtraction test the sign bits, and multiplication computes the exact product ..." is F-132's subject (the map moves claims 4 to 6).
- **Rule.** "(R-386)": a closed row named after a repaired property. Cut the number and keep the property.
- **Map and rules.** Claim 8 (`Integer3.fss`) has the fate "stays" in the map, but it serves claim 5 only, so it goes with claim 5. Claim 3's "`asZZ32` throws out of range" restates F-331's getters on the compiled path: it moves to F-331 as a condition with claim 2, or is cut.
- **What the merge with F-125 needs.** The merged entry covers both paths, so it needs the conditions that P-69 names: compiled, `NN32` and `NN64` have no shift (R-442), and `ZZ` has no `shift` (R-383, see F-125).

### F-125: reorganize (merged into F-124)

- **Ownership and rule.** "The compiled path declares no `shift` (F-126)." restates F-126, and that missing `shift` is R-383's defect (NEGATIVE-VERIFIED: "the specification's `shift(self, k: IndexInt): ZZ` is declared under `walk` only"). In the merged line it is a bare verdict with R-383, or a pointer to F-126 once F-126 names the row.
- **Cites.** In FACTS only F-132 points to F-125 ("the shifts `LSHIFT` and `RSHIFT` ... (F-125)"), which `record.py merge` repoints. Live file: `review-queue.md:1243`, item 251, "Does F-125 take the clarity pass's rewrite?", which goes in `repoint.md`.

### F-126: reword

- **Evidence fails.** "and not on the compiled path, whose prelude declares no `shift`": this is R-383's defect, stated as a property with no row.
- **Rule.** The opening holds a limit and its reason.
- **Map and rules.** The map has it "stays as it is". The defect needs its row.

### F-128: reword

- **Settled (claim 8 and remains.md section 3, a defect that names no row).** By the code, `Coercions.coerceTuple` returns null at a varargs element (`FTypeRest`; its comment says so), and `Coercions` has no case for a keyword element. The specification asks for both (`basic/conversions-coercions.tex`, the tuple coercion's conditions on varargs types and keyword-type pairs, and its paragraph on coercions to varargs types). The rung's judge left varargs, keyword and arrow targets unconverted and unmeasured (`rung-interp-coercion/REPORT.md` sections 5 and 11). No team comment states the rule. The ledger has no row for the varargs or keyword element. The keyword half is downstream of R-652 ("keyword parameters are built on neither path"), so it can cite R-652. For the varargs half: a varargs parameter does convert (claim 1, `CoercionCallRungC.fss`), and a varargs type is not a first-class type (`basic/types-vals-vars.tex`). So no program may reach `coerceTuple` at a varargs element at all. Unless a program does, the varargs half is a limit, stated as it is now, and not a row. If the writer files it, the status is `CONTESTED` ("not measured"), since no reproducer exists.
- **Rule.** A row restated: "a function argument by the arrow coercion, where the call fails with a 'Unification error' (R-1083)". The message is the row's.
- **Map and rules.** Claim 7, "the compiled path converts that one, but not to a function type of no parameters (R-1084)", is a claim on the code generator's subject, which has no owner entry. It stays only as a condition that bounds claim 6, as a bare verdict.

### F-130: reword

- **Settled.** R-700 is `LinearCongruential`, and its claim and notes hold what the entry says of it: the formula, the condition and "The library builds it only with 2^48, where it is right". R-700's notes also say "By reading, not run", which matches the entry. Source: R-700; `reviews/wrap-dependent-code.md` section 11.
- **Consistency fails.** "So it agrees with the true state only where no step overflows or where the modulus divides 2^width of its type `N`." R-700 says "for a modulus that does not divide 2^64 ... which wraps at 64 bits since every `widen` gives `ZZ64`", and the review says "right only when the modulus is a power of two". For `N` = `ZZ32` the entry's 2^32 is wrong.
- **Rule.** A row restated: "`Random`'s `LinearCongruential` computes `(mult DOTTIMES widen(state)) DOTPLUS add` and only then takes `MOD modulus`. ... The library builds it only with the modulus 2^48, where it is right." These sentences go, and the bare verdict "(R-700)" stays.
- **Rule.** The opening holds two claims: the operators are declared, and the bodies and tests that meant to wrap use them.
- **Map and rules.** The map has it "stays as it is". The restated row and the disagreement bar that.

### F-131: reorganize

- **Settled (map section 8, claim 7).** R-575 is the claim's row. R-575 (CONTESTED) is "`RR64`'s `coerce(x: NN32)`, which P-75 decides and the tree lacks", with the conflict that it measured, and P-75 names R-575. The sentence becomes a bare verdict with R-575, without "yet".
- **Settled (giver F-90, claim 8).** The claim holds: `QQ`'s `ceiling` and `truncate` throw `DivisionByZero` at a zero denominator (`Library/FortressLibrary.fss`, the two methods), and `tests/NumberOrderListDeclarations.fss` checks `ceiling`, `truncate`, `floor`, `round` and both brackets at the three values. The second half ("still to build") is false as a status, as the plan says.
- **Settled (remains.md section 1).** Claims 9 and 10, kept for F-228's chunk, take the report pointer (sections 5 and 17, copied) and their own pointers (F-344, R-436). `FlatTowerRungF.fss` does not gate them.
- **Present meaning fails.** "`NN32` does not yet convert into `RR64`: P-75 decides that it will." "Not yet" is a state word.
- **Evidence fails.** The same sentence names no row (R-575).
- **Ownership fails.** "The compiled checker gives a numeral its numeral type and converts it where it stands (F-342); walk gives it its default, `ZZ32`, or `ZZ64` or `ZZ` when its value does not fit, and converts it where its place fixes a type (F-341)." restates two entries. A pointer with a few words is enough. Claims 9 and 10 are F-228's subject (kept for the receiver).
- **Map and rules.** The giver's `QQ` claim goes against the rule on owners. F-131's opening ("The one library's number tower is flat") does not lead a reader who looks for `QQ`'s rounding at +∞, −∞ and 0/0 to the claim. P-54 states that rule as built ("The library raises `DivisionByZero`"), and R-795 holds its later change. So the claim is held already, and the test is the only thing that it adds. Two options: no sentence (removed: P-54 holds it, and the giver keeps it until chunk arrays cuts it), or a new entry "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0" with its test. It is not a sentence of F-131.

### F-132: reorganize

- **Settled.** R-453 and R-1208 are the two rows that the ledger's split of 2026-12-02 made. R-1208 is the range `#`, `lo : (lo+sz-1)`, which raises on `MAX # 1` and `MIN # 0`.
- **Scope fails, once F-124's claims arrive.** The opening "Under `walk`, fixed-width integer arithmetic raises ..." and "The compiled path is outside this fact." are false once F-124's compiled overflow claims (4 to 6) move here. The new opening names both paths. Its limits (the compiled power and ranges) stay in the body.
- **Consistency fails.** "the compiler prelude's ranges raise `IntegerOverflow` where their bounds sum beyond `ZZ32` (R-453, R-1208)": the words describe R-453 (`lo+hi`) but not R-1208 (`lo+sz-1`, also at `MIN # 0`).
- **Ownership fails.** "`^` saturates, throws an uncatchable Java exception or adds (R-523, R-524, R-525)" restates three rows, and F-263, the owner of integer powers, holds the compiled power's defects too (R-441, R-523). Each defect needs one home (F-263, with all three overflow rows), and this entry needs a pointer.
- **Cites.** The pointer to F-125 is repointed to F-124 by the merge.

### F-138: reword

- **Settled (map section 8; the checks of 2026-11-24, "a ledger row's status disagrees").** R-442 holds the claim. Its claim lists the prelude's missing "`NN32` into `ZZ64`", and its notes name `XXXMaxNN32IntoZZ64RungM` among its gates. That test asserts that `u MAX z` and `u MAX w` answer at `ZZ64`. `rung-integer-minmax/REPORT.md` section 9 calls compiled `MAX` over an `NN32` and a `ZZ32` or `ZZ64` answering `ZZ` "R-442's face". The check read 330 characters of the row and stopped before the face and the test. F-173 cites the same row for the same cause. The pointer's few words: the prelude's missing `NN32`-into-`ZZ64` conversion.
- **Rule.** The opening holds two claims joined by "so": "Each integer type declares its own `MIN`, `MAX` and `MINMAX`, so under `walk` the family answers at the type that its arguments promote to."
- **Map and rules.** "Under walk an `NN32` operator with a numeral answers an `NN32` ... (`tests/NumeralWithNN32.fss`)" is F-341's rule in general (the test checks `+` as well as `MAX` and `MAXNUM`). It stays only as the family's condition ("with a numeral, at the other argument's type"), with a pointer to F-341.

### F-139: reword

- **Rule.** A row restated: "On the compiled path `=` at the prelude's `RR32` overflows the stack, save `c = 0`, refused statically (R-528)". The bare verdict with R-528 stays.
- **Rule.** The opening holds two claims ("and `RR64` converts from it").

### F-261: reorganize (merged into F-331; claim 2 with claim 3 to F-263)

- **Settled (evidence).** The claims were observed once, by a probe in a scratchpad (`ProbeUnsignedPower.fss`, on `main` at `3f463d3b5`), not by a test: `reviews/integer-power-fable-judgement.md` section 8 prints the run, and section 9 the sentence for FACTS. The report pointer serves both parts, so it is copied to F-331 and F-263.
- **Evidence fails.** The entry does not state its kind (observed once, by a probe, not kept).
- **Map and rules (remains.md section 3).** Claim 3, "No test checks it.", is not a defect. By the rule on the shape of an entry, what is not tested is a limit. No new row; it stays as the moved claim's limit, with the evidence kind.
- **For the writer's test.** Claim 2's decision is how to convert a signed exponent for an unsigned power. That is way X of the judgement, which was not built. P-153 made the power take any integer exponent type (F-263). Claim 1 restates F-331's "`unsigned` keeps the bits" and adds only the example `unsigned(-1)` = `4294967295`. Both may fail the test of "What stays, and what is removed".
- **Cites.** `tools/orientation/README.md:16` and `orientation.js:23` name `F-261` as an example argument, not for its claim, so they need no repoint.

### F-263: reorganize

- **Settled (map section 8, claim 6).** "The compiled checker accepts the library's own uses of these powers (the distance stage)" was observed by the distance stage at the rung: the six power sites went, and none came (`rung-integer-power/REPORT.md` section 4). Today it holds as a case of F-53 (the distance is 0). A pointer to F-53 holds it, or the writer's test removes it.
- **Rule.** Rows restated: "At a negative exponent its `ZZ32` power gives 0 at every base but 0, 1 and -1, and a raw Java `RuntimeException` at a base of 0 (R-441). P-153 lists this, with that power's overflow, which throws a raw Java exception that no Fortress `catch` sees, or saturates quietly (R-523)."
- **Consistency fails.** The compiled power's overflow is R-523 (`ZZ32`), R-524 (`NN32`) and R-525 (`NN64`). F-132 names all three, but F-263 names R-523 only. As the owner of integer powers, F-263 names the three as bare verdicts, and F-132 points to F-263.
- **Rule.** The opening holds two claims (the declared result type, and walk's rule at a negative exponent).

### F-280: reword

- **Settled (giver F-366, claim 7).** The claim is already F-280's third sentence. Lines `:98` (`opr =/=(a:Any, b:Any)`) and `:102` (`Equality`'s `=/=`) hold today. The pointer "; F-366" is dropped, as the plan says.
- **Rule.** Line numbers: "(`Library/FortressLibrary.fss:98`, `:308`)", "(`:102`; F-366)", "(`Library/List.fsi:67`)". Two of them moved: the three-argument `assert` is now at `:310`, and `List`'s `extends` at `List.fsi:69`. The method and trait names take their place.
- **Rule.** The opening holds two claims joined by "so".
- **Comprehension.** "so a list's `=` stays element by element there whatever the condition": "there" has no clear referent.
- **Map and rules: the move of F-324's claims 4 and 5 is not followed.** F-280's opening, about `=/=` and `assert` reaching a type's own `=` through a library trait, could cover "two numbers of different types compare by value where a coercion joins them" only by holding a second claim. A reader who looks for mixed-type number equality goes to F-324: its opening names "an `=` at each number type it coerces from or into", F-131 points there ("`Number` declares no `=`; each number type declares one ... (F-324)"), and the orientation key cites F-324 for it (`tools/orientation/regression/key.md:329`). Claims 4 and 5 stay in F-324, and claim 7's tests are not copied.

### F-305: reword

- **Rule.** Line numbers: "(`Library/FortressLibrary.fss:926`, `:1030`)", "(`nativeHelpers/simpleIntArith.java:222-225`, `simpleLongArith.java:200-203`)", "(`simpleIntArith.java:174-175`, `simpleLongArith.java:153-154`)". `:1030` is now `ZZ64`'s `REM`, and its `CHOOSE` is at `:1038`. The helpers' class and method names stay.
- **Present meaning fails.** "so calls in parallel no longer corrupt each other": repair history. The property is that calls share no state.
- **Rule.** The opening holds four claims (names its helper, exact, raises past its table, shares no state).
- **Map and rules.** The map has it "stays as it is". The line numbers bar that.

### F-316: reword

- **Settled (map section 8, claim 9).** Review-queue item 333 (the `CHOOSE` property at `m = n = −1`) holds the question. The sentence is cut, as the map says, and claim 2's "at a natural `n`" keeps the limit.
- **Rule.** A review-queue item in an entry: "what `ZZ`'s `CHOOSE` should answer at a negative `n` is an open question, review-queue item 333".
- **Rule.** Closed rows named as what the tests gate, not as evidence: "(R-334 and R-385, fixed)", "(R-337, fixed)". The numbers are cut, and the properties stay.

### F-324: reword

- **Settled (map section 8, claim 3).** Each number type declares the getter: `getter asRR64(): RR64` six times in `Library/FortressLibrary.fsi` and twice in `FortressBuiltin.fsi`, abstract in `QQ`, and no `asFloat` in either api.
- **Comprehension fails.** "the reflective generator chooses among the five former listed types": a reader cannot tell which five, or what "former listed" refers to.
- **Rule.** Line numbers "(`Library/FortressLibrary.fss:383-384`, `.fsi:289-290`)". The `.fsi` lines moved to `:291-292`.
- **Rule.** The opening holds two claims (`Number` declares nothing; each type declares its getter and its `=` pairs).
- **Map and rules.** Claims 4 and 5 stay here (see F-280). If the writer keeps F-324's opening to "`Number` declares nothing", the `=` pairs need a new entry, not F-280.

### F-326: reword

- **Settled.** The prelude's `===` family (`Library/CompilerLibrary.fss`) answers `ZZ64`, `ZZ32`, `RR64`, `RR32` and `String` by `=`, and `Boolean` by `<->`. For integers and booleans this agrees with the rule. For floats it does not, which is R-908. For strings it does not either: two strings built apart are `===` compiled, where the revised rule makes strings reference objects. No row holds the string half. R-908 is narrowed to floats, and `ledger-find` on "=== String", "prelude's ===" and "string SEQV" finds none. `rung-seqv-meaning/REPORT.md`, "Programs run old against new", notes the string line as kept under P-38 (fork E8). The writer widens R-908's claim to strings, in its rewrite, or adds a row.
- **Evidence fails.** "which answers `ZZ32`, `ZZ64`, `RR32` and `RR64` values, strings and booleans by `=` (P-38, R-908)": R-908 holds the floats only.
- **Comprehension fails.** "a tuple of four or more compares by `SEQV` (R-923)": it is the tuple's `=` that falls back to `SEQV`. In an entry on `SEQV`, the sentence reads as if `SEQV` changed.
- **Ownership.** "Under walk a float numeral bound to `RR64` converts there, so it is `SEQV` a computed `RR64` of the same bits (F-341), and two string literals of one text are one object on both paths (F-343)" restates two entries. Pointers with a few words are enough.

### F-331: reorganize

- **Rule.** The opening holds two claims: "... and the low-bits names on every type where they apply, and `ZZ` converts out only by its getters."
- **Map and rules.** The incoming claims restate F-331's own claim that `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits. F-124's claim 2 adds only the compiled path (the prelude's `narrow` of `ZZ64` and `NN64`), with `IntSemanticsRungB.fss` and its report section copied. F-261's claim 1 adds only an example. If F-124's "`asZZ32` throws out of range" is kept, it comes here as the compiled condition of claim 1.

### F-388: reorganize (takes F-359)

- **Settled (map section 8, R-1081 CONTESTED unsaid).** By the rules, a `CONTESTED` row's behaviour stays as a limit with its row, and a pointer carries its subject, not its status. So "contested" is not needed. The few words say what R-1081 holds: whether the refusal is right, since the specification's `typecase` section names no such static error.
- **Rule.** The pointer "(R-1081)" carries no words.
- **Map and rules.** F-359's merge: see F-359.

### F-403: reorganize

- **Settled.** The run on the compiled path under the one library is gated by the gate's suite list (`compile-ladder/gate/suite-compiled.tsv`, `tests/BooleanEquivalenceWalk.fss` under `one`, the gate's step 7), not by `one_library_tests/OneLibraryBooleanEquivalence.test`, which only compiles ("compile"). The top-level form is the rung's decision 1, fork E1 (`rung-boolean-equivalence/REPORT.md`, "Decisions").
- **Evidence fails.** "walk and the compiled path under the one library run them", with the tests `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`: the named one-library test does not run them.
- **Rule.** Status words: "that form is a default of the batch's plan, which the curator has not decided". A worker's choice is marked with its pointer (the rung's decision 1), with no words that it waits for the curator.
- **Rule.** The opening holds three claims.
- **Map and rules.** Claims 7 to 9 are kept for F-26's chunk, with 12 and 13 copied. Claim 10 is cut, since F-416 holds it. Both agree with the rules.

### F-411: reword

- **Settled (map section 8, claim 5).** The specification's method entry for `⊽` (`Specification/basic-lib/booleans.tex`, "returns false if both arguments are false; otherwise it returns true") describes `OR`, against the trait's property `(a NOR b) = NOT (a OR b)`. The library and its test follow the property. No open row holds it: R-1121, now fixed, held it in its notes. `PLAN.md:796` holds the curator's question (E.skeptic.3: correct the text in the revision form?). By the rule on defects that name no row, it needs a new row on the specification's own text, with the class `design limit (specification)` as in R-394's precedent, and F-411 cites that row.
- **Settled.** The compiled run under the one library is gated by the suite list (`suite-compiled.tsv`, `tests/BooleanOplusNandNorMajorityWalk.fss` under `one`). `OneLibraryBooleanOplusNandNorMajority.test` only compiles. The form is the rung's decision 1, fork B1 (`rung-boolean-operators-one-library/REPORT.md`, "Decisions").
- **Rule.** Status words: "a default that the curator has not decided".
- **Evidence fails.** "walk and the compiled path under the one library run them": the named one-library test only compiles.
- **Map and rules.** The map has it "stays as it is". The status words and the new row bar that.

### F-361: reorganize (merged into F-379)

- **Settled (the checks of 2026-11-24, a thing that is gone).** `XXXGenericBesidePlainReturnParam` is now `tests/GenericBesidePlainReturnParam.fss`, promoted with R-550's fix. The sentence that names it is history, which the map cuts.
- **Present meaning fails.** "With the five number traits merged with their objects in a scratch tree, the checker count and the distance stay 0, ..." is a probe's result on `832f7d0d91`, which landed nothing.
- **Map and rules.** Claim 6 restates F-379 and F-382, so nothing of it is new to F-379. Claim 8, the probe's pointer, moves to F-379. `PLAN.md:12` and review-queue item 515 cite F-361 as the probe's record, so `repoint.md` sends them to F-379.

### F-379: reorganize

- **Rule.** Line numbers: "the objects are `Library/FortressLibrary.fss:386`, `:846`, `:951`, `:1063`, `:1170`" (now `:386`, `:854`, `:959`, `:1071`, `:1178`), and "(`interpreter/evaluator/BuildEnvironments.java:459-470`)". The route stays: `BuildEnvironments`, its table `NATIVE_NUMBER_OBJECTS`, and the glue package `interpreter/glue/prim`.
- **Rule.** Closed rows named after repaired properties: "'Int is undefined.' (R-959, fixed; F-382)". "(R-550, fixed)" is in the part kept for F-252's chunk.
- **Present meaning.** "P-178's one-library half holds" is a status-like phrase. Claim 10 of the map ("It builds P-178's one-library half") is the form.
- **Map and rules.** Claims 7 and 8 are kept for F-252's chunk, with claim 12 copied. F-361 merges in (claim 8).

### F-168: reword

- **Rule.** Line numbers: "`Specification/basic-lib/numbers.tex:245-250` (ℚ's traits); `Specification/advanced-lib/numbers-advanced.tex:14` (the callout)". The first moved a little: the four traits' sentence starts at `:251`. Section names take their place.
- **Rule.** The opening holds two claims (the chapters describe the flat library; the advanced chapter stays under a callout).
- **Map and rules.** The map has it "stays as it is". The line numbers bar that.

### F-172: reword

- **Rule.** Line numbers: "`Specification/basic-lib/basic-integers.tex:39-98` (the conversions and the shifts) and `:562-574` (the power); `Specification/basic/operators/opr-overview.tex:262-268` (`GCD` and `LCM`)". Section names take their place.
- **Scope.** The opening names "the integer chapter", but the `GCD` and `LCM` rule is from the operators overview. The body says so in its detail. The writer may word the opening for both.
- **Map and rules.** The map has it "stays as it is". The line numbers bar that.

### F-359: reorganize (merged into F-388)

- **Settled (map section 8, claims 1 and 2).** The commits hold what the entry says. `b2880c05c` (2009-03-03, chf) adds `object ZZ32 extends Number`, and `ZZ64`, `RR32` and `RR64`, to `CompilerBuiltin.fss`. `76c267f98` (2009-03-30, jmaessen) adds `trait ZZ32 extends ZZ64` and `object IntLiteral extends ZZ32`. `6896886fb` (2009-08-31, dr2chase) changes `CompilerBuiltin.fss` and `.fsi` ("ZZ32 is NOT a subtype of ZZ64"). `Papers/Implementation/TypeMapping.tex` has "For the time being, some primitive types are treated as special cases" (now at `:92`), and `compiler/optimization/Unbox.java` exists. The `git log -S` command was not run again, as the brief says.
- **Present meaning and ownership fail.** It is a history entry: dates, commits and a command.
- **Map and rules.** Claims 4 (the paper) and 5 (the unboxing plan) are on F-271's and F-11's subjects, but they are claim 6's evidence, so they travel with it. F-388's opening, the prelude's number types as value objects, leads a reader who looks for their earlier form. For the writer's test: claims 1, 2 and 6 were evidence of the team's intent for P-178, which is decided and built on both paths (F-379, F-388), and review-queue items 513 and 514 are settled or stale. So they change no decision now. `PLAN.md:12` cites F-359 among the probe records, so the claim is not removed outright: it moves, at most as one sentence of evidence in F-388 with the review's pointer (`reviews/carriers-ways-2026-11-13.md`), and `PLAN.md:12` is repointed. The dates, commits and command go to the history.

## The map's departures, together

- F-124, claim 8 (`Integer3.fss`): goes with claim 5 to F-132, not "stays".
- F-128, claim 8: the keyword half cites R-652. The varargs half is a limit unless a program reaches it, and it gets a `CONTESTED` row only if the writer files one.
- F-261, claim 3: a limit, not a new row.
- F-90's claim 8 into F-131: not a sentence of F-131 (P-54 holds it). It is removed, or it gets a new entry.
- F-324, claims 4 and 5 into F-280: not followed. They stay in F-324, or get a new entry.
- F-313, F-126, F-130, F-305, F-411, F-168 and F-172 are "stays as it is" in the map. Each needs a rewrite, for the reasons above.

## Notes for the writer

- `tools/orientation/regression/key.md:661`, "The compiled run of `≡` on two booleans is in no gated test", is stale since the suite list runs `BooleanEquivalenceWalk.fss` under `one`. It is a tool file, not a skill, so it is listed here and not in `concepts.md`.
- The rows that the chunk's rewrites touch: R-908 (the string half, F-326), the new row for `NOR` (F-411), and perhaps R-886's notes, whose `UnsignedLong` sentence predates the number-object merge (F-313).

## Open questions for the writer's test (not investigate)

- Does any program reach walk's `Coercions.coerceTuple` at a varargs element (F-128, claim 8)? If one does, the case is a row, `CONTESTED` until it is measured. If none does, it is a limit.
- Does F-261's claim 2 (the overflow of `2^unsigned(-1)`) change any decision now that the power takes any integer exponent type?
- Does F-263's claim 6 add anything to F-53's distance of 0?
- Do F-359's claims 1, 2 and 6 change any decision now that P-178 is built? The live citation in `PLAN.md:12` decides only where the pointer goes.
