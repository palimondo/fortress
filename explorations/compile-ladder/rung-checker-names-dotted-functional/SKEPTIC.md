# Rung G2's skeptic

Verdict: **approved.** The rung is right with two fixes of mine, settled by the specification's sentence and fork X29, and one correction of record.md; none is contested. Head judged: `98f749eb79` (the worker's code `55114c94f4`). Two launches of this role worked the rung: the first (07:14 to 07:20 UTC) read the briefing's slice, saved it and wrote two cross-api probes, and committed nothing; this launch reused its saved slice, its run script and its probes, and did the rest.

## What I checked

1. **The count stage, run myself in one session** (compiler.md, "The checker's time", for a reviewer). `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, the base build from `/home/user/fortress-base42c` and the worker's head from its tree, each in the background:

   | run | tree | load at start | real | user |
   |---|---|---|---|---|
   | base | `47ec9dd496` | 2.60 | 164.3 s | 215.0 s |
   | head | `98f749eb79` (code `55114c94f4`) | 12.50 | 164.1 s | 209.2 s |

   The machine was shared (load 10 to 13 during both runs), so both are slower than the worker's 98.6 s and 100.3 s, and in the same order of size: no slowdown. My two tables are equal (`diff` prints nothing, `#total 0`, `#locations 0`, `#crash none`); my head's table equals the worker's `change` table; my two `run.txt` files, each tree's path replaced by `TREE`, are byte for byte equal to each other and to the worker's `base` and `change` `run.txt` (`cmp` prints nothing). The worker's distance table (`distance-postedit.txt`, `#total 0`) and `compare.sh`'s 'DISTANCE SAME 0' are on `55114c94f4`, the worker's final code. The report's tables are those of the worker's head; I ran no stage after my fixes.

2. **The test first**, from the worker's transcript (`agent-ab1133d5f5c52bfb2.jsonl`), by time (UTC) and call id:
   - 00:51:23, `4Xsqtd`: the "Expected failure:" line echoed, then `harness-one.sh .../h1` on the three refusal programs, the seeded base build (the first code edit is `mjRJBw` at 00:59:22, the first build `8xCU72` at 00:59:57): ' Missing expected refusal at load', ' Refused at load, but did not satisfy load_exception_matches', 'Tests run: 3,  Failures: 2,  Errors: 0'.
   - 00:51:45, `UPBh1J`: the echoed line, then the driver over `list-base.tsv`, read at 00:57:59 (`NFwaVs`): 'LISTED 6 PASS 0 FAIL 6', 'FAIL one tests/DottedMethodShadowsRefused.fss compiled, not refused as its .test names', 'EXIT=1'.
   - The two cases added after the fix (object `R`, object `Os`), seen on the base's code through `old-fortress.sh`: 'old compile rc=0'; 'Ambiguous call to function m ... ZZ32->String; ZZ32->String.' rc 255.
   - The pass after the last code edit (`v8UJaz`, 01:31:52) and its build (`5f7A1u`, 01:32:00): `8TGsMn` at 01:32:42, 'OK (8 tests)', and in the same call `XXX9c.test` 'OK (1 test)', which only the rebuilt code passes; the driver over `list-after.tsv` (`x7jADD`, 01:45:10): 'LISTED 9 PASS 9 FAIL 0', 'EXIT=0'.
   - `HiddenFieldBesideFunctionalMethod` guards behaviour that holds on the base (a boundary of the new refusal): it passes on the head and exercises a hidden field beside an inherited functional method.

3. **The diff, line by line.** R-1557 (`STypesUtil.exprProvidedMembers`, `keepsOut`, `sameParameters`, `exprParamTypes`, `knownToNameBinding`): parameter types compared by `NodeComparator` at the instance that the extends clause names, the count where a type is not known; my programs below hold it across a generic instance, a field in a body and two components. R-1511 (`extendWithMethods`): `definedDecls` holds only dotted methods (`partitionDecls` leaves out functional methods, `exprInheritedMethods` reads `uberInheritedMethods` with the dotted flag alone), so an unqualified identifier that a dotted method of the type declares names those methods alone, and every other name falls through to the parent environment as before. R-1516 (`checkDottedBesideFunctional`): one defect, below (F1). Walk's copy: the first loop of `FunctionalMethodMeets.check` and the dotted members it collected are gone; the rest is the Meet Rule for Functional Methods, unchanged; its callers in `BuildEnvironments` are unchanged.

