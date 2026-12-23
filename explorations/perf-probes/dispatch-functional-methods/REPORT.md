<!-- The probe of a compiled call that reaches another component's functional method (R-1307) and generic declaration (R-1635): where the call's set is decided, which declarations it holds and what each arm calls, a prototype whose 18 programs print walk's lines but for two walk defects, what it changes in the class files, the ways not taken, the rung that it makes, and five draft rows. -->

# A compiled call that reaches another component's functional method (R-1307, R-1635)

Brief: the coordinator's of 2026-12-22, so that the next batch can hold the repair with its design decided (P-205). Base: `8d28c2eb3a`, whose code is `7263291eb8`'s. Worktree seeded from the built main tree, removed at the end. Nothing of the original tree is changed by this commit: the prototype is `prototype.patch` beside this report, the programs `Dfm*.fs?`, the runner `run-probes.sh`. Line numbers are the base's, under `ProjectFortress/src/com/sun/fortress/`.

## Where it stands, 2026-12-23

- **Landed** as designed, climb batch 43's rung D (`75f4ac8e29`): the prototype byte for byte, then two fixes of the rung's skeptic. R-1307, R-1635, R-1662, R-1663 and R-1664 are closed. The landed form is in F-444 and F-603.
- **What the skeptic found that the design lacked:** a caller's own lone generic declaration had no table of instances, so such a program died; and no arm asked the bound that a `where` clause gives (`../../compile-ladder/rung-compiled-call-reaches-functional-method/SKEPTIC.md`, "The fixes").
- **Left:** a set of generic declarations of which none is less specific than every other (R-537); a method that a generic trait declares at its own static parameter (R-1675); a call at a tuple held as an `Any` (R-1310); two defects of walk (R-1665, R-1666).
- The library's `=` no longer needs it: the 37 declarations that such a call would have reached left the library in the same batch.

## 1. The design

**The set of a call holds each visible declaration below the chosen one that no other member's own method already runs.** One function decides it, `STypesUtil.reachedOverloadings` (`scala_src/useful/STypesUtil.scala:1437`); the design changes that function and adds no other site that decides it.

1. *Below.* A visible declaration of the name is a candidate where its declared domain lies at or below the chosen declaration's (for a functional method the domain holds `self` at its place), and does not exclude the call's. It is a function or a functional method, plain or generic. Two conditions of the base go: `ty.getMethodInfo.isNone` (`:1459`, R-1307) and `!hasStaticParams(ty)` (`:1454`, R-1635). The chosen declaration may itself be a functional method: the guard `bestArrow.getMethodInfo.isSome` (`:1444`) keeps dotted methods alone (`selfPosition == -1`).
2. *Already run.* A member `m`'s own method is its owner's dispatch method at `m`'s header. It runs `d` in three cases: `d` is the same owner's; `m` and `d` are functional methods with `self` at one place, and `d` has no static parameters of its own, so that the receiver's class dispatches (F-399, F-490); or `m`'s owner has a functional method between them that the receiver's class takes to `d` so. The order matters: an owner's dispatch then a receiver's composes, a receiver's then an owner's does not (`DfmInter`'s `pair`).
3. *Left out* is a `d` that a member of the set runs, unless `d` lies below another member that does not run it and that the first is not below: that member's arm would take `d`'s arguments first (`DfmInter`'s `f`).

This replaces the base's last line, "where the set then holds the declarations of more than one owner" (`:1464`): a set of one owner keeps its direct call because the chosen declaration's own method runs every other member. So a call that reaches nothing new keeps its set and its direct call, and its class file stays.

**What the arm calls.** For a functional method: its component's static method of the method's name, at the method's header (`CodeGen.functionalMethodWrapper`, `:4590`), which `AmongApis.invokeParticularMethod` (`compiler/OverloadSet.java:3063`) already names for any `Functional`. That method is the component's own dispatch where the component overloads the name, and it ends in a call on the receiver, so an object's override runs (`Ell` in `DfmPlain`). No change is needed there. An arm at an abstract functional method works the same way, since its wrapper is written too (`:4496`, read in the code; no run shows it).

**R-1635 comes by the same road.** The set takes the generic declaration by point 1. Its arm is the one that a component's own dispatch has: `generateCall` infers the static arguments from the values and tests the bounds. It needs four edits of the code generator, none of which decides the set:

- *The table of instances.* The arm reads the generic declaration's table in the declaring component's class by a name that holds the declaration's place in the `.fss` file, which the api does not give. The arm of an api's generic declaration keeps its instances in a table of the caller's class (`AmongApis.generateClosureTableName`, `generateClosureTableOwner`; the fields beside the component's own tables, `CodeGen.java:3199`).
- *The name.* A set with two generic members takes the name that the class loader can read, as a set with one does (`OverloadRewriteVisitor.hasOneGenericMember`, `:224`).
- *The static arguments.* In a caller's set, the principal member alone runs at the template's static arguments, and it may be a generic trait's functional method; each other generic member's come from the values (`OverloadSet.atTemplateParams`, `:1527`).
- *The bounds, in a component's own set.* `atTemplateParams` reads an arm at the template's parameters without asking whether they meet the arm's bounds. Without this edit, R-537's program would go from a crash to a wrong answer, which the base already gives (`DfmTwoOwn`).

