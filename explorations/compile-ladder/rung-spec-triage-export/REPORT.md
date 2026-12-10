# Rung A, climb batch 39d: the specification's triage answers, the export section's note 2 and its rule for methods, and the sentences that runs 2 and 3 left

- problem: the review queue's triage of 2026-12-08, "The specification's text" (items 3 and 593) and "The checker" (item 551), and "636 stands" (R-770's note 2) — `explorations/reviews/review-queue-triage-2026-12-08.md:19-25`, `:39`, `:69-72`; fork A1 — `explorations/reviews/batch-38c-review.md:248`; the sentences that runs 2 and 3 left — `explorations/compile-ladder/climb-batch-39b/RECORD.md:295`, `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md` section 10.
- spec: `Specification/basic/components/source-code.tex:288` ("Export Statements"); `Specification/basic/overloading.tex:291` ("Overloading Resolution"); `Specification/basic/expressions/typecase.tex:12`; `Specification/basic/traits.tex:424` ("Method Declarations"); `Specification/basic/expressions/aggregate.tex:117` ("Array Expressions"); `Specification/appendices/changes.tex:7214` ("Passages not yet revised").
- precedent: the revision form of `Specification/appendices/changes.tex`, "The traits that extend a closed trait" (`:1584`), which replaced a draft note's sentence by normative text; R-770's test kept as a program rightly refused, as `ProjectFortress/compiler_tests/XXXExportCoverWiderReturn.test:1` is.
- deviation: the simplified grammar of `Specification/appendices/grammars/concrete-syntax.tex:1066` changes without a box, since its tables hold none; two files beyond those the section names are edited, `Specification/basic/inference.tex:68`, `:294` and `Specification/appendices/future.tex:293`, whose sentences the section's own changes made false.
- historical: Specification/appendices/changes.tex, Specification/appendices/future.tex, Specification/appendices/grammars/concrete-syntax.tex, Specification/basic/components/source-code.tex, Specification/basic/components/type-inference.tex, Specification/basic/expressions/aggregate.tex, Specification/basic/expressions/typecase.tex, Specification/basic/inference.tex, Specification/basic/objects.tex, Specification/basic/overloading.tex, Specification/basic/traits.tex — `git cat-file -e a874948ac:<file>` succeeds for each.

The rung edits only prose, and the comment lines of one test. No code changed, so no test fails first; each changed sentence is checked against the tree by a probe run on both paths, and against the decisions on record. One launch worked the rung. Its commits, on `wip/rung-spec-triage-export` from the base 4fda056c14: `b3b3e1de3d` (step 1), `aee8c12836` (the probe programs of step 2), `3fbb1f42f7` (step 3), `7f79f03e90` (step 4), `9841b43d17` (step 5), `f56de3193c` and `a557743c7d` (step 6), then this report's commit.

## 1. What changed and why

