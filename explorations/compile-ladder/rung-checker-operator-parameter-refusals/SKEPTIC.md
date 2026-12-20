# Rung D3 (`rung-checker-operator-parameter-refusals`): the skeptic's check

Head judged: `feb5bc1e70`, the worker's last commit. One launch of this role worked the rung (no earlier `SKEPTIC.md`, no earlier "Skeptic's" commit). The skeptic's commits: `d47dc9c9ac` (corrections of `record.md` and `REPORT.md`), then this file. No code of the tree is changed by the skeptic, so nothing was built and no suite was run again; the report's count and distance tables are those of the worker's head (`ba422dc28d`'s code), and the gate's tables on the merged tree are the record.

Verdict: **approved**. The change does what the section asks, at the places that it names, and no fix of code was owed; the corrections are of the record.

## What was checked, and how

1. **REPORT.md and record.md** are on the branch (the first step's lines: "REPORT.md: on the branch", "record.md: on the branch").
2. **The count stage, run by the skeptic on the base build and on the worker's head in one session** (`compiler.md`, "The checker's time"; `time explorations/coordinator/tools/checker-count/run.sh $S/$N.txt $S/$N`, the base's from `/home/user/fortress-base42c`, the head's from the rung's worktree, built at `ba422dc28d`'s code): the two tables are equal, and equal to the worker's `change` table; the two `run.txt` files, each tree's and scratch's path replaced by one word, are equal (34 lines), and equal to the worker's normalised `change` and `pass` files. `#total 0`, `#locations 0`, `#crash none`. Times, 4 CPUs, `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family: 6`, `model: 207`, `cpu MHz: 2100.000`, booted 2026-12-20 06:43:11, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`: base 162.1 s real, 231.0 s user (load 1.34 at start); head 156.1 s, 226.7 s (load 3.66). The worker's runs (base 115.9 s, change 112.1 s, pass 138.8 s) were taken on another boot, so they are compared only in order of size, which is the same: no slowdown. The stages' starts against the last change of code, read in the worker's transcript: the `change` count on `a86fe5aad4` (01:58:22, before step 5, and named so in `REPORT.md`); the `pass` count started in the call that committed step 5 (02:05:39), after `build3` built step 5's edit; the distance stage on `ba422dc28d` (02:08:07), `compare.sh`: 'DISTANCE SAME   0', `errors.tsv` its header alone.
3. **The tests first**, by time and call id in the worker's transcript. A Fortress program observes each goal, and each test came first:
   - `tests/OprParamOverloadRefused.test` (step 1): the call `DgS5ns` at 01:27:42 echoed 'Expected failure: the driver prints 'FAIL	one	tests/OprParamOverloadRefused.fss	refused at compile, not as its .test names: ...' ...' and started the gate's driver over the worker's one-line list, before the first edit of code (01:34:11); its log ends `FAIL	one	tests/OprParamOverloadRefused.fss	refused at compile, not as its .test names`, `EXIT=1`, the compile's own output 'ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id', as the line said. Seen passing on `a86fe5aad4` under both libraries ('PASS refused at compile as its .test names'). That run predates step 5's change of code (`ba422dc28d`), after which no compiled run of the family was made; the skeptic's `fortress typecheck` of the test on the head's build (check 5, below) prints its three refusals, 'File OprParamOverloadRefused.fss has 3 errors.', so the key holds on the last code.
   - `compiler_tests/OprArmDispatchLink.test` (step 2): the call `bWRS7S` at 01:33:00, before any edit, echoed 'Expected failure: junit reports FAILURES!!! ... its link fails on the base checker's crash, 'ClassCastException: ... NamedOp cannot be cast to ... Id'' and ran the promoted program's `link` (then named `OprArmDispatch.test`): `java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id`, 'Tests run: 2,  Failures: 2'. The pair as committed ran at 01:36:56 (`hkbReV`) with its own 'Expected failure:' line, on the tree's base build: the edits of 01:34 and 01:35 were compiled only into a scratch folder ahead of the class path (`tmp/quick/classes`), and the tree's first `ant compileAll` started at 01:37:08 (`NzbWej`); the link red at the same crash. Seen passing in `ant testQuick` on `ba422dc28d`: 'link .../compiler_tests/OprArmDispatch  OK', the run 'REACHED', 'Saw expected failure (Exit code != 0)'.
   - The first `XXX` test added, `compiler_tests/XXXOprArmDispatch.test`, was run red once on a deliberate fix (`oprarm-deliberate`: 'Did not see expected failure'), as `tests-writing.md` asks.
4. **The diff, line by line**, against `Specification/basic/trait-parameters.tex`, "Operator Parameters" (its two restrictions and its rule for an operator method named by an operator parameter), `advanced/overloading.tex`, "Subtype Rule", and the section:
   - `SNodeUtil.alphaRenameTypeSchema` renames an `opr` parameter to a fresh `NamedOp` (`makeFreshName` keeps the kind of name, `SNodeUtil.scala:364-368`), and builds its `StaticParam` with the constructor that `NodeFactory.makeStaticParam(StaticParam, Id, List)` calls, with the same fields (`nodes_util/NodeFactory.java:2004-2009`); the factory's `Id` parameter cannot take an operator name. A smaller form would widen that factory's parameter to `IdOrOp`, an edit of `NodeFactory.java`, a file outside the section that every rung's code reaches; not taken, and no trim.
   - The three inference-variable sites of `TypeSchemaAnalyzer` now match `n: Id`: every parameter named by an `Id` (a type or a size) is read as before; an `opr` parameter, whose name is an operator, is skipped where it crashed. `boundsSubstitution` keeps an `opr` parameter as it keeps a size (`:638-641`). The skeptic's programs show both directions of the Return Type Rule at an `opr` parameter: the valid pair accepted (`OprArmDispatch`, `SkInstGood`, `SkFnMethod`), and two invalid pairs refused (`SkRtrBad`, `SkInstBad`), each crashing on the base.
   - `checkOprInstances` (`OverloadingChecker.scala:858-880`) is the two restrictions as the specification words them, "of the same fixity" included (`SkValid`'s prefix and infix methods given one operator compile); `checkOprParameterMethods` (`:791-848`) is the section's step 3 as worded, "at each name that an instance of its type in the component passes, or at every operator name of the component where none is fixed". Both read instances only from `oprInstances` and `passedOperators`.
5. **Where the fix belongs.** The precedents that `REPORT.md` names hold at the base (`OverloadingChecker.scala:661-681`, `objectExpressions`; `:646-650`, the report-once by text; `TypeSchemaAnalyzer.scala:636-637`, the sizes kept). `oprParameterTexts` writes `getKind.isInstanceOf[KindOp]`, the test that `NodeUtil.isOpParam` makes (`nodes_util/NodeUtil.java:467-469`), as `TypeSchemaAnalyzer.scala:641` writes it too: no new device.
6. **The tests read against the specification**, and `fortress typecheck` on the family test with the rung's build under the one library: its three refusals are 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of the return type of (Any, ZZ32)->String' (the rule of `trait-parameters.tex`, "Operator Parameters", at the instance `Bar extends Baz[\OTIMES\]`, by the Subtype Rule), 'The opr parameters OPA and OPB of Q are both given OTIMES, though Q declares or inherits operator methods of one fixity for both: the operators passed for them must differ.' (restriction 1) and 'The opr parameter ODOT of R is given OTIMES, the name of an operator method of the same fixity that R also declares or inherits: an opr parameter must not be given such a name.' (restriction 2): each as the specification says. Each test file holds one comment line; `OprArmDispatch.fss`'s messages cite `overloading.tex, section "Overloading Resolution"`, which is a section of `Specification/basic/overloading.tex`. The four rows' reproducers, typechecked on the head's build, are each refused with one error, as `REPORT.md` says (`OprOwnOperator.fss`, `DeOprSameActual.fss`, `OprO3.fss`, `OprParamOwnMethodTrait.fss`).
7. **Names added** (check 10): each new member's name occurs in `OverloadingChecker.scala` alone, but `providedBy`, which also names a local function of `STypesUtil.providedMethods` and a private method of walk's `OverloadedFunction`, neither in the checker's class; `OprArmDispatch` names the three test files alone.
8. **The ledger and the siblings.** `ledger.py find --open` on the new words found R-1243 holding NEW-D3-2's cause (`STypesUtil.gatherMethods` keys each inherited method by its declared name, there in the abstract-method check); NEW-D3-2 stays its own row, a provider check's case, and now names R-1243 (`d47dc9c9ac`). The team's `other_compiler_tests/OprPa2.fss`, which crashed on the base, is now refused by R-1243's check, 'The inherited abstract method <=(...) from the trait Compareish[\Foo,BELOWEQ,ABOVE\] has no concrete implementation in the object Foo'; no suite runs it. Walk's 'Expect all oprefs to be top level OTIMES', at a call of an inherited `opr`-parameter method whose operator no top level declares (`SkValid2`, `SkR1Inherit` under walk), is R-1519's case under another message.
9. **The report.** Its five provenance lines were opened at their lines: the rows at `fortress-gap-ledger.md:798`, `:803`, `:812`, `:773`; `verdicts.tsv:449-450`; `trait-parameters.tex:245-267`, `:273-275`, `:278-284`; the precedents at the base. One citation was off, `checkOprParameterMethods` at `:791-856`, which runs into the next member's comment; corrected to `:791-848` in both files (`d47dc9c9ac`). The whole suites that a checker edit asks ran on `ba422dc28d`, the head's code: `ant testQuick` 'BUILD SUCCESSFUL' (CompilerJUTest 'Tests run: 1689, Failures: 0', LibraryJUTest 69, OtherCompilerJUTest 105), `ant testOneLibrary` 'BUILD SUCCESSFUL' ('Tests run: 892, Failures: 0'). No sentence of the specification is made false: the rung builds what `trait-parameters.tex` says, and no `\revision` or Appendix I entry names these rows.
10. **The failure-mode question.** The rung turns the checker's crash into a compile for each valid program with an `opr`-generic declaration in an overload set, and one of them then runs a quiet wrong value: `OprArmDispatch`'s `pick(s)` for an `OpBox[\+\]` behind a `Shape` answers the plain arm's `Plain()` (its `tag()` 1), where "Overloading Resolution" picks the generic arm (2). It is NEW-D3-1, gated by `compiler_tests/XXXOprArmDispatch.test`; its cause, read by `javap -c` on the compiled jar, is the dispatch method's type test (below). The crash also turns into a wrong refusal for `ProvSplit` (NEW-D3-2) and `OprPa2` (R-1243): loud, not quiet.
11. **The curator's three criteria.** Speed: the count stage's times are the same within a smoke test's noise (item 2); the walk for instances runs only in a unit that sees a type with an `opr` parameter, none in the library; where it runs, the rule's check costs two passes of the overloading check over the operator's set for each method, instance and operator, linear in the unit's operators where no instance fixes one. Smallest: the restrictions and the rule reuse `checkFunctionOverloading` and `StaticTypeReplacer`; the one repeated piece is the `StaticParam` constructor above, kept to stay inside the section's files. Correct: yes, at the places that the section names; NEW-D3-4 is a place it does not name.

## Programs

Each run with the rung's build (`bin/fortress compile P.fss` then `bin/fortress run P`, a private caches folder holding the step-7 driver's library jars, `FORTRESS_LIBRARY=one` for "one"; walk `bin/fortress P.fss`) and with the old code (`old-fortress.sh /home/user/fortress-base42c <worktree>/tmp/old-caches compile P.fss`, then `run P`, the prelude), each under `timeout -k 5 120`, `FORTRESS_THREADS=1`. No program writes a mutable variable or a field, so no four-thread run was owed.

| program | base, compiled | head, compiled | walk |
|---|---|---|---|
| `SkRtrBad` | crash, 'NamedOp cannot be cast to ... Id' | refused, 'the return type of [\opr ODOT\]OpBox[\ODOT\]->String ... should be a subtype of the return type of Shape->Shape' | loads, prints `OpBox[\+\]` (NEW-D3-6) |
| `SkInstBad` | crash, NamedOp | refused, 'the return type of OpBox[\+\]->ZZ32 ... should be a subtype of the return type of [\opr ODOT\]OpBox[\ODOT\]->OpBox[\ODOT\]' | loads, prints 1, then 'Failed to find any matching overload' (NEW-D3-6, R-1367) |
| `SkInstGood` | crash, NamedOp | `1`, `2`, `PASS` | 'Failed to find any matching overload' (R-1367) |
| `SkFnMethod` | crash, NamedOp | `PASS` | `PASS` |
| `OprArmDispatch` | crash at the link | 'FAIL:  1 =/= 2' (NEW-D3-1) | (R-1367) |
| `SkR1Inherit` (restriction 1 through `trait Q2[\opr OPX, opr OPY\] extends Q[\OPX, OPY\]`) | compiles, prints `OPA` | refused, 'The opr parameters OPX and OPY of Q2 are both given OTIMES ...' | 'Expect all oprefs to be top level OTIMES' (R-1519) |
| `SkR2Inherit` (restriction 2, the actual operator's method inherited from `S`) | compiles, prints `ODOT` | refused, 'The opr parameter ODOT of R2 is given OTIMES ...' | prints `ODOT` |
| `SkObjExpr` (restriction 1 at an object expression) | 'emitDesc of type Q[\OTIMES,OTIMES\] failed' | refused, restriction 1's words | refused at load |
| `SkTypeAnn`, `SkTypeAnnR2` (an instantiation written as a parameter type) | compiles; run: 'ClassFormatError: Duplicate method name "OTIMES⚙0"' | the same (NEW-D3-4) | `SkTypeAnnR2` loads and prints `declared` |
| `SkValid2` (two parameters given two operators; `R[\OCIRC\]` beside `R`'s own `OTIMES`) | crash, NamedOp | `PASS`, both libraries | 'Expect all oprefs to be top level OCIRC' (R-1519) |
| `SkPrefixOnly`, `SkPrefixInfix` (a prefix method named by an `opr` parameter) | compiles; run: 'Unable to read serialized data for SkPrefixOnly⟦$prefix OMINUS⟧...' | the same, both libraries (NEW-D3-5) | 'Expect all oprefs to be top level prefix OMINUS' (R-1519) |
| `SkRuleGood` (`Baz[\OTIMES\]` beside `OTIMES(a: Any, ...)`, `Baz[\OCIRC\]` beside `OCIRC(a: Tok, ...)`) | `PASS` | `PASS`, both libraries | `PASS` |
| `SkRuleBad2` (`Bx[\ZZ32, OTIMES\]` beside `OTIMES(a: Any, b: ZZ32): String`) | compiles, prints 3 | refused, the return type rule's words | — |
| `SkRuleGood2` (`Bx[\String, OTIMES\]` beside it) | `PASS` | `PASS` | — |
| `SkRuleCtor` (`R[\OTIMES\](3)` beside `OTIMES(a: Any, ...): String`) | compiles, prints 3 | refused, the return type rule's words | prints `t` |
| `SkRuleGenericInst` (`Ob[\T, OTIMES\](v)` in a generic function) | compiles, prints `t` | refused, 'Invalid overloading of OTIMES ... [\T\](Ob[\T,OTIMES\], T)->T' | prints `t` |
| `SkTwoOpr` (two traits' `opr` methods both given `OTIMES`), `SkTwoPlain` (two traits' plain `OTIMES` methods) | — | both compile and print `1`, `b`: the rule's reading agrees with the checker's reading of plain functional methods | — |
| `OprPa1`, `OprPa3` (team) | crash, NamedOp | compile and run | — |
| `OprPa2` (team) | crash, NamedOp | refused by the abstract-method check (R-1243) | — |
| `TypeAliasExpansion`, `XXXOprParamMethodWalk` (on step 7's list, one library) | compile, run clean | the same | — |

The programs that the new rows cite:

    component SkTypeAnn
    export Executable
    trait Q[\opr OPA, opr OPB\]
      opr OPA(self, o: ZZ32): String = "OPA"
      opr OPB(self, o: ZZ32): String = "OPB"
    end
    f(x: Q[\OTIMES, OTIMES\]): ZZ32 = 1
    run(): () = println("declared")
    end

    component SkTypeAnnR2
    export Executable
    object R[\opr ODOT\](v: ZZ32)
      opr ODOT(self, o: ZZ32): ZZ32 = 1
      opr OTIMES(self, o: ZZ32): ZZ32 = 2
    end
    g(x: R[\OTIMES\]): ZZ32 = 1
    run(): () = println("declared")
    end

    component SkPrefixOnly
    export Executable
    trait Pg[\opr PRE\]
      opr PRE(self): String = "PRE"
    end
    object M extends Pg[\OMINUS\] end
    run(): () = do
      assert(OMINUS M, "PRE", "the prefix method given OMINUS")
      println("PASS")
    end
    end

    component SkValid2
    export Executable
    trait Q[\opr OPA, opr OPB\]
      opr OPA(self, o: ZZ32): String = "OPA"
      opr OPB(self, o: ZZ32): String = "OPB"
    end
    object O extends Q[\OTIMES, OCIRC\] end
    object R[\opr ODOT\](v: ZZ32)
      opr ODOT(self, o: ZZ32): ZZ32 = v + o
      opr OTIMES(self, o: ZZ32): ZZ32 = v o
    end
    run(): () = do
      n: ZZ32 = 3
      r = R[\OCIRC\](5)
      assert(O OTIMES n, "OPA", "OPA given OTIMES")
      assert(O OCIRC n, "OPB", "OPB given OCIRC")
      assert(r OCIRC n, 8, "ODOT given OCIRC")
      assert(r OTIMES n, 15, "the object's own OTIMES")
      println("PASS")
    end
    end

    component SkRtrBad
    export Executable
    trait Shape
      tag(): ZZ32
    end
    object OpBox[\opr ODOT\]() extends Shape
      tag(): ZZ32 = 2
    end
    pick(x: Shape): Shape = x
    pick[\opr ODOT\](x: OpBox[\ODOT\]): String = "generic"
    run(): () = println(pick(OpBox[\+\]()))
    end

    component SkInstBad
    export Executable
    object OpBox[\opr ODOT\]()
      tag(): ZZ32 = 2
    end
    pick(x: OpBox[\+\]): ZZ32 = 1
    pick[\opr ODOT\](x: OpBox[\ODOT\]): OpBox[\ODOT\] = x
    run(): () = do
      println(pick(OpBox[\+\]()))
      println(pick(OpBox[\-\]()).tag())
    end
    end

NEW-D3-1's cause, `javap -c -p` on `OprArmDispatch.jar` compiled with the head's build under the prelude:

    public static OprArmDispatch$Shape pick(OprArmDispatch$Shape);
         1: instanceof    #42                 // class "OprArmDispatch$OpBox⟦ODOT⟧"
         4: ifeq          15
        11: invokestatic  #48                 // Method "OprArmDispatch⚙$pick⟦ODOT⟧..."
        19: invokestatic  #53                 // Method "pick⚙":(LOprArmDispatch$Shape;)LOprArmDispatch$Shape;

The arm comes first, so the checker's order of the arms is right; its type test names the stem annotated with the parameter's own text, `ODOT` (`OverloadSet.makeTypeStructure`, `compiler/OverloadSet.java:1341-1356`, `Naming.oprArgAnnotatedRTTI`), which an `OpBox⟦+⟧` is not.

## Findings and what was done with each

1. **NEW-D3-1's cause was unread** (`record.md`: "Whether `OverloadSet` leaves the arm out or its type test fails is not read."). Read above; the row's notes now name it. A correction (`d47dc9c9ac`).
2. **NEW-D3-2 shares R-1243's cause** and did not name it. Its notes now do. A correction (`d47dc9c9ac`).
3. **The restrictions are unchecked at an instantiation written as a type** (`SkTypeAnn`, `SkTypeAnnR2`): the program compiles and the run stops at the instance's class, 'ClassFormatError: Duplicate method name', on the base and on the head. The specification's restrictions hold for "any instantiation" of the type; the section's step 4 names the places where the rung checks them, "an extends clause or an object's instantiation", and the rung checks both. Not fixed here: a written type is a third place that the section does not name, and the checked tree that the overloading check walks also holds the checker's inferred types, so reading every written trait type means deciding how one instantiation is counted once, a design past a repair. Row NEW-D3-4, home 3 by fork X18 (the row, its programs here), and a settled fix for the batch after.
4. **A compiled prefix method named by an `opr` parameter dies at its call** (`SkPrefixOnly`, on the base and the head, both libraries): row NEW-D3-5, home 3 by fork X18; not the rung's (the code generator).
5. **Walk's load check accepts a pair that the Subtype Rule refuses by its return types at an `opr`-generic arm** (`SkRtrBad`, `SkInstBad`): row NEW-D3-6, home 3 by fork X18; not the rung's (walk).
6. **The family test's compiled pass predates step 5's change of code**: closed by the skeptic's `fortress typecheck` on the head's build (item 3 above); no change.
7. **One citation off** (`:791-856`): corrected (`d47dc9c9ac`).

No fix of code was made, so none is contested; each correction is settled by the brief's list of corrections.

## The drift check

The decision sites that the diff adds or widens, of the five kinds:

- **The declarations that an instance's operator puts into an overload set, and what an instance passes for an `opr` parameter** (a dispatch arm, or the declaration that a call runs): `oprInstances` and `passedOperators` (`OverloadingChecker.scala:698-766`), read by both new checks and by nothing else. The search of `ProjectFortress/src` for what they decide, an instance's operator argument (`OpArg`, `SOpArg`, `KindOp`, `isOpParam`): in the checker, `StaticTypeReplacer.forOpArg` (`compiler/typechecker/StaticTypeReplacer.java:214-218`), the one substitution, which `providedBy` and the rule's reading call rather than repeat; `STypesUtil`'s matching of static arguments to parameters (`useful/STypesUtil.scala:399`, `:416`, `:431`, `:627`, `:863`, `:894`, `:1009`) and inference over operators (`:1107`), which answer other questions (a kind's fit, an instance inferred at a call); `TypeAnalyzer` and `ExportChecker`, equality of arguments. Two checker places should read the instance's operator and do not: `checkProvider` through `gatherMethods` (NEW-D3-2) and the abstract-method check (R-1243), each outside the section's members, reported for the batch after. Outside the checker, each layer decides it for its own output: the code generator's names (`compiler/codegen/CodeGen.java:654`, `compiler/NamingCzar.java`) and its dispatch test (`compiler/OverloadSet.java:1341-1356`, NEW-D3-1's cause), walk's `EvalType.forOpArg` and `OprInstantiaterVisitor`; none decides the checker's question again.
- **An `opr` static parameter read as an operator name, not an inference variable** (`TypeSchemaAnalyzer.scala:354`, `:376`, `:498`, `:638-641`; `SNodeUtil.scala:192-210`): the search for a static parameter's name read as an `Id` (`asInstanceOf[Id]` under `scala_src/`) finds each remaining site filtered to a type parameter (`OverloadingOracle.scala:156`, `:164`, `KindEnv.scala:177`), to an `Id` name (`STypesUtil.scala:1256`, `:2277`), to a `where` clause's `extends` (`STypesUtil.scala:252`, `OverloadingChecker.scala:1516`), or, in `disambiguator/ExprDisambiguator.scala:873`, behind `!NU.isOpParam(sp)`; the three that rename a method's own parameter whatever its kind (`OverloadingChecker.scala:326`, `STypesUtil.scala:2100`, `AbstractMethodChecker.scala:206`) are reached only through `StaticTypeReplacer.java:210`'s crash, NEW-D3-3. No second reading of the parameter in the comparison is left.

No site decides again what code elsewhere decides; nothing to move.

## Points to report

As `REPORT.md`, section 7, lists them, each reached and none holding the push: each test failing on the base and passing after, the promoted test by its old and new names (`XXXOprArmDispatch.fss` to `OprArmDispatch.fss`, `XXXOprArmDispatch.test` to `OprArmDispatchLink.test`, a new `XXXOprArmDispatch.test`); each check by file and member, and its words; the count's and the distance's tables, equal to the last landed gate's, no new refusal in the one library; the checker's timing; the drift check's places (above); no declaration of either library refused, the team's `OprPa3` kept valid by fork X29's narrower reading; the Return Type Rule at an `opr` parameter, fixed in step 2's commit; the open rows that cite the edited files; no sentence of the specification made false.

## For the curator

- Fork, as the worker files it: the reach of `trait-parameters.tex:278-284`, the letter (every operator of the component, over the type's parameters) or the instances' reading landed by fork X29's default.
- Settled fixes for the batch after: NEW-D3-1 (`OverloadSet`'s dispatch test at an `opr` argument), NEW-D3-2 (`checkProvider`'s names, beside R-1243), NEW-D3-3 (the crash on a shadowing `opr` parameter), NEW-D3-4 (the restrictions at an instantiation written as a type, by "any instantiation"), NEW-D3-5 (a compiled prefix `opr`-parameter method), NEW-D3-6 (walk's load check at an `opr`-generic arm).
