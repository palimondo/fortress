<!-- The entries writer's report for climb batch 39d's record landing: for each change of owed.md whose writer is entries, what was written, its meaning and the sentences it adds, then the five sections that the later stages read. -->

# The entries writer's report, climb batch 39d

The files, in this folder:

- `record.apply`: 25 entry lines. They are 24 FACTS entries rewritten and 1 new FACTS entry, `F-?1`, last in the file under `## Landed semantics`. The file also holds 1 merge, F-471 into F-294. Each block has its provenance line, commit `f7f7f7edc`.
- `rows.rewrite`: rows 996, 1064 and 1067. No row's status changes.
- `clean.txt`: the 25 new entry lines. `F-?1` stands for the new entry's number, which `record.py` gives it.
- No `cut-only.txt`: no change of this run touches POSITIONS.

I could not run `record.py`, `ledger.py`, `skills-lint.py` or any `python3`, `awk` or `git clone` in this session: each call needs an approval that this session does not get. So no dry run of `record.apply` was made; `checks.sh` runs it. I checked by hand:

- Each entry line has one provenance line, and each `from` heading is a heading of its file (read with `grep -n '^#'`).
- Every new test, file and section that an entry cites exists in the tree (`git ls-files`, `grep`): the `AsIfAbstract*` tests, `XXXSizeAsValueTooLargeRefused`, `XXXNumeralTypeParameterRefused`, `XXXCondExtendValueParamsCompiled`, `XXXNumberTypeAsValueCompiled`, `NumberTypeAsValue*RefusedWalk`, `XXXExitWithoutEnclosingLabel`; `type-annotation.tex`, "Type Assumption"; `label.tex`, "Label and Exit"; `try.tex`, "Try Expressions"; `exceptions.tex`, "Information of Exceptions"; `objects.tex`, "Object Declarations"; `typecase.tex`, "Typecase Expressions", box `revival-typecase-names`; `traits.tex`, "Method Declarations", lines 695-708.
- `changes.tex:7278-7280` holds the `BottomType` clause of C4. `CodeGen.java:1323` holds `PLACE_ORDER`.
- No pointer to F-388 or F-395 in FACTS, POSITIONS, PLAN, the review queue or the skills means the claim that moves to `F-?1` (`git grep`). No entry outside F-294 and F-372 points to F-471, and both new lines drop it. No entry points to F-468's moved claim.
- Row 996's notes are about 680 characters by my count; the limit is 700. Please trust `ledger.py check` over my count.

## The fix round

Each failure of `check.md` and `mech-1.md`, and what I did. The sections below give the first round's text; where the fix round changed it, this list holds the new text, and each "Meaning" line below stays true.

- **mech-1.md, `record.py apply`, and C20, F-388, form.** Line 51 read `- F-388**The ...`. Fixed: `- F-388 **The ...`. The file was refused whole, so `checks.sh` must apply it again.
- **C19, F-382, fidelity.** As corrected: "Limit: a name that names no type beside an element written as `name: Type`, as `x` in `(x, k: ZZ32) =>`, is read as a binder without a type, so neither path refuses it statically (R-1418); the code generator and walk's run then stop at the clause (R-964)." The text's rule now reads "an element written without `name:` before its type is a type" (the cold reader read "with an identifier" two ways).
- **C28, F-294, fidelity.** As corrected: "The note beside the rule lets a declaration at a wider parameter type satisfy the api's, where the api declares one of that name whose parameter type covers it; the text states this for top-level functions only, though the note says that it applies to methods too. The compiled check matches a method's header exactly, and whether the text states the note's rule for methods is the curator's to decide (fork A1 of `coordinator/CLIMB-BATCH-39.md`; R-1348 and R-834 hold the same question for the return type)." My first sentence said that the note says nothing of methods; that was false (`source-code.tex:381-390`).
- **C39, row 1064, fidelity.** As corrected, the notes' added words: "... which item 592 did not weigh; climb batch 39d's review weighed it against the Working Draft's types-only clause, and the answer stands on the revised grammar's binder `x: T` (`typecase.tex:73`) and climb batch 33's refusal of the bare arm (`18240c9d85`)". I could not run `ledger.py note 1064 TEXT --check`; by my count the notes are about 640 characters, under 700.
- **C79** is the routing writer's.