**Two neighbours come with it.** `OverloadingOracle.lteq(Functional, Functional)` (`scala_src/overloading/OverloadingOracle.scala:55`) orders two functional methods only where `self` stands at one place: it appends each one's declaring trait to its domain. `OverloadSet.split` orders the arms by it, so a set of two such methods has no principal member and no method is written. The trait is now appended only where the two places agree; this repairs the same fault within one component (`DfmMethOne`). `CodeGen.forwardToMember` (`:10480`) asks the generic cover too (climb batch 42d's review-routed.1; `DfmFwRun` is its owed program).

**The cost in the checker.** Most calls are decided without comparing the other declarations among themselves: if the chosen declaration's owner or its receiver runs each of them, and no functional method of the owner stands with `self` at another place, only the rest are compared with the chosen one. In `FortressLibrary`, 96 of 2,427 calls go further, all of `=`, `||` or `NE`. Plain domains are compared by `isSubtype` in the call's analyzer. The first form of the prototype compared every pair through the oracle, which makes new analyzers for each comparison: `FortressLibrary` then took 781 s in the suite's JVM of 768 MB, and in the final form 242 s against the base's 295 s, each one run beside other work. The figures show only that the first form is wrong and that the last costs nothing that one run shows.

## 2. Every way to do it

- **Drop the one condition and list every declaration.** It gives the row's answers (the prototype's first step). The set of `=` at `(Any, Any)` then has 115 members in place of 38; `NE` gets a set that it does not need; and a chosen functional method stays unhandled, or each `a + b` gets a set.
- **Put imported declarations in the owner's own dispatch method.** One change for every caller, but the method would then run declarations that the call cannot see, against P-181's "visible", and each component's classes change. `DfmHidRun` holds the case: walk runs the top-level body where the call's component does not import the method's trait.
- **Test at the call site, or rewrite the call into a `typecase`.** The order of dispatch written a second time, against P-204; the C6 probe rejected both (`compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, section 6).
- **One method table for each name at run time.** It replaces `OverloadSet` for every call; many rungs.
- **Change the library's `=/=`.** It mends the one wrong answer and leaves the rule broken for every program (P-190's reason).
- **R-1635 in a rung of its own.** Its set comes from deleting one more condition in the same expression, and its arms from the same class. Apart, the checker would hold a "not generic" case for one batch and lose it in the next.

## 3. What the prototype shows

`run-probes.sh <tree> <work-dir> [one]`. The base's lines are from `old-fortress.sh` on the main tree's build. With the patch, the prelude and the one library print the same lines.

| program | walk | base, compiled | with the patch |
|---|---|---|---|
| `XXXCrossComponentDispatchMethod` (R-1307) | PASS | FAIL: top-level at S =/= method at V | PASS |
| `GenBelowPlain` (R-1635) | generic plain | plain plain | generic plain |
| `DfmPlain` `lab`, one parameter, an object's override | lab Rd, lab Ell, lab top, lab Rd, lab top | lab top, five times | as walk |
| `DfmPlain` `duo`, two parameters | duo Rd, duo top, duo top | duo top, three times | as walk |
| `DfmPlain` `rev`, `self` second | rev Rd, rev top, rev Rd | rev top, three times | as walk |
| `DfmPlain` an operator | stops, 'Expect all oprefs to be top level' | opr top, three times | opr Rd, opr top, opr Rd |
| `DfmGen`, the chosen one generic | gen Rd, gen top | gen top, gen top | as walk |
| `DfmOwn`, the chosen one the caller's own | lab Rd, lab Ell, lab own; opr Rd, opr own | lab own ...; opr own ... | as walk |
| `DfmTrait`, a generic trait's method | tag Bx, tag Bx, tag top; put Bx, put top, put Bx, put top | tag top ...; put top ... | as walk |
| `DfmMeth`, the chosen one a functional method | pair R, pair P, pair P2, pair R | pair P, pair P, pair P2, pair R | as walk |
| `DfmMethOne`, one component | pair R, pair R, pair P; rap Z, rap A | pair P, pair R, pair P; rap A, rap A | as walk |
| `DfmGPlain`, generic ones below plain ones: a bound, two parameters, a size, a generic object, a type parameter returned | wa G, wb G, wc G 7, wd G, we G | the caller's own, each | as walk |
| `DfmGPlain`, `DfmWfOne` `wf`, a method with its own static parameter | wf own | wf own; in one component wf Gm | wf Gm |
| `DfmGGen`, two generic members | wa G, wa own | wa own, wa own | as walk |
| `DfmGMethRun`, the chosen one a generic trait's method | wt Q, wt Tr | wt Tr, wt Tr | as walk |
| `DfmInter`, the order between owners | f P1, f R, f top; pair R2, pair P2, pair P0, pair P0 | f P1, f top, f top; pair P2, pair P2, pair P0, pair P0 | as walk |
| `DfmHidRun`, a trait that the call's component does not import | top-level at S | the same | the same |
| `DfmFwRun`, the forwarder at a generic cover | cv generic | NoSuchMethodError | as walk |
| `DfmTwoOwn`, one component's own dispatch | round, shape | round, round | as walk |

In the two places where the patch and walk differ, walk is wrong (rows 4 and 5 of section 6): the operator's program stops in walk, and `wf`'s declared domain, `(Gm, Object)`, lies strictly below `(Top, Object)`.

`DfmEqOne`, on the one library, walk's lines, which the patch prints too:

```
ZZ16 RR64 true|false|false|true      base: true|true|false|true
NN32 ZZ64 true|false                 base: true|true
RR32 RR64 true|false                 base: true|true
as Any true|false|true|false
```

**Tests**, on the build with the final patch:

- `ONE_JVM=1 junit.sh dfm2 ProjectFortress/compiler_tests <149 .test files>`, those whose names hold overload, dispatch, cover, generic function, functional method, cross-component or assumption: 'Tests run: 235, Failures: 3'. The three are the expected failures that now pass: `XXXCrossComponentDispatchMethod`, `XXXOverloadTwoGenericBare` (R-537) and `XXXOverloadExistentialMeet`.
- `harness-one.sh` on the 204 programs of `tests/` whose names hold overload, dispatch, generic or functional method, since the overload rewrite also names walk's sets: 'OK (204 tests)', on the patch before its last edit, which touches the checker alone.
- `ant testOneLibrary`, since each string concatenation inside the library may now run another body: 'Tests run: 899, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL', on the final patch.

## 4. What it changes in the class files

`jarcmp.py`, the base's jars beside the prototype's.

- The prelude's five: 'TOTAL jars 5, entries 583, classes 476, jars differing 0'.
- The one library's fourteen: 'TOTAL jars 14, entries 3461, classes 2312, jars differing 4', 26 classes. 25 of them name a set that the base does not make: 17 in `FortressLibrary`, 6 in `String`, 2 in `FlatString`. They hold the 16 calls of `=` at `(Any, Any)` and the 50 of `||` at `(String, String)`, `(String, Any)` or `(Any, String)`. The last, `List$AnyList$DefaultTraitMethods`, has the same code: the names of two type variables that the checker opened hold its running count of them (`E#160`), which any change in the number of its schema comparisons moves. In `FortressLibrary`'s component class, the instructions that differ are the names of those calls and the four overload methods that they name; none is removed.
- microGPT's C4 and C5 quick checks and the components that they import, linked on the base and on the patch before its last edit, which changes how the set is decided and not the set: no class of theirs differs but `FlatArrays` and `ArrayAlgebra`, whose table names hold the folder that the base's run was started from. With that prefix taken out, the two are the same.

No library call gets a generic arm. The set of `||` has two members beside the chosen one, `Concatenable`'s and `FlatString`'s. The set of `=` has 37, all `=` between two different number types of `FortressBuiltin`: its method is about 1 kB of bytecode and tests up to 37 first arguments before the library's own dispatch.

**Review-queue item 712 empties the set of `=`.** The 37 are among the 82 declarations of `=` between two number types that leave the library. After that, `a = r` is `false` and `a =/= r` is `true` for a `ZZ16` and an equal `RR64`, by the general `=`, with this rung or without it. So the rung's tests rest on traits of their own, and its one test on the library asserts what holds before and after: `a = r` and `a =/= r` are never both true. The generic general `=` was not probed, by the coordinator's boot note; `DfmGen` and `DfmGGen` show a chosen generic declaration above functional methods and above another generic one.

## 5. The rung

**One rung**, about 157 lines added and 52 removed in five files:

- `scala_src/useful/STypesUtil.scala`: `reachedOverloadings`.
- `scala_src/overloading/OverloadingOracle.scala`: `lteq(Functional, Functional)`.
- `compiler/OverloadSet.java`: `atTemplateParams`, a new `boundsHold`; in `AmongApis`, `atTemplateParams`, `generateClosureTableName`, `generateClosureTableOwner`, new `tabledByCaller` and `callersTables`.
- `compiler/codegen/CodeGen.java`: `forComponent`'s tables, `RewrittenSet.sets`, `forwardToMember`.
- `compiler/OverloadRewriteVisitor.java`: `hasOneGenericMember`, which becomes `hasGenericMember`.

It closes R-1307, R-1635, the first half of R-537 (a set whose principal member is generic; `XXXGenericBoundsMeet`, a set with no principal member, still fails), and rows 1 to 3 of section 6. It leaves R-1308 (varargs), R-1310 (another number of parameters), R-1257 (written static arguments), R-1437 and R-1464.

*Tests.* The three `XXX` tests promoted, with `CrossComponentDispatchMethodLink`. The programs of section 3 as cases of the family's home, `ProjectFortress/tests/CrossComponentDispatchWalk.fss`, which step 7 of the gate compiles under both libraries, but for the operator imported twice and `wf`, which are compiled tests until walk is repaired. `DfmFwRun` and `DfmTwoOwn` as compiled tests, and `DfmEqOne`'s claim, in the form of section 4, in `one_library_tests/`.

*Checks.* The rung edits the checker and a phase that walk runs too, so `ant testQuick`, `ant testOneLibrary` and `ant testSystem`, or in a batch the gate; the count and distance stages with the checker's time; and the byte oracle, whose expected answer is that the four library jars of section 4 differ, in those classes alone, `List`'s one in the two numbers only.

*What it meets.* `generateCall`'s generic arms are the code that technical-debt item 16 would hand to one run-time function (`reviews/architecture-debt-2026-12-22/RANKED.md`); this rung adds arms and no second form of them. The checker's repeated comparisons (PLAN) touch the same analyzers: if that rung makes the oracle's comparison cheap, the quick decision of section 1 may shrink to the full rule.

## 6. For the record

**Draft rows.** `ledger.py check --rows`: each fails only its `?` number. For section 5 of the ledger (1 to 3), and for walk's (4, 5).

```
| ? | compiled, two functional methods of one component with `self` at different places are not ordered: `pair(p, o)` with `pair(self, x: Object)` in `P` and `pair(x: P, self)` in `R` runs `P`'s at an `R` held as an `Object` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Overloading Resolution" | explorations/perf-probes/dispatch-functional-methods/DfmMethOne.fss | the probe dispatch-functional-methods | siblings: R-1307, R-573. At 8d28c2eb3a: compiled 'pair pair P', walk 'pair pair R'; `rap(z, a)` likewise. `OverloadingOracle.lteq(Functional, Functional)` (`scala_src/overloading/OverloadingOracle.scala:55-65`) appends each method's declaring trait to its domain, so two with `self` at different places compare as unrelated, and `OverloadSet.split` puts no order between their arms. With the trait appended only where the two places agree, the program prints walk's lines (the probe's patch). |
| ? | compiled, a component's dispatch runs a generic declaration whose bound the value breaks: `name(q)` at `q: Shape = Square`, with `name[\T extends Shape\](x: T)` beside `name[\U extends Round\](x: U)`, runs the one bounded by `Round` | NEGATIVE-VERIFIED | implementation gap (codegen) | `advanced/overloading.tex`, "Declarations with Static Parameters" | explorations/perf-probes/dispatch-functional-methods/DfmTwoOwn.fss | the probe dispatch-functional-methods | siblings: R-537, R-1437. At 8d28c2eb3a: compiled 'name round\|round', walk 'name round\|shape', with no error. `OverloadSet.atTemplateParams` (`compiler/OverloadSet.java:1527`) reads the arm at the template's static parameters, by position, without asking whether they meet the arm's own bounds. Read at the values' types where they do not, the program and `compiler_tests/XXXOverloadTwoGenericBare` print walk's answers (the probe's patch). |
| ? | compiled, a call whose set has one member alone of its number of parameters, an api's plain declaration that its component meets by a generic one, dies: 'NoSuchMethodError: DfmFw.cv(S, S)' | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/components/source-code.tex`, "Cross-Component Overloading" | explorations/perf-probes/dispatch-functional-methods/DfmFwRun.fss | the probe dispatch-functional-methods | siblings: R-1332, R-1333, R-1310. At 8d28c2eb3a; walk prints 'forward cv generic'. The api declares `cv(x: S, y: S)` and `cv[\X extends Object\](x: X, y: X)`, its component the generic one, another api `cv(p: (V, V))`. `CodeGen.forwardToMember` (`compiler/codegen/CodeGen.java:10480`) asks `apiDeclarationAbove` alone, where an arm and a direct call ask `genericCoverAbove` too. Asked there, the program prints walk's line (the probe's patch). |
| ? | under walk, a call of an operator that two on-demand imports bring, one as a trait's functional method and one as a top-level declaration, stops with an InterpreterBug, '** bug! Expect all oprefs to be top level' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/components/source-code.tex`, "Import Statements" | explorations/perf-probes/dispatch-functional-methods/DfmOprC.fss | the probe dispatch-functional-methods | siblings: R-184. At 8d28c2eb3a: `import DfmOprT.{...}` with `opr CIRCLEDAST(x: Any, y: Any)` beside `import DfmShapes.{...}`, whose `trait Rd` declares `opr CIRCLEDAST(self, other: Rd)`. The bug is `Evaluator.getOp`'s check of the reference's lexical depth (`interpreter/evaluator/Evaluator.java:1159`). A function in place of the operator runs (`DfmPlain.fss`), and so does the operator imported by name, `import DfmOprT.{ opr CIRCLEDAST }` (`DfmOprB.fss`), the workaround. |
| ? | under walk, a trait's functional method with a static parameter of its own never runs beside a less specific plain top-level function of its name: `wf(Gmo, t)` runs `wf(x: Top, y: Object)`, not `Gm`'s `wf[\U extends Object\](self, u: U)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Overloading Resolution" | explorations/perf-probes/dispatch-functional-methods/DfmWfOne.fss | the probe dispatch-functional-methods | siblings: R-1290, R-723. At 8d28c2eb3a: walk 'wf wf own\|wf own\|wf own', compiled 'wf wf Gm\|wf own\|wf Gm', where `Gm` extends `Top`, so the method's declared domain, `(Gm, Object)`, lies strictly below the function's, `(Top, Object)`. The same across two components (`DfmGPlain.fss`). Not traced. |
```

