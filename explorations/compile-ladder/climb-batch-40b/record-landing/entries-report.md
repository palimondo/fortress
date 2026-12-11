<!-- The entries writer's report for climb batch 40b's record-landing, run 1: each change of owed.md whose writer is `entries`, with what was written and why. -->

# The entries writer's report, climb batch 40b, run 1

The files:

- `record.apply`: 46 changed entries after the fix round (44 FACTS, 2 POSITIONS), one merge (F-485 into F-380) and one removal (F-494), each with its provenance line.
- `cut-only.txt`: P-17 and P-185.
- `clean.txt`: the 46 new entry lines.
- No `rows.rewrite`: no change of mine has a row as its home.

Each change below gives the changed words, old and new. The whole new line is in `record.apply`. The whole old line is in `entries.md`, or in FACTS at 9f5ddbc47.

## The changes

### C1, F-11 split, its claims on the compiled step into F-489

- Old opening: "The code generator boxes every number; in microGPT's compiled step the boxes take 10 to 15 % of the sampled time and about half of the bytes allocated." New: "The code generator boxes every number."
- Moved to F-489: the compiled step's box construction (10 and 15 %), the boxes' bytes (53 and 61 %), GC (about 1 %), the second probe's 9 and 15 % and 52 and 61 %, the whole cost of boxing (inferred), and the boxes' escape (inferred). Their evidence clause and their two detail sections moved with them.
- Cut: "The step's own shape costs more: its matrix product takes about two thirds of the time (F-489, ...)". F-489's opening holds it.
- Added: "In microGPT's compiled step most boxes escape (inferred; F-489, the compiled step's split, which gives their share of the time and of the bytes)."
- Corrected on the way: "about 52 and 39 MB a step" was each step's whole allocation, not the boxes' bytes. F-489 now gives both: about 52 MB (C4) and 39 MB (C5) a step, of which the boxes are about 20 to 30 MB.
- Meaning: unchanged for F-11's own subject. The step's figures have one home, F-489.
- Added sentence: the pointer sentence. Question 3: without it, a reader takes the small loop's "escape analysis removes every temporary box" to hold in microGPT's step.

### C2, F-12: keep

No line. One subject. Its evidence is stated, and nothing in it is false against its sections.

### C3, F-18: the pass

- Cut: "The `fortress-repo` skill's "The compiled runtime" gives the mechanism." An entry names no skill.
- Meaning: unchanged.

### C4, F-22: keep

No line. Its added sentence is read in the tree, and it changes a choice.

### C5, F-53: keep

No line. Its figures are the commit stage's. It holds no pointer to a skill and no account of an earlier gate.

### C6, F-58: the pass

- Cut and moved into F-487: "Arrays sized at run time stay unsized: the loaders' `parseRow` takes ... (`...FlatData.fss:44`, `:64`; `...FlatData2.fss:47`, `:67`; P-87, a loader's line). The vocabularies write the index bound `I extends Index` ... no declaration at unsized types remains (F-478)." The loaders' line numbers stay in the report (question 5).
- Cut: "C4 itself, its arrays all sized, has none, as the probe's sized copy of C4 had (F-450, ...)". It restates C4's count of 0.
- Added: "The programs' sized form, and the arrays that stay unsized: F-487, decision D's programs."
- Meaning: unchanged. The sites, the floor and "behind R-1441 nothing of the APL program's step and Adam is read" stay.
- Added sentence: the pointer. Question 1.

### C7, F-59: the pass

- Old: "are over arrays (`...MicroGptFlat.fss:25`, `:44`)". New: "are over arrays, read in the code (`...`)".
- Meaning: unchanged.

### C8, F-73: the pass

- Old: "The rule reaches the elements of a tuple argument at a tuple parameter type, so against the one library the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)`, is accepted and answers `true` (`one_library_tests/PairOrderNumeralsOfTwoDefaults`; the prelude was not run), and `pickb(u, -1)` ..."
- New: "The rule reaches the elements of a tuple argument at a tuple parameter type (the order on pairs of numerals: F-92), and `pickb(u, -1)` ..."
- Meaning: unchanged. F-92 holds the pair order, its test and the prelude's limit. The pointer "(F-380, the meeting rule)" stays right after the merge (C46).

### C9, F-92: keep

No line. One subject. Its evidence is the tests named, and nothing in it is false against its sources.

### C10, F-119: the pass

- Old: "as functional methods of a trait that is not an array, walk reads the number-first two beside `AdditiveGroup`'s `+` on their declared domains (`tests/GenericTraitNumberFirstMethodWalk.fss`), and such a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`)"
- New: "as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252)"
- Meaning: unchanged. Walk's reading of the pair and its test are now in F-252 (C47).

### C11, F-232: the pass

- Old: "(`CodeGen.PLACE_ORDER`; no test, its program test refused by the Meet Rule)"
- New: "(`CodeGen.PLACE_ORDER`, tested where it orders a type's narrowing bridges and a call's finder, F-354; no valid program reaches a tie, so the tie's choice has no test, F-483)"
- Meaning: corrected. The old words said that the place order has no test. `NarrowingBridgeOrderJUTest` and `GenericFinderOrderJUTest` test it. Ground: the review's Part 1, finding 9, which corrected the same words in F-455.

### C12, F-240: keep

No line. Its figures are the commit stage's. Its sentence on a like load and host is what the fact means for the work (question 2).