The cold reader's passages, in the entries that I wrote (F-372 is a citation-only change and stays as it is):

- F-240: "the file times of the gate's log" now names them: "Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage." (the commit stage's provenance; the review, section 6). The batch-16 detail now reads "Detail, for how load lengthens a stage: ...". Left: "the last landed gate" in the title; it is the count entry's form, which the commit stage rewrites at each gate.
- F-227: "A closed trait is one whose `comprises` clause lists its types." added; the opening now says "by the union of those of its listed types" (rung-checker-bounds `REPORT.md`, section 1: `normConjunct` builds a union from the clause); "Below a union" is now "In a subtype test against a union". Left: "beside a declaration on the closed trait", "the array family" and "ground": the sentences are unchanged by this landing, and the report section that the entry names holds them; "ground" goes to "Terms".
- F-232: "Two kinds of value that nodes hold" and "neither of the two kinds of value named next". "makeAST" and "PLT" go to "Terms".
- F-255: "it" is now "the provider"; the value parameters' sentence now says what is refused and that the `XXX` test is a program rightly refused (its `.test` file). Left: "provider", "readings", "instantiation exclusion" and the other checker names, to "Terms"; the list of `XXX` tests, whose files each say what they assert.
- F-266: "a gap of the implementation (R-405)" (R-405's class) and "stops the checker with a Java exception (R-1032)" (F-370's words).
- F-273: "which bounds the run-time instance"; "The compiled path's departure is an open defect: it gives the rule's instance only where ...". Left: the POPL 2019 rule and what P-48 decided; the entry points to P-48 and its detail, and the rule is a term ("Terms").
- F-294: the draft note is "the Working Draft's hidden draft note on the export rule" (`source-code.tex:445-449`); "so the text is to state that exception to the rule's "same header" (R-844)" (R-844's notes: "the check stands and the text is to state the exception"); "(R-1417, its repair a sentence of the text)"; the siblings sentence as in C28 above. "fork" as a batch's decision branch goes to "Terms".
- F-325: "The code generator refuses the other partial calls, 'Can't compile ...', among them:" (R-818, R-1216, R-1217 and R-1251 are each the code generator's). Left: R-919, whose pointer already says what walk does; the row holds the gap.
- F-342: "and, with the one library, `(1/256).asRR64` is `QQ`'s". Left: the four numbers, to "Terms".
- F-350: "splits into two halves, passed as a call's two arguments". Left: "on either path" for microGPT's vectors: no source that I read settles it under the compiler's prelude; question below.
- F-354: "a pair that the checker wrongly accepts, contrary to the rules of overloading"; "a result that depends on a remaining order, such as a class's bytes, can come and go between builds".
- F-368: Left: the opening's "else at the narrowest type", since the join is the body's further condition and an opening holds no limit; "paste" and "horizontal elements" go to "Terms".
- F-417: "each name written as `name: Type` binds to its element". Left: "the pattern's one name": the source (`rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2) says only "keep the single-name binding of the whole value elsewhere"; question below.
- F-468: "the bytecode label"; "A `finally` clause still runs while an exception escapes, and if it throws, its own exception leaves the `try`."
- F-469: "from the single abstract declaration of its name that has as many parameters and no static parameters of its own and that the types ...".
- F-470: "an uncaught exit with no enclosing label block".
- F-?1 and F-395, "singleton": F-?1 now reads "a number type has many values, so its name denotes no value, though the libraries declare it as an object without value parameters (read)", so both entries use "singleton" for the declaration form. F-?1 adds "The compiled checker refuses `FlatString`'s name with the one library by the same test, which no run shows." (rung C's `REPORT.md`, section 1, R-1082). The placeholder `F-?1` is numbered by `record.py`.
- F-140: Left: "a `ZZ32` where it is a size"; the sentence is P-40's and P-173's reading and no source that I read settles the words; question below.
- F-388, F-395: "stamped instances" and "registers ... constructor" go to "Terms".
- The conflicts with the skill (F-239, F-255, F-315, F-350, F-373, F-382, F-417, F-468, F-?1): each skill passage is already owed.md's C100 to C108, listed under "For the skill writer".

## The changes

### C1, F-53

- Keep. The pass finds it right: one subject, an opening of one claim with no number, its evidence and detail, no skill, nothing false against `distance.txt` and `checker-count.txt`. No line.

### C2 and C3, F-240

- Old: "So a time compares only with one taken under a like load."
- New: "The gate ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives." and "So a time compares only with one taken under a like load and on a like host."
- The pass (C2) finds the rest right. The commit stage's figures and their sentences stay.
- Meaning: changed by the condition of the comparison, from the review's Part 1, finding 4, and section 6: every Java stage of the gate rose 1.4 to 1.8 times with the host, and the checker's own measure on one host gave no change by the code.
- Sentences added: the host sentence, question 2 (a worker who compares 130 s with an earlier 75 s would report a slower checker); "and on a like host", question 2.

### C4, F-227

- Old: "Appendix I's "Passages not yet revised" states the question settled: two parameter types exclude each other where every static argument at which they could meet is one that a bound rules out (the triage's item 9)."
- New: "Appendix I's "Passages not yet revised" states the rule: two parameter types exclude each other where every static argument at which they could meet is one that a bound rules out, or `BottomType`, which programmers must not write and inference never chooses."
- Meaning: changed to the text's sentence at `f7f7f7edc` (`changes.tex:7278-7280`). The old sentence never held: every bound admits `BottomType`. "(the triage's item 9)", a queue handle, goes to the history.
- Sentence added: none; one clause, question 2 (a reader judging whether two bounded parameter types exclude each other).
- The task's reason holds. The batch record's note that rung A's skeptic struck `BottomType` from the text is wrong: the text holds it.

### C5, F-232

- Old: "the order in which it writes a component's closure-table fields, some bridges and a generic function class's locals still follows the identity hashes (F-354, R-996); a dispatch method's tests and a trait's forwarders do not."
- New: "some orders in which the code generator writes a class still follow them (F-354, the code generator's byte orders)."
- Meaning: unchanged. The list is F-354's.

### C6, F-239

- Old opening: "... takes a `Boolean` by its value and refuses every other value, a `Maybe` among them, "If clause did not return boolean"."
- New opening: "... takes a `Boolean` by its value and refuses every other value, "If clause did not return boolean"."
- The body's list now reads "every object that is not a `Boolean`, a `Maybe`'s `Just` and `Nothing` among them". "now write it" becomes "write it".
- Meaning: unchanged.

### C7, F-255

- New clause among the limits: "a dotted call of an object's method that implements a conditionally inherited abstract method is refused as ambiguous where the condition holds (R-1407)".
- Meaning: changed by R-1407, opened by rung C (rows.md).
- Clause added: question 2 (a worker who writes such a call meets a refusal that the entry did not name).

### C8, F-266

- Old: "A method that implements an abstract declaration takes the type from it instead (`Specification/basic/traits.tex`, "Method Declarations"; F-469). F-370 gives the other untyped parameters: those that no exported api and, for a method, no implemented abstract declaration types are refused (F-469; R-405), and an object's value parameter stops the checker (R-1032)."
- New: "The other untyped parameters take the types that an exported api or an implemented abstract declaration gives (F-370, F-469); where neither gives one, a parameter is refused (R-405), and an object's value parameter stops the checker (R-1032)."
- Meaning: unchanged.

### C9, F-273

- The opening's second claim, "the instance inferred for the call gives the call its static type, which bounds that instance", is now the body's first sentence. The rest stands.
- Meaning: unchanged.

### C10 and C28, F-294 with F-471 merged in

- Old opening: "The specification's export rule asks a component to declare each field and method of an api's trait or object, the abstract ones at their header with a body or without one, and a method that is not abstract with a body, also in a trait whose `comprises` clause lists types that define it."
- New opening: "The specification's export rule asks a component to declare each field and method of an api's trait or object, and to give a body to each method that the api does not declare `abstract`." The body's first sentence: "An abstract method is declared at its header, with a body or without one." The header stays with the abstract method alone, as the old opening had it: for a method that is not abstract, the rule takes a narrower return type (R-1348).
- New sentences, from F-471: the box `revival-export-bodiless`, which takes out the draft note's item 2 and keeps items 3 and 4; the compiled check's 'due to different method', by the team's rule of 2012; walk compares no component with its api (R-841); the third departure, R-1417; the note beside the rule, its scope for top-level functions only, and the open question of methods, "the curator's to decide (fork A1 of `coordinator/CLIMB-BATCH-39.md`; R-1348 and R-834, its siblings at the return type)"; the test `XXXApiFunctionalMethodOfComprisedObject`; the detail, rung A's report.
- "The compiled check departs from the rule in two ways, which the Appendix I entry's Effect names" becomes "in three ways, and the Appendix I entry's Effect names the first two" (`changes.tex:4936`, `:4943` name R-844 and R-1348 only).
- F-471's "The cover of the note beside the rule is stated for top-level functions only" becomes, after the fix round, "The note beside the rule lets a declaration at a wider parameter type satisfy the api's, where the api declares one of that name whose parameter type covers it; the text states this for top-level functions only, though the note says that it applies to methods too." The word "cover" told a cold reader nothing; the new words come from `source-code.tex:381-390`.
- Fix round, from the cold read: the draft note, R-844's and R-1417's repairs and the siblings, as in "The fix round" above.
- The sentence "The rule for a method that is not abstract is the team's 2012 rule, which the compiled export check builds (F-471)" is replaced by F-471's own sentence on the compiled check.
- Meaning: unchanged. Every claim of F-471 is in F-294; the history keeps F-471's line.
- Sentences added, all moved from F-471: each keeps its question there (2, the export rule a worker writes against; 4, the evidence and detail).

### C11, F-315

- Old: "The `finally` clause runs on that way out too, before the `ForbiddenException` leaves the `try`. Tests: `compiler_tests/ForbidClauseCompiled.test`, `FinallyOnEscape.test`."
- New: "The `finally` clause runs on that way out as on the others (F-468, the `finally` clause on every way out). Tests: `compiler_tests/ForbidClauseCompiled.test`."
- Meaning: unchanged. The order "before the `ForbiddenException` leaves the `try`" is not in F-468's text; F-468 says the clause runs by a handler of every `Throwable` on that way, which holds the order.

### C12, F-350

- Old: "`FORTRESS_THREADS` sizes the pool of worker threads (the `fortress-repo` skill, "Parallelism and mutable state")."
- New: "`FORTRESS_THREADS` sizes the pool of worker threads."
- Old: "...wherever it is declared (`compiler/codegen/ForkByWorkJUTest`); a function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions."
- New: "...wherever it is declared (`compiler/codegen/ForkByWorkJUTest`). A function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions: read in the code (`ParallelismAnalyzer`), and no test runs such a call."
- Meaning: unchanged; the kind of evidence is now stated.

### C13, F-354

- Old: the measures of `832f7d0d91`, probe Y's patch (16 of 312), `d06e4710e5` (17 of 241) and `4fda056c14` (161 of 2,211), with their source on `d06e4710e5`; the detail for the reading, `reviews/batch-39c-review.md`.
- New: "Two cold compiles by one build at `85e5eb1568`, one under `-XX:hashCode=0`, differ in 3 of the compiler prelude's 241 classes and in 37 of the 2,189 classes of the one library's fourteen components." "Measured once, at `85e5eb1568` (...)". "Detail, for the reading: `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why"." "no longer varies" becomes "does not vary".
- The earlier values go to the history, by question 6. A search for their words (`16 of 312`, `17 of 241`, `161 of 2,211`) finds them only in reports, batch records and earlier record-landing runs, which are sources, not readers that need the entry.
- Meaning: unchanged for the present; the count's earlier values leave.

### C14, F-368

- Old: "... (`Evaluator.forArrayElements`; `tests/ArrayLiteralStaticArgsWalk.fss`); other static arguments are refused; the compiled checker refuses the form, ..."
- New: "... (`Evaluator.forArrayElements`; `tests/ArrayLiteralStaticArgsWalk.fss`), and other static arguments are refused: a worker's choice, which the curator has not decided (`compile-ladder/rung-walk-rules-triage/REPORT.md` section 10, decision 6). The compiled checker refuses the form, ..."
- New clause: "and stops at an untyped literal whose elements are arrays, which the text pastes (R-1412)".
- The mark points to rung H's decision 6, the report section that holds the choice; fork H1 itself is in `coordinator/CLIMB-BATCH-39.md` and in the provenance. When the curator answers the queue item of C80, "a worker's choice ..." becomes "It builds P-N".
- Meaning: unchanged; the claim is now marked as a choice.
- Clauses added: the mark, required by "What an entry is"; R-1412, question 2 (a worker who writes `[u v]` for two arrays).

### C17, F-372

- Old: "(`Specification/basic/components/source-code.tex`, "Export Statements"; F-471)"
- New: "(`Specification/basic/components/source-code.tex`, "Export Statements"; the export rule, F-294)"
- Meaning: unchanged.

### C18 and C25, F-373 (it takes F-468's late exit)

- Old: "settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made (`tests/LabelEvaluationIdentityWalk`); an exit after its label block has completed throws the libraries' `LabelException` (...), which a `catch` may take and which, as an exception, discards an enclosing `atomic` block's writes (`compiler_tests/ExitAfterLabelCompletedCompiled`, `tests/LateExitDiscardsAtomicWalk`); and no `catch` clause takes an exit (`tests/ExitThroughCatchWalk`; walk's exits, F-470). One limit stands, with its test: a label block as a call's later argument fails verification (R-322); a `finally` clause on the exit's way runs (`compiler_tests/FinallyOnEscape`)."
- New: "settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (...), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322)."
- Tests gain `ExitAfterLabelCompletedCompiled`; Detail gains rung E's report for the late exit.
- Meaning: unchanged. The compiled late exit's mechanism moved here from F-468.
- Sentences added: the moved mechanism, question 2 (a worker who catches a late exit compiled), kept as F-468 held it.

### C19, F-382

- New sentences: "This is the text's rule: an element written without an identifier is a type (`Specification/basic/expressions/typecase.tex`, "Typecase Expressions", and its box `revival-typecase-names`)." and "Limit: a name that names no type beside an element written with an identifier, as `x` in `(x, k: ZZ32) =>`, is accepted as a binder (R-1418)."
- Fix round: the limit and the rule's wording as in "The fix round" above.
- Meaning: changed by R-1418, opened by rung A's skeptic: such a name passes both paths' static checks, and the clause stops when it runs.
- Sentences added: the text's rule, question 4 (its ground); the limit, question 2.

### C20 and C21, F-388 and F-395 split, into the new entry F-?1

- F-388, old: "... (R-1081), and a number type named as a value is a static error, 'ZZ32 is a type of many values, not a value.' (`compiler_tests/XXXNumberTypeAsValueCompiled.test`), as are `Boolean` and `Char` with `FORTRESS_LIBRARY=one`."
- F-388, new: "... and a `typecase` clause at such a trait over a number is refused as unreachable, a static error that the specification's `typecase` section does not name (R-1081). A number type's name used as a value: F-?1."
- F-395, old: "The seven number types' names are then bound to `BuildEnvironments.TypeOfManyValues`, ... (R-1409). `Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled checker's refusal of such a type's name as a value, which covers every payload object, has no site there."
- F-395, new: "`Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled checker's refusal of a payload type's name as a value (F-?1) has no site there."
- F-?1, new, in "Landed semantics": "A built-in number type's name used as a value is refused on both paths, 'ZZ32 is a type of many values, not a value.'.", with the compiled refusal and its test, walk's binding and its tests, R-1409 for `Boolean` and `Char` under walk, and the text's singleton declaration (`objects.tex`, "Object Declarations") as its ground, marked read.
- Meaning: unchanged. The ground sentence is the triage's reading of the text, "a type of many values is no singleton (`objects.tex:213-217`)", as rung C's report gives it; the text itself says only that a singleton declaration declares a sole object.
- Sentences added: the ground, question 4.

### C23, F-417

- Old: "stops the code generator (R-964);"
- New: "stops the code generator (R-964), the checker taking such an untyped name as a binder (R-1418);"
- Meaning: changed by R-1418.
- Clause added: question 2.

### C25, F-468

- Old opening: "A compiled `try`'s `finally` clause runs on every way out of the `try` block and its clauses, and a compiled `exit` after its label block has completed throws the library's `LabelException`."
- New opening: "A compiled `try`'s `finally` clause runs on every way out of the `try` block and its clauses."
- Cut: the late exit's sentence (moved to F-373), "Walk's late exit: F-401." (moved to F-373 as its pointer to F-401), and "The choice a worker would get wrong without it: ...", which spoke of the defects that the fix ended (question 6). A search for "choice a worker would get wrong" finds the sentence only in record entries and records of past runs.
- New: "A `finally` clause that throws while an exception escapes runs too. The text then chains the earlier exception to the new one (`Specification/basic/expressions/try.tex`, "Try Expressions"; `Specification/basic/exceptions.tex`, "Information of Exceptions"), but neither library declares an exception's `chain` field, only `ForbiddenException(chain)` (`Library/CompilerLibrary.fss:211`), so no path chains it: read in the code, not run."
- Tests: `ExitAfterLabelCompletedCompiled` moves to F-373. Detail gains rung E's `SKEPTIC.md`, "Where the skeptic differs from the worker's account".
- owed.md names the section "Chained Exceptions" of `exceptions.tex`. No heading of that name exists: the passage is under "Information of Exceptions", whose label is `chained-exceptions`. I cite the heading.
- Meaning: changed by the chain sentences, from rung E's skeptic; the rest unchanged.
- Sentences added: the chain, question 2 (a worker who reads the chained exception after a throwing `finally` clause).

### C26, F-469

- New sentence: "The rule is the specification's, which covers an object expression's method too (`Specification/basic/traits.tex`, "Method Declarations")."
- Old: "an object expression's method and a local function are not read". New: "an object expression's method (R-405) and a local function are not read".
- Meaning: unchanged; the ground and the row are now named.
- Sentence added: question 4 (its ground); "which covers an object expression's method too", question 3, since without it a reader takes the compiled limit for the rule.

### C27, F-470

- Old opening: "Under walk an exit leaves the evaluation of its label block in which it was made, passes every `catch` clause, and after that evaluation has completed throws the library's `LabelException`."
- New opening: "Under walk, `label` and `exit` follow the specification's reading of an exit."
- The three claims are now the body's first sentences. Cut: "The choice a worker would get wrong without it: a `catch` of `Exception` around an exit does not see it." (it restated "neither a `catch` nor a `forbid` clause sees it"). "which discards the writes of an atomic block that it leaves; an exit to a running evaluation commits the atomic blocks it passes (F-401)" becomes "What an exit does to an atomic block that it leaves: F-401."
- New: "The reading: `Specification/basic/expressions/label.tex`, "Label and Exit"."
- The limit stays without a row; owed.md C126 files one.
- Meaning: unchanged.

### C29, F-325

- Old: "Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch."
- New: "Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch; where that declaration is abstract, both paths refuse the call (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, `tests/AsIfAbstractDeclarationRefusedWalk`), since the text makes the assumed type the call's static and dynamic type (`Specification/basic/expressions/type-annotation.tex`, "Type Assumption")."
- New, after the list of refused partial calls: "At a receiver assumed at a trait whose method is abstract, walk refuses a dotted call with an argument that is no assumption and a getter (`tests/AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`), where compiled both run the object's body (R-1411)."
- Meaning: changed by rungs C and H (R-941 closed) and R-1411.
- Sentences added: both, question 2 (a worker who writes such a call). The ground cites the text, not the triage's item 422, a queue handle, which goes to the provenance.

### C30, F-140

- New: "The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a method's, an imported function's or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408)."
- The sentence before it, which states what P-40 and P-173 ask, stays.
- Meaning: changed by rung C's refusal and R-1408.
- Sentence added: question 2 (a worker expects a static refusal where the run raises `IntegerOverflow`).

### C31, F-342

- Old: "`NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends." and "P-174's rule that the numeral types are written only as parameter types".
- New: "`NaturalNumeral` and `RadixPointNumeral` are written in a program only as a coercion's or an operator's parameter type, never as a type that an object or a trait extends; the checker refuses one at another declaration's parameter (`compiler_tests/XXXNumeralTypeParameterRefused.test`), where walk loads such a function and fails only at a call (R-1406)." and "P-174's rule that the numeral types are written only as a coercion's or an operator's parameter types".
- Meaning: changed to P-174's words and rung C's refusal.
- Clause added: question 2 (a worker who declares a function at a numeral type).

### C38, row 996

- Old notes: "... Sites: the closure tables, a loop over a `HashSet` of `Functional`s (`compiler/codegen/CodeGen.java:2910-2913` at 85e5eb1568); the bridges, whose place order within a name stands; the locals, not traced. By reading, no method that runs changes."
- New notes: "... Sites at f7f7f7edc: the closure tables, a loop over a `HashSet` (`compiler/codegen/CodeGen.java:2910-2935`); the bridges within a name, where candidates equal by `PLACE_ORDER` (`:1323-1333`) keep the set's order; the locals, not traced. By reading, no method that runs changes. `PLACE_ORDER` compares absolute file names, so a program-library tie follows the disk layout, which no valid program reaches."
- "compared class by class" and "`compiler/codegen/`" after the two test names are cut for length. The claim, status and other cells stand.
- Meaning: the absolute-path edge returns, as the line before run 4 held it.

### C39, row 1064

- New, in the notes before the history marker, after the fix round: "The fix removed the team's 2012 reading of such names as binders over `Any` (`typeToPatternBinding`, `rewriteTypecaseClause`; `Compiled7.PatternMatching.a`), which item 592 did not weigh; climb batch 39d's review weighed it against the Working Draft's types-only clause, and the answer stands on the revised grammar's binder `x: T` (`typecase.tex:73`) and climb batch 33's refusal of the bare arm (`18240c9d85`)".
- Meaning: unchanged; the row stays `FIXED`, and its claim and earlier notes stand.
- owed.md asks for a noted block in the row's history. My one file for rows is `rows.rewrite`, which `ledger.py rewrite` applies, so the words go into the notes cell (below, "Decisions not taken").

### C40, row 1067

- Cut from the notes: "Also at the guard `Any` that `(x, y)` gets (R-1064): `(x, y) => x + y` for `p: (ZZ32, ZZ32)`, one library, 'AnyType$Any ... not assignable to ... FZZ32'; walk runs it."
- No typed-binder case is added: no run shows one.
- Meaning: changed; the case no longer compiles.

### Changes of owed.md with no writer here

C15, C16, C22, C24, C32 to C37, C41 and C42 have the writer `none`: no line.

## Not in owed.md

None. The one split (F-388 and F-395 into `F-?1`) and the one merge (F-471 into F-294) are owed.md's, C20, C21 and C28.

## For the skill writer

Each passage the cold reader found in conflict with an entry; each is already owed.md's (C100 to C108):

- `.claude/skills/fortress-repo/references/interpreter.md:35`: "Walk takes a `Maybe` as an `if` condition, `Just` as true and `Nothing` as false" against F-239 (C106).
- `.claude/skills/fortress-repo/references/compiler.md:56`: "Can't compile the number type ZZ32 as a value yet" (R-1082) against F-?1 (C100).
- `.claude/skills/fortress-repo/references/compiler.md:148`: "A `try`'s `finally` clause does not run when one of these leaves the `try` block" (R-890) and the `VerifyError` (R-891) against F-315, F-373, F-468 (C101).
- `.claude/skills/fortress-repo/references/compiler.md:149`: "calls, written `f(x)`, of functions that the program declares" against F-350 (C102).
- `.claude/skills/fortress-repo/references/compiler.md:152`: the late `exit` "ends a compiled program with the Java exception `LabelExit`" (R-1041) against F-373 (C103).
- `.claude/skills/fortress-repo/references/compiler.md:156`: "Neither path stops on `(x, y)` or `(x, ZZ32)`" (R-1064) against F-382, F-417 (C104).
- `.claude/skills/fortress-repo/references/compiler.md:185`: "an object's value parameters" checked under the condition against F-255 (C105).

## Terms

- closed trait: a trait whose `comprises` clause lists its types; F-227 defines it, and F-258 uses it.
- ground type: a type that names no type variable. F-227.
- provider, reading (of the overloading check), instantiation exclusion, the self-parameter check: F-255.
- makeAST, the PLT `Option` classes: F-232.
- the POPL 2019 paper's instance rule: F-273, and P-48's subject.
- fork (a decision branch of a batch's plan, as fork A1, H1, M1, W1): F-294, F-368's provenance, F-372, F-417.
- the four numbers of a numeral coercion: F-342.
- paste (an array literal whose elements are arrays joins them), horizontal elements: F-368.
- stamped instance, payload class: F-388.

- payload object, payload class: F-388 defines the payload class; F-?1 and F-395 use "payload object" for an object whose class extends one.
- late exit: an exit that runs after its label block has completed. F-373 and F-401 use it as a pointer's words; F-401 defines it.
- export rule: the specification's rule on what a component declares for its api. F-294, F-372.

## Decisions not taken

- C39, row 1064. Taken: the words in the notes cell through `rows.rewrite`; `ledger.py rewrite` keeps the earlier line in the row's history. Not taken: a noted block in the history alone, with the notes cell unchanged, as owed.md asks. My files cannot carry it. The coordinator can run `ledger.py note` instead and drop my line.
- C25, F-468. Not taken: a pointer from F-468 to F-373 for the late exit. No question keeps it: F-468 now names only the `finally` clause.
- C14, F-368. Taken: the mark's pointer to rung H's report, section 10, decision 6. Not taken: "fork H1 of `coordinator/CLIMB-BATCH-39.md`", which owed.md names. The report section holds the choice and its alternatives; the fork's name is in the provenance.
- C10, F-294. Taken: "the curator's to decide (fork A1 ...)", F-471's words. Not taken: "a worker's choice, which the curator has not decided", since the landed default writes no sentence and the compiled check builds the team's 2012 rule.

## Questions for the curator

Three wordings that a cold reader read two ways and that no source I read settles; each keeps its current words:

- F-140: in "a `ZZ32` where it is a size", is a size read as a value a `ZZ32` everywhere, or only at some places?
- F-350: does "a reduction over one of these vectors forks nothing on either path" hold on the compiled path under the compiler's prelude too, whose `parloop` splits down to 1 element?
- F-417: where a tuple pattern of two names meets a value that is not a tuple, what does walk bind? The entry says "the pattern's one name binds to the whole value".