**For FACTS.**

- In the one library, the only compiled calls that can reach another component's more specific declaration past the chosen one's own method are those of `=` at `(Any, Any)`, 37 declarations, all between two number types of `FortressBuiltin`, and of `||` at `(String, String)`, `(String, Any)` and `(Any, String)`, two each. Limits: the fourteen components at `8d28c2eb3a`, before item 712. The choice a later worker would get wrong: taking a wider set for a change of many class files. Evidence: a listing of each call's set in a build of this prototype, which names no library code, and section 4's comparison. Detail: section 4.
- A comparison of two declarations by `OverloadingOracle.lteq` on arrow types makes new type analyzers, with empty memos, also where neither declaration has static parameters (`TypeSchemaAnalyzer.subtypeEDInner`, `scala_src/types/TypeSchemaAnalyzer.scala:166-172`). The choice a later worker would get wrong: calling it for plain declarations on a path that every call takes. Evidence: read in the code; the two forms of the prototype, 781 s and 242 s for `FortressLibrary` in a JVM of 768 MB, one run each, the first beside a heavier load. Detail: section 1, "The cost in the checker".
- F-444 and F-603 change with the rung, not now.

**Defects.** Rows 1 to 5. No other.

**Sentences of the specification made false.** None: the change makes the compiled path do what `Specification/basic/overloading.tex:298-315` says.

**Decisions.**

- *What the owner's or the receiver's own method runs is left out of the set*, over listing every declaration: section 2, first way. No decision of the curator covers it; it is P-204's one place, and P-181's answer is the same either way.
- *A chosen functional method gets a set too.* R-1307's claim names the declaration that is not reached, and P-181 every call. `DfmMeth` is wrong on the base.
- *R-1635 and the own dispatch's bounds in the same rung.* Section 1; without the second, a loud failure would become a quiet wrong value.
- *Visible is what the call's component imports*, as today: `DfmHidRun`, where walk agrees.

**Commands.** `run-probes.sh`, above. A scratch build of one Scala or Java file put ahead of the build on the class path, as `compiler.md`, "Testing an edit here", gives it.

**Rules for the skills.** None.

**Questions for the curator.** None.