### C13, F-250: the pass

- Cut: "The library edits that landed with this reading are F-242's (...) and F-59's (...) and `embiggen` typed `BigReduction[\T,T\]`."
- Meaning: unchanged. The sentence was history. F-242 holds the `where` conditions on `SumReduction`'s `distribute` overloads, and F-59 holds the identity fallbacks.
- The search: the sentence's words are only in reports, in earlier passes' files and in the history.

### C14, F-268: keep

No line. One subject, its limits read in the code and marked so, and its rows with their words.

### C15, F-294: keep

No line. "The curator's to decide" is the form that the rule gives.

### C16, F-318 split, its claim into F-486

- Cut and moved into F-486: "Where the pair is valid and the top-level generic function's declared domain lies strictly inside the method's, walk refuses it at load, ... (`...traitMethodPairValid`). A top-level function, plain or generic, more specific than a functional method ... beside a library trait's method it loads (R-1425)." The two refusal tests `GenericInsideTraitMethodReturnRuleWalk` and `GenericInsideTraitMethodRefusedWalk` moved too, with the two detail sections.
- Added: "A top-level function more specific than such a method is refused at load (F-486, a top-level function more specific than a functional method)."
- Meaning: unchanged.
- Added sentence: the pointer. Question 3: without it, a reader takes every valid pair of the subject to load.

### C17, F-325: keep

No line.

### C18, F-333: keep

No line. Its added sentence cites the lines that it reads and changes a choice, decision A's ways.

### C19, F-339: the pass

- Added, before the tests: "Limits, against the one library: at a call among two or more declarations, at a join and at an array literal's element, the checker types a folded quotient as a `QQ` value, not as a numeral, so `k(7/2)` runs `k(x: Any)` beside `k(x: RR64)` (R-1452); and it refuses the fold's `p.0 / d` whose denominator is beyond `ZZ32`'s range, as `1.0 / 3000000000.0` at a parameter of type `Any` (R-1456)."
- Meaning: narrowed by two limits from rows R-1452 and R-1456, which the batch filed after the gather wrote the entry.
- Added sentence: question 2. A worker who sees `k(7/2)` run `k(x: Any)` files no new row.

### C20, F-341: the pass

- Cut: ", for a numeral bound alone, not one inside a tuple (R-1453)" from the body. "Limits" keeps "and in a tuple bound without a type (R-1453)".
- Meaning: unchanged.

### C21, F-350: the pass

- Old: "In microGPT's compiled step, the matrix product's splits make a task object for each arm also at one thread, where none forks, and the step is slower at four threads than at one (F-489, the compiled step's split)."
- New: "Compiled, a group makes a task object for each arm after the first, forked or not, so a split makes them also at one thread (their share of microGPT's step: F-489, the compiled step's split)."
- Meaning: unchanged. The step's figures are F-489's.
- Added sentence: question 2. A worker who adds a grain to the product needs to know that the objects are made at one thread too.

### C22, F-354: the pass

- Old opening: "A comparison of jars cannot show that a change of the compiler left the compiled code as it was."
- New opening: "Two cold compiles of one source by one build of the compiler give the same class files, and no run has compared the compiles of one source by two builds."
- Old: "Two cold compiles of one source by one build give the same bytes, under ...". New: "This holds under ...".
- Old: "Whether compiles of one source by different builds give the same bytes, no run has asked." New: "A change of the compiler makes a second build, so a comparison of jars across it rests on no measurement; the tests are the check that the compiled code stayed as it was."
- Old: "no longer varies between builds (read in the code). So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed." New: "does not vary between builds (read in the code)."
- Cut to the history, a count's earlier values (question 6): the base's 3 of 241 and 33 of 2,194; `832f7d0d91`'s equal classes; probe Y's 16 of 312; `85e5eb1568`'s 3 of 241 and 37 of 2,189. Their two sections left the Detail.
- New evidence: "measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing."
- Meaning: narrowed. "Cannot show" stood on no measurement. The entry now states what is shown, and keeps the tests as the check. Ground: [S58], "4. R-996's measure, before and after"; R-996.
- Added sentences: the "second build" sentence, question 2 (a worker does not compare jars after a change of the compiler); the evidence sentence, question 4.

### C23, F-356: the pass

- Old: "In microGPT's compiled step the product takes about two thirds of the time (F-489, the compiled step's split)." New: "The compiled step agrees in direction (F-489, the compiled step's split)."
- Meaning: unchanged.

### C24, F-358 split, its claim into F-460

- Cut from F-358: "The transaction check was measured in other compiled loops: ... `TxArray`, the checks took 64 % of the time, 14.8 of 23.2 ns an element, ...; P-183 ... took that loop from 20.75 to 8.03 ns an element in one smoke-test timing. In microGPT's compiled step, the checks that remain ... take about 3 % (F-489, ...)."
- Added to F-358: "The transaction check's cost was measured in other compiled loops (F-460, the compiled local's check) and in microGPT's step (F-489, the compiled step's split)."
- Added to F-460, before its smoke-test timing: "Before the change, measured in pairs with the checks removed by a class-path shadow, the checks took 64 % of `TxArray`'s loop over a `ZZ32Vector`, seven checks an element, 14.8 of 23.2 ns an element." The transaction probe's section moved to F-460's Detail.
- Not touched: "Boxing does not explain that distance", the cut that the curator asked for.
- Meaning: unchanged. The 64 % keeps its figures in F-460. P-183's 8.03 ns was already there.
- Added sentences: F-358's pointer, question 1; F-460's 64 %, question 2 (it is the measured cost that P-183 removes).

