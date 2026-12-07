# Rung T, rung-checker-expressions: the judge's ruling

Head judged: 9726ecf53 (the skeptic's last commit). One launch of the judge's role worked this rung. I ran no build, test or program; every result below is quoted from `SKEPTIC.md` or `REPORT.md` beside this file, with the command that printed it.

## Decision: stands

Both contested fixes are upheld, so nothing is reverted. The rung lands as the branch holds it: R-1156, R-1128 (with R-460), R-1165 and R-1162 fixed, R-1151 in part, R-837 not small, and rows NEW-T-1 to NEW-T-5 in `record.md`.

| commit | fix | ruling |
|---|---|---|
| 4b6d14689 | R-1128: a `typecase` rebinds its variable only in a clause whose type is strictly below the variable's | uphold |
| 32835391a | R-1162: `outcome` is in scope of an ensures subclause's expression only | uphold |

## Ruling 1: 4b6d14689, R-1128's rebinding kept to a clause below the variable's type: uphold

**The question.** The worker's cee49adc0 rebinds the selector variable in every clause whose type narrows it, at the meet of the two types (`impls/Misc.scala:340-341` at cee49adc0). Where that meet is an intersection, does the rebinding land, or only where the clause's type is strictly below the variable's (`Misc.scala:346-349` at 4b6d14689)?

**What the specification asks.** `Specification/basic/expressions/typecase.tex:126-133` says that a `typecase` without a binding "is equivalent to one that rebinds the variables to their values". It also says that "within that clause, the static type of the variable is the intersection of its original type and the guarding type". Both sides agree on this reading. The worker's typing follows it whole. The skeptic's follows it only where the intersection is the clause's own type.

**What the compiled path does at an intersection.** The skeptic measured four programs that compile and run on the base and under walk, and that the worker's rebinding breaks. Its harness run on the worker's head, `ONE_JVM=1 .../junit.sh skhead ProjectFortress/compiler_tests TypecaseUnrelatedClauseMembers.test TypecaseUnrelatedClauseRuns.test ...` (SKEPTIC.md, "Finding 1"), printed:

    ...TypecaseUnrelatedClauseMembers.fss:10:17-24:
        No such method AND(Marked,Shape).name.
    ...TypecaseUnrelatedClauseMembers.fss:23:15-21:
        No such method AND(Marked,X).name.
    F. run ProjectFortress/compiler_tests/TypecaseUnrelatedClauseRuns (247ms) Exception in thread "main" java.lang.Error: Unable to read serialized data for Intersection??, ...

Each failure comes from a defect that the record already holds, in code outside this rung's files:

- **R-1072.** `traitTypesCallable` keeps only the conjuncts of an intersection that are trait types, so it drops a type parameter or a self type (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Common.scala:96-97`). The row's own workaround is "call the method on the selector, `x.name()`". The worker's rebinding is what breaks that workaround (SkTcParamBound, SkTcSelfLocal).
- **R-1067.** The code generator stores a clause's binder at the guarding type: `bindAndGenerateClauseBody` casts to `typ` and makes the local at `typ` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2746-2752`). When the checker types the binder at a meet that is narrower than `typ`, the JVM's verification fails (SkTcParamReturned, the selector returned at `X`). The row's workaround, "read the selector itself", is the form that breaks here.
- **R-559.** No run-time class exists for an intersection type (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:2591`). Passing the rebound variable to a generic function therefore dies (SkTcTraitMeetGeneric, `TypecaseUnrelatedClauseRuns`).

The section names the rung's files and excludes the code generator ("Not: ... the code generator"). `Common.scala` is not among the files it names either.

**Why the narrower rule stands.**

1. **Fork X3 decides it** (`explorations/coordinator/CLIMB-BATCH-38.md:684`). A row whose fix "reaches past the function its section names" is reported, and its row stays open with its new line. The intersection half of the narrowing needs R-1072, R-1067 and R-559 repaired first, in three files outside the section. The skeptic did what X3 asks: it narrowed the fix and filed the remainder as NEW-T-3, with `XXXTypecaseNarrowsToIntersection` pinning today's refusal. Fork T1's default, "narrows it in each clause to its meet", therefore lands for every clause whose meet is the clause's type, and leaves the rest open.
2. **The goal is one tree with everything running.** The narrower rule loses nothing that the base runs:
   - With the rebinding kept to a clause strictly below the variable's type, the meet is the clause's type. That is the type at which the code generator stores the binder (`CodeGen.java:2746-2752`), so the checker and the bytecode agree.
   - R-1128's own case (`v: Any` at `ZZ32`) still narrows, and so does R-460's (`c: Cond` at `Rel[\E\]`). Both are in `TypecaseNarrowsVariable`, which SKEPTIC.md, "The suite", reports 'OK (2 tests)'.
   - The worker's way gains two programs that the base refuses statically, TypecaseNarrowTraits and SkTcGenericMeet. It loses four that the base runs, and two of those four now fail only at run time, one with a VerifyError and one with a JVM `Error`.
   - A refusal that has a workaround (NEW-T-3: name the binder, `m: Marked => s.name() || m.mark()`) is a smaller loss than a crash in a program that runs today.
3. **The specification still stands.** The narrowing at an intersection that `typecase.tex:133` asks for is not given up. NEW-T-3 holds it, and once R-1072, R-1067 and R-559 are repaired, the worker's condition can return, with `TypecaseUnrelatedClauseMembers` and `TypecaseUnrelatedClauseRuns` as its guards.

**Which claims were right.**

- **Worker, right:**
  - Rebinding the variable as a named clause's binder is the specification's own equivalence (`typecase.tex:128-130`). The code generator binds it through `forTypecase` (`CodeGen.java:2719-2720`).
  - Limiting the rebinding to an unqualified, immutable variable other than `self` follows `typecase.tex:127` and its note forbidding `self`. The skeptic kept that limit (`Misc.scala:692-696`).
  - TypecaseNarrowTraits is a real gain over the base.
- **Worker, wrong:** "limited to narrowing clauses, so ... does not meet R-1067" is too wide a claim. A narrowing clause whose meet is an intersection still meets R-1067's store at the guarding type, and R-1072 and R-559 besides. The worker's probe tried only two plain trait types, the one intersection that `traitTypesCallable` keeps whole, and passed nothing to a generic.
- **Skeptic, right:**
  - The four regressions, with tests seen red on the worker's head and green on the base.
  - The three mechanisms and their sites.
  - The two named workarounds that the rebinding breaks.
  - The cure lies outside the section.
- **Skeptic, imprecise:** NEW-T-3's claim (`record.md:53`) names "a clause at a trait its type does not extend". The narrowing is also withheld for a variable whose type is a type parameter, at any clause, as in SkTcGenericMeet (`x + 1` for an unbounded `X` at `ZZ32`). `record.md`'s finding 3 (`record.md:9`) states that limit and NEW-T-3's notes name the type parameter's case, so the row holds it. The gather may name it in the claim when it adds the row.

## Ruling 2: 32835391a, `outcome` in scope of an ensures subclause's expression only: uphold

**The question.** The worker's 26e4a735c binds `outcome` at the return type over the whole contract (`impls/Decls.scala:229-233`), so the requires clause, the provided subclauses and the invariant clause see it too. The skeptic's fix conceals it there, in the `SContract` case (`impls/Misc.scala:187-201`), using `extendWithout` (`Misc.scala:191`).

**What the specification says.** `Specification/basic/functions.tex:519-521` reads: "A \KWD{outcome} variable is implicitly bound to a return value of the function and is in scope of the expression preceding the \KWD{provided} subclause." That is the citation the section itself gives for R-1162 (`functions.tex:519-522`). The surrounding text says why the scope is narrow. The provided subclause is "evaluated immediately after the requires clause ... (before the function body is evaluated)" (`:510-511`), when there is no return value yet. The invariant's expressions "are evaluated before and after a function call" (`:525-527`).

**Walk agrees with the text.** Walk's desugaring binds `outcome` only around each ensures expression (`ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java:1576-1603`). The provided subclause and the requires clause are evaluated outside that binding, and so is the invariant's first evaluation (`:1607-1627`, `t1` before `outcome`). SKEPTIC.md, "Finding 2", reports walk's 'undefined variable [outcome]' on SkOutcomeScope. On the worker's head, by contrast, the checker accepts all three forms, and the base refuses them.

**Which claims were right.**

- **Worker, wrong:** the scope of `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:548-556` is not the standard (P-25, "`Specification/` stays the standard"). The disambiguator resolves names and is lenient over the whole contract. The checker is the phase that enforces the static scope.
- **Worker, right:** binding at the declared return type before the body, and at the inferred one after it (`Decls.scala:229-253`). The skeptic kept that.
- **Skeptic, right:**
  - The text's scope.
  - The base's refusal becoming an acceptance that walk then stops on.
  - The device: `extendWithout` (`STypeChecker.scala:266-271`), as the `SSpawn` case conceals its labels (`Misc.scala:463`).
  - The site: the `SContract` case is one of the cases that the section's "Files" names for this rung.
- **Tests:** `XXXOutcomeOutsideEnsures` pins the three refusals, and `EnsuresOutcomeBound` stays green (SKEPTIC.md, "Finding 2").

**A limit that lands, read in the code, with no run.** `extendWithout` hides every binding named `outcome` in those clauses, and not only the implicit one. Take a function declared inside another function's ensures expression. Its requires clause would lose the enclosing contract's `outcome`, which the text's scope leaves visible there; `functions.tex:455`'s note on nested contracts also speaks of that case. The worker's way is wrong there too: it types that `outcome` at the inner function's return type. A program cannot declare `outcome` itself (the team's `ProjectFortress/tests/XXXoutcome.fss:16`), so a nested contract is the only such case. This is not a reason to revert. No row holds it, and it goes to the curator below.

## Test lines that the rung's diff respells or re-pins, each kept

The rung changes these test lines from the base (`git diff dc5a8bd2c..9726ecf53 -M -- ProjectFortress`). My ruling keeps each one.

1. **`ProjectFortress/compiler_tests/XXX9af.test:19-20`** (the worker's, 65aebf9ce, R-1156).
   - The third pinned error was 'Could not assign an expression of type OR(NaturalNumeral[\\1,10,4\\],String) to variable z of type String.' at `Compiled9.af.fss:19:10-26:6`.
   - It is now 'A finally clause has type NaturalNumeral[\\1,10,4\\], but it must have () type.' at `:25:7`.
   - Kept as the worker wrote it. Rule: `try.tex:87`, "The type of this expression block must be ()". The finally clause `4` (`Compiled9.af.fss:24-25`) is the error that the text names. The test keeps its key `compile_err_equals` and its count of three errors.
2. **`ProjectFortress/compiler_tests/XXXTypecaseNestedTupleExcluded.test`** (the worker's, 7362ffa27, R-1165).
   - It is renamed from `XXXTypecaseNestedTupleUnderAny.test` and keeps its key `typecheck_err_contains=is unreachable`, but on a new program in which the nested element is `b: ZZ32`.
   - The old program is promoted as `TypecaseNestedTupleUnderAny`, a `typecheck`, as the section's step 4 asks.
   - Kept. Rule: a clause whose element type excludes every tuple stays unreachable (`Misc.scala:310-318`, `self.analyzer.excludes`). Accepting every nested pattern was the way not taken (REPORT.md, "Decisions", 6).
3. **`ProjectFortress/compiler_tests/TypecaseNarrowsVariable.fss:5-9`** (the worker's second launch, before the commit cee49adc0).
   - Its first form ended its clauses in `else => 0` at a declared `ZZ32` and met R-340 at the link. It is respelled to a `String` result.
   - Kept. Rule: R-340 is pinned by its own test, `compiler_tests/XXXTypecaseBodyCoerceRungG.test` (`compile_exception_contains=Error trying to close method scope`), and this test checks R-1128 alone.
   - The skeptic's 99ac99a17 only adds R-460's case (`:11-32`). The line 1 comment, "narrows the variable in each clause to its meet", holds for both of its clauses, each below the variable's type.
4. **The skeptic's tests respell no line.** 4b6d14689 and 32835391a add new files only. `XXXOverrideReturnTypeNotSubtype` is unchanged from the base, as step 7 asks.

## For the gather

- **R-1128 and R-460** close by cee49adc0 with 4b6d14689, test `TypecaseNarrowsVariable`.
- **R-1162** closes by 26e4a735c with 32835391a, tests `EnsuresOutcomeBound` and `XXXOutcomeOutsideEnsures`.
- **NEW-T-3** is added as `record.md:53` gives it (see Ruling 1 on its claim's wording).
- **Runs after the skeptic's code:**
  - The skeptic ran `ant testQuick` on its two fixes: compiler 'Tests run: 1928, Failures: 0, Errors: 0', library 'Tests run: 86, Failures: 0', othercompiler 'Tests run: 263, Failures: 0' (SKEPTIC.md, "The suite").
  - It did not run `ant testOneLibrary` or either stage. The worker ran those on 26e4a735c ('#total 0', 'DISTANCE SAME   0', REPORT.md, "The stages and the checker's time").
  - The skeptic's code rebinds in a subset of the clauses that the worker's rebound, and it conceals a name in clauses that the base checked without it. The gate's count and distance on the merged tree measure both changes.

## For the curator

1. **Fork T1's default lands narrower than it is written for R-1128.**
   - What lands: a `typecase`'s variable is narrowed only in a clause whose type is strictly below its own (`Misc.scala:346-349`). It is not narrowed at a meet that is an intersection, which `typecase.tex:133` asks for.
   - The ways: (a) as landed, with NEW-T-3 open until R-1072 (`Common.scala:96-97`), R-1067's binder store (`CodeGen.java:2746-2752`) and R-559 (`InstantiatingClassloader.java:2591`) are repaired, and then the worker's condition from cee49adc0 restored; (b) the worker's rebinding now, at the cost of four programs that run on the base.
   - I took (a) by fork X3 and by the rule of one tree with everything running.
2. **`outcome` concealed in a nested function's contract.** Concealing `outcome` in a requires clause, a provided subclause and an invariant clause also hides an enclosing contract's `outcome` from a function declared inside an ensures expression (`functions.tex:455`, `:519-521`). This was read in the code and not run, and no row holds it.