4. **Where the fix belongs.** Name binding, beside G's `checkAccessorsBesideInherited` at the same three sites, as forks X15 and X19 name it; walk's copy deleted, as W1's skeptic asked. Step 5 stopped: I read `Constructor.overriddenBy` (`interpreter/evaluator/values/Constructor.java:890-911`, only an own `override` keeps a member out) and `allMethodsNotReplaced` (`scala_src/useful/STypesUtil.scala`, by declaring types strictly below), which differ from name binding's rule as REPORT.md, section 5, says; the section allows the stop.

5. **The tests.** Each case read against the specification: `basic/declarations.tex`, "Reach and Scope of Declarations" and `advanced/overloading.tex:37-55` (the two shadowing rules and the rule of one name); `basic/traits.tex:555` and the definition of "inherits" (`:584-591`); `traits.tex:763-765`, a hidden field has no implicit getter. Each file has one comment line, cites files and sections, no line. The family test as I changed it compiles on the one library with my build to 'File DottedAndFunctionalOneNameRefused.fss has 3 errors.', O, P and R, the key's three.

6. **My own programs**, scratch that I do not commit, each named and described below, each under walk and compiled (the prelude), new code and old (`old-fortress.sh`), `FORTRESS_THREADS=1` only: the diff touches no mutable variable, field, atomic block or library state. The worker's head is `55114c94f4`'s build, my final code `773fc7a553`'s; my fix reaches only a type that has a dotted and a functional method of one name, so the programs of R-1511 and R-1557 ran on the worker's head alone.

   | program | old walk | old compiled | worker's head | final |
   |---|---|---|---|---|
   | `SkPairPlusOther`: trait `T` with dotted and functional `m`, trait `W` with functional `m(self, x, y)`, `object O extends {T, W}` | refused at `T` | runs | runs, both paths | refused at `O`, both paths |
   | `SkOwnDottedBesidePair`: `object O extends T` (T's pair) with its own dotted `m(x, y)` | refused at `T` | 'java.lang.StackOverflowError' at run | runs, both paths | refused at `O`, both paths |
   | `SkPairExtended`, and the row's `RvDottedAndFunctionalOneBody`: `object O extends T` (T's pair) | refused at `T` | runs | `SkPairExtended` runs, both paths | runs, both paths ('dotted', 'functional') |
   | `FieldBesideFunctionalMethod` (one body) | refused | runs | runs (REPORT.md, section 3) | runs (5, 3) |
   | `SkOwnPairRedeclares`: `O extends T`, `T` with `m(self, x: ZZ32)`, `O` with its own `m(self, x: ZZ32)` and `m(x: String)` | refused | runs | not run; its code reads T's member as provided | refused, both paths (below, F2) |
   | `SkInheritedTwoLevels`: `U extends T` adds a functional `m` beside T's dotted | refused at `U` | runs | refused at `U` | refused at `U` |
   | `SkFieldBesideInheritedFunctional`: `object O(x: ZZ32) extends V`, V's functional `x(self, y)` | refused | runs | refused | refused |
   | `SkObjExprBoth`: an object expression extending a dotted and a functional `m` | refused | 'Can't compile ObjectExpr' | refused | refused |
   | `SkObjExprShadow`: an object expression's dotted `m(x: String)`, `m(n)` inside, top-level `m(x: ZZ32)` | 'Unification error' | 'Can't compile ObjectExpr' | walk 'Unification error'; compiled 'Could not check call to function m' | not reached by my fix |
   | `SkObjExprShadowFits`: the same with calls that fit | 'objexpr m(x: String) top-level m(x: ZZ32)' | 'Can't compile ObjectExpr' | the same | not reached by my fix |
   | `SkInheritedShadowInObject`: `object O extends T`, T's dotted `m(x: String)`, `m(n)` in `O` | 'Unification error' | runs the top-level `m` | walk 'Unification error'; compiled 'Could not check call to function m' | not reached by my fix |
   | `SkGenericDottedShadow`: a generic dotted `m[\X\](x: X, y: String)` beside a top-level `m` | 'T.m generic' | 'T.m generic' | the same, both paths | not reached by my fix |
   | `SkMethodAsValue`: `h = m` in a trait | 'T.m(x: ZZ32)' | 'NoSuchMethodError' (R-1498) | the same, both paths | not reached by my fix |
   | `SkLocalFnBesideDotted`: a local function in a method beside a dotted method | 'local k T.m(x: String)' | the same | the same, both paths | not reached by my fix |
   | `SkSettableGenericOther`: `object O(var x: ZZ32) extends Q[\String\]`, Q's `x(s: X)` | runs | runs | refused, both paths, 'Getter/setter declarations should not be overloaded with method declarations.' | not reached by my fix |
   | `SkVarFieldBodyOther`: `var x: ZZ32 = 5` in the body beside Q's `x(s: String)` | runs | runs | refused, both paths | not reached by my fix |
   | `XApiOther`, `XApiSOther`: R-1557 across two components | runs | compiles | refused, both paths | not reached by my fix |
   | `SkSettableGenericSame`, `XApiSSame`, the first launch's `SameCompSetter`, `XApiSetter`: the setter at the method's own parameter type | loads | refused, 'the return type of (O, ZZ32)->() ... should be a subtype of the return type of (Q[\ZZ32\], ZZ32)->String' | the same on both paths (below) | not reached by my fix |

   The programs of `ProjectFortress/compiler_tests/` whose names name the rung's mechanisms (`ls compiler_tests | grep -i 'functional\|dotted\|shadow\|getter\|setter'`, 67 programs), each under walk, my final code against the old code, outputs compared after each path is replaced: 67 programs printed 'SAME', none 'DIFF'; the first eleven also on the worker's head, 'SAME'.

   microGPT, which the gate does not run: its three quick checks compile on the one library with my final code (a copy of `mg-compiled.sh`'s layout, `fortress compile` of each, in a private caches folder): 'c4 MicroGptFlatQuick compile exit 0', 'apl MicroGptAplQuick compile exit 0', 'c5 MicroGptQuick compile exit 0', each with its jar.

7. **The three homes.** R-1511, R-1557, R-1336: home 1, the worker's tests. R-1516: its inherited half home 1, with my P and R; its one-body half home 3, the rewritten row. F2 (below): home 3, a sentence of R-1516's rewritten notes, since the curator's answer to the one-body question decides it. NEW-G2-1: home 3. The setter beside a method at its own parameter type, loaded by walk and refused by the checker's Return Type Rule on the base and the head alike: R-1305 holds its cause (walk checks no redeclaration's return type against the inherited one), so no new row.

8. **The ledger and the sibling sites.** `ledger.py find --open` on 'dotted method' 'functional method', 'shadow', 'setter', 'getter', 'same name', 'setter' 'return type', 'redeclares inherited': R-1305, R-1513 (CONTESTED, item 707), R-126, R-92 bear on the rung and stay. Sibling sites of R-1557 across components and generic instances: held (table above). R-1557's note, "a one-parameter method beside an inherited setter at another type": by the code, the own method stays refused beside the inherited getter of the field, as on the base (`checkAccessorsBesideInherited`'s second loop, `ExprDisambiguator.scala:1077-1079`); I ran no program of it.

9. **The report.** Its five provenance lines opened (`traits.tex:555`, `:584-591`, `declarations.tex:476-533`, `overloading.tex:37-55`, walk's copy at the base `OverloadedFunction.java:2587-2599`, `ExprDisambiguator.scala:713-736` and `:1022-1082`): each says what the line claims. Its whole-suite runs are on `55114c94f4`, the worker's code. No sentence of the specification is made false. record.md's FACTS entry, notes, rows and Revival change section: corrected for my fix (below); with that, true.

10. **Competing declarations.** `ProvidedMember`, `exprParamTypes`, `knownToNameBinding`, `sameParameters`, `keepsOut`, `checkDottedBesideFunctional`: declared once in `ProjectFortress/src`; the two new test names once in the test corpora.

11. **The failure-mode question.** R-1511 turns a quiet wrong value, the shadowed function's, into a static error, and R-1336's 'Ambiguous call' into the dotted method's value, the rule's. R-1557 turns a quiet load into a refusal. R-1516's one-body pair turns walk's load refusal into a load that runs both declarations, 'dotted', 'functional': fork X29's narrower reading, the curator's question. `SkOwnDottedBesidePair`'s compiled 'StackOverflowError' on the base is now a static error.

12. **The curator's three criteria.**
    - Speed: the count stage takes the same time on the base and the head in one session (164.3 s, 164.1 s); the worker's second pass reads the supertraits once for both checks. My fix adds, for each name that a type has as both a dotted and a functional method (rare), the set of the bodies that declare them: no measurable cost. `extendWithMethods`' scope scans the type's dotted methods at each lookup of a name in the body, linear in their number, which the timing does not show.
    - Smallest: the change stays inside the section's steps and files; my fix adds 23 lines and removes 18 in two files, and adds two objects to the family test.
    - Correct: with my fix, yes.

## Findings and fixes

**F1, a defect of the change: a pair from two bodies beside a trait's own pair loaded on both paths.** `checkDottedBesideFunctional` (`ExprDisambiguator.scala:1084-1130` at `55114c94f4`) exempted every type below a supertrait that provides both kinds ("where no single supertrait provides both (provided, by extends entry), which is refused itself"). Under the narrower reading, a trait whose pair one body declares is not refused itself, so the exemption also passed an object that adds another trait's functional method beside such a trait's pair (`SkPairPlusOther`) and one that declares its own dotted method beside it (`SkOwnDottedBesidePair`). Walk refused both on the base; the specification refuses both ("must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance", `advanced/overloading.tex`, "Principles of Overloading"); fork X29 keeps valid only what the team's test needs, `Compiled9.c.fss:77-87`, a pair in one body; and the worker's own words refuse them ("a pair with an inherited member refused, a one-body pair not", REPORT.md, decision 3).

- `b12298ed76`, the first form: the exemption held only where the supertrait inherits one of the two. Its test, the family file with objects P, Q (`object Q extends V`, V's pair alone) and R and the key at four refusals, failed on the worker's head ('Refused at load, but did not satisfy load_exception_matches', only O's refusal; `harness-one.sh .../hf1`, 'Tests run: 1,  Failures: 1') and passed on the build ('OK (8 tests)', `hf2`). It refused Q, which the rung's report keeps valid: its section 3 and its rewrite of R-1516 give `RvDottedAndFunctionalOneBody.fss`, an object extending a trait with the pair, as loading. So I replaced it.
- `773fc7a553`, the fix as it lands: each provided member carries the trait that declares it (`STypesUtil.ProvidedMember`, `in`), and a type is refused where the members of the name come from two bodies or more, unless it declares none of them and one supertrait alone provides them, which is judged itself. The family test holds O, P and R, its key at three. Seen failing on the worker's code, rebuilt in place for it (source equal to `98f749eb79`'s, `git diff --quiet`), with its "Expected failure:" line echoed in the command: 'Refused at load, but did not satisfy load_exception_matches', 'Tests run: 1,  Failures: 1,  Errors: 0' (`hf3`); passing after: 'OK (8 tests)' with the rung's and G's tests (`hf4`); compiled on the one library: 'File DottedAndFunctionalOneNameRefused.fss has 3 errors.' Settled by the specification's sentence above and fork X29; it keeps the worker's non-cascading report (decision 5) where its premise holds, and the one-body pair valid in its type and below it, as the worker's report has it.
- `e8abc3b037`, a correction: record.md's finding, FACTS paragraph, skill sentences, R-1516 line (linted, '0 fail the template') and handover line say the reading as fixed; `SKILL.md:132`'s rule is quoted with words that keep it true.

**F2, left in R-1516's notes: a pair of one body beside an own redeclaration of an inherited member is refused.** `SkOwnPairRedeclares`: name binding counts T's `m(self, x: ZZ32)`, which O's own declaration at the same parameter types keeps from being inherited (`traits.tex:584-591`), as provided, so O's pair is read as spanning two bodies. The specification's letter refuses O; the narrower reading would load it; the base's walk refused it and the base's checker accepted it. The curator's answer to the one-body question decides it, so the notes of the rewritten R-1516 hold it, with its program.

**F3, reported: three places decide which fields declare a getter or a setter.** The desugarer (`compiler/desugarer/DesugaringVisitor.java:294-327`) and the index (`scala_src/typechecker/IndexBuilder.scala:360-363`, `:398-401`, `:416-419`) give none to a varargs object parameter; the new site's own-field predicate (`ExprDisambiguator.scala:1105-1113`) counts one, and G's `checkAccessorsBesideInherited` counts every field (NEW-G2-1). Their move into one predicate edits declarations outside the section: for the batch after.

## The drift check

The decision sites that the diff adds or widens, and my searches:

1. **The declarations that a naked call in a type's body reaches** (`extendWithMethods`, `ExprDisambiguator.scala:713-736`). `grep -rn unambiguousFunctionNames ProjectFortress/src`: `LocalFnEnv` (its union, which `LetFn` and `extendWithFnsNoCheck` keep), `LocalGetterSetterEnv`, `TopLevelEnv`, `DelegatingNameEnv`, and the disambiguator's three readers (`:449`, `:500`, `:944`). Walk looks a name up in its own environments, which already gave the dotted method alone (my programs above). No other site of name binding decides a type body's scope.
2. **Which types may have a dotted and a functional method of one name** (`checkDottedBesideFunctional`). `grep -rn -i 'dotted method with the same name\|functional method and a dotted\|functional method declaration and a dotted\|dotted and a functional\|functional and a dotted'`: the new site alone; walk's `FunctionalMethodMeets` holds only the Meet Rule; `OverloadingChecker.scala` decides nothing of the rule.
3. **What a type provides** (`exprProvidedMembers`, `keepsOut`, and my `in`): five readers, as REPORT.md, section 5, lists; their move is the section's step 5, not taken, for the batch after. `in` names the trait whose index lists the member, as the checker's readers take a declaration's trait from `Functional`'s declaring trait: no second decision.
4. **Which fields declare accessors**: F3.

## Points to report, and items left

As the worker listed them, with the evidence of my fix where it changed: the tests; the refusals (`checkDottedBesideFunctional` at `ExprDisambiguator.scala:1084-1134` since `773fc7a553`); walk's copy deleted, callers `BuildEnvironments.java:1140`, `:1155`, `:1511`; step 5 stopped; the suites; the count and the distance; the drift check; fork X29 over `compiler_tests/XXX9c` (my program: `Compiled9.c.fss` compiled with the old code and my final code, outputs equal, 'File Compiled9.c.fss has 36 errors.', none of the rule); the open rows of the edited files. The other reserved point, a member counted as provided otherwise after step 5: step 5 was not taken; `SkSettableGenericSame` and `XApiSSame` answer on the base and on the worker's head alike, which my fix does not reach.

## The suites after my last fix

On `773fc7a553`, my last code (`e8abc3b037` adds record lines only), each once, one at a time, the skill's rule for a change of name binding, a phase that both paths run (`tests-running.md`, "When to run a whole suite"); the gate runs every suite on the merged tree:

    ant testQuick
        [junit] Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 313.383 sec
        [junit] Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 326.681 sec
        [junit] Tests run: 1688, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,263.79 sec
    BUILD SUCCESSFUL
    ant testOneLibrary
        [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,296.861 sec
    BUILD SUCCESSFUL
    ant testSystem
        [junit] Tests run: 271, Failures: 0 ... 275, Failures: 0 ... 272, Failures: 0 ... 273, Failures: 0
    BUILD SUCCESSFUL

The compiler track holds the team's `compiler_tests/XXX9c`, which stays green: the one-body pairs of `Compiled9.c.fss:77-87` load.