### C25, F-364: the pass

- Cut: ", and the flat program has no clause-form sum (F-59)". Question 6; F-59 holds it.
- Meaning: unchanged.

### C26, F-368: keep

No line.

### C27, F-372 split, its claim into F-483

- Old: "(`OverloadingChecker.lowerByReceiver`); elsewhere too the checker orders a self-typed trait's dotted method by its plain receiver, ... (`OverloadingChecker.plainReceiver`; `compiler_tests/XXXSelfTypedDottedReceiverRefused`), ...; a comprising trait's dotted method is still ordered by its self type (R-1438)."
- New: "(`OverloadingChecker.lowerByReceiver`; elsewhere, F-483, a dotted method's signature in the overloading check)."
- Meaning: unchanged. F-483 holds `plainReceiver`, the test and R-1438.

### C28, F-376: the pass

- Old: "no run reaches such an arm on either path". New: "no compiled run reaches such an arm".
- Meaning: corrected. Walk runs the generic `bool` arm, as the same sentence says.

### C29 and C46, F-380, with F-485 merged in

- Old: "Where no type reaches, the results of a join meet by one rule: numerals alone at their narrowest default; else the typed results' join, where each numeral converts into it; else the numerals' default, where each typed result's type is a subtype of it, not only one that converts into it."
- New: "Where no type reaches, the results of a join meet by one rule, which also meets a type parameter's arguments (F-73), a tuple argument's elements at a tuple parameter type and an array literal's elements: at the narrowest of the typed values' types, the numerals' default and their coercion targets, among those that each typed value is substitutable for and each numeral converts into. So numerals alone meet at their narrowest default. A tie of a float numeral's conversions, as 2.5's into `QQ` and `RR64`, is read as `RR64`, so `k: ZZ32` beside `2.5` meets at `RR64` in a join and in an array literal; at a type parameter that a typed value fixes beside the numeral, the union instance stands and the value stays unconverted (R-1444). Where the rule finds no type, each numeral takes its default beside the typed results, also in an array literal, so as a `typecase` selector a `String` beside `1` reaches the `ZZ32` clause (`compiler_tests/TypecaseSelectorNumeralBesideValue`). Typed values alone meet by the rule too in an array literal and at a type parameter, so a `ZZ32` and a `ZZ64` meet at `ZZ64`, since a numeral coercion's domain excludes every type but a numeral type (`CoercionOracle.rejects`). A folded quotient of integer numerals in a join is typed as a `QQ` value, not met as a numeral (R-1452). The rule holds against both libraries at a join, and against the one library at a tuple argument and an array literal."
- Cut: "A type parameter's numerals meet by the same rule (F-73)." The rule's sentence holds it.
- Cut: "Where neither the typed results' join nor the numerals' default holds them, each numeral takes its default beside the typed results, also in an array literal, so as a `typecase` selector `k: ZZ32` beside `2.5` reaches a clause of the numeral's default (`compiler_tests/TypecaseSelectorNumeralBesideValue`)." It was false for `k: ZZ32` beside `2.5`. The test's own program is a `String` beside `1`.
- Tests added from F-485: `PairOrderNumeralsOfTwoDefaults`, `InferTupleMixedWidthsOneLibrary`, `ArrayLiteralTypedElementsMeet`. Detail added: `rung-checker-numerals-meeting/REPORT.md`, "What changed and why".
- `merge F-485 into F-380`: F-485's pointers become F-380's. No entry pointed to F-485.
- Meaning: corrected. The three steps were the rule before rung N's fallback in `numeralMeeting`. Ground: [S12], row R-1373; rows 1373, 1444 and 1452.
- Added sentences: the tie, R-1444, typed values alone, R-1452 and the libraries' scope. Question 1 for each: they replace F-485, which held them, and keep its rows. R-1452: question 2.

### C30, F-433: keep

No line. It holds R-470's walk half and the choice by bounds word for word, which is why F-486 drops them (C47).

### C31, F-436: the pass

- Old opening: "The code generator's bridges at a narrower return type: a narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it at the type's own static parameters, and an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows."
- New opening: "The code generator writes bridges by which a class answers at an inherited method's descriptor whose return type a declaration of the type narrows." The two old claims open the body, word for word.
- Added: "Evidence: observed in the tests named, and read in `CodeGen`."
- Meaning: unchanged.
- Added sentence: the evidence, question 4.

### C32, F-443: the pass

- Old: "; and `m[:] := n` on two matrices ... (R-1435; its cause, F-490, the dispatch through a later supertrait)."
- New: "; `m[:] := n` on two matrices ... (R-1435; its cause, F-490, the dispatch through a later supertrait); a call of a generic type's generic functional method whose own static argument names one of the type's static parameters (R-1436; F-474, the generic functional method's call); and a generic function whose body is `cast[\T\](())`, whose class fails the JVM's verification as it loads (R-1459). A run gives another value where an object reaches a trait's more specific overload through a supertrait not its first: it runs the wider body (R-1457; F-490). MicroGPT's three programs stop at such walls (F-491, the programs' compiled walls)."
- Added to the checker's refusals: "a call of a generic type's generic functional method whose receiver's static argument names one of the method's own static parameters (R-1458; F-474);"
- Detail added: r1435's "3. The cause, traced", r1436's "For FACTS" and unboxed-store's "6. Found on the way".
- Meaning: widened by four departures from their rows, which were filed after the landing. R-1459 is named by its row, since F-494 is removed (C55).
- Added sentences: each pointer, question 1; each answers where a reader of this list looks.

