<!-- The entries writer's report for climb batch 38's record landing: each change C1 to C20 of owed.md, its old and new words, its meaning, and the sentences it adds with the question that keeps each. -->

# The entries writer's report, climb batch 38

The whole old line of each entry is in `entries.md` ("Now"), or `facts-extract.sh 'F-N'` for F-42, F-76, F-128 and F-366. The whole new line is in `record.apply` and `clean.txt`. Below, each change gives the sentences that it changes, old and new.

## C1, F-26 split; its moved claim into F-128

- Old (F-26): "So a functional method of a generic trait or object is compared on its instance, and two with static parameters of their own in a generic trait are read on their declared domains in an extending object, which chooses among them the inner first."
- New (F-26): "So a functional method of a generic trait or object is compared on its instance, save two with static parameters of their own in a generic trait: an extending object reads them on their declared domains (F-435, the load check of generic dotted methods), and chooses among them the inner first."
- Moved out of F-26: "If the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again, ... In two cases walk keeps the chosen instance, with no second dispatch: an overloaded dotted method, and a position whose conversion `Coercions.coercionFor` does not find, such as a tuple converted element by element.", the test `DispatchConvertedAgain.fss` and section 5.2.
- Moved: "It builds P-45, ..." now stands after the limits, before "Gated by". The generic dotted method's sentence now stands before the limits, since it is a further claim.
- New (F-128), added after "A varargs parameter converts too, and walk dispatches an overloaded call again after it converts.": "Where the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again, so the most specific declaration for the converted values runs. In two cases walk keeps that generic instance, with no second dispatch: an overloaded dotted method, and a position whose conversion `Coercions.coercionFor` does not find, such as a tuple converted element by element." Gated by adds `tests/DispatchConvertedAgain.fss`; Detail adds "for the generic instance dispatched again, `compile-ladder/rung-walk-dispatch/REPORT.md` section 5.2".
- Meaning: unchanged. The claim moves word for word but for "that generic instance", which section 5.2 gives ("Two cases keep the promoted instance").
- Sentences added: the two sentences in F-128 (question 2: a worker who sees a converted call run another declaration acts on them; they were F-26's). The pointer to F-435 in F-26 (question 1).
- Repoint: none. F-253's pointer ("among them, walk chooses as F-26 gives") and P-45's ("compares two functional methods ... on the instance", F-26) mean the claims that stay. The `sources.md` lines of the skill that name F-26 are provenance.

## C2, F-34

- Moved: "The test that checks this count of refused declarations is `one_library_tests/OneLibraryComponents.test`, ..." now stands after the limits ("A declaration counts at its first wall ..."; "The script runs no class ..."), before "Measured once on each code".
- Old: "Command: `...codegen-measure.sh <scratch-worktree> <out-dir>`; its patch no longer applies whole, and the script then goes on without it."
- New: "Command: `...codegen-measure.sh <scratch-worktree> <out-dir>`."
- Meaning: unchanged. The cut clause is a fact of a probe script, needed only by one who runs the measure again (question 5). The section that the entry names holds it ('`git apply --check measure-hacks.patch` fails ...'). "On the code of `f3439cf7ce`" and "Measured once on each code" stay.
- Sentences added: none.

## C3, F-53

- Old: "Detail: the `coordinator` skill's `references/batch.md`, "The checker count and the distance"; for the classes, `perf-probes/prelude/distance-triage.md` section 2."
- New: "Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2."
- Fix round (check.md, C18's coverage): "and each unit stops at its first failing checker stage (F-42)" becomes "and each unit stops at its first failing checker stage, save a held tie (F-42)".
- Meaning: changed in that clause only, as the tree changed (the review's repair `1a997bf88`, `StaticChecker.java:253-261`, `:282-298`). An entry names no skill. The gate's figures and their sentences are the commit stage's and stay.
- Sentences added: the clause "save a held tie" (question 3: the sentence is false without it).

## C4, F-174

- Moved: "It states P-45 and P-42." now stands after the limits, before the evidence.
- Added before it: "The section and P-45 conflict: the section calls the positional restriction one that is not a rule of the language (`Specification/advanced/overloading.tex:644-652`), where P-45 keeps it as the rule of the old sentence that survives; which reading holds is the curator's to decide." Question 2 keeps it: a worker who meets the positional rule asks the curator, and does not take one reading as settled. It also meets the consistency check: entries on one subject state their conflict.
- Added: "Evidence: read in the specification." Question 4.
- Checked and kept: the gather's list of Appendix I's sets (R-1268 to R-1271), against `changes.tex:3161-3169` and `:3196-3201` as `owed.md` gives.
- Meaning: unchanged. The entry takes no side.

## C5, F-240

- Old: "That stage started at a load of 0.70, then ran beside the first minutes of `testFast`, so its time is one under that suite's load, against 199 s (128 s) at a load of 0.23 at climb batch 37b's gate. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log, `reviews/batch-37b-review.md`, "The practice's measures, the last five runs", and `compile-ladder/climb-batch-38/gate/distance.txt`."
- New: "That stage started at a load of 0.70, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-38/gate/distance.txt`."
- Meaning: unchanged. The earlier gates' figures are an account of earlier gates (question 6). The Detail, `reviews/batch-16-review.md` section 2, grounds the load clause. The gate's figures (about 110 s; 169 s, 107 s; load 0.70) and the clause on `testFast` stay.
- Sentences added: none.

## C6, F-257

- Old: "... (`methodPairValid`; F-405)." New: "... (`methodPairValid`; F-435, the load check of generic dotted methods)."
- Old: "R-539 and R-779 hold valid pairs that walk refuses." New: "R-539 and R-779 hold valid pairs that walk refuses, and R-1270 a valid set of three generic dotted methods that walk refuses, 'fails the Meet Rule'."
- Meaning: unchanged; the pointer goes to the entry that owns the reading, and R-1270 is a further case of the claim. The clause on R-1270 is kept by question 2: a worker who sees the Meet Rule's refusal of a valid set knows it is a defect.

## C7, F-285

- Cut: "Compiled under the one library, the checker types a pure list's range subscript, strided or not, as a `List[\E\]` (`one_library_tests/OneLibraryPureListRangeSubscript`), and its open-range subscript `l[#]` at `Indexed`'s (R-1159)."
- Search before the cut: `facts-extract.sh 'R-1159+'` finds only F-285 and the row; `git grep` of "types a pure list" finds only history files and batch records. No live line cites the claim.
- Meaning: unchanged for the entry's subject, the library's written static arguments. The range half is held by its test (question 1), and the open-range half by R-1159's claim (question 1).
- Sentences added: none.

## C8, F-383

- Cut: "A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors."
- Search before the cut: `git grep` of "plain-named" and of "red whenever the compile reports errors" finds no live skill, test or tool line; only F-383 itself and earlier workflow files. F-103 holds the compiled rule ("A compile-stage failure needs one `XXX` compile test"; "An `XXX` compile test ... whose program compiles is red"), and F-102 points to F-103 for it.
- Meaning: unchanged. A worker who writes a compiled refusal test reads F-103 and acts the same.
- Sentences added: none.

## C9, F-396

- Old: "Against the one library the compiled path still departs from walk, each at a row: `println` of a number or a boolean (R-1098, ...); a `Vector`'s `+` and `-`, ...; a failing `assert` with a message, whose varargs array holds no `map` at `Generator`'s schema (R-1140); an array literal of radix-point numerals bound at a declared `RR64` array type, which the checker refuses (R-1151)."
- New (after the fix round): "Against the one library the compiled path still departs from walk, each at a row. A run dies at: `println` of a number or a boolean (R-1098, ...); a `Vector`'s `+` and `-`, ...; a failing `assert` with a message, ... (R-1140); `CovariantCollection`'s `APPCOV`, a generic declaration that the compiled dispatch method calls, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException' at a class named at `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: an array literal of radix-point numerals bound at a declared `RR64` array type (R-1151); a list's or a pure list's open-range subscript `l[#]` (R-1273, R-1159), where a string's `s[2:]` runs, and a list's range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call)."
- Detail adds: "and "Step 7 on the rung's list", for the walls that the gate's step 7 met".
- Meaning: the list now names every departure that a row holds. Ground: rows.md, R-1233, R-1273, R-1277 to R-1280, R-1283; rung G's REPORT.md, "Step 7 on the rung's list"; the review's Part 4.
- Sentences added: each new item, question 2: each is what stands between the library's jars and a run, and a worker who meets it finds its row. R-1151 moved from the dying runs to the checker's refusals, since the checker refuses it. R-995's "which no program shows yet" stays (rows.md, R-1279, "Not traced further").

## C10, F-405

- Old: "The symbolic instantiation is made in the object's environment, where a bound that names an api that the object's component does not import is no name (R-1272). At load walk reads two such instances on their declared domains, each with the type that declares it as its receiver, by the three rules (F-435): an object that inherits two such methods ... 'fails the Meet Rule'; two of one key ... (R-1268); a generic object's set ... (R-1269); two of one key whose overlap a third covers are refused (R-1270)."
- New: "At load walk reads two such instances by the three rules of overloading (F-435, the load check of generic dotted methods)." And, after the call's limits: "An object stops where it is made, 'Missing api name', where an inherited generic method's bound names an api that the object's component does not import (R-1272)."
- Kept: the call's choice with R-1271.
- Meaning: unchanged. F-435 states the cut claims and their limits (question 1). R-1272 is now named by what the reader meets, and stands with the other defects.

## C11 and C13, F-408 with F-434 merged in

- Old opening (F-408): "The compiled checker chooses among a call's declarations, coerced or not, by their signatures as declared, and takes them in the order of their places."
- New opening: "The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones."
- The order of places is now in "How it works": "the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM". This replaces "So a call's choice and type no longer follow the JVM's identity hashes, nor does a value's coercion into a type, ..." (question 6: an account of a change, stated as the present).
- From F-434, into F-408: the order of decision; the held error ("A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations"; and in "How it works", `compiler/StaticChecker.java` holds the error until the check has run); the override clause and its width; "The type that judges an attempt against the call's context is the decided declaration's"; the coercions' choice, stated once; the limits R-579 and R-1286; the tests `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled` and its `B`; the Details of SKEPTIC.md and REPAIR-review.md.
- From F-434, into F-429 (C12): R-918, the rule of work on a component's own declaration, and the import tests. R-1267 is already F-429's.
- Sentence added, the review's finding 1: "where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set (read in the code, and seen in a run before the checker held a tie's error)". Question 2: a worker who writes a test of a refused set, or who removes such a call from a test, acts on it. No row holds it yet; C83 files one. Ground: the review's Part 1, finding 1 (`Functionals.scala:1291`, `StaticChecker.java:257-261`, `:282-287`; K's SKEPTIC.md, "The fixes", 'Tests run: 1904, Failures: 1' on `1832b87e2`).
- Sentence added: "It builds ... P-181, a static error where no rule decides a call." Question 2: the refusal builds that decision. Ground: rung K's SKEPTIC.md, "The fixes" ("Settled by P-181"). The old line named P-181 only for the departure (R-1143).
- Sentence added: "(F-42, the early returns)" beside the held error. Question 3: F-42 states the stage order that the hold changes.
- Removed: "climb batch 38's ties" in the Detail, a batch handle.
- Meaning: unchanged. The merged entry says what F-408 and F-434 said, once. The one addition of meaning is finding 1's defect, with its ground above.

## C12, F-429

- Old: "... and it judges a unit's own declarations against the implicit library's by the No Duplicates Rule."
- New: "... and it judges a unit's own declarations against the implicit library's by the No Duplicates Rule only, so a component's own `opr`, function or `assert` at a library declaration's exact parameter types is refused, 'There are multiple declarations of': name it otherwise. Against the implicit library the check does not read the Meet and Return Type Rules, which walk reads at load (R-918)."
- Detail adds rung K's REPORT.md, "A component's own declaration at a library declaration's types".
- Meaning: unchanged; F-434 stated both. The message is the test's key (`compiler_tests/XXXOwnOperatorAtLibraryTypes.test`, `compile_err_contains=There are multiple declarations of XOR`).
- Sentences added: the refusal of a component's own declaration (question 2), with its rule of work "name it otherwise", kept because no skill states it yet (C82). R-918's sentence (question 2: a worker who adds an overload beside the library's knows the Meet Rule is not checked there). Ground: rows.md, R-918, notes (`OverloadingChecker.scala:296-301`, "this pair still passes").

## C14, F-435

- Cut: "; a call does not read the receivers where two declared parameter types are equal (R-1271)".
- Meaning: unchanged. F-405 states the call's choice with R-1271 (question 1).
- Sentences added: none.

## C15, F-436 split; its moved claim into a new entry F-?1

- Old opening (F-436): "... an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows, and a generic method's body holds `self` at its declaring type."
- New opening: the same, without "and a generic method's body holds `self` at its declaring type".
- Cut from F-436 (question 6, an account of two fixed rows): "Applying the inherited declaration's instance to the narrowing declaration's types was R-1138's defect, and writing narrowing bridges only beside `toConsider`, which misses a declaration that another covers and one inherited from a supertrait other than the first, R-1149's."
- Moved: `GenericMethodBodyMakerFnDecl`, and the tests `GenericMethodClosureSelfThroughTrait.test` and `OneLibraryRunConditionalReduction.test`.
- New entry, in "The checker and the one library": "On the compiled path, a generic method's body holds `self` at the trait or object that declares the method, so a function expression in the body that reads `self` runs when the method is called through a trait's type." Its body says how it works, from rung G's REPORT.md, "What changed and why", item 2.
- Meaning: unchanged. The new entry adds the mechanism from the report section; it adds no claim beyond it.
- Sentences added (new entry): how it works (question 3: a reader would not tie `self`'s type to the verifier without it); "Either library; against the one library it lets a reduction over a zip of two lists run (F-396)" (question 2: which programs it reaches; the one-library test is that reduction).

## C16, F-437

- Old opening: "The front end that both paths share reads a coercion's modifier `widens` and the `where` constraint `T widens or coerces U`; the compiled checker accepts both, and the code generator refuses the modifier."
- New opening: "The front end that both paths share reads a coercion's modifier `widens` and the `where` constraint `T widens or coerces U`."
- New body: "The compiled checker accepts both." opens the body; "as P-74 defers the `widens` declaration" joins the sentence on no meaning; "The code generator refuses the modifier (R-1255), so a widening coercion is no compiled test's case until it is fixed: assert the front end with a `typecheck` test." stands with the open defects.
- Meaning: unchanged.
- Sentences added: the pointer to P-74 (question 1: the decision that holds why `widens` has no meaning). The rule of work stays, since no skill states it yet (C81).

## C17, P-45

- Old: "... walk refuses two generic functional methods of a trait without static parameters whose declared domains lie one inside the other (R-779); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)."
- New: "... walk refuses two generic functional methods of a trait without static parameters whose declared domains lie one inside the other (R-779); walk loads two generic dotted methods of one object with one name, the same bounds and the same parameter types, the second dropped (R-1268), checks a generic trait's pair only where an object of the trait is made (R-1269), and refuses three of one name and the same bounds where the third covers the overlap of the other two (R-1270); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)."
- Fix round (check.md, C17's coverage): the first clause "walk compares two functional methods of a generic trait or object on the instance that a call makes (F-26)" becomes "walk compares two functional methods of a generic trait or object on the instance that a call makes, save a generic trait's two generic functional methods (F-26)". By the curator's rule of 2026-10-31, the fewest words that bring it in line with the tree (F-26, F-435 since rung W).
- Not cut only: it adds words. A pointer to F-174 in place of the list would cut more words, but F-174 does not name R-786 to R-788 or F-26's comparison on the instance, so that cut would lose them.
- The gather's cut of R-780's clause, by the fewest words, is kept.
- The decision before and after: overloaded declarations may differ in their static parameters, by the 2011 model with its three rules, and one positional rule of the old sentence survives. Unchanged.
- Its reach before and after: the specification, the compiled checker, walk and the library. Unchanged.
- Its requirement before and after: walk and the checker accept the same pairs; the library repairs the sets that the checker refused; no line of microGPT changes. Unchanged.
- "One rule of the old sentence survives" stays as written. Review-queue item 60 holds whether it does (C71).
- Meaning: unchanged. The list of departures gains three that the tree holds (rows.md, R-1268, R-1269, R-1270).

## C18, F-42

- Added after "... and it returns before a component's export check when `OverloadingChecker` found errors.": "One exception: where every error of the type check is a held tie among the unit's own declarations, and no other stage before the overloading check found one, the overloading check runs, and its refusal is reported in their place, else the held errors (F-408, the held tie)."
- Meaning: changed, as the tree changed. Ground: `StaticChecker.java:253-261` and `:282-298` at `85592da64`, the review's repair `1a997bf88`. "No other stage before the overloading check" includes `TypeWellFormedChecker`, which runs after the type check: where it finds an error, the held errors are reported with it (`:282-287`).
- Sentence added: the exception (question 3: the old sentence is false without it). Its evidence stays "read in the code".

## C19, F-76

- Old: "It takes the intersection where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, the boundary of the text (`Specification/appendices/changes.tex`, `revival-meet`); F-408 gives ..."
- New: "It takes the intersection where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, the boundary of the text (`Specification/appendices/changes.tex`, `revival-meet`), and where no two of the tied declarations' parameter types exclude each other, else the call is 'Ambiguous call'; F-408 gives ..."
- Meaning: changed, as the tree changed. Ground: rung K's skeptic's fix `c397e67ba` (SKEPTIC.md, "The fixes"; `compiler_tests/XXXTieNoValueAmbiguous`).
- Clause added: question 3, the old sentence is false without it.

## C20, F-366

- Old: "Two departures: under walk a numeral beside a value typed `Any` is converted by the value's run-time type (R-1016), and on both paths a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017)."
- New (after the fix round): "Three departures: under walk a numeral beside a value typed `Any` is converted by the value's run-time type (R-1016); on both paths a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017); and, compiled under the one library, a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches is 'Ambiguous coercion', as `widen(1) LSHIFT 40` (R-1277)." The row's mechanism, which no one traced in the checker, stays in the row.
- Meaning: changed, as the tree holds a third departure. Ground: rows.md, R-1277 (`fortress typecheck` under the one library at `9262c7c41`; walk runs the program's own `k`). The scope "under the one library" is the row's; it was not measured under the prelude.
- Clause added: question 2, a worker who meets 'Ambiguous coercion' at a numeral finds its row.

## C21 and C22

Nothing owed, as `owed.md` says. No line written.

## Not in owed.md

- The rule of work from F-434, "A component's own `opr`, function or `assert` at a library declaration's exact parameter types no longer compiles: name it otherwise", moved to F-429, not to F-408. Its fact is F-429's No Duplicates refusal against the library, as C13 says. The merge of C13 would otherwise write a claim into an entry that does not own it.
- F-396's sentence on R-1151 moved from the list of runs that die to the list of the checker's refusals, where its own words ("which the checker refuses") put it.
- F-53: "save a held tie" added to "each unit stops at its first failing checker stage (F-42)". The sort's omission, by check.md under C18: the review's repair `1a997bf88` makes the clause false, as it makes F-42's.

## For the skill writer

- `.claude/skills/fortress-repo/references/compiler.md:246`: "In each api or component, it stops at the first of its stages that finds errors". F-42 (C18) and F-408 (C13) give the exception of the held tie.
- `.claude/skills/fortress-repo/references/interpreter.md:82`: "At load, it does not check two functional methods of a generic trait or object on their declared domains. It compares them at each call ... (ledger R-780)". F-26 (C1), F-405 (C10) and F-435 read the pair on its declared domains in an extending object.
- `.claude/skills/fortress-repo/references/tests-writing.md:45`: "or a static error of a phase after the parse and before the run, such as the disambiguator's, counts as a refusal". F-383 counts the parse's refusal too.
- `.claude/skills/fortress-repo/references/compiler.md:52`: the list of constructs lacks the code generator's refusal of a widening coercion. F-437 states the rule of work (assert the front end with a `typecheck` test).
- `.claude/skills/fortress-repo/references/compiler.md:186`: the "Imports" bullet lacks the refusal of a component's own declaration at a library declaration's exact parameter types. F-429 states it, with its rule of work.

## Terms

- key, a generic dotted method's: the name with each static parameter's kind and bounds, by which an object makes one symbolic instantiation. Defined in F-405 since the fix round; used in F-435 ("two of one key", with a pointer to F-405). F-174 now says it in words.
- symbolic instance, symbolic instantiation: an instance of a generic declaration at its static parameters standing for themselves. Used in F-26, F-257, F-405, F-435.
- declared domain: a declaration's parameter types with each type parameter standing for itself under its bounds. Used in F-26 (defined there), F-174, F-257, F-405, F-435, P-45.
- held error, held tie: a call's 'Ambiguous call' among a unit's own declarations that the checker keeps aside until the overloading check has run. Used in F-42 and F-408.
- P-60's tie: several most specific declarations under a closed trait, typed by their intersection. Used in F-76, F-408.
- payload class: the run-time class that carries a built-in number type's Java value. Used in F-396, F-436.
- the gate's step 7: the compiled run of listed programs of `tests/` at the gate. Used in F-396's Detail.
- a rung's manifest and `expectedCheckerCrash`: where a rung declares a crash of the checker that the count stage expects. Used in F-53.
- strided subscript: a subscript by a range with a step. Used in F-285.
- tuple-joining bridge; a method's finder; an inherited schema: code generator terms. Used in F-436.
- arrows without a declaration; a declared arrow: the checker's candidates and their arrow types. Used in F-408.
- the specification's tuple coercion, and its varargs and keyword elements. Used in F-128.

## Decisions not taken

- C8: move "a plain-named compile test is red whenever the compile reports errors" into F-103, against cutting it. F-103 already holds the consequence, so I cut it. Alternative: add the clause to F-103 as its reason.
- C11: name P-181 in "It builds" (taken) or leave it to the departure's sentence. Taken, since rung K's skeptic settles the refusal by P-181.
- C13: keep finding 1's defect without a row (taken, with its evidence's kind), or leave it out until C83 files its row. Left in, since C13 asks for it and a worker meets it now.
- C17: add the three departures (taken), or cut the list to a pointer to F-174. The pointer loses R-786 to R-788 and F-26's case.
- C8: move "a plain-named compile test is red whenever the compile reports errors" into F-103 stays not taken (above).
- The fix round left some passages that the cold reader could not resolve; each is named, with its reason, under "The fix round" below.

## Questions for the curator

- P-45 reads "both paths refuse the paper's own valid example (R-539)", where "the paper" is the 2011 paper named before it. R-539 holds the POPL 2019 paper's valid set, and F-174 calls it so. R-539's claim is walk's refusal; whether the compiled path refuses it too is not in the row. The sentence was not made false by this landing, so I kept it. Is "the paper's own" meant as the 2019 paper, and do both paths refuse it?
- P-45's positional rule and F-174's conflict stay his, as review-queue item 60 holds (C71).

## The fix round

Fixed from `check.md`:
- C13: `record.apply:36` is now `merge F-434 into F-408`, without the bullet that made `record.py apply` refuse the file.
- C3, C5, C8: the provenance lines drop the `from:` that named the skill's `record.md`; each keeps its `note:`.
- C9: R-1278 and R-1279 named by what the reader meets, their causes left in the rows; R-1159's open-range half named beside R-1273.
- C15: in the new entry, "Either library; ..." stands right after the opening.
- C17: P-45's first clause, as above.
- C18's coverage: F-53's clause, as above, written into F-53's line with C3.
- C20: F-366's departure states the observed outcome only.

Fixed from `cold-read.md` (each passage reworded in the entry):
- F-26: the generic trait's two methods are "generic functional methods, each with static parameters that the method declares", not the entry's defined term, which leaves out a method of a generic trait.
- F-128: the second dispatch is its own sentence, "At every overloaded call, walk dispatches again after it converts"; the tuple case is tied to R-395 ("which converts element by element where it converts at all").
- F-34: "the rehearsal" points to F-396; "under the selection" is "under `FORTRESS_LIBRARY=one`"; "some hold a second" is "a count above 0 can hide a second wall behind the first".
- F-174: "one more restriction, in two parts"; "The specification so states P-45 and P-42, the implicit bound `Any` of a type parameter"; R-1268 and R-1270 in words, not by "key"; "and the work follows P-45 meanwhile" (record.md, "What an entry is": workers decide by POSITIONS where the curator is not asked).
- F-240: "That stage" is "The distance stage".
- F-257: "A pair that the parameter check orders, one declaration more specific than the other, it reads only by the No Duplicates Rule (F-274)", as F-252 words it.
- F-396: `l[#]` set against a string's `s[2:]`, which runs.
- F-405: the key stated in words, "name" kept for the method's name, and "with its static parameters named otherwise".
- F-435: "inferred without `self`" said plainly (rung W's REPORT.md, section 1); "key" points to F-405; "the first instance that a run makes".
- F-408: "each of these three keeps its first candidate by place, which the code generator calls"; "attempt" said as "where it tries the call with that context"; finding 1's evidence: "read in the code as it stands; a run showed it before the checker held a tie's error, and none has run since".
- F-429: "on demand alone" is "only by on-demand imports, a name that the unit neither declares nor imports by name" (rung K's REPORT.md, R-1142).
- F-437: "both programs" is "a program with the modifier and one with the constraint".
- F-42: the type check is named among the stages, before `TypeWellFormedChecker` (`StaticChecker.java:250-261`, `:283-287`).
- F-76: "the boundary of the text" is "the boundary that the specification states".
- F-366: "counts no" is gone with C20's rewrite.

Left, each with its reason:
- F-34, "the bound `Any`": the distance stage's setting, which F-53 names by pointer; no source in this landing defines it more closely. Kept.
- F-53, `expectedCheckerCrash` and its manifest: a term of the batch's process, listed under "Terms". "F-334: the checker's new order" carries its gloss. "twelve" components: the stage's script lists them, a detail (question 5).
- F-174, "override": the specification's own word for the refused pair (`overloading.tex:653`, "So it refuses this override"). Kept.
- F-240, the machine: the gate's `distance.txt` line 14 holds it; a detail (question 5).
- F-257, "at object types" and "not found": F-375 and the report hold them; unchanged sentences, and no source in this landing settles them.
- F-285, "typecheck kind 0", F-364's binding, "strided": unchanged sentences, not in this landing's sources; "strided" goes to "Terms".
- F-383, `Driver.evalComponent` and "directly": unchanged sentences; the report sections cited hold them.
- F-396, `FValue` over two sets: F-388 owns that claim. The rehearsal's sentence: unchanged, and its Detail names the walls.
- F-408, "on its declared arrow", "arrows without a declaration", "three narrow cases", the covered coercion tie, R-579's few words: the words of the report sections that the entry cites, which no source of this landing rewords; the terms go to "Terms".
- F-435, the title's scope against functional methods: a functional method is a dotted method's kind in walk's reading (rung W's REPORT.md, section 1); kept.
- F-436, "tuple-joining bridge", "finder", "schema", "pairs whose types name a static parameter": code generator terms, listed under "Terms".
- F-128, the specification's tuple coercion with varargs or keyword elements: an unchanged sentence; listed under "Terms".
- F-366, the order's status and "a value's coercion is not ranked so": unchanged sentences; P-46 holds the status in its own words.
- P-45, "line up position by position", "against", "repairs", and the conflict with the specification: P-45 changes only by the fewest words that the tree makes false; a clarity rewrite is the curator's.
