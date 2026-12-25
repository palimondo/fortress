<!-- Rung J of climb batch 46: one walk says what each node of the checked tree must hold, stops the compile at a node that breaks a rule, and lists the kinds that are known to; a typecase has the join of its clauses' types. The finished patch stopped seven valid programs and lost a cast that others need: an ascription leaves its value at its own type. Both are mended here. -->

# Rung J, `rung-check-of-checked-tree`: a check of the checked tree that counts, and a typecase of the right type

The change is the finished patch of the probe `perf-probes/tree-check/REPORT.md` (below: the probe's report), as the commit `cf672c4f42` has it, with one mend of mine. This report says what was put on, what ran on this tree, what the mend is and what I decided. For the design, read the probe's report, sections 1, 2, 4 and 6. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`.

**Start at section 3.** The skeptic found four more programs that the change broke, two of them of the patch itself, and mended them: `SKEPTIC.md`, "Findings and repairs". Where this report says what they made untrue, the sentence is corrected here.

## 1. What was wrong, and what changed

**The tree.** What the code generator may rely on in the checked tree was written nowhere. One assertion looked for seven kinds of node, and died with a `ClassCastException` where it found one (R-1479). `compiler/TreeCheck.java` walks a component's tree after the type check and after the desugaring (`compiler/phases/DesugarPhase.java`), asks each node for what the probe's report lists in section 2, and stops the compile at the node's place, with the words 'A defect of the compiler, found in the tree that … left'. The kinds of which the compiler is known to leave some that break a rule stand in its list `OPEN`, each with its cause.

**A typecase.** It had the raw union of its clauses' types. So names could not be bound to its pairs (R-1765), a function that it answered could not be called, and no method on a value that is an animal or a dog. `scala_src/typechecker/impls/Misc.scala` gives it their join in normal form, as an `if` has. `CodeGen.forTypecase` casts each clause to that type (`castResult`), as `forIf` does. The patch took the branch for a union out of `heldAboveDeclared`. It is back, since the join of a typecase or an `if` can be a union itself (`compiler_tests/TypecaseNameBesideParameterRun`). That is the way that `main` has for an `if`, a `try` and a `label` since climb batch 45.

**An intersection below a union.** `scala_src/types/TypeAnalyzer.scala`: an intersection is a subtype of a union that lists it.

## 2. The specification

`Specification/basic/expressions/typecase.tex:127-128`, "Typecase Expressions", governs the typecase:

> The type of a \KWD{typecase} expression is the union of types of all right-hand sides of the typecase clauses.

The join in normal form is that union. `Specification/basic/expressions/type-annotation.tex:20-23`, "Type Ascription", governs the mend:

> The value of the expression is the value of the subexpression.  The static type of the expression is the ascribed type. The type of the subexpression must be a subtype of the ascribed type.

**Sentences made false: none.** I searched `typecase.tex`, `if.tex`, `case.tex`, `try.tex`, `label.tex`, `inference.tex`, `types-vals-vars.tex` and Appendix I for what they say of a typecase's type and of the compiled path. The check of the tree is no part of the language.

## 3. The mend: what an ascription and a join leave above a value

`TypeAscriptionDesugarer` drops an ascription after the type check and leaves its value, at the value's own type. The nodes around it keep the ascribed type. The probe's report has this as cause 6 and saw it at a block alone. Its count held 14 ascriptions and 8 atomic expressions of the prelude, 6 and 2 of the one library. I read `TreeCheck`'s rules against this desugarer and wrote programs for what I found. All of them ran on the base build.

**The check stopped valid programs.** `n: ZZ32`, `one(x: Any): ZZ32`:

| Program | Node | What the patch said |
|---|---|---|
| `atomic (n typed Any)`, `atomic (d typed Shape)` | `AtomicExpr` | after the desugaring: 'AtomicExpr has a type that does not fit its parts: Any is not ZZ32' |
| `(one typed (ZZ32 -> Any))(n)`, and so for a variable and a function expression | `_RewriteFnApp` | after the desugaring: '_RewriteFnApp has a type that does not fit its parts: Any is not a subtype of ZZ32' |
| `if b then atomic n else (if c then x else 1 end) end`, `x: Any` | `AtomicExpr` | after the type check: the same. `Functionals.joinInto` gives the atomic expression the type of all results, cause 7 |

The tree of rung C, which holds all pieces, says the same. So `OPEN` has these kinds now beside the block's, under the same two causes: `FITS AtomicExpr` and `FITS TryAtomicExpr` at both stages, and `FITS _RewriteFnApp.above` after the desugaring. The last is a kind of its own, the call whose type lies above its function's range. A call whose type lies beside the range is refused as before.

**A cast that programs need was lost.** A clause that ends in an ascribed pair:

    f(o: Any): (Shape, Any) = typecase o of
        String => (Disc, 1) typed (Shape, Any)
        else => throw ...
      end

On the base the typecase had a union for its type, with `Bottom` in it, so the function's result was always cast. Now the clause's block has the ascribed type, equal to the typecase's, and nothing was cast: `IncompatibleClassChangeError: Class ...ConcreteTuple...Disc...ZZ32... does not implement the requested interface ...Tuple...Shape...Any...`. So it was at every place in the clause that I tried, ten: alone, after another expression, after a local declaration, after a local function, in `atomic`, `if`, `label`, `try`, `case` and another typecase. `CodeGen.castResult` now casts from the type of the value that the node passes on (`CodeGen.passedOn`), and not from the node's own. It is one function, which every clause, branch and body asks. A clause that ends in a call of an ascribed function, `(pairOf typed (ZZ32 -> (Shape, Any)))(3)`, was not among the ten and died too: such a call leaves its value at its function's range (`CodeGen.leftAt`).

This also cures two things that the base has: the same pair at the end of a function's body, and `self typed T` in an arm, a `VerifyError` there. A call's argument that passes on an ascribed pair still dies, as on the base (`programs/AscribedArgument.fss`, `NEW-J-4`). Rung C cures it.

**For the gather.** The mend merges with P, M, A, R, S and F without a conflict (`git merge-tree`). With C there is one, in `CodeGen.java`: C has no `castResult`, and its side of the conflict is empty. **C's side stands**, and `passedOn`, `leftAt` and the branch for a union in `heldAboveDeclared` go, with the import of `LetExpr`. C asks what was left on the stack, which is the same rule. The lines in `TreeCheck.java` stay. I ran my tests on C's tree as it stands: `TypecaseArmAscribed` passes there, and `AscriptionPassedOn` waits for the lines in `TreeCheck.java`.

## 4. The patch as applied

| Commit | What |
|---|---|
| `505eb42518` | `1-tests.patch`, 14 files |
| `b69f10bc0c` | `2-code.patch`, 12 files |
| `ad86c67e6f` | the mend, its two tests and one more unit test; two expected failures |
| the commit of this report | one expected failure |

Both patches went on whole. After them, `git diff cf672c4f42ba80bb2b723e040476311d96a71e84 -- ProjectFortress Library default_repository/configuration` printed nothing. Of the patch's own lines, the mend changes three places: `OPEN` and `call` in `TreeCheck.java`, and `castResult` in `CodeGen.java`. The skeptic's commits change `OPEN` and `castResult` further, put the branch for a union back into `heldAboveDeclared`, and change one line of `CaseExprDesugarer.java`, which the patch leaves alone.

## 5. The tests

**The failing run of the patch's tests**, on the base build `ad3f58c981`, with the failures written down before it:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base46 <caches> junit <the 8 .test files that 1-tests.patch adds or changes>

`Tests run: 13,  Failures: 8`.

| Test | On the old code |
|---|---|
| `TypecaseJoinOfArmsRun`, `TypecaseTupleClauseTakenApart` | the link: 'Right-hand side has type OR((ZZ32, String),BottomType), but left-hand side is a tuple of 2 variables.', and so for `OR((Disc, ZZ32),(Shape, ZZ32))` |
| `TypecaseArmsLeftAtJoin` | the link: '… is not applicable to an argument of type (OR(Any->ZZ32,ZZ32->ZZ32), NaturalNumeral[\1,10,5\])', and the tuple's message |
| `TypecaseNameTupleIntersectionLink`, `XXXTypecaseNameTupleIntersection` | the link: the tuple's message at the case that the patch moves here. The run finds no class |
| `TypecaseClauseNamePassedOn`, `TypecaseNameOfTwoTypesInUnion` | pass. They are programs that the new check must not stop. The second did fail on the patch without its last mend, `plan-46/before-the-launch.md` |
| `XXXTypecaseNameTupleBranches` | is refused at line 11, as it expects. The patch takes the other case out of it |

**The failing run of the mend's tests**, on `b69f10bc0c`, the patch as it was, with the failures written down before it:

- `AscriptionPassedOn`, `Tests run: 4,  Failures: 4` with the next: 'AscriptionPassedOn.fss:22:25-36: AtomicExpr has a type that does not fit its parts: Any is not ZZ32'. On the base build it passes.
- `TypecaseArmAscribed`: its first run stopped at a slip of mine, two functions of one name. Then `Tests run: 2,  Failures: 1`: it links and dies with the `IncompatibleClassChangeError` above. The case of `self` came after that run. It dies on the base with 'VerifyError: Bad return type'.

**The passing run**, on `ad86c67e6f`'s code:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh pass2 ProjectFortress/compiler_tests <the 8 files, the four programs of climb batch 45, XXXApiContractApplied, and my four>
    OK (28 tests)

    ant testOnly -DtestPattern=TreeCheckJUTest
    Tests run: 19, Failures: 0, Errors: 0

`TypecaseArmAscribed` with its case of `self`, and `AscriptionPassedOn`, once more: `OK (4 tests)`. Before that case, both also passed against the one library. Both pass under walk. `ant compileAll` and both libraries build, each twice, for the patch and for the mend.

The patch has 18 of these unit tests, and the mend adds one. Rung P adds another, so the merged tree has 20.

**The three expected failures**, each seen as the harness reports it, and red with the defect taken away: `XXXCaseInCase`, `XXXAscriptionInAscription`, `XXXArrowResultsCoerced`. All three fail in the same way on rung C's tree. Walk passes each.

**The class files of the two libraries**, against the base build's with `byte-oracle/jarcmp.py`, since E changes none: 14 classes differ, all of the one library. Twelve are the probe's, in `RangeInternals`, the name of a union. Two are new, in `FortressLibrary`: point 2 below. The mend changes none.

**What I searched and ran beside.** The search for gated programs is made (the gate before the launch), so I ran none. I wrote thirteen programs of my own, for the prelude, the one library or both: setters and compound assignments with coercions; comprehensions, reductions and arrays; coercions in tuples, in local functions, in `try`, `label` and varargs; coercions of arrow types and of unions; names of two types at a dozen places; overloaded functions as values; `while`, `atomic`, `label` and `exit` one inside the other, `finally`, `case`; `self` at its type parameter. No other valid program was stopped among these; the skeptic found one, at `OpRef.argument` and `MethodInvocation.argument`. A `typecase` in a clause of another whose union is coerced, `OR(String,OR(String,ZZ32))` before, was refused on the base and runs now.

**What I left.** No suite, no count, no timing, no distance: the section says so. `FITS TryAtomicExpr` has no program that needs it, since the code generator stops at every `tryatomic` (R-353). The count of `tools/tree-check` will name its two lines as such.

## 6. Points to report

1. **A valid program that the check stops, with the node.** Seven programs of section 3, at `AtomicExpr` and `_RewriteFnApp`. They ran before the patch, and run again. So did a component that passes a value to a generic operator or method at a type that the checker opens, `CNT a` for `a` of a trait that lists `Box[\E\] where [\E\]`: it was refused at `OpRef.argument` and `MethodInvocation.argument`, and compiles again, up to a run of that call (R-1430). What the check still stops could not be compiled before it either: a `case` in a `case` (`CaseExpr`, `NEW-J-1`), `Library/SetClosure.fss`, `tests/generatorTest.fss` and `tests/objectCC_shadowTest.fss` (`Juxt`, R-1481), and an api whose contract applies a function (`Juxt`, R-1791).
2. **A cast that a class file lost or gained.** `FortressLibrary`'s `__resolveBottomArgumentType` and `andCondCombine` end in a typecase of functions and lose the cast of the whole typecase to the declared arrow type. `Library/FortressLibrary.fss:1923` and `:5562` show why nothing is missing: each clause has that type itself, and `andCondCombine`'s clauses keep their own casts. The probe's report does not have the two, since the cast came with climb batch 45. And two casts that programs need were lost and are back: that of an ascribed clause (section 3), and that of a clause's name beside a value of another type parameter (`compiler_tests/TypecaseNameBesideParameterRun`). No class gained one.

## 7. Decisions

1. **The new kinds go into `OPEN`, and `TypeAscriptionDesugarer` stays.** Not taken: to hand the ascription on to the code generator, which repairs the cause. It is piece 13's, and the batch's record keeps it from this rung.
2. **A call above its function's range is a kind of its own**, `_RewriteFnApp.above`. Not taken: to open `_RewriteFnApp`, under which a call of a wrong type beside the range would pass after the desugaring.
3. **`castResult` looks through the nodes that pass a value on.** Not taken: a cast at the end of each block, declaration and atomic expression. It would reach a call's arguments too, in four places that rung C writes anew.
4. **The expected failure of `case` in `case` names the check's words**, 'CaseExpr should be gone'. The probe saw the code generator's, 'Can't compile CaseExpr', on a build without the check.

## 8. Defects

- `NEW-J-1`, a `case` inside a `case`, and `NEW-J-2`, an ascription inside an ascription: the probe's two drafts, run again on this tree.
- `NEW-J-3`: a `typecase` and a `label` do not coerce one function among their results to the expected arrow type, and an `if` does. The base has it. What settles it: `inference.tex` gives a clause of a typecase and the value of an `exit` the expected type of the whole, in the list in which a branch of an `if` stands, and walk runs all three.
- `NEW-J-4`: a call's argument that passes on an ascribed pair. The base has it, and rung C cures it.
- `NEW-J-5`: a numeral in a pair that an `exit` gives, where the label's body ends in that `exit` alone and the label is a branch of an `if` (`programs/ExitNumeralInTupleAlone.fss`). The base has it, and rung C's tree runs it.
- Mended here, though the base has it: a `case` that is coerced from a union, `case n of 3 => n else => wide end` for a `ZZ32` and a `ZZ64` at a `ZZ64`, stopped the compile (`compiler_tests/CaseCoercedCompiled`). The patch brought it to a `case` with a typecase in a clause, which ran on the base.
- Pieces beneath mine: none found in E.