### C33, F-448: the pass

- Added: "A folded quotient of integer numerals as an element is typed as a `QQ` value and not converted, so `b: RR64[2] = [1/2 1]` is refused (R-1452)."
- Meaning: narrowed by one limit from R-1452.
- Added sentence: question 2.

### C34, F-450: the pass

- Old: "C4 itself carries decision D's sized form (F-58), whose views are a chain (`view`, `next`), its Adam a top-level function and its training loop `Gpt`'s method `train`."
- New: "C4 itself carries decision D's sized form, whose views and Adam differ from this copy's (F-487, decision D's programs)."
- Meaning: unchanged. C4's form moved into F-487.

### C35, F-453: keep

No line.

### C36, F-455: the pass

- Old: "has no such tie, also at a dotted method whose one parameter has a tuple type, since". New: "has no such tie, since".
- Old: "The checker refuses such a program (`compiler_tests/XXXMeetRuleDottedTupleParamRefused`), so no valid program reaches a tie, and the tie's choice has no test; the place order itself is tested where it orders a type's narrowing bridges and a call's finder (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`; F-354)."
- New: "No valid program reaches a tie, so the tie's choice has no test (F-483, a dotted method's signature in the overloading check); the place order is tested where it orders a type's narrowing bridges and a call's finder (F-354, the code generator's byte orders)."
- Cut from the Detail: "the tie's test refused, `.../rung-checker-overloading-forms/REPORT.md`, "R-1382"". F-483 cites it.
- Meaning: unchanged.

### C37, F-456: the pass

- Old: "The call makes its instance table, a `BAlongTree`, afresh at the call itself (...), ... so every call misses and instantiates its callee through `RTHelpers.loadClosureClass`'s slow path: ... (`InstantiatingClassloader.java:110`, `:261`). In microGPT's compiled step, C4's row views' `[:] :=` make about 240 such calls a step, ... took 21 % off C4's step at one thread and 14 % at four, and nothing off C5's, ... (F-489, the compiled step's split). The table made at each call is the code generator's gap (R-1460)."
- New: "The call makes its instance table afresh at each call, so every call misses (R-1460); its share of microGPT's step: F-489, the compiled step's split."
- Cut from the Detail: the microgpt-compiled report's "5. The lookup defect".
- Meaning: unchanged. R-1460 holds the cause, and F-489 the share.

### C38, F-474: the pass

- Old: "the compiled checker drops the call's one overloading: `STypesUtil.isDynamicallyApplicable` substitutes ... (`scala_src/useful/STypesUtil.scala:1193-1204`). The call then names a template of the calling component at its own argument only, and dies 'Unable to read serialized data for' it, within one component as across components, on both libraries (R-1436)."
- New: "the call dies at run time, within one component as across components, on both libraries (R-1436)."
- Old: "the checker refuses the call, '… is not applicable to an argument of type …', where walk runs it (R-1458; the probe's `XXX` test, ...)." New: "the checker refuses the call, where walk runs it (R-1458)."
- Old: "The two captures observed ...; the substitution read in the code." New: "The two calls observed ...". Old Detail "the captures" became "the two calls".
- Meaning: unchanged. The rows hold the cause and the messages.

### C39, F-477: keep

No line.

### C40, F-478: keep

No line.

### C41, F-479: keep

No line.

### C42, F-481: the pass

- Cut: "; it no longer stores the error over `this` and calls `InstantiatingClassloader.eep`, which threw 'Second classloader detected!!' with the monitor held, so the program saw 'IllegalMonitorStateException'". The code before the fix goes to the history.
- Meaning: unchanged.

### C43, F-482: the pass

- Old: "at load; it was a constant naming the parameter where the parameter stood in a tuple, as `ReadableArray1`'s `asString` calling `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2616-2627`), 'NoClassDefFoundError: T$RTTIc'. The library's text is unchanged."
- New: "at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2616-2627`)."
- Meaning: unchanged.

### C44, F-483: the pass

- Added before the tests: "Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`."
- Meaning: unchanged. It is now the one home of the self-typed receiver's clause (C27).
- Added sentence: question 4.

### C45, F-484: the pass

- Old: "and walk no longer reads a later field's value". New: "and walk refuses such a program at load".
- Added: "Evidence: observed in the tests named."
- Meaning: unchanged. F-416 holds the scope in which a member is checked, so there is no merge.
- Added sentence: question 4.

### C47, F-486 split, its claims into F-252 and F-258

