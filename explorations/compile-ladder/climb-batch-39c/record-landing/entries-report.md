<!-- The entries writer's report for climb batch 39c's record landing: for each change of owed.md whose writer is entries, what was written, its meaning and the sentences it adds, then the five sections that the later stages read. -->

# The entries writer's report, climb batch 39c

The files, in this folder:

- `record.apply`: 43 entry lines (38 FACTS entries and 4 POSITIONS entries rewritten, and 1 new POSITIONS entry, `P-?1`, under `### The standard and the sources`), 5 merges (F-461 into F-318, F-462 into F-349, F-463 into F-433, F-457 into F-380, F-459 into F-137) and 1 removal (F-465). Each block has its provenance line, commit `5591d372a`.
- `rows.rewrite`: row 996.
- No `rows.add` after the fix round: the two new rows wait for C106's runs (below, "The fix round", C57 and C58). Their drafts are in that section, for the coordinator.
- `clean.txt`: the 43 new entry lines. `P-?1` stands for the new POSITIONS entry's number, which `record.py` gives it (P-183 in round 1).
- No `cut-only.txt`: no POSITIONS change only deletes words (below).

I could not run `record.py`, `ledger.py`, `words-subset.py` or any `python3` in this session: each call needs an approval that this session does not get. `checks.sh` runs them; round 1 passed every check (`mech-1.md`). I checked by hand:

- Each entry line has one provenance line, and each `from` heading is a heading of its file.
- Row 996: its claim 264 characters and its notes 699 (`cut`, `wc`).
- No opening holds a number of a row or an entry, P-176's included after the fix round.
- The merged and removed entries have no pointer left: a search of the tracked files finds F-461, F-462, F-463 and F-465 only in their own lines, in F-349 (F-462, cut in its new line) and in records of past batches; F-457 and F-459 in F-448 and F-137, whose new lines drop them.

## The fix round

Each failure of `check.md`, and what I did. The sections below give the first round's text; where the fix round changed it, this list holds the new text.

