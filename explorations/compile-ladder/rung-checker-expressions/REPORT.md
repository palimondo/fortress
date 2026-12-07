# Rung T, rung-checker-expressions: the checker's typing of expressions

problem: six defects of the compiled checker's typing of expressions, each refusing a program that the specification allows and walk runs; R-1128 alone is 17 of the 19 one-library refusals 'Any has no getter called asString' in the count of the interpreter's suite on the compiled path, explorations/compile-ladder/suite-compiled-2026-11-24/REPORT.md:22
spec: Specification/basic/expressions/try.tex:87, :103; Specification/basic/expressions/typecase.tex:133; Specification/basic/functions.tex:519-522; Specification/basic/expressions/aggregate.tex:132; Specification/basic/objects.tex:258 (R-837, not fixed)
precedent: the named clause's binding of its binder at the clause's meet, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:336 (at dc5a8bd2c); the numeral joins' default, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1434 (numeralDefault) and :1443 (numeralInto); a catch clause's binding of its name, Misc.scala:807 (at dc5a8bd2c)
deviation: an array literal of numerals alone is typed at the narrowest default that holds every numeral, not at the union of its elements' types that aggregate.tex:132 spells, Misc.scala:1002
deviation: Misc's self type names Functionals, to reach numeralDefault, where the other traits reach Functionals' helpers through abstract declarations in STypeChecker.scala, which this rung does not edit, Misc.scala:60
deviation: a typecase without a binding is rebound only for an immutable unqualified variable other than self, and only in a clause whose type is a type strictly below the variable's, at that type, not at a meet that is an intersection (the skeptic's 4b6d14689), Misc.scala:346-349, :692
historical: ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:60; ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:229; ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1508; ProjectFortress/compiler_tests/XXX9af.test:19

Two launches of the rung worker worked this rung. The first (transcript `agent-acc43ec0f35da2e1a` of this run) seeded the worktree, wrote and promoted the tests, ran them on the base's code through the harness before any build, ran the base's checker timing, and made R-1156's fix and its first build; it was killed before any commit. The second (this report's author) found its edits uncommitted, verified and committed R-1156's fix, and made the rest. Nothing whose log was whole was run again.