- Old opening: "Under walk, the load check refuses a top-level function more specific than a functional method, reads two generic traits' functional methods, a generic trait's functional method beside a plain declaration and F-bounds by their declared domains, and a written static argument chooses among equal domains by bounds."
- New opening: "Under walk, the load check refuses a top-level function, plain or generic, more specific than a functional method of a trait in the same component."
- New body: F-318's two sentences (C16), and R-1425, R-342 and R-1446 with their words. A "How it works" sentence names `traitMethodPairValid` and `topLevelInsideFunctionalMethod` through `refuseTopLevelInsideMethod`, which runs after every other reading of a pair. Evidence and tests follow.
- Moved to F-252: walk's reading of two generic traits' functional methods (`tests/GenericTraitNumberFirstMethodWalk.fss`), and of a declaration without static parameters beside a generic trait's functional method, the self type on either side (`tests/ExclusionSelfTypeScalarRightWalk.fss`). F-252's opening: "or one beside a generic trait's functional method" became "or a declaration beside a generic trait's functional method", so that it covers them.
- Moved to F-258: the F-bound read at an object and at each of its supertypes (`SymbolicType.boundAtLeaf`), with its three tests. "So `RR64` no longer excludes it" became "so `RR64` does not exclude such a `T`".
- Cut: the written static argument's choice by bounds and R-470's walk half (F-433 holds them), the `bool` unification (F-376), and the instance at an own static argument (F-474).
- Cut to the history, a bare list: "Limits: R-1367's `opr` half, R-1393, R-1394, R-1395, R-1360, R-1445 and R-1446, each with its expected failure." R-1446 stays with its words. F-376 holds R-1367, F-250 holds R-1395 and F-474 holds R-1445. Another entry holds R-1393. R-1394 and R-1360 leave FACTS (below, "Not in owed.md").
- Meaning: unchanged for each claim. Each now stands in the entry that owns its question.
- Added sentences: F-486's limit R-1446, question 2 (a worker who meets such a pair loading files no new row); "How it works", question 3; the evidence, question 4. In F-252, the two moved sentences, question 3: without them a reader of F-252 takes walk to refuse those pairs. In F-258, the moved sentence, question 3, for the same reason.

### C48, F-487: the pass, with C4's form from F-450 and the programs' form from F-58

- Old opening: "C4 and the APL program carry decision D's sized array types: under walk their quick and full checks pass with today's values, and under the compiled checker against the one library C4 has no error site and the APL program one, with no declaration stopped."
- New opening: "C4 and the APL program carry decision D's sized array types, and under walk their quick and full checks pass with today's values."
- Cut: "The checker (F-58's command): C4 0 sites, 0 stopped; the APL program 1 site ... 0 stopped." and the limit "behind R-1441 nothing of the APL program's step and Adam is checked". F-58 holds both. In their place: "The compiled checker's sites: F-58, the programs' error sites."
- Cut: the limit "no compiled run was measured". It became false after the landing, when two probes compiled and ran all three programs. In its place: "The compiled runs: F-491, the programs' compiled walls."
- Added from F-450: "In C4 the views are a chain (`view`, `next`), Adam is a top-level function, and the training loop is `Gpt`'s method `train`."
- Added from F-58: the vocabularies' index and ring bounds and their sized declarations, and the loaders' unsized `parseRow` and `numbersOf` (P-87, a loader's line).
- Evidence: F-58's command `f58.sh` left with the sites. The kind is now in words: "observed in runs of ...".
- Meaning: corrected by one limit made false. Otherwise unchanged.
- Added sentences: C4's form, question 2 (a worker who edits C4 needs its shape); the two pointers, question 1; the moved sentences, question 1 (they leave F-58 for this entry).

### C49, F-488: the pass

- Old opening ends: "the pure-Java step, and longer at four threads than at one." New: "the pure-Java step."
- Meaning: unchanged. The four-thread times stay in the body.

### C50, F-489: the pass, with F-11's claims (C1)

- Cut: "A scratch leaf for `mul`, which runs small blocks as sequential loops in the recursion's order of additions, gains on both paths and changes no value (the report's section 8)." It is an unlanded patch's run, and its detail section left with it.
- Old: "Of the bytes allocated, about 40 to 50 MB a step, number boxes are 53 to 61 %, ..."
- New: "Of the bytes allocated, about 52 MB a step in C4 and 39 MB in C5, number boxes are 53 and 61 %, about 20 to 30 MB a step, ... A second probe's recordings of the same programs gave box construction 9 and 15 % of the samples and number boxes 52 and 61 % of the bytes. Most boxes escape: the product passes six boxed `ZZ32` indices into each call of its two closures, and each split's task object holds them (inferred from the sampled frames and classes; no inlining log read). The whole cost of boxing, with the allocation inlined into its callers, is larger than the construction's share, and sampling cannot separate it (inferred)."
- Evidence and Detail add the second probe: `perf-probes/unboxed-store/run.sh <tree> jfr` at `f3a61e53ab`, and `unboxed-store/REPORT.md`, "4. The measurements".
- Meaning: corrected in one figure, the bytes a step. Otherwise unchanged.
- Added sentences: each moved from F-11, question 1 (F-11 no longer holds them).

### C51, F-490: keep

No line.

### C52, F-491: keep

No line.

### C53, F-492: the pass

- Old: "crashes, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null' (R-1063)". New: "crashes (R-1063)".
- Meaning: unchanged.

### C54, F-493: the pass

- Old: "refused, 'Could not determine all parameter types of function expression.' (R-1441)". New: "refused (R-1441)".
- Meaning: unchanged.

### C55, F-494: removed

- `remove F-494`. Every claim is R-1459's. Two of them contradicted the row: "Compiled against the one library" (the row gives the prelude too) and "walk was not run on it" (the row gives walk's run).
- The search before the removal: `facts-extract.sh 'F-494+'` and `git grep -F 'F-494'` find one line outside the record and its history, `explorations/coordinator/INDEX.md:798`. INDEX is not one of my homes, so I did not change it. Its repoint to R-1459 is left for the coordinator.
- F-443 now names R-1459 (C32).
- Meaning: unchanged. The row holds the defect.