1. **R-770, note 2 (`b3b3e1de3d`).** `source-code.tex:438-444`: "A method declaration of an exported trait or object declaration that does not include the modifier abstract is not satisfied by a method declaration without a body, which is an abstract method declaration (§methods), even where the satisfying declaration is a trait declaration whose comprises clause lists only types that declare the method with a body." Box `revival-export-bodiless` at `:445-454`. The draft note's item 2 is taken out; items 3 and 4 stand (`:479-483`). Appendix I gains "A method without a body that satisfies an exported method" (`changes.tex:6920-6994`); the covering entry's sentence on the note (`changes.tex:3602-3604`) says it held the changed words until this change. Why: the curator let the export check's refusal stand on 2026-12-08; the team's 2012 code enforces `abstract` (`9f26d81d64`, `aadfc4befe`); the note is a hidden 2009 draft that no code built (`explorations/reviews/bodiless-export-636-archaeology-2026-12-08.md`, sections 1, 3 and 6).
2. **Fork A1 (`aee8c12836`, probes only).** Both readings remain; no sentence is written (section 3, and "Decisions not taken").
3. **Item 3, the dispatch paragraph (`3fbb1f42f7`).** `overloading.tex:316-323`: "The declaration to which a call dispatches, whether or not the static call selected it, runs at the instance in which each type parameter is the intersection of the upper bounds placed on it ... The instance inferred for the call (§static-arg-inference) gives the call its static type, which bounds that instance through the return type." `:331` speaks of the declaration to which a call dispatches. The box (`:333-356`) gains the amendment and says what each path runs. `inference.tex:68-72` and `:294-301`, which said that the call invokes and runs the inferred instance, follow, with a box. Appendix I's `revival-dispatch` entry (`changes.tex:3426`) records it: Affected sections `:3430-3431`, Change `:3447-3457`, Rationale `:3479-3493`, Effect `:3497-3517`.
4. **Item 593, names in a typecase clause (`7f79f03e90`).** `typecase.tex:66-74` (grammar), `:98-113` (prose, box); `concrete-syntax.tex:1066-1072`; Appendix I "The names inside a typecase clause" (`changes.tex:6995-7068`).
5. **Item 551, an implemented method's left-out types (`9841b43d17`).** `traits.tex:695-716`, `objects.tex:252-259`, `type-inference.tex:52-53`; Appendix I's `revival-paramtype` entry (`changes.tex:4193-4195`, `:4217-4221`, `:4229-4234`) and the new "The types that a method leaves out of the declaration it implements" (`changes.tex:7069-7140`).
6. **The sentences of runs 2 and 3 (`f56de3193c`, `a557743c7d`).** `aggregate.tex:129-157`; Appendix I "The element type of an array expression" (`changes.tex:7141-7213`); "Passages not yet revised" `changes.tex:7244-7256`; `future.tex:293-295`.

`decision-record.md`, beside this report, holds each passage's original and new text, its reason and its way back.

## 2. R-770's test

The test pins the export check's refusal, which is the rule: `compiler_tests/XXXApiFunctionalMethodOfComprisedObject` keeps its name and its keys (`tests=`, `compile`, `compile_err_contains=due to different method num`). Its two comment lines, before and after:

- `.test:1` before: `# An api whose trait and the object that it comprises both declare a functional method of one name compiles.` After: `# A component whose trait declares without a body a method that the api's trait declares without abstract is refused, though each type that its comprises clause lists defines the method (source-code.tex, section "Export Statements").`
- `.fss:1` before: `(* An api's object that declares the abstract functional method of the trait comprising it, with the same parameter type, declares that one method, not a second declaration with the same parameter type (traits.tex, section "Method Declarations"). *)` After: `(* The export check refuses this component: its Q declares num(self) without a body where the api's Q declares it without abstract, though R, the one type that Q comprises, defines it. *)`

Its run after the edit, the only one (no code changed, so no failing run; the test is green as an expected failure before and after):

    echo "Expected failure: the harness reports XXXApiFunctionalMethodOfComprisedObject's compile as the expected failure, ..."
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r770 ProjectFortress/compiler_tests XXXApiFunctionalMethodOfComprisedObject.test

prints (2026-12-10T04:19:02Z):

    Expected failure: the harness reports XXXApiFunctionalMethodOfComprisedObject's compile as the expected failure, the export check's refusal 'due to different method num', and JUnit says OK (1 test): green, before and after the comment lines
             due to different method num @ ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.fsi:4:3-5:1,
     Saw expected failure
    OK (1 test)

Walk runs the same component: `cd ProjectFortress/compiler_tests && ../../bin/fortress XXXApiFunctionalMethodOfComprisedObject.fss` prints `PASS`, exit 0 (walk compares no component with its api, R-841).

## 3. Fork A1: the probe of a method at a wider type than its api's