The skeptic's commits 4b6d14689 (the rebinding of finding 3 kept to a clause strictly below the variable's type), 32835391a (`outcome` concealed from the requires clause, provided subclauses and the invariant clause) and 99ac99a17 (R-460's case in `TypecaseNarrowsVariable`) change items 3 and 5 below and add rows NEW-T-3, NEW-T-4 and NEW-T-5 to record.md; `SKEPTIC.md` beside this file gives each. Below, a line of `Misc.scala` is cited as at 26e4a735c; the provenance lines above cite the tree at the skeptic's last commit.

## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = [0.0 1.0 3.14]`, `z: ZZ32[2] = [5 6]`, an untyped `[1 2 3]` bound then at `ZZ32[3]`, and an untyped `[1 2.5]` bound then at `RR64[2]`. It has no run: the code generator has no case for an array literal (R-1245), and `FORTRESS_LIBRARY=one fortress compile` of its program on 2e5c9aa0f stops there, 'Can't compile ArrayElements at .../OneLibraryNumeralArrayLiteral.fss:6.17'. The cases where the default is not the declared element type stay R-1151's: `one_library_tests/XXXNumeralArrayLiteralWiderElement` (f0f86c160) pins today's refusal of `RR64[3] = [0 1 3]` and `QQ[2] = [0.5 1.5]`, which walk binds, printing `3.0` for `g[2]` and `1/2` for `q[0]` (probe `ArrayLiteralWiderElement.fss`, `bin/fortress` on 26e4a735c).
3. **R-1128, a `typecase` that narrows its variable** (cee49adc0). The `STypecase` case (`Misc.scala:676-`) checked each clause's body with the selector variable at its original type. It now computes `rebound` (`:684-689`), the selector where it is an unqualified, immutable variable other than `self`, and `checkClause` (`:335-354`) gives a clause without a name that variable as its name where the clause's type is a type, not a pattern, and narrows it, `!isSubtype(checkedType, checkLeft._1)` (`:340-341`); the named clause's own binding, at the meet `checkLeft._1` (`:348`), then types the body, as `typecase.tex:133` gives ("the static type of the variable is the intersection of its original type and the guarding type"), and the code generator binds it as it binds a named clause's binder (`compiler/codegen/CodeGen.java`, `forTypecase` and `bindAndGenerateClauseBody`), casting to the clause's type, as the specification's equivalence reads ("equivalent to one that rebinds the variables to their values"). Test: `compiler_tests/TypecaseNarrowsVariable`, a link and a run of `doubled(v: Any): String` with `ZZ32 => (v.asZZ32 + v).asString` and `else => "other"`, from `explorations/compile-ladder/suite-compiled-2026-11-24/repro/TypecaseNarrowAsString.fss`. Its first form, by the first launch, ended in `else => 0` at a declared `ZZ32`; with the fix it met R-340 at the link, 'Error trying to close method scope' (the `CoercionDesugarer`'s typecase over the union `OR(ZZ32, NaturalNumeral[\1,10,0\])`), so the second launch respelled it to a `String` result and saw the new form fail on the base before its pass.
4. **R-1165, a nested tuple pattern under `Any`** (7362ffa27). `getTypeAndIdTyList` (`Misc.scala:286-326`) refused a tuple pattern wherever the element's static type was no tuple type. It now reads the pattern against a tuple of `Any` of its size where that type is no tuple type and does not exclude such a tuple (`:305-321`, `self.analyzer.excludes`), so the clause `(ZZ32, q: (s: String, ZZ32))` meets `(Any, Any)`; where the type excludes it, as `ZZ32`, the clause stays 'is unreachable'. Tests: `compiler_tests/TypecaseNestedTupleUnderAny`, promoted from `XXXTypecaseNestedTupleUnderAny`, a typecheck, since a compiled run of a name inside the nested pattern meets R-1258, rung M's in this run; `XXXTypecaseNestedTupleExcluded`, by the first launch, the clause at `b: ZZ32`, still refused.
5. **R-1162, `outcome` in an `ensures` clause** (26e4a735c). The `SFnDecl` case of `impls/Decls.scala` checked the contract with no binding of `outcome` (`:217` at dc5a8bd2c), though the disambiguator puts it in scope over the whole contract (`scala_src/disambiguator/ExprDisambiguator.scala:552`). It now checks the contract with `outcome` bound at the return type, `checkContract` (`:229-233`): at a declared return type before the body, as before, and at the body's type after the body where none is declared (`:253`), as `functions.tex:519-522` binds it ("A outcome variable is implicitly bound to a return value of the function"). Test: `compiler_tests/EnsuresOutcomeBound`, promoted from `XXXEnsuresOutcomeBound`, a typecheck with `positive(x: ZZ32): ZZ32 ensures { outcome > 0 provided true } = x` and `echoed(s: String) ensures { outcome = s } = s`; the code generator still refuses a contract (R-701).
6. **R-837, an object's field without a type: not small, not fixed.** The fix the section names, at `scala_src/typechecker/Thunker.scala:91`, is one of three sites. A probe, Thunker's site typing the field from its initializer through a `TryChecker` (scratch copy compiled ahead of the build), stops next at `impls/Decls.scala:164`, 'Cannot handle (LValue ... _text="sz"))' (`staticenv/STypeEnv.scala:212`), where the `SObjectDecl` case binds the object's fields for its methods from the untyped lvalue, as it does for later fields at `:177-178`. With that site typed too (a second scratch copy), the compile stops at `Pair(2, 3).sz`, 'Pair has no getter called sz', since `compiler/index/FieldGetterMethod.java:31-34` gives a field's getter a type only where the field declares one; without that read, the program compiles and prints PASS. The second and third sites lie outside the files that the section names (`Decls.scala` for the `SFnDecl` case's contract only), so by fork X3 the row stays open with its whole new line (record.md) and `XXXObjectFieldWithoutType` keeps its name; the first launch's promotion of it was undone before any commit. `Library/PureList.fss:499`'s `ls`: `cd Library && FORTRESS_LIBRARY=one ../bin/fortress typecheck PureList.fss` on 26e4a735c prints 'PureList.fss:499:3-32: Must provide type for initializer List(ls)', as before.
7. **Run 1's review's finding 1** (aa3449297): `compiler_tests/OverrideReturnTypeTieNoValueCall.fss` with `XXXOverrideReturnTypeTieNoValueCall.test`, the form the brief gives, pins 'Ambiguous call to function println' and the absence of 'the return type of the overriding declaration'. It passed through the harness on the base and on 26e4a735c (below); its row is NEW-T-1 in record.md. `XXXOverrideReturnTypeNotSubtype` is left as it is.

## The tests: failing on the base, passing after

The first launch wrote or promoted the tests and ran them through the harness on the base's code in the worktree at dc5a8bd2c, with only the test files changed, at 17:41:17Z and 17:41:36Z; its first edit of code was at 17:42:38Z and its first build began at 17:45:36Z. Its calls echoed, before the harness command:

    Expected failure: TryFinallyValueCompiled red, its link refused 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.'
    Expected failure: TypecaseNarrowsVariable red, its link refused 'Any has no getter called asZZ32'
    Expected failure: TypecaseNestedTupleUnderAny red, its typecheck refused 'is unreachable'
    Expected failure: EnsuresOutcomeBound red, its typecheck refused "Variable 'outcome' not found"
    Expected on the base (no fix): XXXTypecaseNestedTupleExcluded green, Saw expected failure 'is unreachable'; XXXOverrideReturnTypeTieNoValueCall green, Saw expected failure 'Ambiguous call to function println'; XXX9af green

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests TryFinallyValueCompiled.test TypecaseNarrowsVariable.test TypecaseNestedTupleUnderAny.test XXXTypecaseNestedTupleExcluded.test EnsuresOutcomeBound.test ObjectFieldWithoutType.test XXXOverrideReturnTypeTieNoValueCall.test XXX9af.test`, on the base's code:

    . link ProjectFortress/compiler_tests/TryFinallyValueCompiled ProjectFortress/compiler_tests/TryFinallyValueCompiled.fss:9:15-15:8:
        Right-hand side has type OR((),ZZ32), but declared type is ZZ32.
    . typecheck ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny.fss:7:15-31:
        The typecase clause, Pattern at ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny.fss:7.15, is unreachable.
    . typecheck ProjectFortress/compiler_tests/EnsuresOutcomeBound ProjectFortress/compiler_tests/EnsuresOutcomeBound.fss:5:35-40:
        Variable 'outcome' not found.
    . compile ProjectFortress/compiler_tests/OverrideReturnTypeTieNoValueCall ProjectFortress/compiler_tests/OverrideReturnTypeTieNoValueCall.fss:13:13-27:
        Ambiguous call to function println: of the declarations applicable to an argument of type BottomType, none is more specific than every other: Object->(); (Any, Any)->(); (Any, Any, Any)->(); (Any, Any, Any, Any)->().
     Saw expected failure
    Tests run: 11,  Failures: 8,  Errors: 0

(`ObjectFieldWithoutType`, the promotion that the second launch undid, failed there too, 'Must provide type for initializer List(sz)'.)

    Expected failure: OneLibraryNumeralArrayLiteral red, its typecheck refused 'Right-hand side has type Array1[\OR(RadixPointNumeral[\2,1,10,0\], ...),0,3\], but declared type is Array1[\RR64,0,3\]'

`FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1 ProjectFortress/one_library_tests OneLibraryNumeralArrayLiteral.test`:

    . typecheck ProjectFortress/one_library_tests/OneLibraryNumeralArrayLiteral ProjectFortress/one_library_tests/OneLibraryNumeralArrayLiteral.fss:6:17-27:
        Right-hand side has type Array1[\OR(RadixPointNumeral[\2,1,10,0\],RadixPointNumeral[\2,1,10,10\],RadixPointNumeral[\3,2,10,314\]),0,3\], but declared type is Array1[\RR64,0,3\].
    Tests run: 1,  Failures: 1,  Errors: 0

The first XXX test the rung adds, `XXXTypecaseNestedTupleExcluded`, went red on a deliberate change, `b` at `(Any, Any)`, then restored (`junit.sh deliberate ProjectFortress/compiler_tests XXXTypecaseNestedTupleExcluded.test`): 'Saw failure, but did not satisfy typecheck_err_contains; expected / is unreachable', 'Saw wrong failure. typecheck'.

`TypecaseNarrowsVariable`'s respelled form, on the base's code, by the second launch (the call echoed `Expected failure: on the base's code TypecaseNarrowsVariable red, its link refused 'Any has no getter called asZZ32', its run 'Could not load TypecaseNarrowsVariable'`); `old-fortress.sh /home/user/fortress-base38b <worktree>/tmp/old-caches junit <worktree>/ProjectFortress/compiler_tests/TypecaseNarrowsVariable.test`:

    . link .../ProjectFortress/compiler_tests/TypecaseNarrowsVariable .../TypecaseNarrowsVariable.fss:7:14-20:
        Any has no getter called asZZ32
    F. run .../ProjectFortress/compiler_tests/TypecaseNarrowsVariable (180ms) Could not load TypecaseNarrowsVariable
    Tests run: 2,  Failures: 2,  Errors: 0

Each fix's own run after its build, in the call that echoed its expected pass: `junit.sh try1` (65aebf9ce's code: 'run ProjectFortress/compiler_tests/TryFinallyValueCompiled (400ms) fin / PASS / Passed'), `junit.sh arr1` (2e5c9aa0f's: 'typecheck ProjectFortress/one_library_tests/OneLibraryNumeralArrayLiteral OK', 'OK (1 test)'), `junit.sh tc2` (cee49adc0's: 'run ProjectFortress/compiler_tests/TypecaseNarrowsVariable (460ms) PASS', 'OK (2 tests)'), `junit.sh tc3` over the 108 `.test` files of `compiler_tests/` whose programs hold a `typecase` (7362ffa27's: 'OK (192 tests)'), `junit.sh ens1` over the ten whose programs hold a contract (26e4a735c's: 'typecheck ProjectFortress/compiler_tests/EnsuresOutcomeBound OK', 'OK (12 tests)').

The last runs, after the last change of code (26e4a735c; f0f86c160 adds a test only), `ant testQuick`:

    [junit]  link .../compiler_tests/TryFinallyValueCompiled  OK (time = 424ms)
    [junit]  run .../compiler_tests/TypecaseNarrowsVariable (1041ms) Passed
    [junit]  typecheck .../compiler_tests/TypecaseNestedTupleUnderAny  OK (time = 20ms)
    [junit]  typecheck .../compiler_tests/EnsuresOutcomeBound  OK (time = 51ms)
    [junit]  compile .../compiler_tests/OverrideReturnTypeTieNoValueCall  Saw expected failure
    Tests run: 1922, Failures: 0, Errors: 0 (compiler); 86, 0 (library); 263, 0 (othercompiler); BUILD SUCCESSFUL, Total time: 17 minutes 21 seconds

and `ant testOneLibrary`: 'typecheck .../one_library_tests/OneLibraryNumeralArrayLiteral OK (time = 110ms)', 'typecheck .../one_library_tests/XXXNumeralArrayLiteralWiderElement Saw expected failure', 'Tests run: 77, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL'.

## Where the fix belongs, and the precedent search

The feature table's row for `typecase` (`explorations/coordinator/map/spec-to-implementation.md:249`) gives the checker's site as `Misc.scala`'s `typecase` case, and the type checking phase (`map/modules-and-phases.md`, B.6) runs `Thunker` before `STypeChecker.typeCheck`, as R-837's probe met it. Every fix but R-1162's lies in `Misc.scala`'s cases that the section names; R-1162's lies in `Decls.scala`'s `SFnDecl` case, where the declared return type is at hand.

Precedents followed: R-1128, the named clause's binding of its binder at `checkLeft._1` (`Misc.scala:348`), reached by giving the clause the variable as its name, one site; R-1151, the numeral joins' `numeralDefault` and `numeralInto` (`Functionals.scala:1434`, `:1443`), whose `try` cases (four sites, `:1508`, `:1538`, `:1561`, `:1594`) R-1156 extends; R-1162, the binding of an implicit name at a type in a nested checker, as a `catch` clause binds its name (`Misc.scala:807` at dc5a8bd2c, `this.extend(List(NF.makeLValue(name, t)))`), here `newChecker.extend(id, type)`; R-1156, `checkExpr(e, type, errorString(...))`, as the `SContract` case checks a clause at `Boolean` (`Misc.scala:188-195`); R-1165, the tuple-type branch of `getTypeAndIdTyList` itself, given element types of `Any`.

## What the specification settles

`try.tex:87` and `:103` settle R-1156's typing; `typecase.tex:133` R-1128's; `functions.tex:519-522` R-1162's; R-1165 follows from `Any` being "a supertype of every type" (`types-vals-vars.tex:544-545`), tuple types among them, and walk takes the clause. For R-1151, `aggregate.tex:132` types a literal as the union of its elements' types, and P-173 gives a numeral its default where nothing fixes its type and a type parameter that several numerals fix the narrowest default that holds every value; the literal's element type is such a parameter, so where every numeral fits its default and that default is the declared element type, both readings agree. Where the default is not the declared element type, the case turns on whether a typed binding's declared array type fixes its literal's numerals' type, which no text settles (R-1151's new line). R-837: `objects.tex:258`, "Field Declarations", lets a field leave out its type.

## Programs run old against new

- A probe program, `TypecaseNarrowTraits`: traits `Shape`, with `name(): String`, and `Marked`, with `mark(): String`, `object Sq extends { Shape, Marked }`, `shown(s: Shape)` with `typecase s of Marked => s.name() || s.mark() else => s.name() end`, and `sq(a: Sq)` with `typecase a of Shape => a.name() ... end` (a clause above the selector's object type, which keeps the unnamed path): old `fortress compile`, 'No such method Shape.mark.', 'File TypecaseNarrowTraits.fss has 1 error.'; new (cee49adc0), `fortress compile` then `fortress run`: `shapemarked`, `shape`, `shape`.
- `compiler_tests/TypecaseNarrowsVariable`: above.
- New only: `OneLibraryNumeralArrayLiteral.fss` compiled with `FORTRESS_LIBRARY=one` (2e5c9aa0f), 'Can't compile ArrayElements' (R-1245); `ArrayLiteralWiderElement.fss` under walk (26e4a735c), `3.0`, `1/2`; R-837's two probes (Thunker, then Thunker and Decls, scratch copies ahead of the 26e4a735c build), above.

## The stages and the checker's time

Both stages ran once, on 26e4a735c, the final code; no code changed after either began.

- Checker count (`checker-count/run.sh tmp/rung-checker-expressions/checker-count-postedit.txt tmp/rung-checker-expressions/cc-post`, under `time`): '#total 0', '#locations 0', '#crash none'. `diff explorations/compile-ladder/climb-batch-38/gate/checker-count.txt` against it prints nothing.
- Distance (`distance/run.sh tmp/rung-checker-expressions/distance-postedit.txt tmp/rung-checker-expressions/dist-post`): '#total 0', '#crash none', '#seconds 205 FortressLibrary 130'. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-38/gate/distance.txt <it>` prints 'DISTANCE SAME   0'. `dist-post/errors.tsv` holds its header only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's time (P-148; the count stage; nproc 4, Intel Xeon Processor @ 2.10GHz, 2100 MHz; openjdk 25.0.4.1; both under `nice -n 19`):

| run | commit | load at start | real | user |
|---|---|---|---|---|
| base, from the base build, by the first launch | dc5a8bd2c | 1.41 1.32 0.82 | 136.4 s (2m16.406s) | 3m33.962s |
| change | 26e4a735c | 6.10 7.16 4.64 | 128.4 s (2m8.373s) | 3m10.356s |

The two tables are equal (`diff tmp/count/base.txt checker-count-postedit.txt`: nothing), and the two `run.txt` files, 33 lines each, are equal once each run's tree and scratch paths read `TREE` and `SCR`. Other agents ran beside the change's run; the difference is within noise.

The second pass: a JFR profile of the count stage on 26e4a735c (`JAVA_TOOL_OPTIONS=-XX:StartFlightRecording=filename=.../rec-%p.jfr,settings=profile`, not a timed run; its table equal to the change's) holds 7,763 execution samples, none of them in `numeralsAtDefault`, `checkClause`, `getTypeAndIdTyList` or the contract's check. `jfr view hot-methods`' top frames: `Walker.walkCases7$` 6.75 %, `Walker.walkCases0` 4.66 %, `walkCases2` 4.44 %, `walkCases5` 4.15 %, `walkCases4` 4.11 %, `walkCases1` 3.81 %, `walkCases3` 3.58 %, `walkCases6` 3.21 %, `List.prependedAll` 2.67 %, `BoxesRunTime.equals2` 2.56 %, `Statics.anyHash` 2.50 %: the generated walker (`scala_src/nodes/FortressAst.scala`, from `astgen/ScalaAstGenerator.java`), outside this rung's files. The profile shows no gain in the rung's code, so the pass changed nothing, and `change` stands for `pass`; no memo was added.

## The interpreter's suite on the compiled path

The candidates: the 70 programs of `ProjectFortress/tests/` that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold, whose source holds `typecase`, `finally` or `outcome`, and that the count of 2026-11-24 stopped at the checker or later under a library, or that are newer than it; each on two lines, in the list's form. `explorations/coordinator/tools/suite-compiled/run.sh <it> - tmp/rung-checker-expressions/suite tmp/rung-checker-expressions/suite-out` on 26e4a735c: 'LISTED 140 PASS 0 FAIL 140'. None joins the list. The seventeen programs whose one-library compile R-1128 stopped now stop at their `else => v.asString` clause, 'Any has no getter called asString': the `else` clause has no guarding type, and `Any` declares no getter (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`; `Object` does, `FortressBuiltin.fsi:32-34`), which walk does not check; NEW-T-2 in record.md holds them.

## Names added

`grep -rlw` over `ProjectFortress/tests`, `ProjectFortress/*_tests` and `ProjectFortress/src/com/sun/fortress` for `numeralsAtDefault` and the eight test components (`TryFinallyValueCompiled`, `TypecaseNarrowsVariable`, `TypecaseNestedTupleUnderAny`, `XXXTypecaseNestedTupleExcluded`, `EnsuresOutcomeBound`, `OneLibraryNumeralArrayLiteral`, `XXXNumeralArrayLiteralWiderElement`, `OverrideReturnTypeTieNoValueCall`) finds each only in its own files: no competing declaration.

## Sentences of the specification made false

None. `grep -rn '~1156\|~1151\|~1128\|~1165\|~1162\|~837\b' Specification --include=*.tex` prints nothing in the worktree; Appendix I (`Specification/appendices/changes.tex`) holds no effect on the checker's typing of a `try`'s `finally` clause, a `typecase`'s variable, a nested tuple pattern, `outcome` or an array literal (grep for `finally`, `outcome`, `typecase`, `array literal`), and the chapters' notes on the compiled path (`functions.tex:187-193`, `:446`; `objects.tex:16`) speak of other things. The array literal's typing departs from the spelling of `aggregate.tex:132` (the deviation line above), a normative sentence that the record reads with P-173.

## Points to report

1. Each row's fix, by file and member: R-1156, `Misc.scala` `STry` case (`:799-850`) and `Functionals.scala` `tupleJoin`, `numeralResult`, `joinNumerals`, `joinInto` (their `STry` cases, `:1508`, `:1538`, `:1561`, `:1594`), 65aebf9ce; R-1151 in part, `Misc.scala` `SArrayElements` case (`:887-`), new `numeralsAtDefault` (`:994-1015`) and `Misc`'s self type (`:59`), 2e5c9aa0f; R-1128, `Misc.scala` `STypecase` case (`:684-689`) and `checkClause` (`:335-354`), cee49adc0; R-1165, `Misc.scala` `getTypeAndIdTyList` (`:305-321`), 7362ffa27; R-1162, `Decls.scala` `SFnDecl` case (`:229-253`), 26e4a735c.
2. Each test, failing on the base and passing after: `TryFinallyValueCompiled`, `OneLibraryNumeralArrayLiteral`, `TypecaseNarrowsVariable`, `TypecaseNestedTupleUnderAny`, `EnsuresOutcomeBound` (above). Promoted: `compiler_tests/XXXTryFinallyValueCompiled` to `TryFinallyValueCompiled`, `XXXTypecaseNestedTupleUnderAny` to `TypecaseNestedTupleUnderAny`, `XXXEnsuresOutcomeBound` to `EnsuresOutcomeBound`. Added beside: `XXXTypecaseNestedTupleExcluded`, `XXXNumeralArrayLiteralWiderElement`.
3. A row not small: R-837 (finding 6 of record.md; its whole new line there).
4. A test line whose pinned message changed: `ProjectFortress/compiler_tests/XXX9af.test:19-20`, the team's, before `${STATIC_TESTS_DIR}/Compiled9.af.fss:19:10-26:6:` / `\ Could not assign an expression of type OR(NaturalNumeral[\\1,10,4\\],String) to variable z of type String.`, after `${STATIC_TESTS_DIR}/Compiled9.af.fss:25:7:` / `\ A finally clause has type NaturalNumeral[\\1,10,4\\], but it must have () type.`; the test still checks that the program is refused with three errors, and is green before and after. No team test or library line changed its verdict.
5. Step 7's test, `OverrideReturnTypeTieNoValueCall.fss` with `XXXOverrideReturnTypeTieNoValueCall.test`, green on the base with today's message and on 26e4a735c; its row NEW-T-1, whole line in record.md.
6. The two stages' tables on 26e4a735c against the comparand: unchanged (above); the checker's time, 136.4 s base and 128.4 s change.
7. Sentences of the specification made false: none.
8. Open rows that cite a file edited, beyond the section's, each staying by fork X3 (the rung fixes no row beyond its section's; P-180's sentence answered by this list): `Misc.scala`, R-26, R-392, R-1239, R-1071, R-963, R-82, R-604; `Decls.scala`, R-773, R-1010, R-781; `Functionals.scala`, R-470, R-506, R-507, R-705, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-446, R-1009, R-1143, R-1257, R-579, R-1017, R-1008, R-480, R-482, R-1085, and R-1286, whose way is the curator's (review-queue item 632), as NEW-T-1's is. R-963, a numeral as a `typecase`'s selector, is the nearest to this rung's `typecase` work; its fix is the selector's default, another site.
9. Files edited beyond those named: none outside them; within `Misc.scala`, beyond the four cases and the reachability, `Misc`'s self type (`:59`) and the new member `numeralsAtDefault`; within the tests, `XXX9af.test` (point 4).

## Decisions

1. **R-1156: the finally block checked at `()`** with `checkExpr(b, Types.VOID, errorString("A finally clause"))` (the first launch's). Ways not taken: checking it with no expected type and dropping its type, which would accept `finally 4`, which `try.tex:87` refuses; keeping the join. Evidence: `try.tex:87`, `:103`.
2. **R-1156's numeral joins take a `try` with a `finally` clause by its block and `catch` clauses, the clause carried unchanged** (the section's way). Way not taken: leaving the joins to a `try` without one, which keeps `x = try 4 ... finally ... end` a union of numeral types.
3. **R-1151: the default applied in the outermost literal only, without static arguments, where every element through nested rows is a numeral, by `Functionals.numeralDefault`.** Ways not taken: defaulting each `SArrayElement` on its own, which types `[1 2.5]` at the union of `ZZ32` and `RR64` and breaks nested rows' join; converting into the declared element type, the other reading, which fork T1 leaves open; defaulting where static arguments are written, which the case's explicit branch then types `None` whatever the elements (`Misc.scala`, the `case _ =>` branch ending `None`, the team's). Reaching `numeralDefault`: `Misc`'s self type names `Functionals`. Ways not taken: an abstract declaration in `STypeChecker.scala`, the precedent for helpers shared across the traits (`STypeChecker.scala:457-483`), outside this rung's files; a copy of `numeralDefault`'s logic in `Misc`; a cast of `this`.
4. **R-1151's open cases filed CONTESTED in its new line, with a test of today's refusal.** Way not taken: NEGATIVE-VERIFIED with walk's conversion as the defect, reading P-173's list of places that fix a type as excluding an aggregate's elements; P-173 does not speak of an aggregate's elements, and the record has held the case open (R-1151's notes; fork T1). The reading is put to the curator.
5. **R-1128: the variable rebound as a named clause's binder**, the specification's own equivalence, so that the code generator casts and binds it. Ways not taken: extending the clause's checker with the variable at the meet and leaving the tree unnamed, after which the code generator loads the variable at its declared JVM type and casts a receiver only where its type is an intersection or a type variable (`CodeGen.java`, `forMethodInvocation`, `castReceiver`), so `v.asZZ32` would call `ZZ32`'s method on an `Any`-typed value (read in the code, no run shows it); rebinding in every clause, which would cast a clause above the selector's object type to the trait and meet R-1067's verification failure where the unnamed path runs today. Rebinding limited to an unqualified immutable variable other than `self` and to a clause whose type is a type: `typecase.tex` asks an immutable variable, its note forbids `self`, and a pattern clause keeps the code generator's own path.
6. **R-1165: a non-tuple element type read as a tuple of `Any` of the pattern's size, where it does not exclude one.** Ways not taken: the meet of that tuple with the element's type for the binder, equal for `Any`; accepting every nested pattern, which would make `XXXTypecaseNestedTupleExcluded`'s clause reachable.
7. **R-1162: `outcome` bound over the whole contract**, as the disambiguator scopes it, at a declared return type before the body and at an inferred one after it. Ways not taken: binding it only in the `ensures` clauses' expressions; checking every contract after the body, which would move a declared function's contract errors after its body's.
8. **R-837 reported not small**, by fork X3: the fix reaches `Decls.scala`'s `SObjectDecl` case and the getter's type, outside the section's files. Way not taken: the three-site fix, shown by the probes.
9. **`TypecaseNarrowsVariable` respelled to a `String` result**, so that no clause ends in a numeral at a declared type (R-340), and seen failing on the base again.
10. **R-1151's test a typecheck only**: the code generator has no array literal (R-1245); the section's "a run where it links" does not arise.
11. **The base's timing reused** from the first launch's run on the base build, not run again.
12. **NEW-T-2 filed** for the seventeen programs, not repaired: their `else` clauses are test lines outside the section, and the rung fixes no row beyond its own (fork X3).

## Defects and their homes

- R-1156, R-1128, R-1165, R-1162: home 1, repaired, each by its test.
- R-1151: its agreeing cases home 1 (`OneLibraryNumeralArrayLiteral`); its open cases home 3, `XXXNumeralArrayLiteralWiderElement` pinning today's refusal and the row's new line, CONTESTED, since no rule settles them.
- R-837: home 2 as it was, `XXXObjectFieldWithoutType`, `objects.tex` settling it; its new line names its three sites.
- Run 1's review's finding 1: home 3, `XXXOverrideReturnTypeTieNoValueCall` pinning today's message and NEW-T-1, its way the curator's.
- The seventeen programs' `else => v.asString`: home 3, the programs themselves as today's behaviour under walk and the suite's compiled verdicts, and NEW-T-2.
- R-340, met by `TypecaseNarrowsVariable`'s first form: held by its row and `XXXTypecaseBodyCoerceRungG`; nothing new.

## For FACTS

In record.md, "For FACTS", with the sentences of F-380, F-396 and F-408 that this rung makes false.

## Commands worked out

- A JFR profile of the count stage without changing its script: `JAVA_TOOL_OPTIONS="-XX:StartFlightRecording=filename=<dir>/rec-%p.jfr,settings=profile"` in the detached call's own `bash -c`, the `%p` keeping `javac`'s recording apart from the checker's; then `jfr view hot-methods <the larger file>` and `jfr print --events jdk.ExecutionSample` counted with grep.
- A probe of a trait's Scala edit without a build: copy the file under `tmp/`, edit, `java -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$CP" -d <classes> <file>.scala`, and run `com.sun.fortress.Shell compile` with `<classes>` first on the class path and a fresh copy of the caches; a trait (`Decls`) works so, since its implementation class is called from `STypeCheckerImpl`'s forwarders.

## Rules for the skills

- A `typecase` whose clause value is a numeral at a declared type, as `else => 0` in a body declared `ZZ32`, meets R-340 at the link; a compiled test of a `typecase` should end its clauses in a typed value, as the skill's trap list says for a `label` block.

## Questions for the curator

1. R-1151's open cases (`g: RR64[3] = [0 1 3]`, `q: QQ[2] = [0.5 1.5]`): does a typed binding's declared array type fix its literal's numerals' type, as walk reads it, or do they take their default, so that the literal is refused, as the checker reads P-173 and `aggregate.tex:132`? Ways: (a) the checker converts each numeral into the declared element type where one is expected; (b) walk refuses, or converts only where the default is the element type. Evidence: `XXXNumeralArrayLiteralWiderElement`, the walk probe's `3.0` and `1/2`.
2. NEW-T-1's repair, as R-1286's: report the overloading check's refusal of the set in the call's error's place or beside it (review-queue item 632).
3. NEW-T-2: respell the seventeen programs' `else` clauses (`else => "" || v`), or give `Any` a getter `asString` in the one library, which `AnyType.fsi:14` and the record keep empty.