### C56, F-495: keep

No line.

### C57, F-496: keep

No line.

### C58, P-17: cut only

- Old: "In Java models of microGPT's three array kernels, the dot product, the matrix product and the row lift, boxed elements cost 2.6 to 6.5 times `double[]`, and in microGPT's compiled step box construction takes 10 to 15 % of the sampled time and the boxes are about half of the bytes allocated (F-11 holds the measurements)."
- New: "In Java models of microGPT's three array kernels, the dot product, the matrix product and the row lift, boxed elements cost 2.6 to 6.5 times `double[]` (F-11 holds the measurements)."
- Why: the compiled step's figures moved from F-11 to F-489 (C1), so "(F-11 holds the measurements)" no longer held for them. The cut keeps the sentence true with the fewest changes, by his rule of 2026-10-31.
- Decision, before and after: unboxed doubles and arrays of unboxed doubles are required. Unchanged.
- Reason, before and after: a language meant for high performance cannot box its numbers. Unchanged.
- Reach, before and after: the code generator's numbers and arrays of doubles; how arrays store doubles is P-84's. Unchanged.
- Requirement, before and after: unboxed doubles, and arrays of them. Unchanged.

### C59, F-342: the pass

- Added: "Against the one library it accepts such a numeral, written or folded, as an operand of `RR64`'s `+` or prefix `-`, as `(1.5 TIMES 10^400) + d` for `d: RR64` (R-1449)."
- Meaning: narrowed by one limit from R-1449.
- Added sentence: question 2.

### C60, P-185: cut only

- Cut: "The compiled checker refuses the element-type form (R-1410)." It is false since R-1410's fix, `3b3156b10` (F-448).
- Decision, before and after: an array literal's written static arguments may give its element type alone, or the array type's whole list where its lower bounds and sizes match the literal's. Unchanged.
- Reach, before and after: walk and the compiled checker. Unchanged.
- Requirement, before and after: walk and the compiled checker are to accept the same forms. Unchanged.

## The fix round

The sections above give the first round's words. Where the fix round changed a line, this section gives the words that now stand. `record.apply` now holds 46 entry lines: the 42 of the first round, and F-257, F-433, F-491 and F-496, which the check's corrections add.

### The check's failures in my homes

- **C19, F-339 (fidelity).** "at a call among two or more declarations, at a join and at an array literal's element" became "at a call among two or more declarations or at a type parameter, as `two(7/2, 2.5)` for `two[\T\](a: T, b: T)`, at a join and at an array literal's element", as row 1452's notes give it. Meaning: the limit is wider by the type parameter's case, which is the row's.
- **C22, F-354 (fidelity).** The opening is now "Two cold compiles of one source by one build of the compiler give the same class files." The first round's "A change of the compiler makes a second build, so a comparison of jars across it rests on no measurement; ..." became "Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was." Probe Y's section is back in the Detail. Meaning: narrowed to what is shown, with probe Y's comparison kept as a bounded measurement.
- **C32, F-443 (fidelity).** R-1457's sentence now keeps its condition: "Where an object reaches a trait's more specific overload through a supertrait not its first, a call that reaches the object at the wider declaration's method, a dotted call through the wider trait or a functional call from another component, runs the wider body and gives another value (R-1457; F-490)." Meaning: the departure is narrowed to the row's condition.
- **C46, F-380 and F-73 (subject).** F-380: "; at a type parameter that a typed value fixes beside the numeral, the union instance stands and the value stays unconverted (R-1444)" became " (a type parameter's case: F-73)". "Typed values alone meet by the rule too in an array literal and at a type parameter, so ..., since a numeral coercion's domain excludes every type but a numeral type (`CoercionOracle.rejects`)" became "Typed values alone meet by the rule too in an array literal, so a `ZZ32` and a `ZZ64` meet at `ZZ64`: a numeral coercion's domain excludes every type but a numeral type (`CoercionOracle.rejects`), so `QQ`, which numeral coercions reach, is not read as narrower than `ZZ64` (a type parameter's case: F-73)". The reason now follows the report's row R-1379. F-73: "Where the rule finds no type, each numeral takes its default beside the typed value." is cut, since F-380 holds it. Meaning: unchanged; each claim has one home.
- **C47, F-486 (fidelity, subject).** "since walk checks a program's operator against the library's only on an empty cache (R-342); a top-level function that overlaps ... loads (R-1446)" became a separate sentence: "Walk checks a program's declarations of a library operator's name against the library's only where the program declares two or more of that name, and only on an empty cache (R-342)." R-1446 moved to F-252: "Within one component, walk still loads a top-level function that overlaps a self-typed trait's functional method, with neither more specific and no declaration at their meet, which the Meet Rule refuses (R-1446)." Question 2 keeps it.
- **C47, F-433 (fidelity, the lost bound).** "the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`; `tests/ReflectTest.fss:175`), which no tuple type meets" became "the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`): `tests/ReflectTest.fss:175` writes `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]`, a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`)". Meaning: unchanged; the ground is back.
- **C47, F-257 (coverage).** "two declarations with static parameters of their own (F-252)" became "two declarations with static parameters of their own, two generic traits' functional methods, and a declaration without static parameters beside a generic trait's functional method (F-252)". Meaning: unchanged; the list is complete again.
- **C48, F-487 (fidelity).** The evidence adds "C4's form read in its source (`explorations/run-c4/src/MicroGptFlat.fss:45-47`, `:68`, `:82`), and the vocabularies' declarations in `FlatArrays.fss` and `FlatArrays2.fss`". Meaning: unchanged.
- **C52, F-491 (direction).** The messages of R-1435 and R-1436 are cut to their rows. "C5 stops at" became "C5 dies at". Meaning: unchanged.
- **C57, F-496 (direction).** "refused at name binding, 'Variable 'shared' not found.', since the one library declares a function `shared` (`Library/FortressLibrary.fsi:45`) beside the program's exported variable: R-343's collision, which walk meets too" became "refused at name binding by R-343's collision of an exported variable with the library's `shared`, which walk meets too". Meaning: unchanged.
- **C1 (`PLAN.md:128`) and C55 (`INDEX.md:798`)** are the routing writer's, by the check's corrections.