Programs: `probes/ProbeMethodCoverBoth.{fsi,fss}` (the api declares `m(x: ZZ32): ZZ32` and `m(x: Object): ZZ32` in trait `T`; the component declares only `m(x: Object): ZZ32 = 1`), `probes/ProbeMethodWiderOnly.{fsi,fss}` (the api declares only `m(x: ZZ32): ZZ32`), `probes/ProbeFunctionalMethodCoverBoth.{fsi,fss}` (as the first, a functional method `f(self, x)`). Run from `probes/` with `bin/fortress compile P.fss` and `bin/fortress P.fss`, each under `timeout -k 5 120`, at 4fda056c14:

    === compile ProbeMethodCoverBoth
        (TraitDecl T at .../ProbeMethodCoverBoth.fsi:4.1,
         due to missing members of the trait/object in the component)
    === compile ProbeMethodWiderOnly
         due to different method m @ .../ProbeMethodWiderOnly.fsi:5:3-6:1)
    === compile ProbeFunctionalMethodCoverBoth
         due to missing members of the trait/object in the component)
    === walk ProbeMethodCoverBoth / ProbeMethodWiderOnly / ProbeFunctionalMethodCoverBoth
    PASS (each, rc=0)

The team's 2012 commits on the cover: of the commits that changed `ExportChecker.scala` from 2011-08 to 2012-07 (twelve, two of them merges), Guy Steele's `06b72ca729` (2012-02-22, "Numerous typechecker fixes") rewrote `OverloadingChecker.coverOverloading` ("The following is used by the ExportChecker"), which the export check calls on top-level function sets and whose result keeps only `SDeclaredFunction`s; its `ExportChecker.scala` hunks reformat `equalFnHeaders` and add an empty comment. Tristan King's `9f26d81d64` and `aadfc4befe` concern `abstract`. `git log --all --since=2011-01-01 --until=2012-09-01 -i --grep="cover\|export"` prints five commits, none on methods at a wider type. The member check at `a874948ac` is the 2009 one (`equalListMembers`, header for header, with `inAPI.length > inComp.length` refused as "missing members"; `ExportChecker.scala:765-790` there).

The reading: both remain. (a) The note's cover for methods: the note says "This comment also applied to the method declarations below", and P-182 has the text state the note's rule. (b) Header for header: the team's 2012 check never read a method by the cover, and no commit or comment says whether that limit was chosen. R-1348 and R-834, the same check's header-for-header matching of return types against the text, are `CONTESTED` on the same question. So no sentence is written; the question is under "Decisions not taken".

Beside it, `probes/ProbeAbstractMethodNotExported.{fsi,fss}`: a component's trait declares, beside the api's `n()`, a method `k()` without a body that the api lacks, and its object defines `k`. Compiled: `due to Asbtract method k @ .../ProbeAbstractMethodNotExported.fss:7:3-8:1 is not declared in the API`; walk: `PASS`. The text allows it ("A satisfying trait or object declaration may contain method and field declarations not exported by the API", `source-code.tex:459-463`); the team's 2012 rule refuses it (`aadfc4befe`'s `allAbstractsMadePublic`, "the export checker ensures that abstract method are revealed in API"). Its home: NEW-A-5, a settled fix of the text for the batch after.

## 4. What the specification and the record settle

- Note 2: the triage's "636 stands", P-26, P-95; the 2012 code. One reading.
- Item 3: P-48 ("when dispatch, at run time, picks a generic declaration and must choose the instance to run ... at run time, by the static type that the checker gave the call"), P-26; the triage's answer.
- Item 593: P-95; the tree binds the names.
- Item 551: the triage's answer; F-371 (the team's texts state no rule); the scope is what rungs C and H build (decision 4).
- The array expression: P-173 and forks W1 and N1; the union kept where no type is narrowest (decision 5).
- The bound question: the triage's item 9, P-48 ("never `Bottom`"), P-25.

## 5. Programs run, and what each path does

No program was run old against new: the rung changes no code, and every probe ran once on this branch, whose code is the base's. Each is under `probes/`, run from there under `timeout -k 5 120` with `bin/fortress`, at 4fda056c14:

