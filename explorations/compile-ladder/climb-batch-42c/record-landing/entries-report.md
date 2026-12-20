<!-- The entries writer's report for climb batch 42c's record-landing: each change of owed.md whose writer is `entries`, with its old and new words, its meaning, the sentences that it adds with the question that keeps each, and the five sections that the later stages read. -->

# The entries writer's report, climb batch 42c

The files are in this folder: `record.apply` (53 entry lines, 3 merges, 1 removal, 2 new entries), `rows.rewrite` (2 rows), `cut-only.txt` (4 POSITIONS entries), `clean.txt` (the 55 new entry lines). The fix round's changes are in the last section, "The fix round"; the sections of the changes below give the text as it now stands where the fix round changed it.

How to read the old and new words below. For each change I give the sentences that changed, old and then new. The whole old line of each entry goes to its history when `checks.sh` applies `record.apply`. The whole new line is in `record.apply` and `clean.txt`. An entry that is not named here is not changed.

A provenance line names the landing commit `8d7128af6` and a report section that holds the ground. I could not run `skills-lint.py` or `record.py`: this session may not run a script without approval. `checks.sh` runs both.

## The changes

### C1, F-24

- Old: "So `DIV`, `REM` and `MOD` by zero on the nine integer types raise `DivisionByZero` under walk (F-312)." and "for each of the five types".
- New: "So under walk `DIV`, `REM` and `MOD` by zero raise `DivisionByZero` on `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`, observed in the tests below, and on `ZZ8`, `ZZ16`, `NN8` and `NN16`, read in the code only (F-312)." and "for each of `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`".
- Meaning: changed. The claim on the 8- and 16-bit types is now read in the code, not observed. Ground: F-312's own body, "read in the code, which no run shows at a zero divisor".

### C5, F-131

- Old: "and R-1565 the four new types' edges into `RR32` and `RR64`, which wait with it." and "every type but `RR32`, the four new types and the numeral types".
- New: "and R-1565 the 8- and 16-bit types' missing edges into `RR32` and `RR64`; the repair of each is the curator's to decide." and "every type but `RR32`, the 8- and 16-bit types and the numeral types".
- Meaning: unchanged. A status word became the words that say whose decision it is. "new" was a state word.
- The added clause "the repair of each is the curator's to decide" is kept by question 2: a worker asks the curator, not builds. R-575 is in it because R-1565's notes say it waits with R-575 on the same two items.

### C8, F-264

- Old: "Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`)."
- New: "Under walk the first ten operators' casts hold at the eight number types at which `array1` and `array2` build a vector (F-229), observed in `tests/VectorMatrixCastsWalk.fss`."
- Meaning: unchanged. The scope is named.

### C10, F-312

- Old opening: "`DIV`, `REM` and `MOD` on the nine integer types throw `DivisionByZero` at a zero divisor." Old body: "... and `intMod`, read in the code, which no run shows at a zero divisor."
- New opening: "`DIV`, `REM` and `MOD` on the integer types throw `DivisionByZero` at a zero divisor: observed on the 32-bit, 64-bit and unbounded types, and read in the code on `ZZ8`, `ZZ16`, `NN8` and `NN16`." The body's clause on evidence goes, since the opening now holds it.
- Meaning: unchanged. The opening says no more than the body showed.

### C11, F-314

- Old opening: "... `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, ... name new helpers ...".
- New opening: "... `GCD` and `LCM` on the 32-bit, 64-bit and unbounded integer types, `partitionL` on the four 32- and 64-bit types, ... name helpers ...".
- Meaning: unchanged. "the four fixed widths" was ambiguous among eight fixed widths, so I named them too (see "Not in owed.md"). "new" was a state word.

### C12, F-316

- Old opening: "... and `CHOOSE` answers 0 outside its range, on the nine integer types." Old body: "it holds by `SmallIntegers.gcd`, `lcm` and `choose`, read in the code, which no run shows outside the range."
- New opening: "... and `CHOOSE` answers 0 outside its range on the integer types: observed on the 32-bit, 64-bit and unbounded types, and read in the code on `ZZ8`, `ZZ16`, `NN8` and `NN16`." New body: "it holds by `SmallIntegers.gcd`, `lcm` and `choose`, which no run shows outside the range."
- Meaning: unchanged.

### C18, F-354