### The cold reader's points, fixed

- F-11: the small loop's result is now in the past tense, "observed while the prelude declared the number types as traits". "no test checks them" became "no test checks the loop's boxes or the models".
- F-489: "1.7 % and nothing in C5" became "in C5 1.7 % of the samples and nothing of the step by difference". "the programs carried F-488's vocabulary lines" became "each program ran with a one-line change to its vocabulary that took it past its compiled wall (F-488, F-491)".
- F-488: the same words for its vocabulary line.
- F-350: "wherever it is declared" became "wherever in the component it is declared", as its next sentence bounds it.
- F-460: "the way that he chose" became "the way that the curator chose for P-183, way 2, gives such an access the plain cell access, and the worker kept the check because the variant without it never ended". Source: `rung-compiled-transaction-numerals/REPORT.md`, "R-641: ...", "The last clause departs from way 2".
- F-58: "reported in the object `Gpt` (its step) and in `adam`" became "one place reported from two declarations, the object `Gpt` (its step) and `adam`". "decision D's programs" became "the programs of decision D (P-87)".
- F-487: "decision D's sized array types" became "the sized array types of decision D (P-87)". "(P-87, a loader's line)" became "the loaders are part of the model programs, and P-87 lets a worker fix one of their lines without a diff first", P-87's own words.
- F-450: "four more edits ... are needed to reach no site" became "the copy carries four more edits of its vocabulary and loaders, not about sizes, which it needs to reach no site".
- F-364: "first checks the call as written, where the big operator typed alone has an instance" became "... but only where ...", as `rung-static-argument-inferred/REPORT.md` gives it ("Where the big operator typed alone has an instance ..., the call is checked as it is written").
- F-73: "meet as a type parameter's arguments do" became "meet by the same rule".
- F-455: "is not bridged to where it is the only candidate" became "is not made a bridge's target, even where it is the only candidate".
- F-483: "meets the Meet Rule for dotted methods, 'Invalid overloading ...'" became "is refused by the Meet Rule for dotted methods, ...".
- F-252: "read on either side" became "read on whichever side of the pair the method stands", as the skeptic's finding 1 gives it. The first step's reading of two instances of one generic object is now said to be part of that step.
- F-258: "such a pair one of whose declarations has a `where` clause" became "a pair whose domains exclude read whole and one of whose declarations has a `where` clause", as F-252 gives R-787.
- F-341: the run of appositives became "..., outside the coercion, and so does a folded quotient of integer numerals, ...".
- F-380: "So, where no type reaches" lost its "So".
- F-474: "names one of the type's static parameters" became "has the name of one of the type's static parameters", with the example's `c` said to be also the name of `Blocks`' own static parameter, as row 1436 gives it; the same for R-1458. "keep a call's arguments that are already the schema's every one" became "leave a call as it is where it gives all of the schema's static arguments". "such a call that writes" became "a call of such a method that writes".
- F-481: "which passes once R-1300's factory is fixed too" became "which passes with R-1300's factory fixed too, as it now is". Climb batch 40b fixed R-1300.
- F-492: "the disambiguator stops at a grammar declaration" became "the disambiguator does not walk into a grammar declaration", the contrast that row 1063 makes.

### The cold reader's points, left, with the reason

- Undefined terms ("finder", "tuple-joining bridge", "override bridge", "principal member", "template gap", "the numeral's four numbers", "P-45's positional rule", `HasRank`, "scratch tree", "class-path shadow", the premises of existential reduction, "wall"): "What an entry is" keeps a term that the skills lack out of the entry. Each is under "Terms".
- Handles ("rung N" in F-58, "array decision A, way A4" and "probe 1" in F-18, "forks M1 and M2" in F-372): text that this landing did not touch, whose referents the entries' sections hold. They are listed under "Terms" for the consolidate run.
- F-11's "the prelude's `import java` alias", F-436's "at the type's own static parameters", F-350's dotted call, F-339's own-type limit, F-59's compiled path, F-342's "P-174's four numbers", F-443's R-995, F-493's `(r)` example: no source that I read settles them, and the text was not changed by this landing. F-493's example is the report's own (`apl-compiled/REPORT.md`, "2. Wall 1"). They keep the current words.
- P-17's scope and "is P-84's decision", P-185's state under walk: a change of a POSITIONS entry beyond the sentence that the tree made false is held for the curator (his rule of 2026-10-31). They are under "Questions for the curator".
- The cold reader's conflicts with the skill (F-486, F-341, F-481 and F-443): the entries are the newer text. They are under "For the skill writer".