- `ProbeDispatchInstanceStatic`, `ProbeDispatchInstanceStaticOverloaded` (`wrapAny[\T extends Number\](x: T): Any = Box[\T\](x)`; the text now gives `Box[Number]` for each call). Walk prints `single declaration, argument of static type ZZ32: Box[ZZ32]` and `..., argument of static type Number: Box[ZZ32]`, and the same for `overloaded`. Compiled (`compile`, then `run`): `... static type ZZ32:  Box[ZZ32]`, `... static type Number:  Box[Number]`, for both. (The compiled output's double space is R-76's.)
- `ProbeTypecaseClauseNames`: `n: ZZ32 =>`, `(s: String, k: ZZ32) =>`, `p: (String, String) =>` over an `Any`; walk `PASS`, compiled `PASS`.
- `ProbeTraitMethodTypesFromImplemented`: trait `Enzyme extends Catalyst` with `catalyze(reaction) = reaction.rate() + 1`, object `Lipase extends Enzyme`. Walk: `Object Lipase does not define an abstract method declared in type Catalyst: .../ProbeTraitMethodTypesFromImplemented.fss:12:3-13:1: catalyze(Reaction):ZZ32`. `fortress typecheck`: `Missing parameter type for reaction`. Both on the base; rung C's change types it on the compiled path; rung H's types an object's own method only (`Constructor.typedFromImplemented` over `own = declaredIn(bte)`, read in 531224faff), so walk's refusal stays on the merged tree by that reading, which no run of mine shows.
- `SpecData/examples/basic/Trait.Method.e.fss` and `Object.Decl.Cons.fss` on the base: `fortress typecheck` prints `Missing parameter type for reaction` and `Missing parameter type for x`; walk runs both (exit 0). After rung C, Enzyme's parameter is typed; Cons's `cons(x)` implements nothing (the extracted `List` declares only `append`) and stays refused, `Object.Decl.Cons.fss:24:8: Missing parameter type for x` (rung C's REPORT.md, "R-405's method half").
- `ProbeArrayLiteralElementType` (`numerals = [1 2]` at `ZZ32[2]`, `both = [k l]` at `ZZ64[2]`, `mixed = [k 2.5]` at `RR64[2]`, for `k: ZZ32`, `l: ZZ64`). Walk prints the first two lines, then `RHS expression type PrimitiveArray[\Number,2\] is not assignable to LHS type Array1[\RR64,0,2\]`. `FORTRESS_LIBRARY=one bin/fortress typecheck`: `Right-hand side has type Array1[\OR(ZZ32,ZZ64),0,2\], but declared type is Array1[\ZZ64,0,2\].` and `Right-hand side has type Array1[\OR(ZZ32,RadixPointNumeral[\2,1,10,25\]),0,2\], but declared type is Array1[\RR64,0,2\].`
- `ProbeArrayLiteralNoNarrowest` (`pair = [Ci Sq]` then `ws: Sh[2] = pair`). Walk prints its line, exit 0; the checker: `Right-hand side has type Array1[\OR(Ci,Sq),0,2\], but declared type is Array1[\Sh,0,2\].`
- `ProbeArrayLiteralTypedPlace` (`m: RR64[2] = [k 2.5]`, `w: ZZ64[2] = [k l]`, `ws: Sh[2] = [Ci Sq]`). Walk `PASS`; the checker refuses all three, at `Array1[\OR(ZZ32,RR64),0,2\]`, `Array1[\OR(ZZ32,ZZ64),0,2\]` and `Array1[\OR(Ci,Sq),0,2\]`.

The specification builds: `( cd Specification/fortress && ./ant genSource && ./ant tex )` twice, the second on the final text: `BUILD SUCCESSFUL` both, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` prints `0`; the build's files removed with `git clean -fXq -- Specification`. The gather builds the merged text and runs its examples (P-124).

## 6. Sentences of the specification changed, and those the change makes false

Each sentence changed is in section 1 with its line, and in `decision-record.md` with its before and after. Sentences outside the named passages that the changes made false, each corrected in the same commit:

- `Specification/appendices/changes.tex:3564-3565` at the base (the covering entry): "The draft note says ``all its listed types'' where it said ``all its immediate subtraits''; a draft note prints only in a draft build, so it has no box." False once item 2 is out; now `:3602-3604`.
- `Specification/basic/inference.tex:67-68` at the base: "the instance of the declaration that the call invokes"; `:290-291`: "and the converted call runs that instance." False under item 3's rule; now `:68-72`, `:294-301`.
- `Specification/appendices/changes.tex:3467-3471` at the base (the `revival-dispatch` Rationale): "this text keeps the instance inferred for the declaration that the static call selected"; and its Effect, "No value that a valid program computes changes. The interpreter ... and the compiled path ... take the dynamic type of the argument": now `:3479-3493` and `:3497-3517`.
- `Specification/basic/components/type-inference.tex:47-52` at the base (the `revival-paramtype` box) and `changes.tex:4177`, `:4186-4187` at the base: a method that implements an abstract declaration no longer refused on the compiled path after rung C, nor under walk where an object declares it after rung H; now `type-inference.tex:52-53`, `changes.tex:4217-4221`, `:4229-4234`.
- `Specification/appendices/future.tex:293-295` at the base: "Whether a bound that rules out ... is not settled (§revival-notrevised)". Now the rule.

The rows' greps. R-770, the row this rung closes: `grep -rn '~770\b' Specification --include=*.tex` prints nothing. R-538 (its line rewritten): `changes.tex:3516` and `overloading.tex:354`, both written by this rung, true. R-405 (its whole new line given): `changes.tex:4205` ("Before this change the compiled type checker refused such a parameter of a top-level function or a method with that message, which no passage stated (row 405)"), a sentence of history, true; `:4234` and `:7120`, written by this rung, true on the merged tree by rung H's scope.

Sentences that rungs of runs 2 and 3 reported, and none left: run 2's `aggregate.tex:132` is rewritten here; its `changes.tex:5646-5649` and `inference.tex:507-509` were corrected by run 2's gather; run 3's `changes.tex:3245-3247`, `:3273-3283`, `:5709-5715` and `:6904-6909` were corrected by run 3's gather (`compile-ladder/climb-batch-39c/RECORD.md:203`, `:216`, `:228`), all but the "is not settled" clause, rewritten here. "Passages not yet revised" lists no question that item 356 settles. Row 446's sentence (`changes.tex:7229-7232`) stays true.

A sentence of the same kind, not reported by any rung and left: `Specification/basic/expressions/aggregate.tex:105`, a list expression's element type, "the union type of the types of all element expressions", which run 2's varargs conversion of numerals may have made false for a list of numerals; no run of mine shows it (settled fix for the batch after, under "forCurator").

## 7. Points to report

- **Each sentence changed, before and after, with its Appendix I entry:** section 1 and `decision-record.md`, sections 1 and 3 to 6; entries `revival-export-bodiless`, `revival-dispatch` (amended), `revival-typecase-names`, `revival-implemented-types`, `revival-paramtype` (amended), `revival-array-element-type`, `revival-covering` (one sentence), and "Passages not yet revised".
- **R-770's test's two comment lines:** section 2; name and keys unchanged.
- **The probe of a method at a wider type:** section 3; both readings remain; a decision not taken.
- **Each sentence that a rung of runs 2 and 3 reported and that was left:** none (section 6).
- **An example of the specification whose verdict changed:** none under walk, which runs the examples (P-124): the text changes no program's walk run. On the compiled path, `SpecData/examples/basic/Trait.Method.e.fss` is refused on the base ('Missing parameter type for reaction') and, by rung C's rule, accepted on the merged tree, which the new text states; no run of mine shows the merged tree's verdict. `Object.Decl.Cons.fss` stays refused for `cons(x)`, which implements nothing (the entry's Effect says so).
- **A sentence of the specification that names a rule that no path builds (a reserved point):** the dispatch paragraph's rule for the statically selected declaration (`overloading.tex:316-323`), which neither path runs where the value does not fix the type parameter, as its box and Appendix I's Effect say (R-538; walk by P-48). Also the array expression's rule where an element converts (`aggregate.tex:135-155`), which each path builds in part (R-1373, NEW-A-1 to NEW-A-4), and the typecase names, which both paths build.
- **Open rows that cite an edited file, beyond the section's (P-180; fork X3):** section 9.
- **The files edited (STAGE_BLIND):** section 8. Edited beyond those the section names: `Specification/basic/inference.tex`, `Specification/appendices/future.tex`, `Specification/appendices/grammars/concrete-syntax.tex`, `Specification/basic/components/type-inference.tex`, `Specification/basic/objects.tex` and the covering entry's sentence, each because a sentence there was made false by the section's own change or is the same rule's second statement; and the probe programs under `explorations/compile-ladder/rung-spec-triage-export/probes/`.

## 8. The stages: none (STAGE_BLIND)

Every path that the rung adds or changes (`git diff --name-only 4fda056c14 HEAD`) is under `Specification/`, `ProjectFortress/compiler_tests/` (`XXXApiFunctionalMethodOfComprisedObject.fss` and `.test`, comment lines) or `explorations/`, so neither the count stage nor the distance stage can move: neither was run. The files: `Specification/appendices/changes.tex`, `Specification/appendices/future.tex`, `Specification/appendices/grammars/concrete-syntax.tex`, `Specification/basic/components/source-code.tex`, `Specification/basic/components/type-inference.tex`, `Specification/basic/expressions/aggregate.tex`, `Specification/basic/expressions/typecase.tex`, `Specification/basic/inference.tex`, `Specification/basic/objects.tex`, `Specification/basic/overloading.tex`, `Specification/basic/traits.tex`, `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.fss`, `.test`, and this folder. No suite was run (no Java, Scala or library edit); the compiled path's suite list is untouched (the change is not on that path).

## 9. Open rows that cite an edited file (P-180, fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` over the thirteen files prints 183 distinct open rows (`source-code.tex` 29, `overloading.tex` 27, `inference.tex` 31, `traits.tex` 55, `objects.tex` 19, `aggregate.tex` 12, `typecase.tex` 9, `concrete-syntax.tex` 9, `changes.tex` 8, `type-inference.tex` 2, the test 1). All but five are implementation gaps of walk, the checker, the code generator or the library that cite a passage as the rule they miss: each needs code, which this rung may not edit (fork X3), and stays with its own line. The rows of the specification's own area:

- R-770: closed by this rung.
- R-844 (`design limit (specification)`, the export rule's "same header" and `var` on an object's value parameter): a reading of the rule that the curator's record has not settled; beyond the section (X3).
- R-1190 (the stale note at the head of `traits.tex`, value traits supported): a settled fix, the note's sentence, for the batch after (X3).
- R-1241 (Appendix I's sentence on R-547, fixed, in "The Meet Rule for traits with comprises clauses"): a settled fix, one sentence cut, for the batch after (X3).
- R-165 (`design limit (specification)`, an operator is no function value): a design question, beyond the section.

And the `CONTESTED` rows among them, each awaiting the curator's or the record's answer: R-1032, R-1064 (rung C's this run), R-1081, R-1244, R-1246, R-1348, R-555, R-575, R-663, R-729, R-825, R-834, R-838, R-851. R-1348 and R-834 are fork A1's siblings.

## 10. Decisions

1. **Note 2's rule goes into the text and the note's item comes out.** Ways not taken: the note kept with a box saying it does not hold, which leaves a draft build printing a rule that the text denies; the note's words rewritten in place, which a release build hides. Evidence: `changes.tex`, "The traits that extend a closed trait", the precedent; P-96 (a `\note` will not do).
2. **Fork A1: no sentence.** Both readings remain after the probe and the 2012 commits (section 3). Way not taken: stating either reading, which would decide the curator's question.
3. **Item 3 amends the existing entry `revival-dispatch`, not a new one,** and corrects the inference chapter's two phrases in place, since the passage and the rule are the entry's. Ways not taken: a new entry beside it, which would leave the old Rationale's "this text keeps the instance inferred" false; leaving `inference.tex` to the gather, which would leave a sentence false in the rung's own subject.
4. **Item 551's rule covers parameter types, for declarations without static parameters of their own,** the scope that rungs C and H build. Ways not taken: the return type too, which rung C's decision 5 declined (it would widen every library method that leaves out its return type); generic methods, whose static parameters would first have to be matched, which neither path builds. Evidence: C's REPORT.md, decision 5; H's commit 531224faff.
5. **The array expression's element type: the meeting rule, the union where no type is narrowest, and the declared element type at a typed place.** Ways not taken: the bound `Any` where no type is narrowest, as a type parameter takes (P-48), which loses the shared type; the join, walk's choice (W's decision 4), which is no type the checker has and is a named supertype the text cannot give in general; the numerals alone converting at a typed place, as the checker builds, where P-173 says the literal "stands at that type's element type". Evidence: section 5's probes.
6. **The "is not settled" sentence becomes the settled rule, in place,** and `future.tex`'s box follows. Way not taken: deleting the sentence from "Passages not yet revised", which would drop the description of what the checker reads.
7. **Item 593: the simplified grammar of `concrete-syntax.tex` changes too, without a box.** Way not taken: leaving it, which keeps two grammars of one construct in disagreement; a box inside its tables.
8. **The rung's commits are one per step,** each step's Appendix I hunks split out of one working file (`changes.tex`); the probes go with the step they check.
9. **A decision record is written,** the revision form's fourth part (P-96), though the section does not name one.

## 11. Decisions not taken

- **Fork A1, a question for the curator.** Does a component's method at a wider parameter type than its api's satisfy the api's method where the api declares a method of its name whose parameter type covers it, as the note beside the export rule says for methods too ("This comment also applied to the method declarations below"), or is a method matched header for header, as the team's 2012 export check does? Reading (a): state the cover for methods in the export section, beside the functions' sentence (P-182's "the specification's text states the note's rule"); the export check and the code generator would then need the cover for members, which neither has (the probe: 'missing members of the trait/object in the component'). Reading (b): state that the cover is for top-level functions only, the check's 2009-2012 behaviour; no code changes. Evidence: section 3's runs; `06b72ca729`; `a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:765-790`; R-1348 and R-834 (`CONTESTED`, the same question at the return type). Walk compares no component with its api (R-841).

## 12. Defects, each with its home

- R-538 widened: the compiled path runs the statically selected generic declaration at the checker's inferred instance, where the text now gives its bound under the call's static type (`ProbeDispatchInstanceStatic`). Home 3 as the row stands: its whole new line in `record.md`, its `XXX` test unchanged (the triage: R-538 holds the dispatcher that builds it).
- NEW-A-1, walk, `[k 2.5]` at `Number`: home 2 is owed (the text settles it; an `XXX` walk test), which this rung may not write; its row in `record.md`.
- NEW-A-2, walk, an untyped literal with no narrowest type at the join: home 3 (a design limit of walk's run-time types); its row.
- NEW-A-3, the checker, typed elements alone at their union: home 2 owed (an `XXX` typecheck test); its row.
- NEW-A-4, the checker, a typed place's typed elements at their union: home 2 owed; its row.
- NEW-A-5, the specification, a component's unexported abstract method: home 3 (a row; the repair is text, a settled fix for the batch after).
- Walk's trait-method case of R-405 (`ProbeTraitMethodTypesFromImplemented`): R-405 keeps it, with rung H's skeptic's expected failure `tests/XXXTraitMethodTypesFromImplementedWalk` and H's whole line for the row; and the compiled object expression's case, with rung C's skeptic's `compiler_tests/XXXObjectExpressionMethodTypesFromImplemented` (corrected by this rung's skeptic: `record.md`, "R-405", and SKEPTIC.md).

## 13. For FACTS, commands, rules for the skills

- For FACTS: `record.md`, "For FACTS".
- Commands: splitting one file's changes into per-step commits, `tmp/rung-spec-triage-export/split.py` (scratch): a `git diff -U0` read into hunks, each tagged with its step, and the file rebuilt for steps 1 to k from the base; the last version compared with `cmp` to the working file before the commits.
- Rules for the skills: a spec rung commits each step as it goes; editing all steps in one working file and splitting afterwards costs a script. `ledger.py note ... --check` is refused by the automatic permission check for a rung (the brief forbids `note`); lint a row with its note added through `ledger.py check --rows FILE` instead.