- Old: "(R-1576; observed at `47ec9dd496`'s code, ...)".
- New: "(R-1576, and R-1540 for the one library's `FortressBuiltin` compiled beside the other components' jars; observed at `47ec9dd496`'s code, ...)".
- Meaning: unchanged. The pointer names both rows of the cold-and-warm difference.
- The pass on the whole entry: I asked the questions of each sentence that the range added (K4's "Cold" sentence). The rest of the entry did not change in the range, so I did not rewrite it.

### C28 and part of C52, F-483

- Old: "so it does not yet refuse such a pair at a tuple instance (R-1544)."
- New: "so it does not refuse such a pair at a tuple instance or at the instance `()` (R-1544)."
- Meaning: unchanged. "not yet" was a state word. "or at the instance `()`" comes from F-572 (C52), which said "at the instance `()` too".

### C33, F-510

- Old: "(F-229, their choice of a vector or a matrix at the eight number types)".
- New: "(F-229, their choice of a vector or a matrix at eight of the number types)".
- Meaning: unchanged.

### C39, F-549 split, new entry F-?1

- F-549 old: the sentence "An alias declared in a `where` clause of a trait, object, function or method is bound by the disambiguator ... a function's where-clause type variable is not bound at all (R-1238)." and the limit "a where alias hides a type of its name ... (R-1592)".
- F-549 new: "An alias declared in a `where` clause is bound and expanded earlier, by the disambiguator (F-?1, a `where` clause's alias)." Its Detail drops "the where clause's alias and".
- F-?1 new, in "Landed semantics": "An alias declared in the `where` clause of a trait, object, function or method is bound by the disambiguator and expanded in its whole declaration, but for a trait's or object's static parameters, extends clause and excludes clause." Its body holds the moved sentences, R-1238 and R-1592, the test `tests/TypeAliasExpansion` and the report section.
- Meaning: unchanged.
- Added sentences. F-549's pointer: question 3, since F-549's opening says that aliases expand in the desugaring, and a reader would misread a `where` alias without it. F-?1's "A top-level alias's expansion: F-549.": question 3, for the same reason. F-?1's "Test: `tests/TypeAliasExpansion`, on both paths.": question 4, its evidence (rung A2's report, "What changed and why", step 1, adds the `where` cases to that test).

### C49, F-569

- Old: "...; on `ZZ` each is the plain operation."
- New: "...; on `ZZ8`, `ZZ16`, `NN8` and `NN16` they saturate too, each bound to a helper of its own type's class (F-571); on `ZZ` each is the plain operation."
- Meaning: changed. The entry now covers the 8- and 16-bit types. Ground: F-571, whose families hold `SaturatingOperatorsWalk`.
- The added clause is kept by question 2: a worker who uses the saturating forms on the four needs it.

### C51, F-571 split into F-366

- F-571 old: "(R-1565, waiting on review-queue items 21 and 281)", "(review-queue item 677)", and the two sentences "Compiled against the one library a numeral left of an integer operator ... (R-1566, a defect of the base that the four types reach). Walk's dispatch cache keys a numeral by its fit to the four as well (...)".
- F-571 new: "(R-1565, its repair the curator's to decide)", "..., their addition the curator's to decide (P-202, each conversion at every width)", and "A numeral left of an integer operator on them, compiled: F-366."
- The two sentences move to F-366 (C70 below).
- Meaning: unchanged. "a defect of the base that the four types reach" is history.
- Added: the pointer to F-366, question 3. A reader of F-571 would otherwise think the four behave as the other types at such a numeral.

### C52, F-572 split into F-483

- F-572 old opening: "... a varargs declaration at its expansions beside any declaration, its expansions offered as the Meet Rule's thirds, and a dotted method's parameter of type `()` as no parameter."
- F-572 new opening: "... a varargs declaration at its expansions beside any declaration, and its expansions offered as the Meet Rule's thirds."
- Body. Out: the sentence on `tupleParamSpread` and `atOneParameter`, the example `m(x: T)` beside `m()`, `withDeclaredReceiver`, the limits R-1544 and R-1567, "Neither stage moved: the count and the distance are 0 at the rung's head.", "or `()`'s", and the two Nullary tests. F-483 holds each of these.
- Body. In: "A dotted method's parameter of type `()` is read as no parameter, and a method of no parameters is grouped beside a lone type-parameter method (F-483, a dotted method's signature)."
- Meaning: unchanged.
- The added pointer is kept by question 1: F-483 holds the claim.

### C53, F-573 split into F-376 and F-27

- Old: "a worker's choice by fork X29's default, which the curator has not decided." and "Past the checker, the compiled dispatch runs the plain declaration where the `opr`-generic one is more specific (R-1568), a prefix method named by an `opr` parameter dies at its call (R-1572), and a method's own `opr` parameter named as its type's crashes the checker (R-1570); walk's load check misses the return types at an `opr`-generic arm (R-1573). The count and the distance stay 0."
- New: "a worker's choice, which the curator has not decided." and "A method's own `opr` parameter named as its type's crashes the checker (R-1570). Past the checker, the compiled dispatch over an `opr`-generic arm is F-376's (a compiled dispatcher's arms), and walk's load check of such an arm F-27's (walk's overload pairs)."
- R-1568 moves to F-376 (C71). R-1573 moves to F-27 (C69). R-1572 is left to its row.
- Meaning: unchanged. "fork X29" is a handle of the batch's amendment, so it goes to the history (see "Terms").
- Added: the two pointers, question 3. A reader who works on an `opr` arm past the checker would otherwise not know where its limits are.

### C54, F-574

- Old: "`mangleAwayFromOverload`, `otherOverloadKeys`, `getOtherKeys` and their copy loop are gone." and "Beside it, the lifted coercion's prefix is tested by one predicate (F-556), and the springboard's name and descriptor are one constant pair (F-558)."
- New: both sentences removed.
- Meaning: unchanged. The first is history. The second restates F-556 and F-558 (question 1).
- The search before the removal: `git grep` of `mangleAwayFromOverload` and `otherOverloadKeys` in the skills, PLAN, the queue and the ledger finds nothing. F-556 and F-558 hold the second.

### C56, F-576 merged into F-435, with claims to F-27 and F-564

- `merge F-576 into F-435`. Each pointer to F-576 becomes a pointer to F-435. Only F-435 pointed to F-576, and F-435's new line drops that pointer.
- F-435 old opening: "Walk's load check reads an object's dotted methods with their receivers, and two of them, ...". New opening: "Walk's load check reads the dotted methods of an object, of a trait without static parameters and, over every instance, of a generic object with their receivers, and two of them, ...".
- F-435 body. In: the trait's check (`checkTraitDottedMethods`) with C83's limit, the generic object's stand-in (`checkGenericDottedMethods`, `checkGenericObjectDottedMethods`, `refuseOverInstances`, `acrossLengths`, the methods made alone, `instancesMayCoincide`) and judge-gate.3's limit (C83).
- F-435 body. The old limit "a generic object's own dotted methods without static parameters of their own are read at load over every instance, on its stand-in, and the rest of a generic object at the first instance that a run makes" becomes "the rest of a generic object is read at the first instance that a run makes", since the body now holds the first half.
- F-435 body. The old limit "(R-1577)" becomes "on its stand-in (R-1577), since read at each object and instance made they refuse the library's `Map` (R-1578; the narrower reading, a worker's choice, which the curator has not decided)". "A trait without static parameters compares its own dotted methods with its inherited ones at its load (F-576)." goes.
- F-435 tests and Detail: F-576's four `DottedMethodMeetGenericObject…` tests, `Trait.Method.e.fss` under `ant testSpecData`, and the W3 report, JUDGE, SKEPTIC and `REPAIR-gate.md` sections.
- To F-27: the cover by an own generic bounded by both, and the two top-level functions of different lengths (C69).
- To F-564: `Overload.MethodOverload.receiver` and `dotted`, `atCall` and the coerced comparison element by element (W3.reserved.1).
- Meaning: unchanged for F-576's claims. F-435 gains C83's limit (below).
- Added sentence: "The stand-in's check does not type a method from the declarations that it implements, so there a left-out parameter type is read at `Any`: read in the code only, and no run shows it." This is question 2: a worker who fixes judge-gate.3 needs it.

### C57, F-577

- Old: "What a later worker would get wrong without it: a fix of a dotted choice made in `moreSpecificDeclared`, which is not where R-1535's cause was."
- New: "So where a call takes a wrong dotted declaration because neither candidate lies above the other, the fault is in the tie's handling (F-408, the dotted tie), not in this comparison."
- Meaning: unchanged. The audit's "1. The cause" puts the cause in `tieType`, the tie path, not in the comparison. A closed row's cause is history, so the sentence now says where such a fault lies.
- It is kept by question 2: it tells a worker which code to change.

### C58 and C68, F-578 merged into F-408

- `merge F-578 into F-408`. No entry pointed to F-578.
- F-408 old: "else P-60's tie, several most specific declarations under a closed trait, ...".
- F-408 new: "else, among functions and functional methods, P-60's tie, several most specific declarations under a closed trait, ...".
- F-408 added after "else 'Ambiguous call'.":
  - The dotted rule: dotted candidates take none of the three ties. An `override` decides, else the call is refused with the three messages (`tieType`, `decideByOverride`).
  - Why it is exact, and what a change to coverage must do.
  - The numeral's limit (`numeralTie`, `x.s(5)`).
  - "The rule names no library code."
  - The count of call sites that the change moved (8 of 10,513) was added in round 1 and cut in the fix round (see there).
- F-408 limits added: R-1582 and R-1583. Test added: `XXXTwoBoundsMemberAmbiguousChecker.test`. Evidence and Detail of the dotted tie added.
- Meaning: changed for dotted candidates. The old text said that P-60's tie kept the first candidate by place for every call. Ground: F-578, and `5e5b0a2616` (Q2), R-1535 closed.
- Questions that keep each added sentence:
  - The dotted rule: question 2, which call is refused.
  - "This is exact...": question 2, what a change to coverage must also change.
  - The numeral limit: question 3.
  - "The rule names no library code": the pass's check of P-190 (step 3).
  - R-1582 and R-1583: question 2.

### C59, F-579 merged into F-547

- `merge F-579 into F-547`. No entry pointed to F-579.
- F-547 added after "and at a type's use it is left to the instance.":
  - The written call's mechanism (`staticInstantiation`, `staticInstantiationForApp`, `unmetCondition`, `clearStaticParams`, `keepConditions`) with `g[\1\]()`.
  - "A written constructor call leaves its object's condition to the use of its type."
  - "The default for an open condition holds at a written call too, ..." with the three programs that walk runs.
- F-547 also changed: "The choice a later worker would get wrong: ..." becomes "The choices ...: ...; and keeping the `where` clause in every `clearStaticParams`, ...". Its Detail adds sections 1 and 13 and the SKEPTIC's section 3.
- Meaning: unchanged. F-579's claims, one home.
- Questions:
  - The mechanism: question 2 (where to change a written call's decision).
  - The constructor sentence: question 3, beside "a constructor's written call as its type's use".
  - The default at a written call: question 2 (which programs are refused).
  - The choice: question 2.

### C60, F-580 split, new entry F-?2

- F-580 old opening: "... where no one body declares them all, and gives a name that a type's dotted methods declare, in its body, those methods alone." New opening: "... where no one body declares them all."
- F-580 body. Out:
  - "by fork X29's default".
  - ", so walk loads a one-body pair that it refused on the base" (history).
  - The `extendWithMethods` sentence, "walk already called the dotted method alone" and "Not for operator names or qualified references".
  - The tests `DottedMethodShadowsRefused` and `DottedMethodScopeInheritance`.
- F-580 body. In: "In the type's body, its dotted methods shadow every other declaration of their name (F-?2)."
- F-?2 new, in "The checker and the one library": "In the body of a trait, an object or an object expression, the type's dotted methods shadow every other declaration of their name, on both paths." Its body holds the moved sentence, the limit and the two tests.
- Meaning: unchanged. "Not for operator names or qualified references" goes with the shadowing. Rung G2's report, section 1, says that the refusal reads identifiers and operators, so the limit is the shadowing's.
- Added:
  - F-580's pointer: question 3.
  - F-?2's "A functional and a dotted method of one name in one type: F-580.": question 3.
  - F-?2's "walk calls the dotted method alone": the old "walk already called the dotted method alone" without its state word.

### C61, F-581 split into F-505, F-357, F-130 and F-97, then removed

- F-357 (with C73): the claim on the weights read to the bit on both paths, the test `FlatWeightsImmutableArray.fss` and its assertions.
- F-130: the JDK's SplitMix64 and `L64X128MixRandom` over `NN64`'s wrapping operators, the test `SplitMixLxmJdkOutputs.fss`, and its two limits (no reseed of an all-zero state; JDK 21's values).
- F-505: the tabulate's draws at the default grain, `DrandomTabulateSplits` and `XXXDrandomTabulatePathsAgree`, "no other grain is pinned". Also "(R-1469)" becomes "each path on its own tree, the curator's to decide (R-1469)".
- F-97: "A program of `tests/` that imports a library component outside the fourteen of `OneLibraryComponents.test` dies under step 7 (R-1594)." (the fix round's form; round 1 restated R-1594's message and workaround). The list's counts, "439 of its 442" at `09528d13be`, became "462 of its 465" at `8d7128af67`, with the Detail of climb batch 42c's review.
- Then `remove F-581`. `facts-extract.sh 'F-581+'` and `git grep` find no line that points to it.
- Meaning: unchanged. "review-queue item 660's default" became R-1469's words. "fails under walk while ... keeps each path on its own tree" became "fails under walk and passes compiled". The decision words are now at R-1469's pointer.
- Questions:
  - F-357's sentence: question 4, its evidence.
  - F-130's sentences: question 2, for a worker who writes a generator.
  - F-505's sentence: question 2, which draws a test may pin.
  - F-97's sentence: question 2, which program step 7 can run; R-1594 holds the message and the workaround (question 1). The rule of work on how to write such a program is cut from the entry and listed for the skill writer.
- Rung P's fate is the curator's (C141). If he reverts rung P, these moved sentences are cut from F-357, F-130, F-505 and F-97.

### C63, P-202 (cut only)

- Old: "now that the family extends down to the 8- and 16-bit types; in his words, the narrowing and widening forms ran "through the whole numeric family" before the number types were made flat (P-43)."
- New: "now that the family extends down to the 8- and 16-bit types; the narrowing and widening forms ran through the whole numeric family before the number types were made flat (P-43)."
- Cut only.
- The decision before and after: "each conversion exists at every width of the integer family with the same meaning, or at none, and every integer type converts through the binary words". Its reach before and after: "each conversion between the integer types, from the 8- and 16-bit types to `ZZ`". Its requirement before and after: "a design of a conversion ... gives the conversion the same meaning at every width, and leads toward the conversions through the binary words". All unchanged.

### C64, P-203 (cut only)

- Old: "... renamed so that it does. Why: in his words, no "ton of individual files", and "single case for each case. If we already have these tests, that's the home where the new additions should go.""
- New: "... renamed so that it does."
- Cut only. Owed asked to condense the reason. The quotes restate "What it requires" word for word in meaning, and they give no reason beyond it. So the condensed form is empty, and I cut the sentence (question 1). The words stay in the history.
- The decision before and after: "Tests of one kind live as a family of cases in one file". Its reach before and after: "each test that the work adds to the suites". Its requirement before and after: "the worker finds where tests of the same kind live and adds its cases to that file; ...". All unchanged.

### C66, P-205 (cut only)

- Old: "... such as making a program run faster. Why: in his words, the design "cannot be something that the worker invents on its own as it tackles some vague idea of make this run faster"."
- New: "... such as making a program run faster."
- Cut only. The same reason as C64: the quote is the requirement "no brief leaves a worker to invent the design as it pursues an aim such as making a program run faster".
- The decision, its reach ("the planning of each batch and ... each rung's brief") and its requirement: unchanged.

### C67, P-206 (cut only)

- Old: "Why: proper design "can produce robust microbenchmark measurements on a contested machine", as his benchmarking of Swift showed, and the folklore is "not how I do software/systems engineering", in his words."
- New: "Why: proper design can produce robust microbenchmark measurements on a contested machine, as the curator's benchmarking of Swift showed."
- Not cut only since the fix round: "his" had no antecedent in the entry, so it became "the curator's". The folklore clause restates the entry's second sentence ("are folklore, and wrong").
- The decision, its reach ("every timing of speed that the work makes or designs", P-30's check among them) and its requirement ("no method asks for an idle machine, or runs long so that the noise averages out"): unchanged.

### C69, F-27

- Old opening: "Walk's load check reads again two kinds of overload pair that its parameter-by-parameter check refuses, and accepts those that pass: a generic declaration beside a plain one, read on their declared domains, and two plain top-level functions, not methods, whose overlap other declarations cover through `comprises` clauses."
- New opening: "Walk's load check reads three kinds of overload pair beyond its parameter-by-parameter check: a generic declaration beside a plain one, read on their declared domains; two plain top-level functions, not methods, whose overlap other declarations cover; and two plain top-level functions of one and of more parameters, read as a call reads them."
- Old: "Each combination of parts must lie inside the domain of one declaration without static parameters that lies below both. So several such declarations may together cover the overlap."
- New: "Each combination of parts must lie inside the domain of one declaration that lies below both: a declaration without static parameters, or an own generic without a `where` clause, whose domain the check reads exactly as the intersection of its bounds (`OverloadedFunction.boundedDomain`). So several such declarations may together cover the overlap, and `v(x: Aa)` and `v(x: Bb)` beside `v[\T extends {Aa, Bb}\](x: T)` load."
- Added after "A search that does not settle refuses.": the Subtype Rule across two lengths (`validOnDeclaredDomains`, `acrossLengths`), with `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32` refused.
- Limits added: R-1580 (a generic with a `where` clause is no cover) and R-1573 (from F-573). Tests added: `GenericBesidePlainTwoBounds.fss`, `ReturnRuleAnyBesideTwoParamsRefused.fss`. Detail: W3's report.
- Meaning: changed. Ground: F-576 and `ee67d58eee` (W3), R-1549 and R-1551 closed.
- Questions: the cover sentence, question 2. The two lengths, question 2 (which pair is refused). R-1580 and R-1573, question 2.

### C70, F-366

- Old: "the report says which choices walk keeps in its dispatch cache. Four departures:" and "... (R-1558). It builds P-46's rule".
- New: "the report says which choices walk keeps in its dispatch cache, whose key reads a numeral's fit to `ZZ8`, `ZZ16`, `NN8` and `NN16` too (`interpreter/evaluator/values/Numerals.java`, `smallRangeKey`; `tests/NumeralDispatchCacheWalk`). Five departures:" and "... (R-1558); and, compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which may not hold it, as `300 + c` for `c: NN8` (R-1566, observed). It builds P-46's rule". (The fix round cut the row's second example and its four values, which R-1566 holds.)
- Meaning: changed. The opening's "on both paths" now has a compiled departure. Ground: R-1566's claim and notes.
- Questions: the departure, question 3 (a reader would trust the opening on the compiled path). The cache key, question 2 (a change of the cache must keep the small ranges).

### C71, F-376

- Old: "no compiled run reaches such an arm (the checker refuses a `bool` arm's inference, R-307; the compile of an `opr` arm crashes, R-1366; walk runs the generic `bool` arm, `tests/GenericArmBoolWalk.fss`, and the plain declaration beside an `opr` one, R-1367)."
- New: "no compiled run reaches a `bool` arm, since the checker refuses its inference (R-307), and walk runs the generic `bool` arm (`tests/GenericArmBoolWalk.fss`); an `opr` arm compiles, but its dispatcher runs the plain declaration where the `opr`-generic one is more specific (R-1568), as walk does (R-1367), so no run shows the cast of an arm whose return type names its own `opr` parameter."
- Meaning: changed. Ground: R-1366 closed by `27f87c7aa0`, and R-1568.
- Question: 2. A worker who fixes R-1568 can now reach the limit that was read in the code only (C178).

### C72, F-553

- Old: "a tie is refused ('Ambiguous getter read T.v', 'setter assignment T.v')," and the limit "R-1535 (a dotted call or a setter assignment through two bounds whose declarations differ in parameter type at unrelated receivers, accepted);".
- New: "a tie is refused unless an `override` decides it ('Ambiguous getter read T.v', 'setter assignment T.v'; F-408, the dotted tie)," and the limit is cut.
- Meaning: changed. The case is now refused. Ground: `5e5b0a2616`, R-1535 closed.

### C73, F-357

- Old: "...; no Fortress was run for it."
- New: "'4192 numbers, ...'. Walk and the compiled path on the one library read the weights to the bit that the Java port reads: `tests/FlatWeightsImmutableArray.fss` reads ... and asserts the count, spot values, the misrounding at indices 6 and 717, and two checksums ...; it passes under walk and step 7's driver."
- Meaning: changed. Ground: `71e9de47d8` and the test.

### C74, F-379

- Old: "With `NN32` and `RR32`, value objects already, seven of the eight number types are objects, `QQ` the trait; the compiler's prelude declares the same seven as value objects (F-388)."
- New: "With `NN32`, `RR32`, `ZZ8`, `ZZ16`, `NN8` and `NN16`, also value objects (F-571), eleven of the twelve number types are objects, `QQ` the trait; the compiler's prelude declares its seven number types as value objects (F-388)."
- Meaning: changed in the count, from the tree. "already" was a state word.
- "the same seven" no longer names a set that the reader has, so the sentence says the prelude's own seven, as F-388's opening does.

### C75, F-388

- Old: "the code generator writes the one library's seven over the same payload classes, named by its second set (F-396)."
- New: "the code generator writes the one library's same seven over the same payload classes, and its `ZZ8`, `ZZ16`, `NN8` and `NN16` over payload classes of their own, `FZZ8`, `FZZ16`, `FNN8` and `FNN16` (`NamingCzar.payloadObjects`), named by its second set (F-396)."
- Meaning: changed, from the tree (`NamingCzar.java:654-666` and F-396).

### C76, F-324

- Old: "The eight types declare `getter asRR64(): RR64` in their apis, ... 28 declarations give a pair of `=` for each of the 14 coercions between number types, ..." and "The vector norm is declared at each of the eight types."
- New: "Each number type declares `getter asRR64(): RR64` in its api, ... 28 declarations give a pair of `=` for each of the 14 coercions among the number types other than `ZZ8`, `ZZ16`, `NN8` and `NN16`, and for each of the 23 coercions from `ZZ8`, `ZZ16`, `NN8` and `NN16` a pair of `=` is declared, one at each of the two types (F-571), ..." (the fix round's form; round 1 said the four declare both halves). and "The vector norm is declared at each number type but `ZZ8`, `ZZ16`, `NN8` and `NN16`."
- Detail adds rung I's report.
- Meaning: changed in the counts, from rung I's report, section 1. I give no total of declarations: the report gives the 23 coercions and "`=` with each type it coerces into and, on that type, with it", not a count of declarations.

### C77, F-151

- Old: "The vector norm is declared at each of the eight number types, ..." and "The eight number types meet the bound."
- New: "The vector norm is declared at each number type but `ZZ8`, `ZZ16`, `NN8` and `NN16`, ..." and "Each number type meets the bound, those four read in the api only: each extends `Integral` at itself, which extends `MultiplicativeRing` (F-571)."
- Meaning: changed. The bound's claim now covers twelve types, the four by reading. Ground: `FortressBuiltin.fsi:197` (`value object ZZ8 extends { AnyIntegral, Integral[\ZZ8\] }`) and `FortressLibrary.fsi:481` (`Integral[\I\] extends { ..., MultiplicativeRing[\I\], AnyIntegral }`), read at `369be63bc`.
- Question 3. Without it, a reader of "the eight number types meet the bound" would think the four do not, and would read F-229's plain array at them as a bound's refusal.

### C78, F-229

- Old opening: "..., at the eight number types only." Old: "At any other element type the factories give a plain array."
- New opening: "..., at eight number types only." New: "At any other element type, `ZZ8`, `ZZ16`, `NN8` and `NN16` among them (F-571), the factories give a plain array."
- Meaning: unchanged. The scope is said, and the branches stay named in the body.

### C79, F-168

- Old: "The eight number types are siblings under `Number` (F-131)."
- New: "They name eight number types, siblings under `Number`, and not the library's `ZZ8`, `ZZ16`, `NN8` and `NN16` (F-131, the flat tower): read in `Specification/basic-lib/numbers.tex` ("each of the eight number types") and `basic-integers.tex:19-20` ("The five integer types")."
- Detail adds rung I's report, section 11.
- Meaning: changed. The entry states the chapters' scope. Ground: the chapters read at `369be63bc`.
- Question 3: the opening "describe the flat library" would otherwise read as the whole library.

### C80, F-172

- Old opening: "The specification's integer chapter states the library's integer rules." Old: "`LSHIFT` and `RSHIFT` work on the five integer types."
- New opening: "The specification's integer chapter states the library's integer rules for the 32-bit, 64-bit and unbounded integer types." New: "`LSHIFT` and `RSHIFT` work on the five integer types that it names." Added before Detail: "The chapter does not name `ZZ8`, `ZZ16`, `NN8` or `NN16`, which the library declares (F-571): read in `Specification/basic-lib/basic-integers.tex:19-20`, "The five integer types are these"."
- Meaning: changed. The scope is said. Ground: `basic-integers.tex:19-20`.
- Question 3, as for C79.

### C81, F-551

- Old opening: "... a double-struck alias, `ℤ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, ...".
- New opening: "... a double-struck alias, `ℤ8`, `ℤ16`, `ℤ32`, `ℤ64`, `ℤ`, `ℕ8`, `ℕ16`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, ...". Detail adds rung I's report.
- Meaning: changed, in the other direction from the sort's.
- **The sort's ground is wrong.** `Library/FortressLibrary.fsi:867-870` declares `type ℤ8 = ZZ8`, `type ℤ16 = ZZ16`, `type ℕ8 = NN8` and `type ℕ16 = NN16`, and `.fss:1428` declares them too. `git log -L867,870` names rung I's `e143d45f00`. Rung I's report, section 1, says so ("The double-struck aliases `ℤ8`, `ℤ16`, `ℕ8` and `ℕ16` stand beside the others"), and `tests/DoubleStruckNumberAliases.fss` names `ℤ8`. So "each number type" holds for all twelve, and only the list of eight was short. I did not narrow the opening to eight, as the sort asked.

### C82, F-298

- Old: "F-308 gives the transfers for `NN32`, `NN64` and `Char`, and their limits;"
- New: "F-308 gives the transfers for `NN32`, `NN64`, `Char`, `ZZ8`, `ZZ16`, `NN8` and `NN16`, and their limits;"
- Meaning: unchanged. The pointer's words follow F-308.

### C83, F-435

- Added, in the trait's sentence: "its own methods first typed from the abstract declarations that they implement (`Constructor.typedFromImplemented`), as an object's are, so a method that leaves out a parameter type that it takes from one is not compared at `Any`."
- Added after the stand-in's sentences: "The stand-in's check does not type a method from the declarations that it implements, so there a left-out parameter type is read at `Any`: read in the code only, and no run shows it."
- Added test: `SpecData/examples/basic/Trait.Method.e.fss` under `ant testSpecData`. Detail: `REPAIR-gate.md`, "For FACTS".
- Meaning: changed, from the tree: `ff015972e5` and `REPAIR-gate.md`, "For FACTS".
- Both added sentences are kept by question 2.

### C84, P-44

- Old: "The library's `AnyIntegral`, whose `comprises` clause lists the five integer types `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`, stays closed."
- New: "The library's `AnyIntegral`, whose `comprises` clause lists the nine integer types `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `ZZ8`, `ZZ16`, `NN8` and `NN16`, stays closed."
- Not cut only.
- The decision before and after: "`AnyIntegral` stays closed by its `comprises` clause, and the compiled checker reads the clause as the team's 2012 texts do". Its reach before and after: "The library's `AnyIntegral`". Its requirement before and after: "The clause's text in the library, and walk, stay as they are." All unchanged.
- Ground: `Library/FortressLibrary.fsi:476` and the review's finding 4.

### C85, P-47

- Old: "The integer types are the five that `AnyIntegral` lists: `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`."
- New: "The integer types are the nine that `AnyIntegral` lists: `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `ZZ8`, `ZZ16`, `NN8` and `NN16`."
- Not cut only.
- The decision before and after: "Each integer type declares its own `MIN`, `MAX` and `MINMAX`, instead of relying on those that it inherits from the generic order traits". Its requirement before and after: the same words.
- Its reach before: "each integer type", which the sentence counted as five. Its reach after: "each integer type", which the sentence counts as nine. The tree meets it for the four: rung I's report, section 1, lists `MIN`, `MAX` and `MINMAX` on each. See "Questions for the curator".

### C86, P-76

- Old title: "... which each of the eight number types converts from: exactly into the five integer types and `QQ`, and with one rounding into `RR64` and `RR32`."
- New title: "... which each of the twelve number types converts from: exactly into the nine integer types and `QQ`, and with one rounding into `RR64` and `RR32`."
- Not cut only.
- The decision before and after: "An integer numeral has the Working Draft's type `NaturalNumeral`", converting exactly into each integer type and `QQ` and with one rounding into the floats. Its reach before: the eight number types. Its reach after: the twelve. Its requirement before and after: the same words.
- Ground: F-79, F-131, and the four's `coerce` from `NaturalNumeral` (`FortressBuiltin.fsi:198`). See "Questions for the curator".

### C87, P-173 (cut only)

- Old: "as the eight number types have and a program's own type may (P-174)".
- New: "as the number types have and a program's own type may (P-174)".
- Cut only.
- The rule of a place that fixes a type: unchanged.

### C103, row 1069

- Old claim: "`ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic` can fail in `ant testFast` on a loaded machine: its four tasks wait 60 s at a barrier on a pool of four threads, and the case ends in `AssertionError`; alone it passes in 0.08 s".
- New claim: "`ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic` can time out at its barrier: four tasks forked from the primordial task of a pool of exactly four threads must wait at a `CyclicBarrier(4)` at once, a schedule that the pool need not give; alone it passes in 0.08 s".
- Notes rewritten to fit the template's 700 characters (the old notes were about 830). They give:
  - the two sightings, each with its load;
  - the lines at `369be63bc` (`:205` for the barrier, `:219-220` for the forks and joins; the old `:204` and `:218-219` were an earlier commit's);
  - that the cause is inferred from the code and shown by no run;
  - the run alone;
  - that the class reaches no code generator.
- The status is unchanged.
- Meaning: changed. The claim names the schedule, not the load, as the review's finding 7 and section 6 give.

### C104, row 1576

- Old notes: "At 47ec9dd496, ...". New notes: "siblings: 1540. At 47ec9dd496, ...".
- Meaning: unchanged.

## The fix round

### The check's failures in my homes

- C13, F-326 (form, a plan): cut "The representation design names its test, a JUnit test of `equalityRule` with two NaNs of different bits (...)". Meaning: unchanged.
- C25, F-472 (form): "the names `Boolean` and `Char` still answer" became "answer". Meaning: unchanged.
- C27, F-482 (form): "still dies (R-1430)" became "dies (R-1430)". Meaning: unchanged.
- C30, F-492 (form): "the generated Scala `Walker` still rebuilds" became "rebuilds". Meaning: unchanged.
- C41, F-556 (form): "walk still spells ... outside the predicate, so a type's coercions are still checked as an overloading" became "walk spells ... outside the predicate, and a type's coercions are checked as an overloading", as the check corrects it. Meaning: unchanged.
- C44, F-561 (form, history): cut "and the loader's flag for flattening inside arrows and the closure field's second form are gone"; "now throw" became "throw". Meaning: unchanged.
- C48, F-567 (form, a plan): cut "So `run` is added to ... only once R-1559 and R-363 are settled." Meaning: unchanged.
- C51, F-571 (form): "each narrower new type" became the list of the 23 coercions from rung I's report, section 1: "`ZZ16` coerces from `ZZ8` and `NN8`, `NN16` from `NN8`, `ZZ32` and `ZZ64` from all four, `NN32` and `NN64` from `NN8` and `NN16`, and `ZZ` and `QQ` from all four". This also answers the cold reader's point on the order across signedness. Meaning: unchanged.
- C58, F-408 (form): cut the count sentence ("Measured once ... 8 of 10,513 dotted call sites ..."). It is how the fact came about; rung Q2's report, section 5, in F-408's Detail, holds it.
- C61, F-97 (direction): the two sentences became "A program of `tests/` that imports a library component outside the fourteen of `OneLibraryComponents.test` dies under step 7 (R-1594)." The rule of work is listed for the skill writer.
- C61, F-97 (coverage): "The list runs 439 of its 442 programs ... (`... suite-compiled.tsv` at `09528d13be`: 439 `one`, 3 `prelude`)" became "462 of its 465 ... at `8d7128af67`: 462 `one`, 3 `prelude`", and the Detail names `reviews/batch-42c-review.md`, "5. The team's tests, the count's table, the distance and step 7". Meaning: changed, from the tree.
- C70, F-366 (direction): the departure keeps one example, "as `300 + c` for `c: NN8` (R-1566, observed)". Meaning: unchanged.
- C76, F-324 (fidelity): "those four declare a pair for each of their 23 coercions" became "for each of the 23 coercions from `ZZ8`, `ZZ16`, `NN8` and `NN16` a pair of `=` is declared, one at each of the two types". Ground: rung I's report, section 1 ("`=` with each type it coerces into and, on that type, with it"). Meaning: changed, to its source.
- The other failures of `check.md` (C61's item 709, C135's item 698, the routing writer's PLAN.md:242) are the routing writer's.

### The cold reader's passages, entry by entry

Each passage is reworded or answered in the entry, or left with its reason. A **[concept]** that the skill lacks goes to "Terms".

- F-24. Reworded: "It throws" became "A native that raises such an exception throws"; the `LibraryNames` sentence now runs in order (the simple name, then the class name, then walk reading the simple name back). Answered: `MOD` by zero is observed, since the remainder tests assert `REM` and `MOD` (`tests/ZZ32RemainderByZeroWalk.fss:17`). Left: what walk does at a name with no object in its library. No source that I read states it.
- F-27. Reworded: "an own generic" became "a generic declaration ... of the same name"; "A search that does not settle refuses" now names the five ways the search refuses (`rung-walk-dispatch/REPORT.md`, line 124 of section 5.4). Left: the fourth reading of two generic declarations. F-252 owns it, and the body points to it. Left: the conflict with `interpreter.md`, which goes to the skill writer (C153). "Subtype Rule": Terms.
- F-357. Answered: the test reads "the flat program's 4,192 committed weights, the files of `explorations/apl/reference/dzaima/w/`" (F-581's words). Left: whether the parser should be fixed. No source decides it, and the entry says what a port must do. "the loader check", "the Java baseline": Terms.
- F-505. Reworded: `XXXDrandomTabulatePathsAgree` "asserts that the two paths' draws agree, is an expected failure: it fails under walk and passes compiled"; the two limit lists are "The generator's limits" and "The draws' limits". "group", "the grain knob": Terms (F-506 owns the knob).
- F-574. Answered in the opening: "The pawn, `Naming.NON_OVERLOADED_TAG` on a declaration's own method or class". Left: "the instance that a dispatch takes" and "a trait's second abstract method". The parenthesis lists the three keys, and rung K2's report, step 1, which the entry names, gives the four sites.
- F-298, F-354, F-510: a citation alone changed in each (pointer words), so they stay as they are.
- F-312. Reworded: the opening says "observed under walk"; "the glue classes gave" became "the glue classes' natives, which the helpers replaced, gave".
- F-314. Answered: "`CHOOSE` on `ZZ32`, `ZZ64` and `NN32` binds a helper outside these 18, as `ZZ32`'s `simpleIntArith.intOverflowingChoose` (`Library/FortressLibrary.fss:985-986`)", read at `369be63bc`; and "On the compiled path the same bindings call the same helpers (F-298), tested by `compiler_tests/NativeHelperFamilyDivisorsCompiled`". The round-1 cut of "new" had made the opening's list read as every `CHOOSE`; this sentence answers that. `partitionL`: Terms.
- F-316. Left: `CHOOSE` at a negative `n`, and the compiled path. The title is walk's, and no source read states either.
- F-376. Reworded: R-538's limit now says its symptom, from R-538's claim. "principal member": Terms.
- F-408. Reworded: R-579's limit now says its symptom, from R-579's claim. Left: "a tie among arrows without a declaration", "self at one position" and the "three narrow cases" of coerced ties. Each is detail of the reports that the entry names (`rung-inference-checker/REPORT.md` section 3.2; `rung-checker-ties-imports/SKEPTIC.md`), and no source read in this round gives a plainer wording. "the call's head" is answered by the entry's own "which the code generator calls".
- F-483. Reworded: R-1544's sentence says "loads such a pair that the rule refuses ..., a gap (R-1544)", as the row's claim and status hold it; "outside it" became "outside the grouping". "bridge tie": Terms (F-455 owns it).
- F-553. Left: "cast below self's trait where it has self's type". F-377, which the sentence names, holds the casts of `self`.
- F-572. Left: the count range of two varargs declarations. Rung K-varargs's report gives it only as code (`varargsArity`, `expandedAt`, `OverloadingChecker.scala:1075-1089`), and I could not settle a plainer wording from the code in this round. Left: "declared lower", which names `lowerByReceiver`.
- F-573. Reworded: R-1570's sentence, from the row's claim. Left: the narrower reading's check, which the report's section 9 holds. "provider check", `opr` parameters and fixity: Terms.
- F-577. Answered: the evidence line now says that `Dog` lies below `Animal` but the receivers `A` and `B` are unrelated, from the audit's "1. The cause".
- F-580. Reworded: "keeps the team's `compiler_tests/XXX9c` valid" became "keeps the team's program `Compiled9.c.fss`, which `compiler_tests/XXX9c` runs, a valid program". Left: the conflict with `interpreter.md` (C151, the skill writer's), and `F-?2`, which `record.py` numbers when it applies the file.
- F-97. The check's correction replaces the sentence with "neither". Left: "MicroGPT's eighteen components", a sentence that this landing did not touch, with its source named. "rung": Terms.
- F-130. Answered: "a program's SplitMix64 and `L64X128MixRandom` ... `tests/SplitMixLxmJdkOutputs.fss` writes the two generators itself" (`SplitMixLxmJdkOutputs.fss:1`, `:38-59`); "the test's generators do not reseed an all-zero state".
- F-131. Reworded: "Each wider integer type converts from each narrower one" became "Each integer type converts from each narrower one whose every value it holds, so `ZZ16` from `NN8` but not `NN16` from `ZZ8` (F-571)". This agrees with the 23 coercions of rung I's report and the older types' edges.
- F-324. Left: `genType` at `AnyIntegral`, a sentence that this landing did not touch. `SEQV`: Terms (F-326 owns it).
- F-366. Left: the dispatch-cache choices, which the report named in the entry holds (question 5). Left: the status of the subtyping order. The entry states it as the record holds it: a worker's choice that the curator let stand without wording it.
- F-388. Reworded: "`LibraryNames`'s second set names all eleven (F-396)". RTTI: Terms.
- F-435. Reworded: "whose parameter types exclude each other at no position for every instance"; "share one instance" became "load as one declaration, the second dropped as a redeclaration (R-1268)", from the row's claim; the Detail's sentence on the judge's ruling. Left: "a nested pair", a phrase that this landing did not touch, with F-26 named beside it.
- F-547. Answered: "that an inferred one decides it at the call is the gap R-1585 (below)". Left: "keeps its comparisons ... only where the written call asks it": rung Z3's report, sections 1 and 13, does not word `keepConditions` more plainly, and no source read in this round does. Left: "whether it waits", a phrase that this landing did not touch.
- F-549, F-?1, F-?2: the placeholders are numbered by `record.py` when it applies the file (F-582, F-583 in round 1).
- F-?1. Answered: "A type variable, not an alias, that a function's or a method's `where` clause declares is not bound at all: name binding refuses it, 'E is undefined.' (R-1238)", from the row's claim.
- F-?2. Answered: walk calls the dotted method alone, "so where only the other declaration takes the call, walk stops at the call, 'Unification error'" (rung G2's report, section 2, its expected run under walk; walk's binding did not change). Left: whether inherited dotted methods count. `DottedMethodScopeInheritance` holds the inherited cases, but no sentence of the report that I read states the rule for them.
- F-564. Left: the numerals-alone clause, a sentence that this landing did not touch, with its report named.
- F-571. Reworded: the 23 coercions are listed (C51); "the vector norm give no `Vector`" became "`array1` and `array2` give no `Vector` at them, but a plain array, and the vector norm is not declared at them". `bitsAs…`: Terms.
- F-151. Left: the status of "the default that ... recommended", and "no run measures ...", both sentences that this landing did not touch. "the scalar extension": Terms (F-119 owns it).
- F-229. Left: `additiveIdentity`'s shape, decision A and the three inferred types, all in sentences that this landing did not touch, each with its source.
- F-379. Left: why the title names five types. The body's next sentence says that walk builds these five from glue classes (`NATIVE_NUMBER_OBJECTS`).
- F-168. Left: whether the specification's omission is to be fixed. An entry holds no plan; PLAN holds the specification's rewrite.
- F-172. Left: `big`'s bits and the one library's power rule, in sentences that this landing did not touch.
- P-206. Reworded: "his" became "the curator's". So P-206 is no longer cut only.
- P-205, P-44, P-47, P-76, P-173, P-202, P-203. Left. A POSITIONS sentence changes only where the tree made it false, by the fewest words, or with the curator's yes. None of these passages is false, so rewording one would change the curator's text without his word.

## Not in owed.md

The sort lacks no split or merge. These smaller changes are mine, each on a sentence of an entry that a change of `owed.md` already rewrites:

- F-314: "`partitionL` on the four fixed widths" became "on the four 32- and 64-bit types". With the 8- and 16-bit types there are eight fixed widths, and F-571 says the four have no `partitionL`.
- F-314 and F-131: the state word "new" cut ("new helpers", "the four new types" in the gate sentence).
- F-379: the state word "already" cut.
- F-573, F-580 and the claim that F-435 takes from F-576: "by fork X29's default" or "fork X29's narrower reading" cut to "a worker's choice" or "the narrower reading, a worker's choice". "fork X29" is a handle of the batch's amendment.
- F-564: "where the base stopped, 'Ambiguous coercion'" (from F-576) cut as history.
- F-366: "Four departures" became "Five departures", since C70 adds one.
- F-551: the direction differs from the sort's (C81).
- Fix round: F-326, F-472, F-482, F-492, F-556, F-561 and F-567, which `owed.md` passed with no writer, are changed as `check.md` corrects them (C13, C25, C27, C30, C41, C44, C48).
- Fix round: F-97's list counts (C61, which the sort missed), F-314's two answering sentences, F-131's conversion rule worded by values held, and the other rewordings that answer the cold reader (section "The fix round").

## For the skill writer

These passages are already in `owed.md` (C145 to C158). The entries that now hold their ground are named, since F-576, F-578, F-579 and F-581 are gone:

- `.claude/skills/fortress-repo/SKILL.md:135`: "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` are siblings under `Number`." It omits the four (F-131, F-571).
- `.claude/skills/fortress-repo/references/revival-changes.md:83`: "Seven are value objects (P-178): ... No type can extend one of the seven." It is eleven (F-379, F-388, F-396).
- `.claude/skills/fortress-repo/references/revival-changes.md:103`: "The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`". It lacks the four's getters (F-331, F-571).
- `.claude/skills/fortress-repo/references/interpreter.md:142`: "`ZZ32`, `NN32` and `Char` in `int`". The four are carried in `int` too (F-571).
- `.claude/skills/fortress-repo/references/compiler.md:133`: "six transfer helpers ... `NN32`, `NN64` or `Char`". It is fourteen helpers and seven types (F-308, F-298).
- `.claude/skills/fortress-repo/references/compiler.md:193`: "in three places" is four. The passage teaches R-1539, which is closed (F-547, which now holds F-579's written call).
- `.claude/skills/fortress-repo/references/interpreter.md:103`: the load-check refusal of a functional and a dotted method of one name. It is name binding's now (F-580).
- `.claude/skills/fortress-repo/references/interpreter.md:77`: "It accepts them if `comprises` clauses cover the overlap" (F-27, the generic cover) and "two dotted methods of one name that an object declares or inherits" (F-435, a trait and a generic object's stand-in too).
- `.claude/skills/fortress-repo/references/interpreter.md:79`: "Walk checks no other pair of lists of different lengths but the generic pair above". F-27 (two top-level functions) and F-435 (a generic object's own dotted methods) say otherwise.
- `.claude/skills/fortress-repo/references/interpreter.md:88`: a generic type's methods checked only where an object is made. F-435's stand-in says otherwise.
- `.claude/skills/fortress-repo/references/library.md:60`: "They compare its name, static parameters and expanded type." (F-550).
- `.claude/skills/fortress-repo/references/compiler.md:169`, "The checker's gaps": no passage on the dotted tie (F-408) or on the dispatch over an `opr` arm (F-376, R-1568).
- New for the skill: a rule of work that no skill states, cut from F-97 in the fix round (R-1594 holds it as its workaround): a program of `tests/` meant for step 7 imports no library component outside the fourteen of `OneLibraryComponents.test`, and reads a file through `FortressLibrary`'s `makeJavaBufferedReader`, as `tests/FlatWeightsImmutableArray.fss` does (C164, `.claude/skills/fortress-repo/references/gate.md:68`).
- `.claude/skills/fortress-repo/references/interpreter.md`, the passage on walk's load check refusing "a type with a functional and a dotted method of one name, declared or inherited": the cold reader found it in conflict with F-580 (name binding refuses it; a one-body pair loads). This is C151.
- `.claude/skills/fortress-repo/references/interpreter.md`, "Walk checks no other pair of lists of different lengths but the generic pair above": the cold reader found it in conflict with F-27. This is C153.

## Terms

- **fork X29**: the climb batch 42 amendment's handle for the narrower reading of a widened check. It was cut from F-573, F-580 and F-576's claim now in F-435, and no entry uses it now. If workers need it, the coordinator defines it, not an entry.
- **the 32-bit, 64-bit and unbounded integer types**: `ZZ32`, `NN32`, `ZZ64`, `NN64` and `ZZ`, used in F-312, F-314, F-316 and F-172. A short name for them in the skill's numbers part would let entries stop naming them.
- **stand-in**: the type that stands for every instance of a generic object (`symbolicInstance`). Used in F-435 and defined there in place, since F-435 owns it.
- **the pawn**: F-574's term for `Naming.NON_OVERLOADED_TAG` on a declaration's own method or class. It was already in F-574 and is not defined there.
- **dotted candidate**: a candidate whose index entry is a `Method`, defined in place in F-408.
- **primordial task**: the task that the pool's caller runs (row 1069). It is the run time's term (`BaseTask`).
- **step 7's driver**, **the byte oracle**: used in F-97, F-130, F-357, F-?2 and F-574, F-354, as before.
- From the fix round's cold read, terms that the skill lacks:
  - **rung**, **batch**: F-97, P-205, P-202.
  - **Subtype Rule**, **Meet Rule**, **Return Type Rule**: F-27, F-435, F-483.
  - **the loader check**: F-357.
  - **the Java baseline**: F-357, F-355.
  - **group** (walk's parallel parts): F-505.
  - **the grain knob**: F-505, F-506.
  - **`partitionL`**: F-314.
  - **principal member**: F-376.
  - **bridge tie**: F-483, F-455.
  - **provider check**, **`opr` parameter**, **fixity**: F-573.
  - **`SEQV`**: F-324, F-326.
  - **RTTI**: F-388.
  - **`bitsAs…`**: F-571, F-331.
  - **the scalar extension**: F-151, F-119.
  - **the binary words**: P-202, P-201.
  - **Welterweight**: P-44.
  - **numeral coercion place**, **stamp**: F-354.

## Decisions not taken

1. P-203 and P-205: the "Why" is cut, not condensed. Alternatives:
   - Condense it into a reason such as "the suites are to hold no mass of single-test files". This adds words that are not his reason, only his rule again.
   - Keep the quotes. That breaks "Quote the curator only where the exact words are the decision".
2. P-47 and P-76: I read "each integer type" and "each of the number types" as the decision's reach, and the counts as facts that the tree changed. Alternative: hold both as changes of reach and keep the old text. I took the first reading, since the tree already meets both decisions for the four. The question is below.
3. F-151: I wrote that the four meet the bound, read in the api only. Alternative: say only "the eight number types of F-229 meet the bound" and say nothing of the four. That alternative lets a reader think that the four fail the bound.
4. F-581: split now. Alternative: hold the split until the curator answers on rung P (C141). The sort gives the split no need of his word, and a revert cuts the moved sentences in the same way.
5. F-97 (fix round): the rule of work on programs for step 7 is cut, as the check corrected it, since R-1594 holds it as its workaround. Alternative: keep it until a skill states it. The check's ground, that only the row holds a gap's workaround, decides it.
6. F-27: the opening now names three kinds of pair. Alternative: keep the two-kind opening, and put the two lengths in a new entry. The sort routes them to F-27, and the three kinds answer one question: which pairs walk's load check reads again.
7. The long entries that a change of kind "the pass" touches (F-354, F-408, F-483, F-547): I asked the questions of each sentence that the range or this pass added. I did not reword the sentences that the range did not change. Alternative: rewrite each whole entry. That would change many sentences that no change of `owed.md` names, and the checker could not judge them against a ground.
8. F-573's R-1572 (a prefix method named by an `opr` parameter dies at its call) is left to its row, as the sort says. Alternative: keep it with a pointer in F-376. It is a defect of the code generator, which no entry owns.

## Questions for the curator

1. P-47 and P-76 named five integer types and eight number types. They now name nine and twelve, since the library declares `ZZ8`, `ZZ16`, `NN8` and `NN16`. The tree already meets both decisions for these four: each declares its own `MIN`, `MAX` and `MINMAX`, and each converts exactly from `NaturalNumeral`. I read your decisions as made for every integer type and every number type. Is that right? If you meant either one for the five or eight types alone, say so, and the old words go back.