## Not in owed.md

- F-489, the bytes a step: "about 40 to 50 MB a step" became "about 52 MB a step in C4 and 39 MB in C5". The report gives 52 and 39 MB ([S1], "Allocation (sampled weight)": "about 52 MB per C4h step and 39 MB per C5h step"). Both figures lay outside "40 to 50". I wrote the entry whole (C1, C50), so the pass's scope check applies.
- F-486, the bare list of limits (C47): R-1394 and R-1360 leave FACTS. No other entry names them. Their subjects, a `where` clause dropped at a redeclaration and a getter called with parentheses, are not F-486's, and their rows hold them. A worker on walk's overloading or getters finds them in the ledger.
- F-252's opening (C47): "or one beside a generic trait's functional method" became "or a declaration beside a generic trait's functional method", so that it covers the two pairs moved in.
- F-380's example (C29): the test `TypecaseSelectorNumeralBesideValue` was described as `k: ZZ32` beside `2.5`. Its program is a `String` beside `1` (read in `ProjectFortress/compiler_tests/TypecaseSelectorNumeralBesideValue.fss`).
- F-354: "no longer varies between builds" became "does not vary between builds", the present.
- F-474: "the two captures" became "the two calls", since the entry no longer defines a capture.
- F-58: "C4 itself, its arrays all sized, has none, as the probe's sized copy of C4 had (F-450, ...)" cut, since it restated C4's count (C6 named the other sentences only).

## For the skill writer

- `.claude/skills/fortress-repo/references/interpreter.md:90`: "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function." F-486 says that walk refuses such a function, plain or generic, within one component, whatever the trait's static parameters (R-1385 fixed by climb batch 40b's rung W1). Only beside a library trait's method does it load (R-1425).
- `.claude/skills/fortress-repo/references/interpreter.md` ("What walk checks", the bullet on R-1384): says that `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8. F-341 says it answers the `RR64` 8.0 (`tests/NumeralAtFnExprReturnWalk.fss`).
- `.claude/skills/fortress-repo/references/compiler.md` (its R-1300 passage): says that R-1300's program can die at run time with `IllegalMonitorStateException`. F-481 and F-443 give R-1300 and R-1426 as fixed, the first error passing with its own class and message.

## Terms

- "decision D": F-58, F-450, F-487. The curator's decision on the model programs' sized array types (P-87). The entries use it as a name.
- "own generic": F-252, F-318, F-486. A declaration with static parameters of its own, as F-252 defines it.
- "task object": F-350, F-489. The object that the compiled path makes for an arm of a parallel group.
- "the one library": many entries; its definition belongs in `fortress-repo`.
- "finder", "tuple-joining bridge", "override bridge": F-354, F-436, F-455. The code generator's bridge kinds.
- "principal member": F-376.
- "template gap", "`Id` gap", "`Expr` gap": F-492, F-493.
- "the numeral's four numbers": F-341, F-342.
- "P-45's positional rule", `HasRank`: F-119.
- "scratch tree", "class-path shadow": F-11, F-358, F-460, F-488, F-489.
- "the existential reduction's first premise": F-258.
- "wall", used for run-time deaths and checker refusals beside `compiler.md`'s narrower sense: F-443, F-488, F-489, F-491.
- Handles in text that this landing did not touch: "rung N" (F-58), "array decision A, way A4" and "probe 1" (F-18), "forks M1 and M2" (F-372).

## Decisions not taken

- F-250 (C13): I cut the sentence by question 6. The alternative was to reword it to what rests on the reading now, as "The library's `where` conditions on `SumReduction`'s `distribute` overloads check by this reading (F-242)". I did not find in the sources that `embiggen`'s type or F-59's fallbacks rest on this reading, so a reword would say more than its ground.
- P-17 (C58): the cut keeps the Java models' figures, 2.6 to 6.5 times. The alternative was to cut them too, since F-11 holds them. That would leave the reason without its measured premise.
- F-73: its sentences "Where the rule finds no type, each numeral takes its default beside the typed value" and the R-1444 sentence now restate F-380's rule. The alternatives: cut both to F-380's pointer, or keep them. I kept them, since owed.md names only the pair-order clause.
- The entry at FACTS.md:282, F-257: left in the first round; the fix round made the change, by the check's correction (above).
- INDEX.md:798 names F-494 (C55). INDEX is not one of my homes. The alternatives: the routing writer repoints it to R-1459, or the coordinator does.

## Questions for the curator

- P-17: a fresh reader could not tell its scope. Does "unboxed doubles" mean `RR64` only, or the other number types too, and in which places (locals, fields, parameters, returns)? Does "How arrays store doubles, as `double[]`, is P-84's decision" mean that P-84 decided `double[]`, or that the choice is P-84's to make? The entry keeps its words until he answers.
- P-185: "Walk and the compiled checker are to accept the same forms" does not say whether walk accepts the whole-list form today. Should the entry say what walk does now, or point to the fact that holds it? The entry keeps its words until he answers.