- **C9, F-232, direction.** As corrected: the two sentences on the dispatch order are now "The index entries' hashes set the order in which the code generator writes a dispatch method's tests between arms that neither is more specific than the other, and a class's methods (R-996, its site read in the code; F-354, what a comparison of jars can show)." The site stays in row 996 only.
- **C28, F-455, form.** As corrected: the sentence on `BridgeTieByPlaceCompiled` now follows the "Limits:" sentence and comes before "Tests:".
- **C29, F-460, form.** As corrected: "It builds P-?1, ..." now stands before "So the loops of the transaction probe's `TxArray` ...".
- **C33, F-464, form.** As corrected: the pointer to F-452 now stands before "It builds P-156".
- **C35, F-466, form.** As corrected: the `ReadSet` sentence now follows "The choice a worker would get wrong" and comes before the tests.
- **C39, F-341, form.** As corrected: the "Limits:" sentence now follows the load check's sentence and comes before "It builds P-173 under walk." Its two items for C57 and C58 name the tests, `tests/XXXFoldedQuotientAtParameterWalk.fss` and `tests/XXXNumeralJoinQuotientWalk.fss`, since the rows are held.
- **C42, F-73, form.** As corrected: the rule's three steps are F-380's alone; F-73 says "meets them by the rule of a join (F-380, the meeting rule), so `pickb(z, 1)` ... is a `ZZ64` (...)".
- **C53, P-176, fidelity and form.** As corrected: "At a place whose type names a type parameter, the field is the instance class's, one for each instance, filled at the place's first evaluation (F-347)." Review-queue item 450 settled the generic place as P-176's form, so it is no departure. And "(P-174)" left the title, wording only, as at P-76; the body cites P-174. Decision, reach and requirement unchanged: one value at a place, the same on both paths and made once; every numeral place on both paths; the compiler folds or fills a field once, walk runs the coercion at the first evaluation.
- **C55, P-?1, fidelity and form.** As corrected: "Walk takes the rule too, since its bookkeeping is the same cell code as its repair of its nested transactions, so that walk is made correct and faster together." His "made correct and faster" is walk's, and the old sentence planned a change that has landed.
- **C56, row 996, fidelity.** As corrected: "... so a program-library tie follows the disk layout, which no valid program reaches." To keep the notes under 700 characters, "takes the arms from" is "takes arms from", "`compiler/OverloadSet.java`" is "`OverloadSet.java`", "The methods' site is not traced." is "Methods' site not traced.", and "a pair that the checker accepts against the rules" is "a pair the checker wrongly accepts".
- **C57 and C58, rows 1399 and 1400, fidelity.** As corrected: `rows.add` is gone, and F-341 names the two tests. By the rule of `a0cfc66722`, each row is filed after its reproducer runs on the landed build (C106, the coordinator's). The drafts, to file then, with their evidence rewritten to that run:
  - C57's row, its line as written:

        | ? | under walk a folded quotient of integer numerals at a parameter of a float type is not converted, so the call is refused: `g(7/2)` for `g(x: RR64)`, where the quotient converts from its exact value at the type that the parameter fixes, 3.5 | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/expressions/literals.tex`, "Literals" | `ProjectFortress/tests/XXXFoldedQuotientAtParameterWalk.fss` | climb batch 39b rung W's skeptic | siblings: 1374, 1316. By the curator's decision a constant that the numeral fold makes converts as a numeral does, and a parameter's type fixes a type. Walk converts a folded quotient from its exact value only at a typed binding, an assignment and a declared return type (`tests/FoldedQuotientAtRR64Walk.fss`); the cause at a parameter is not traced. Workaround: write `3.5`, or bind the quotient at `RR64` first. |

  - C58's row:

        | ? | under walk an untyped binding of an `if` whose branches end in an integer numeral and a folded quotient binds the taken numeral at its own default: `y = if c then 1 else 7/2 end` binds the `ZZ32` 1, where the narrowest default that holds both, `QQ`, is to be taken | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/inference.tex`, "A Numeral Whose Conversions Tie" | `ProjectFortress/tests/XXXNumeralJoinQuotientWalk.fss` | climb batch 39b rung W's skeptic | siblings: 1296, 1317. By the curator's decision the branches of an `if` bound without a type take the narrowest default that holds them all, and a folded quotient of integer numerals has the default `QQ`. Walk's join of numerals alone reads the integer and radix-point numerals from the tree (`Evaluator.numeralJoin`, `Numerals.atJoin`); its reading of a folded quotient there is not traced. Workaround: bind the `if` at `QQ`. |

  - Once the rows are filed, F-341's two test names become their row numbers.

The cold reader's points, in the entries that I wrote. Each one fixed:

- F-69: "does not try it again without the numeral's default" is now "keeps the sized declaration, which the numeral's default fits, with its size unknown, and refuses the call, as P-46 and P-40 ask"; R-1390 is now called "a defect". This answers which behaviour is the defect (rung O's SKEPTIC.md, finding 1).
- F-250: "a parameter name" is now "a static parameter's name"; R-537's clause is now "a compiled run of such a pair can die, as one of two generic declarations whose bounds differ does (R-537)".
- F-318: R-1385's clause is now "still load where they are more specific than the method".
- F-347: the title "is one value made before the program runs" is now "is one value, made once", since the generic place is filled at its first evaluation; "an interface" is now "a JVM interface, as a trait's class".
- F-450 and F-452: "though the size read at run time runs compiled" is now "a compiled call at a size known only at run time runs"; F-450's "Past them" is now "A copy whose loaders read no file, so that R-1172 does not stop it".
- F-89: the return types of `every` and `atMost` are named as return types, and the bodies of the left, right and full ranges are said plainly.
- F-460: the cold reader found P-?1 broader than the built rule. The check at an access outside the blocks that name the local is now marked: "The check at that access is a worker's choice, which the curator has not decided: the way that he chose gives it the plain cell access (the Detail's section)." Rung D's report gives the departure and its reason.
- F-464: "or varargs" now reads "none takes varargs".
- F-466: "until it ends" is now "as long as the parent has not ended"; "the lost reads' shape" is now "the same race, a nested read and an outer write, on an array element `a[0]`"; "must add the failures" is now "must count the successes and the `TryAtomicFailure`s together, which make up the attempts"; the `ReadSet` sentence now ends "so no run shows it, and no row holds it".
- F-467: "a block" is now "an `atomic` block", as rung T's probe has it.
- F-380: "lies below it" is now "is a subtype of it, not only one that converts into it".
- F-73: the R-1373 sentence now says that the numeral keeps its numeral type beside the typed value and that the call runs at its default.
- F-458: the title's "each element that reads no variable" is now "each element that is a constant", as the body gives it.
- P-176, P-?1: as corrected above.

Each one left, with its reason:

- Terms that the skill does not define, now in "Terms": arm, ilk, closed trait, bridge and finder, the four numbers, a `where` clause's own variable, left, right and full ranges, `label` and exit, witness, opening a value to its size.
- Wording in sentences that the batch and this round did not change, where the cited report section holds the answer and a worker acts the same without it: F-12 ("loop-only", `double[]`, the library of the timing), F-27 (the search, P-46, "unrelated"), F-227 ("below a union", "ground", Appendix I's question, "(read)"), F-232 ("Two kinds of value"), F-123 ("bare type name"), F-342 ("bounded number type", "at a call and across components"), F-339 (`p.0 / d`), F-341 ("and a coercion", the four numbers inside the coercion), F-349 (the chain's head), F-354 (probe Y), F-358 ("6 to 7"), F-374 (choice A1), F-401 (the title's "both paths", which holds for `atomic`), F-405 ("declares together"), F-433 (the evidence's second program), F-443 (R-1279's cause, "two names"), F-446 ("keys"), F-450 (the four edits), F-455 ("the lowest declaration below"), F-368 ("holds"), F-137 (`idg`, "written out"), F-26, P-76, P-45 and P-175 (wording that the curator's words or the fewest-words rule keep).
- F-137's `q: QQ = idg(0.5)`: whether the refusal is right is review-queue item 650's, which no entry names; the entry states what was observed.
- The conflicts with the skill (F-318 and R-894, F-349 and R-1359): the skill is false; "For the skill writer" lists both passages.
- P-?1 and the other forms of capture that F-460 and F-467 count (a `do` block of several arms, an object expression, a spawn, an atomic block beside another part of the scope): each is a closure or a task, the two kinds that his decision names; the entry keeps his reach.
- "P-?1" as a placeholder: `record.py` gives it its number (P-183 in round 1) everywhere in the file.

The questions of "What an entry is" are cited by their number: 1 (another home holds it), 2 (a worker acts otherwise), 3 (a misreading without it), 4 (evidence or report section), 5 (detail for the report), 6 (remove).

## The changes

### C1, F-12

- Old: "pays the transaction check at each read and write (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510)."
- New: "pays the transaction check at each read and write, which a local that the loop's closure captures keeps (F-460, the compiled local's check)."
- Meaning: unchanged. No entry names a review-queue item.
- Sentence added: the clause "which a local that the loop's closure captures keeps": question 3. Without it, a reader of F-460 could think that the check is gone from `bench1t`.

### C2, F-27

- Old: "the compiled checker, which reads the clause as a bound too, refuses the pair, 'Invalid overloading of f' (`compile-ladder/rung-checker-overloading-triage/REPORT.md`, "5. Programs run old against new", `FWhereB`)."
- New: "and the compiled checker refuses it too (F-250, a `where` constraint read as a bound)."
- The refusal, its message and its source moved to F-250 (C34).
- Meaning: unchanged.

### C4, F-69

- Old: "...pin the refusal's message; R-446's numeral form is refused and gated by `compiler_tests/XXXSizedArmUnfixableRefused`; beside a declaration that only a coercion makes applicable, the checker still passes over the sized one (R-1390); R-400 and R-446's form at an argument whose static type lies above the arm have no test."
- New sentences: "A numeral argument is refused so too where every other declaration that the call reaches takes the numeral at its default, as `ee(5)` beside `ee[\nat n\](x: ZZ32)` and `ee(x: Any)`: the checker keeps the sized declaration with its unfixed size and does not try it again without the numeral's default (`impls/Functionals.scala`, `checkApplicableWithInference`)." and "Beside a declaration that only a coercion makes applicable, as `ee(x: ZZ64)`, the checker passes over the sized one, and `ee(5)` runs the other (R-1390)." R-446's sentence gains "as `ee(a)` for `a: Any`". The gating sentence names `XXXSizedArmUnfixableRefused` and "R-400, R-446 and R-1390 have no test". The Detail gains rung O's REPORT.md section 1 and its SKEPTIC.md section 4.
- Meaning: unchanged; the condition, which F-465 held, is now in the claim (rung O's SKEPTIC.md, finding 1).
- Sentences added: the numeral's refusal with its condition, question 2 (a worker writes a numeral at a sized arm); the `ee(x: ZZ64)` example of R-1390, question 3.

### C5, F-123

- Old: "and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows, but a string object and a `Ratio` by the traits that they stand for, `String` and `QQ` (`interpreter/glue/prim/ObjectPrims.java`; F-344), where the compiled path under the one library names the objects (R-1388)."
- New: "and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`), save a string object and a `Ratio`, which it names by their traits (F-344, walk's reading at `String` and `QQ`); the compiled path under the one library names those objects (R-1388)."
- Meaning: unchanged.

### C8, F-227

- Old: "and walk loads it too, reading the bounds together through the closed trait's comprises clause (`tests/OverloadTwoBoundsClosedTraitExclusionWalk`); Appendix I still lists the question among the passages not yet revised."
- New: "and walk loads it too (F-258, walk's exclusion at the meet, which reads the closed trait's `comprises` clause there); Appendix I lists the question among the passages not yet revised."
- Meaning: unchanged. The test is F-258's (question 1).

### C9, F-232

- Old: "but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408), nor the code generator's choice among a bridge's candidates, which takes them by place (`compiler_tests/BridgeTieByPlaceCompiled`); the order in which it writes a class's methods and a dispatch method's tests between excluding arms still follows the identity hashes (F-354, R-996)."
- New: "`DeclaredFunction`s and the other entries of the checker's index are not nodes and also hash by identity. No choice of `ApiTypeExtractor` depends on their order (F-370), no choice among a call's declarations does (F-408), and no choice among a bridge's candidates does (F-455, a compiled class's bridges). Their hashes set the order in which the code generator writes a dispatch method's tests between arms that neither is more specific than the other: `OverloadSet.split` gathers the arms from a hash set of `TaggedFunctionName`s, whose hash adds the index entry's identity hash, and its topological sort, `TopSort.depthFirstArray`, keeps that order among such arms (`compiler/OverloadSet.java`, read in the code). The order of a class's methods follows the identity hashes too, at a site not traced (F-354, what a comparison of jars can show; R-996)." The Detail gains the review's section 6, "R-996 at the curator's word, judged".
- Meaning: unchanged. After the fix round the site stands in row 996 alone (above). I checked the site in the code: `OverloadSet.java:139-141` (`hashCode` adds `tagF.hashCode()`), `:392-402` (`pofuns` filled from `lessSpecificThanSoFar`), `:466` (`TopSort.depthFirstArray`).
- Sentence added: the order of the dispatch tests and of a class's methods, with R-996, question 2 (a worker who fixes R-996's order finds its row). "the dispatch method's tests between excluding arms" became "between arms that neither is more specific than the other", the reading's wider case (the review, section 6).

### C12, F-274

- Old Detail: "the `where` clause, `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new"."
- New: "the `where` clause, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row"."
- Meaning: unchanged.

### C14 and C30, F-318, with F-461 merged in

- Old: "...runs one of two fitting declarations (R-893); walk and the checker both refuse a top-level generic function more specific than such a method, a static error by `Specification/basic/overloading.tex`, "Principles of Overloading"; a plain one beside a functional method, and a generic one beside a method of a trait without static parameters, still load under walk (R-1385)."
- New: "...runs one of two fitting declarations (R-893). Where the pair is valid and the top-level generic function's declared domain lies strictly inside the method's, walk refuses it at load, 'the top-level function is more specific than the functional method', as the checker does, since a top-level function more specific than a functional method is a static error (`Specification/basic/overloading.tex:80-84`; `basic/components/source-code.tex:264-265`; `OverloadedFunction.traitMethodPairValid`). A plain top-level function beside a functional method, and a generic one beside a method of a trait without static parameters, still load (R-1385)." The Detail gains rung V's report section 1.
- Meaning: unchanged. "such a method" pointed to R-893's self-typed method; the refusal is of a generic trait's functional method (rung V's report, R-894), now said apart.
- Sentences added: the message, from F-461's report section, question 2 (a worker who meets it knows the rule).

### C17, F-347

- Old: "a place in an interface would keep the call at each evaluation, and none is known."
- New: "By reading the code, such a place in an interface keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none." The Detail gains rung D's section "R-957: ...".
- Meaning: unchanged; the kind of evidence is stated (rung D's REPORT.md, "R-957", "none met").

### C18 and C31, F-349, with F-462 merged in

- Old: "(`moreSpecificDeclaration`; `coercedMoreSpecific`, F-462)"; "Test: `tests/NumeralLeftOfRR32Walk`. The generic case: `tests/CoercedTieGenericInstanceWalk`."; Detail "the tie, `compile-ladder/plan-39/probes/c5-max/REPORT.md`, "3. Why walk calls the choice ambiguous"".
- New: "(`moreSpecificDeclaration`; `coercedMoreSpecific`)"; "Tests: `tests/NumeralLeftOfRR32Walk`, and for the generic case `CoercedTieGenericInstanceWalk`."; Detail "the generic case, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row"".
- Meaning: unchanged. F-462's opening claimed the declared domain "where a generic declaration is among the candidates"; F-349 keeps the narrower condition that the code has (`coercedMoreSpecific`, rung V's report, R-1359).

### C19, F-354

- New sentences: "These measures cover the compiler's prelude only: no run compared the one library's components under two hash modes. By reading the code, the order changes the bytes and no method that runs, for an overload set that the rules of overloading accept: two arms that neither is more specific than the other either exclude each other, or a third arm covers their meet and the dispatch method tests it before both (`compiler/OverloadSet.java`, `split`). For a pair that the checker accepts against those rules, whose overlap no arm covers, the order could decide which method runs, as for R-918's pair; no run shows it." The Detail gains the review's section 6.
- Meaning: the scope of the measure is narrowed to what it measured (the review, Part 1, finding 3).
- Sentences added: the measure's scope, question 3 (a reader would think the one library compared); the reading, question 2 (a worker judges whether a byte difference matters).

### C20, F-358

- Old: "and the transaction check (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510) and the box on the accumulator (F-12, ...)".
- New: "and the transaction check on the accumulator, which the loop's closure captures (F-460, the compiled local's check), and the box on it (F-12, ...)".
- Meaning: unchanged.

### C22, F-374

- Old: "every access of one pays the transaction check, outside `atomic` too (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510)."
- New: "every access of one pays the transaction check, outside `atomic` too; a mutable local that nothing captures does not (F-460, the compiled local's check)."
- Meaning: unchanged.

### C23, F-401

- Old: "Under walk every `tryatomic` block runs the same `doItOnce`, inside an `atomic` block as a nested transaction, and passes ... discarded; a nested block that a writer aborted before its exception runs again (`Evaluator.forTryAtomicExpr`, `BaseTask.giveUpTransaction`)."
- New: "Under walk a `tryatomic` block runs the same `doItOnce`, inside an `atomic` block as a nested transaction (F-466, walk's nested transactions), and passes ... discarded (`Evaluator.forTryAtomicExpr`)."
- Meaning: unchanged; the aborted nested block is F-466's.

### C25, F-443

- New sentences: "The ilk of a string or of a `QQ` value names the object that holds it, `FlatString` or `Ratio`, where walk names the trait, `String` or `QQ` (R-1388)." In the checker's list: "`truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s and `QQ`'s, where walk answers -2 (R-1396)". The evidence and the Detail gain R-1396's source, climb batch 39c's RECORD.md, "The merged-diff review's corrections".
- Meaning: two cases of the opening's claim added.
- Sentences added: both, question 2 (a worker who meets either on the compiled path knows its row).

### C26, F-446

- Old: "The compiled checker refuses such a call. Its overloading check reads a `where` constraint on a functional's own static parameter as a bound, so it accepts two overloads that differ only in their clauses over excluding traits (`compiler_tests/WhereBoundOverloadCompiled`); the code generator then stops where they share a parameter name (R-1212), and an object's two such methods fail to load (R-1389)."
- New: "The compiled checker refuses such a call, and accepts two overloads that differ only in their clauses over excluding traits (F-250, a `where` constraint read as a bound)."
- Meaning: unchanged; the test and the two rows moved to F-250.

### C27, F-452, and C49, F-450

- Old: "and the size read at run time that stopped it before runs compiled (F-456, ...)".
- New, F-452: "though the size read at run time runs compiled (F-456, ...)"; F-450: "what stops a run behind it is not measured, though the size read at run time runs compiled (F-456, ...)".
- Meaning: unchanged; "that stopped it before" goes to the history.

### C28, F-455 (split; its moved claim into F-89)

- Old: "...(F-408; `compiler_tests/BridgeTieByPlaceCompiled`). The bounded ranges of rank 2 and 3 declare their own `every` and `atMost`, below both inherited declarations, so their classes keep no tie (`one_library_tests/OneLibraryRunRangeEvery`, `OneLibraryRunRangeAtMost`)."
- New: "...(F-408). By reading the code, a type that the Meet Rule for dotted methods accepts has no such tie, since it provides a declaration at the meet whose return type lies below both; so the one library's ranges of rank 2 and 3 keep none (F-89, their own `every` and `atMost`). The test of the tie, `compiler_tests/BridgeTieByPlaceCompiled`, runs a program that breaks the Meet Rule for dotted methods and passes only while the checker accepts it (R-1382)." The two range tests and R-1280's report section left F-455's lists; the review's section on the test joined its Detail.
- F-89 gains: "`BoundedRange2D` and `BoundedRange3D` declare their own `every` and `atMost` per dimension, which answer a `BoundedRange2D` or `BoundedRange3D` and a `FullRange2D` or `FullRange3D`, below both inherited declarations, `BoundedRange`'s and `Range2D`'s or `Range3D`'s: so they provide the declaration at the meet that the Meet Rule for dotted methods asks, and a compiled class of these ranges has one narrowest candidate for each bridge (F-455, a compiled class's bridges). The left and right ranges give the bodies from their parts, and the full ranges at their own type, as the scalar ranges do." and "Compiled against the one library, `every` and `atMost` run on a left range of rank 2 (`one_library_tests/OneLibraryRunRangeEvery`, `OneLibraryRunRangeAtMost`)." Its Detail gains rung D's section "R-1280: ...".
- Meaning: unchanged, with the test's assertion stated (the review, Part 1, finding 2).
- Sentences added to F-455: the reading that a valid type has no tie, question 3 (a reader would think that ties are common); what the test asserts, question 2 (a worker who fixes R-1382 knows that the test then turns red, by design). To F-89: the declarations, question 2 (a worker who edits the ranges keeps the meet declarations).

### C29, F-460 (written whole)

- Changes from the gather's line: the opening says "keeps the transaction check" and "outside every such block", which reads plainer than "outside every block that does not enclose it"; "`REPORT.md`, "R-641"" now names rung D's report and its heading; "round 3" cut; the timing marked "a smoke test taken under other agents' load", as rung D's report gives it; "a `do` of several fronts" is "a `do` block of several arms"; the probe's name and folder given; "It builds P-?1, the transaction check dropped at a local that nothing captures." added (C55).
- Meaning: unchanged; the timing's kind is stated.
- Sentences added: "The reading of the scope errs toward the check.", question 3 (rung D's report: `FreeVariables`' answer is a superset); "It builds P-?1 ...", the form that "What an entry is" asks for a decision built.

### C32, F-433, with F-463 merged in

- Old opening: "A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds."
- New opening: "A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and at a dotted call under walk by their bounds too."
- New sentence: "Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`)." Departures gain "walk's dotted call does not read a method's own `where` clause there (R-1313)". The evidence gains "walk's bounds observed in its tests"; the Detail gains rung V's section 4.
- Meaning: unchanged; F-463's claims, now in their owner.

### C33, F-464 (written whole)

- New: the opening names the operator `_[_]:=`; the body states the arity rule (rung V's report, item 579), the library's `Array2` and `Array3` flat forms, "It builds P-156, by which a tuple of indices is an `Index`", the pointer to F-452, and "Evidence: observed in its test, the arities read in the code."
- Meaning: unchanged; the evidence's kind stated.
- Sentences added: the flat forms, question 3 (a reader of the library's `Array2` would think that walk always packs); "It builds P-156", the decision's form; the pointer to F-452, question 1.

### C34, F-465 (removed; its claims into F-277, F-250, F-372 and F-69)

- F-277: keep. Its body states the claim, "Where the static parameter that the reduction makes of two has bounds that meet only at `Bottom`, the disjunct has no instance (`TypeSchemaAnalyzer.noInstance`)", with its test `ExclusionExcludingBoundsBox` and R-1212.
- F-372: keep. Its body states `OverloadingChecker.lowerByReceiver`, R-1391 and the test `TraitMethodDiamondRedeclaredGenericCompiled`.
- F-250 gains: "The overloading check reads such a constraint as a bound too, on the own static parameters of a function, a functional method or a method, but not on a trait's parameter or on a `where` clause's own variable (`OverloadingChecker.boundedStaticParameters`). So two overloads that differ only in their clauses over excluding traits are valid (`compiler_tests/WhereBoundOverloadCompiled`, and for an object's methods `WhereBoundMethodOverloadCompiledLink`); a declaration with the clause beside the same one without it is valid (`WhereBoundBesideUnboundedCompiled`); and `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'Invalid overloading of f', as walk refuses it (F-27). Past the checker, such a pair stops the code generator where the two share a parameter name (R-1212), a compiled run of it can die (R-537, two generic declarations whose bounds differ), and an object's two such methods fail to load (R-1389); so a test of such a pair asserts the checker's answer, not a run." Also "Evidence: observed in the tests named, the pair beside a plain declaration in a run of the rung that built the overloading check." and the Detail's two sections of rung O's report.
- F-69 gains the numeral's refusal (C4).
- Meaning: unchanged; four claims in their four owners.
- Sentences added to F-250: the overloading check's reading, question 2 (a worker who overloads on a `where` clause); the code generator's stops and what a test asserts, question 2, F-465's "choice a later worker gets wrong".
- The removal's search: `F-465` is in no other entry, row, skill, test, tool, PLAN or queue line (a search of the tracked files: only its own line, its history and the batch's records). Its note names the task in which a reader meets each claim.

### C35, F-466 (written whole)

- New opening: "Under walk an `atomic` or `tryatomic` block inside an open transaction runs as a nested transaction, whose parent answers for the cells that the nested one read." The old one joined two claims with "and".
- New sentence: "Read in the code, not run: `ReadSet(ReadSet)` copies nothing, since `myAdd` iterates the new set's own empty list (`transactions/ReadSet.java`), so `ReferenceCell.cleanup` keeps none of the readers that it means to keep; by the same reading, the readers that it drops are transactions that have ended or ancestors of the writer."
- Cut to the history: the tests' run counts (question 5) and the team's walk's behaviour ("where the team's walk kept the writes and ran the enclosing block again without end"), history. The tests now say that they run at four threads and fail on the code before the change.
- "a probe of R-985's shape" is "a probe of the lost reads' shape": R-985 is closed, and the shape is described in the sentence before.
- Meaning: unchanged, with the defect added.
- Sentence added: the `ReadSet` defect, question 2 (a worker who edits `cleanup` or the read sets), with its kind and its reading of harm, as rung T's report gives them.

### C36, F-467

- New sentences: "Read in the code, not run: a transaction that a writer has aborted runs on through such locals until it touches a shared cell, begins a nested block or reaches its commit, which fails and runs it again; no value of the aborted run escapes (`ReferenceCell.Local.getValue`, `assignValue`)." and "It builds P-?1, the transaction check dropped at a local that nothing captures."
- Changed: "Number:" is "Number, from one measurement at one thread:"; "four cores" is cut, since rung T's report runs the probe "at one thread"; the commits are named as the code before and after the change. The Detail gains rung T's SKEPTIC.md, "The failure-mode question".
- Meaning: unchanged, with the behaviour added.
- Sentences added: the aborted transaction, question 2 (a worker who times or probes such a block); "It builds P-?1", the decision's form.

### C37, F-26

- Old: "Limits: this holds where the two apply without coercion; among declarations that apply only with coercion, walk compares their instances (F-349, walk's choice with coercion)."
- New: "Among declarations that apply only with coercion, walk chooses by the same rule, through other applicable declarations where none wins directly (F-349, walk's choice with coercion)."
- Meaning: changed, as the tree changed: rung V's `coercedMoreSpecific` (R-1359, closed by `e3c1f5413`) takes the declared domains with coercion too.

### C38, F-405

- Old: "a call that writes static arguments instantiates each generic method whose static parameters, by their number and kinds, take them, and chooses among those instances by the call's arguments, as a call of a top-level generic function does (F-433, a call that writes static arguments)."
- New: "a call that writes static arguments instantiates each generic method whose static parameters take them, by their number, kinds and bounds, and chooses among those instances by the call's arguments, or refuses a single generic method whose bound they break (F-433, a call that writes static arguments)."
- Meaning: changed, as the tree changed (R-1358, closed by `e3c1f5413`); a top-level call reads no bound (R-1386, in F-433).

### C39, C43 and C44, F-341

- F-341 is climb batch 39b's held line, with these changes.
- "a declared return type" in the list of places is "a function's declared return type".
- New "Limits:" sentence: "a function expression's declared return type converts no numeral, so `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8 (R-1384); a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error, as `(1.5 TIMES 10^400) + d` for `d: RR64` (R-1376); a folded quotient at a parameter is not converted (`tests/XXXFoldedQuotientAtParameterWalk.fss`); where a join's result is typed, the taken numeral keeps its own default (R-1317), and so does an integer numeral joined with a folded quotient (`tests/XXXNumeralJoinQuotientWalk.fss`)." After the fix round it stands after the load check's sentence.
- 39b's held line said "but the constant that the fold makes of `-1.5 TIMES 10^400` binds the infinity at `e: RR64` with no error, where `wide: RR64 = 10^400` is refused (R-1376, its cause not traced)". The example is now the row's.
- From F-342 (C44): walk's refusal of an infinity at the default (`tests/RadixNumeralInfinityRefusedWalk`) and the join of numerals alone (`tests/NumeralJoinNarrowestWalk.fss`). From F-459 (C43): the folded quotient's limits and R-1317.
- Meaning: changed where the tree is: R-1384 (filed by rung D's skeptic of climb batch 39c) makes "a declared return type" false for a function expression.
- Sentences added: R-1384 and R-1376, question 2 (a worker who writes such a numeral); the moved claims, question 1 in their old homes and question 2 here, where a reader of walk's numeral searches.

### C40, F-37 (split; its moved claim into F-380)

- Old: "A `typecase` that is a whole function body, whose clause values are numerals, compiles and runs, each numeral converted at the declared return type where it stands (`compiler_tests/TypecaseBodyCoerceRungG`); with a size it is not run since then (R-340, ...)."
- New: "Not run on the current code: a `typecase` on sized types that is a whole function body, whose clause values are numerals, one of the shapes that crashed code generation when last measured (R-340). Without sized types such a body runs (F-380, a numeral converted where it stands)."
- Meaning: unchanged. R-340's notes say "measured before the checker converted a numeral at the expected type where it stands, not run since".
- Sentence added: "Without sized types ...", question 3.

### C41, F-380, with F-457 merged in

- F-380 is climb batch 39b's held line, with its meeting rule's third step corrected: "else the numerals' default, where each typed result converts into it" is "else the numerals' default, where each typed result's type lies below it". The limit gains the example "as `k: ZZ32` beside `2.5`" (R-1373's notes), and "mixed join" is "join".
- I checked the step in the code: `numeralMeeting` returns `default.filter(d => types.forall(isSubtype(_, d)))` (`scala_src/typechecker/impls/Functionals.scala:1507`).
- Meaning: F-457's meeting, now in its owner, under the reading that the code has.

### C42, F-73

- F-73 is climb batch 39b's held line, with the same third step corrected ("where each typed value's type lies below it"), and two sentences added: "Where neither holds, the numeral keeps its own type: `pickb(u, -1)` for `u: NN32` runs at the `ZZ32` -1 (R-1373)." and, in place of "The rule does not reach numerals that stand as elements of a tuple argument, as in `(1,2) < (1,2.5)` (R-1380).", "The rule does not reach numerals that stand as elements of a tuple argument, so the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)`, is refused under both libraries (R-1380)." The Detail gains rung N's report.
- Meaning: F-457's meeting at a type parameter, now in its owner.
- Sentences added: R-1373's case, question 3 (a reader would think that the meeting always finds a type); R-1380 with its symptom, question 2.

### C43, F-137, with F-459 merged in

- F-137 is climb batch 39b's held line, with `CoercionTupleOverload` added to its tests, from F-459's list. The expected type is rung W's decision 1, and the `idg` refusal is "observed once on rung W's code, `5e2db81f39` (the numerals audit's cell gen.16)", as owed.md asks.
- Meaning: F-459's claims on walk's inference, in their owner; the expected type narrowed to rung W's decision 1 (39b's diff.md: "F-137, F-459 say more than rung W's decision 1").

### C45, F-368

- F-368 is climb batch 39b's held line, with R-1387 added: "A rank-3 literal puts its horizontal elements on index 1, as the team's library prints an `Array3`, where the specification's rule puts them on the last index; which order holds is the curator's to decide (R-1387)."
- Meaning: the opening widened to the literal with no declared type, which the body states; R-1387 added.
- Sentence added: R-1387, question 2 (a worker who writes a rank-3 literal). Its few words say whose decision the order is, as "What an entry is" asks for a gap that a decision settles.

### C46, F-448 and F-339

- F-448 and F-339 are climb batch 39b's held lines, unchanged from them. F-448's pointer to F-457 is F-380.
- Meaning: the fold's phase orders moved to F-339; R-1378 added to F-448; F-457's folded quotient limit (R-1374) in F-339.

### C47 and C48, P-76

- Old title: "An integer numeral has the Working Draft's type `NaturalNumeral` (P-174), which each of the eight number types converts from: ...".
- New title: "An integer numeral has the Working Draft's type `NaturalNumeral`, which each of the eight number types converts from: ...". The body's sentence reads "`NaturalNumeral` (P-174) takes the place of `IntLiteral`, ...".
- Old last sentence, cut: "Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1249)."
- Not cut only: the pointer moves. Its words are a subset of the old line's words.
- Decision before and after: an integer numeral has the type `NaturalNumeral`, which converts exactly into the five integer types and `QQ` and with one rounding into `RR64` and `RR32`; its default where nothing fixes a type. Reach before and after: both paths, walk converting before it runs the checker. Requirement before and after: `NaturalNumeral` takes the place of `IntLiteral`, and `IntLiteral`'s own arithmetic goes. Unchanged.

### C50, F-458

- Old: "whose pinned messages now name the directly assigned numerals' types".
- New: "whose pinned messages name the directly assigned numerals' types".
- Meaning: unchanged.

### C51 and C52, P-45

- Old, cut: "among declarations that apply only with coercion, walk compares their instances at the call, not their declared parameter types (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects"); ".
- Old: "and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)." New: "and walk and the checker disagree on two kinds of pair (R-787, R-788)."
- Not cut only: "three" is "two".
- Decision before and after: overloaded declarations may differ in their static parameters, by the 2011 paper's model and its three rules. Reach before and after: walk and the compiled checker. Requirement before and after: walk and the checker accept the same pairs; walk chooses by declared parameter types; the library repairs the sets that the checker refused. Unchanged. Only the list of where the tree still departs is shorter by two departures that the tree no longer has.

### C53, P-176

- Old: "R-957 holds where the tree departs: a place whose type names a type parameter."
- New: "The tree departs at a place whose type names a type parameter: its field, one for each instance, is filled at the place's first evaluation (F-347)."
- Not cut only. Cut only, the sentence before ("into a `static final` field filled when the class loads") would read for every place, which is false at a generic place. The new sentence states the departure that remains.
- Decision before and after: a numeral at a place denotes one value, the same on both paths and made once. Reach before and after: every place of a numeral, on both paths. Requirement before and after: the compiler folds the coercion, or runs it once per place into a field; walk runs it at the place's first evaluation. Unchanged.

### C54, P-175

- Old: "(`Library/RangeInternals.fss:1312-1350`)". New: "(`Library/RangeInternals.fss:1341-1357`)", `CompactFullParScalarRange.generate`, whose line 1354 holds `red.join(loop'(lo,mid-1),loop'(mid,hi))` (checked in the tree).
- Not cut only. Decision, reach and requirement unchanged: a citation.

### C55, P-?1 (new)

- New: "**A mutable local that no closure, local function or task captures takes no transaction check, on the compiled path and under walk.** The compiled code does not ask whether a transaction is open at such a local, and walk keeps no transaction bookkeeping for it; an access inside an atomic block that does not enclose the local's declaration still goes to the transaction, so the local reverts. Walk's repair of its nested transactions goes with it, since it touches the same code, so that both paths are made correct and faster in one change. Why: an atomic block undoes and isolates only what existed before it began (`Specification/basic/expressions/atomic.tex:63-67`), and a local that nothing captures is reached by one thread alone."
- Decision: his answer to review-queue item 635 (2026-12-08), way 2 of `reviews/transaction-checks-ways-2026-11-17.md`, widened to walk. Reach: mutable locals, on both paths. Requirement: no check or bookkeeping at a local that nothing captures; an access inside a block that does not enclose the declaration goes to the transaction.
- I checked the condensed text against his words in the review's section 7 and the queue item. The sentence on the access inside a block is way 2's own text, which he chose. "made correct and faster" is his phrase. The coordinator's narrowing, a local that a task captures keeps the check until item 510, is left out, as owed.md asks. His words go to the history in the block's note.
- F-460 and F-467 now say "It builds P-?1, the transaction check dropped at a local that nothing captures."

### C56, row 996

- Old claim: "two compiles of one source by one build can write a class's methods, and a dispatch method's tests between arms whose types exclude each other, in different orders, since the code generator meets them in sets that the JVM's identity hashes order; no method that a call reaches changes".
- New claim: "two compiles of one source by one build can write a dispatch method's tests between arms that neither is more specific than the other, and a class's methods, in different orders, since the code generator meets them in an order that the JVM's identity hashes set".
- New notes: the site read in the code (`OverloadSet.java:139-141`, `:392-402`, `:466` at 5591d372a), the fix's form in the tree (`TopSort.prioritized` with `TaggedFunctionName.compareTo`), the methods' site not traced, the measure on the prelude only, "no method that runs changes" bounded to sets that the rules accept (R-918's kind), and the place order's absolute paths (`CodeGen.java:1298`).
- "No method that a call reaches changes" left the claim: by reading it holds only for sets that the rules accept (the review, section 6), which the notes say.
- Status unchanged. Where its fix runs is C103's, the coordinator's.

### C57 and C58, two new rows

- First round: two rows in `rows.add`, filed in round 1 as R-1399 and R-1400, from rung W's skeptic's programs q5 and j2 on rung W's code (`compile-ladder/rung-walk-numeral-places/SKEPTIC.md`, section 7).
- Fix round: held. `rows.add` is gone; the drafts are in "The fix round" above, for the coordinator to file after C106's runs on `/home/user/fortress-base39d`. I did not run the tests.

## Not in owed.md

- None that splits or merges an entry beyond owed.md's.
- C55's ground says that F-460 and F-467 build the new decision. I added "It builds P-?1, the transaction check dropped at a local that nothing captures." to both (C29, C36). owed.md does not list it under C29 or C36.
- P-176's title: "(P-174)" moved out of it, wording only (the checker's correction under C53; `mech-1.md`, "openings with a number: P-176").
- F-460: the check at an access outside the atomic blocks that name the local is marked as a worker's choice (the cold reader's conflict with P-?1; rung D's report, R-641, gives the departure from way 2).
- F-347's and F-458's titles narrowed to their bodies (the cold reader's points).

## For the skill writer

- `.claude/skills/fortress-repo/references/compiler.md:107`: "Before each read and write of the cell, the generated code asks `BaseTask.inATransaction()` (`runtimeSystem/`)." False for a mutable local that nothing captures (F-460, P-?1).
- `.claude/skills/fortress-repo/references/compiler.md:151`: "At a place whose type names a type parameter of its generic declaration, a numeral's coercion runs at each evaluation (ledger R-957)." False: the place is one value for each instance, filled at its first evaluation (F-347). Climb batch 39c's RECORD.md, "Left for the coordinator", lists it too.
- `.claude/skills/fortress-repo/references/interpreter.md:45`: "With coercion only, walk stops, 'Ambiguous coercion', where the call's instance of a generic declaration has a more specific declaration's parameter types (ledger R-1359)." False: the inner declaration runs (F-349, F-26). The cold reader found the conflict. RECORD.md lists it too.
- `.claude/skills/fortress-repo/references/interpreter.md:89`: "It loads a generic top-level function whose declared domain lies inside that of a self-typed trait's functional method of the same name ... The checker refuses every top-level function more specific than a functional method of its name, a check that the specification does not state (ledger R-894)." False for a generic trait's functional method: walk refuses it, and `Specification/basic/overloading.tex:80-84` states the rule (F-318). The cold reader found the conflict. RECORD.md lists it too.

## Terms

- uncaptured local (a mutable local that no closure, local function or task names): F-460, F-467, P-?1.
- nested transaction (an `atomic` or `tryatomic` block inside an open transaction): F-401, F-466.
- transaction check (the run-time call `BaseTask.inATransaction()` before an access): F-12, F-358, F-374, F-460, P-?1.
- the Meet Rule for dotted methods: F-455, F-89.
- bridge, a bridge's tie, a finder: F-455, F-232, F-89.
- own generic, declared domain: F-26, F-318, F-349, F-433.
- arm (one declaration of an overload set, as a dispatch method tests it): F-69, F-232.
- folded quotient: F-339, F-341, F-342.
- the rule of a join, or the meeting rule: F-73, F-380, F-448.
- a numeral's four numbers: F-341, F-342, F-347, P-176.
- ilk: F-123, F-328, F-443.
- closed trait (a trait with a `comprises` clause): F-227.
- a `where` clause's own variable: F-250, F-446.
- left, right and full ranges; compact kinds: F-89.
- `label` and exit, a label block that has completed: F-401.
- witness, view: F-450.
- opening a value to its size: F-443, F-450, F-452.

## Decisions not taken

- **P-?1 and way 2's task arms.** Way 2, which his "option 2" chose, gives "a local captured only by a task arm" the same rule; the coordinator's narrowing kept the check there, and owed.md keeps that narrowing out. The entry says "no closure, local function or task captures", which says nothing of a local that only a task captures. The checker finds that item 510, which the triage settled as strong atomicity, already answers it, so I withdrew my question. Alternative: state way 2's task-arm part, which is wider than the tree.
- **P-?1's section.** I put it under "The standard and the sources", beside P-175. Alternative: a new section for the run time.
- **F-250's R-537.** F-465 named R-537 among the stops after a `where` pair; R-537's own case is a pair of header bounds. The checker passes the words. Alternative: cut R-537 until a run of a `where` pair shows it.
- **The cold reader's points on sentences that the batch did not change.** Left, as listed in "The fix round". Alternative: reword each, which would grow entries that this landing does not otherwise touch.

## Questions for the curator

None.
