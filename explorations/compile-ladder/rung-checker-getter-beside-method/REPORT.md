# Rung G: a getter beside a method of its name, across a type and its supertraits

problem: R-1494, `explorations/fortress-gap-ledger.md:791` (an object that inherits a getter `x` and a method `x()` from two traits checks clean, and each path runs one body by the order of the extends clause), with its walk half R-1513, `:628`; the review's probe `explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgGetterBesideMethod.fss:11`.
spec: `Specification/basic/traits.tex:555` ("Getter names may not overlap ordinary method names."), with `:573` for setters and `:584-591` ("inherits", "provides").
precedent: `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:961-997` (`partitionDecls`, the refusal in one body and its words); `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2191-2237` (`uberInheritedMethods`, the walk of the hierarchy and its reading of an alias).
deviation: an own declaration of a member's name at its parameter type keeps the member from being inherited, the specification's "inherits", so a redeclaration of the other kind at the same parameter type is not refused (left to the curator, R-1513 rewritten CONTESTED), `ExprDisambiguator.scala:1011-1046`; parameter types are compared by their number, since the disambiguator has no type analyzer (NEW-G-1), `STypesUtil.scala:2311-2342`; a pair that the type inherits whole is reported at the declaration's name, `ExprDisambiguator.scala:1045`.
historical: `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala`.

Commits on `wip/rung-checker-getter-beside-method`, from the base `2350a5d511`: `f129b10c84` (the three tests), `0ee660e15b` (the refusal, first reading), `6d0dbe15a6` (the refusal read over what a type provides, the final code; the third test's shape; `TypecaseBinderMethodCall` respelled), `18e8bcedfb` (`TypecaseBinderMethodCall`'s final respelling, a test only), and the commit of this report. One launch worked the rung.

## 1. What changed and why

"Getter names may not overlap ordinary method names" (`traits.tex:555`). The disambiguator refused a getter, setter or field beside a dotted method of its name only in one trait or object body (`partitionDecls`). An object that inherits a getter `x` from one trait and a method `x()` from another loaded on both paths, and each path ran one body for both `O.x` and `O.x()`: 1, 1 under walk and 2, 2 compiled for `extends { P, Q }`, the reverse for `extends { Q, P }` (R-1494, R-1513).

The refusal now reaches what a trait, object or object expression inherits (fork X15's site): `ExprDisambiguator.checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1011-1046`), called beside `partitionDecls` and `inheritedMethods` in the three cases (`:163`, `:251`, `:340`), refuses with the same words, 'Getter/setter declarations should not be overloaded with method declarations.', now one constant `accessorBesideMethod` (`:999`) that both refusals use:

- an own field, getter or setter beside a dotted method of its name that the type inherits, reported at the own declaration's name;
- an own dotted method beside a getter or setter of its name that the type inherits, reported at the method's name;
- a getter or setter and a dotted method of one name that the type inherits, neither declared in its body, reported at the declaration's name (an object's name, or the object expression).

What a type inherits is what its supertraits provide, read by `STypesUtil.exprProvidedMembers` (`STypesUtil.scala:2311-2342`), a sibling of `exprInheritedMethods`: each supertrait's own getters, setters and dotted methods, as name, number of parameters and kind, and what its own supertraits provide less each member that an own declaration of its name and number of parameters keeps from being inherited, at each level of the hierarchy (`traits.tex:584-591`). The declaration under check applies the same rule to its own members. An overlap of a body's own declarations stays `partitionDecls`'s. The disambiguator runs on both paths, so walk and the compiled checker refuse the same programs (P-180).

`exprInheritedMethods` and the disambiguator's `inheritedMethods`, which put the inherited dotted methods in scope, are as the base had them: the names that a body sees do not change. 89 lines added and 2 removed in the two Scala files.

### The first reading, and why it was narrowed

The first code state, `0ee660e15b`, read every member of every supertrait, with no member kept from being inherited. Every type extends `Object` by the time names are bound (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:107-122` writes it into an empty extends clause), and both libraries' `Object` declare `getter asString()`, the one library's also `getter toString()`, `getter ilkName()` and two more (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:32-39`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:17-21`). So that reading refused every type that declares `asString()` or `toString()` as an ordinary method, and every type below one that does. It refused 215 declarations of the one library, measured by `bin/fortress disambiguate` over every source of `Library/` and `ProjectFortress/LibraryBuiltin/`, under each library (`tmp/.../reach.sh`, one call per file and library):

| place | declarations refused |
|---|---|
| `Library/FortressAst.fss`, each object's `asString():String` (`:23`, `:30`, ...) | 203 |
| `Library/Generator2.fsi:61`, `:70`, `:80`, `:90`, `toString() : String` | 4 |
| `Library/Generator22D.fsi:51`, `:62`, `:73` | 3 |
| `Library/PrefixSet.fsi:50`, the trait's `asString(): String`, and `:84`, the object `fastPrefixSet` below it | 2 |
| `Library/PrefixMap.fsi:43` and `:82`, the same | 2 |
| `Library/Heap.fss:104`, `HeapMerge`'s `getter empty()`, which defines `ActualReduction`'s abstract `empty()` (`Library/FortressLibrary.fsi:2058`) | 1 |

None of the prelude's. It refused the team's `compiler_tests/Compiled17ddd`, `Compiled17dddd` and `Compiled17ddddd` (`asString():String` in an object, `Compiled17ddd.fss:31`), the revival's `compiler_tests/TypecaseBinderMethodCall`, and nine walk tests through those components: `ant testQuick` on `0ee660e15b`, "Tests run: 2146, Failures: 9" in the compiler track; `ant testSystem` on the same code, failures in `parametricManiaCompr`, `ExclusionRemainderRungH`, `Generator22DRects`, `HeapTest`, `NestedReductionFusion`, `Generator2Test`, `PrefixSetIndices`, `testRecImport` and `GeneratorDeclarations`.

Each of those declarations redeclares an inherited member of the other kind at the same parameter type, `()`. The traits chapter says that a type "inherits method declarations from the declarations of its immediate supertraits except those ... whose parameter type ... is equal to the parameter type of a method declaration that occurs in the trait declaration" (`traits.tex:584-590`), and that it "provides the method declarations that it declares or inherits" (`:591`). Read over what a type provides, such a redeclaration leaves no overlap; read over the names of a type and its supertraits, it is refused. The team's library redeclares `Object`'s getters as methods 215 times, and the specification's own `Any` declares `toString()` an ordinary method that objects are to override (`Specification/basic-lib/objects.tex:125-130`). Two answers stay defensible, so the case goes to the curator (section 9). Refusing it would mean respelling 215 declarations of the library, which the section's file list leaves out, and the batch's rule is to report a step that turns out not to be small rather than widen it (fork X3).

So the landed refusal reads the members that a type provides. Under it, the section's own two cases, an object that inherits the getter and the method from two traits in either order, are refused, as is an own method `x(n)` beside an inherited getter `x`, where no redeclaration is possible. The section's third case, an object's own `x()` beside an inherited getter `x`, is a redeclaration at the getter's parameter type, and loads as on the base. The third test takes the shape that both readings refuse, an own `x(n)` beside an inherited getter `x`, and the redeclaration keeps its probe in R-1513 (fork X18: a case that waits keeps its probe in its row).

## 2. The tests

Three walk programs in `ProjectFortress/tests/`, form R, each with a `.test` beside it holding `load_exception_matches=(?s).*Getter/setter declarations should not be overloaded with method declarations.*`, the disambiguator's words on both paths:

- `GetterInheritedBesideMethodPQ.fss`: `object O extends { P, Q }`, `P` declaring `getter x()`, `Q` `x()`;
- `GetterInheritedBesideMethodQP.fss`: the same, `extends { Q, P }`;
- `GetterInheritedBesideOwnMethod.fss`: `object O extends P` declaring `x(n: ZZ32)`, `P` declaring `getter x()`.

The failing run, through the harness on the base's code, before the edit was first built (the first two programs as committed; the third then held `x()`, the section's shape):

    echo "Expected failure: the harness reports each of the three tests red, ' Missing expected refusal at load', and ends FAILURES!!! with Tests run: 3, Failures: 3, since walk on the base loads and runs each program (1 and 2 printed for PQ, 2 and 1 for QP, 2 and 2 for the own method)."
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-checker-getter-beside-method/h1 ProjectFortress/tests/GetterInheritedBesideMethodPQ.fss ... GetterInheritedBesideOwnMethod.test

    . interpret tmp/rung-checker-getter-beside-method/h1/tests/GetterInheritedBesideMethodPQ
    1
    1
     Missing expected refusal at load
    Tests run: 3,  Failures: 3,  Errors: 0

The kind of failure was the one echoed; the printed values were not: walk printed 1, 1 for PQ and 2, 2 for QP, as R-1494 says, where the echoed line guessed 1, 2 and 2, 1. The third program, in its final shape, run on the base's code through `old-fortress.sh` before the reworked check was built, the tree then holding the fix:

    echo "Expected failure: on the base's code, walk loads the program and runs it to its end, printing 1 and 2, exit 0, with no refusal at load, so the test's key '...' is unmet (the harness's 'Missing expected refusal at load')."
    cd tmp/rung-checker-getter-beside-method/oldrun && old-fortress.sh /home/user/fortress-base42b <tree>/tmp/old-caches GetterInheritedBesideOwnMethod.fss
    1
    2
    exit=0

The passing run, on `6d0dbe15a6`, the final code:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-checker-getter-beside-method/h1 <the three .fss and .test>
    . interpret tmp/rung-checker-getter-beside-method/h1/tests/GetterInheritedBesideMethodPQ  OK Saw expected refusal at load
    . interpret tmp/rung-checker-getter-beside-method/h1/tests/GetterInheritedBesideOwnMethod  OK Saw expected refusal at load
    . interpret tmp/rung-checker-getter-beside-method/h1/tests/GetterInheritedBesideMethodQP  OK Saw expected refusal at load
    OK (3 tests)

Compiled, with each library (`cd ProjectFortress && ../bin/fortress compile tests/X.fss`, and with `FORTRESS_LIBRARY=one`), on the final code, each of the three is refused at the same place: PQ and QP at `:12:8`, the object's name, the third at `:10:3`, the method's name:

    tests/GetterInheritedBesideMethodPQ.fss:12:8:
        Getter/setter declarations should not be overloaded with method declarations.
    File GetterInheritedBesideMethodPQ.fss has 1 error.

On the base, `fortress compile` accepts PQ and the section's own-method program and each prints 2, 2.

## 3. Programs run old against new

Under walk, `bin/fortress P.fss`, the new code beside `old-fortress.sh` for the first four:

| program | old | new |
|---|---|---|
| own field `x` beside an inherited `x()` (`object O(x: ZZ32) extends Q`) | 5 | 5 (a redeclaration) |
| trait `R extends P` declaring `x()` beside `P`'s getter `x`, an object below `R` | 2 | 2 (a redeclaration at `R`) |
| object expression `object extends { P, Q } end` | 1 | refused at the object expression, `:10:7-32` |
| object with field `x` implementing `P`'s abstract getter `x`, field `z` `Q`'s, methods `y()` and `w()` | 12 | 12 |
| object's own `x()` beside an inherited getter `x` (the section's third shape) | (2, 2 on the base, R-1513) | 2, 2 |
| object's own `getter x()` beside an inherited getter `x` and an inherited `x()` | | 3 |
| own field `x` beside an inherited `x(n: ZZ32)` | | refused at the field, `:6:10` |
| object that inherits getter `x` and `x()` and declares `x(n, m)` | | refused at its method, `:10:3` |
| settable field `var x: ZZ32` beside an inherited `x(s: String)` | | 5, s: not refused (NEW-G-1) |

## 4. Where the fix belongs

`explorations/coordinator/map/spec-to-implementation.md:226` (getters and setters) and `map/modules-and-phases.md`, B.4: name binding, `ExprDisambiguator`, which both paths run. Fork X15 puts the refusal there, beside `partitionDecls`, which the disambiguator calls at three sites (`:161`, `:249`, `:338`), each beside `inheritedMethods`; each of the three takes the check. The ways the tree offers:

- the disambiguator, both paths, with no type analyzer (taken);
- the overloading check, `OverloadingChecker.checkOverloading` and `toMethodArrows`, which reads getters, setters and dotted methods as kinds of their own and says that "the kinds never share a name in a valid program" (`OverloadingChecker.scala:635-641`), with `providedAndOverridden`'s exact reading of what a type provides; the compiled path only, so walk's refusal would be a reserved point (X15's fall-back, not taken);
- walk's load check, `Constructor.java`, walk only (not taken).

The precedent repaired the same rule in one body; its file holds no other site of the rule.

## 5. The suites, the stages and the checker's time

On `6d0dbe15a6`, the final code, each once, the skill's rule for a phase that both paths run:

    ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 164.862 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 251.99 sec
        [junit] Tests run: 2146, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 905.132 sec
    BUILD SUCCESSFUL
    ant testOneLibrary
        [junit] Tests run: 250, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 400.499 sec
    BUILD SUCCESSFUL
    ant testSystem
        [junit] Tests run: 263, Failures: 0 ... 277, Failures: 0 ... 268, Failures: 0 ... 279, Failures: 0
    BUILD SUCCESSFUL

`TypecaseBinderMethodCall`'s final respelling, which these runs did not hold (its earlier respelling, `flag` in place of `side(n)`, passed in that `testQuick`), is in section 7.

The team demos (`bash tmp/run-demos.sh tmp/demos`, the driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, section 13), once after the last edit of code, on `6d0dbe15a6`: `demos: 52 run, 52 reached their end`. (The run writes `tennisRanking`'s output to `ProjectFortress/demos/tennis051707`, which it leaves untracked; I removed it.)

The count stage, `explorations/coordinator/tools/checker-count/run.sh`, on `6d0dbe15a6`: its table equals the last landed gate's, `explorations/compile-ladder/climb-batch-42/gate/checker-count.txt`, and the base's (`diff` prints nothing), `#total 0`, `#locations 0`, `#crash none`. No new refusal in the one library.

The distance stage, `explorations/coordinator/tools/distance/run.sh`, on `6d0dbe15a6`, against the gate's `distance.txt`:

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt tmp/rung-checker-getter-beside-method/distance-postedit.txt
    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's time (P-148; the skill's `compiler.md`, "The checker's time"), one session, the machine: nproc 4, `Intel(R) Xeon(R) Processor @ 2.30GHz`, cpu family 6, model 167, cpu MHz 2300.000, booted 2026-12-19 06:20:08, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`:

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | `/home/user/fortress-base42b`, `2350a5d511` | 0.32 | 83.9 s | 133.7 s |
| change, first reading | `0ee660e15b` | 1.27 | 84.8 s | 138.7 s |
| change | `6d0dbe15a6` | 2.51 | 85.6 s | 135.4 s |

The base's and the change's tables are equal (`diff tmp/count/base.txt tmp/rung-checker-getter-beside-method/checker-count-postedit.txt` prints nothing), and their `run.txt` files are byte for byte the same (`cmp` prints nothing; neither holds a tree path). The second pass started from a JFR profile of the count stage on `6d0dbe15a6` (`-XX:StartFlightRecording`, read by a `RecordingFile` reader): of 5,114 samples, 41 have a frame of `ExprDisambiguator`, 6 of `checkAccessorsBesideInherited` (0.12 %) and 4 of `exprProvidedMembers` (0.08 %); the top self frames are the generated `Walker`'s `walkCases7$` (9.2 %), `ASTGenHelper.scalaify` (5.9 %) and `walkCases5`, `walkCases4`, `walkCases3`. The profile shows no gain to take: the pass changed no code, so no `pass` run, and the change's results stand for it. A memo of each supertrait's provided members across declarations, in place of each call's own, was not taken: it could save at most the 0.08 %.

## 6. The specification, and sentences made false

`traits.tex:555` gives the rule, `:573` the setters', and `:584-591` "inherits" and "provides", by which the landed refusal reads it. The specification does not say whether an own declaration that redeclares an inherited member of the other kind at its parameter type overlaps it (section 9).

No sentence of the specification is made false: no `\revision` box, `\note` or Appendix I effect states what walk or the compiled path does with a getter beside a method (`grep -n -i getter Specification/appendices/changes.tex` and the two chapters). `grep -rn '~1494\|~1513' Specification --include=*.tex` prints nothing.

## 7. Points to report

- **The tests:** section 2, failing on the base under walk with the expected failure echoed, passing after.
- **The refusal as made:** `ExprDisambiguator.checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1011-1046`) and `STypesUtil.exprProvidedMembers` (`STypesUtil.scala:2311-2342`), its words 'Getter/setter declarations should not be overloaded with method declarations.', the constant `accessorBesideMethod` (`:999`).
- **The suites:** section 5, each green.
- **Each declaration of either library that the refusal reaches (reserved):** on the final code none: the sweep of every source of `Library/` and `ProjectFortress/LibraryBuiltin/` under both libraries prints no refusal, and the 232 runs' exit codes equal the first reading's except the eleven files that it refused, now 0. The first reading reached 215 declarations of the one library (section 1); what I did: the refusal reads what a type provides, which none of them breaks, and the redeclaration case goes to the curator. Reversible.
- **A program of the tracks that the refusal refuses (reserved):** `compiler_tests/TypecaseBinderMethodCall.fss`, whose `SidedFlagged` inherited `Sided`'s `getter side()` and `Flagged`'s `side(n: ZZ32)` of one name, refused under both readings. What I did: `Flagged`'s method is `tag(n: ZZ32)`, `Sided` gains `tag(): String = "sided tag"`, so that the case still calls a getter of one conjunct and a method overloaded across the two, its calls respelled, every value kept. Its lines, before (the base's line) and after (the new line): `:36` `  side(n: ZZ32): String = "flagged " || n` to `:37` `  tag(n: ZZ32): String = "flagged " || n`; `:34` added, `  tag(): String = "sided tag"`; `:41` `    s': Flagged => s'.side || " " || s'.side(3)` to `:42` `... s'.tag(3)`; `:46` `    f': Sided => f'.side || " " || f'.side(4)` to `:47` `... f'.tag(4)`; `:55` the assertion's message `"a getter of one type beside a method of its name in the other"` to `:56` `"a getter of one type, and a method overloaded across the two"`. Run against the prelude, its library order compiled into a private caches folder: `FORTRESS_CACHES=<tmp>/jcaches ../bin/fortress junit compiler_tests/TypecaseBinderMethodCall.test` prints `. run compiler_tests/TypecaseBinderMethodCall (779ms) PASS` and `OK (3 tests)`; with `compiler_tests/Compiled17ddd.test` beside it, `OK (9 tests)`. Reversible.
- **The count's and the distance's tables:** section 5, equal to the gate's; no new refusal in the one library.
- **The checker's timing:** section 5.
- **The drift check's places:** section 8.
- **Open rows that cite an edited file, beyond the section's:** section 10.
- **Sentences of the specification made false:** none (section 6).
- **The section's third shape not refused:** the step that turned out not to be small, reported and not widened (sections 1 and 9). No step was taken that cannot be undone or that acts against a decision on record.

## 8. The drift check's places

The diff adds two decision sites:

1. **Which members of one name a type may have, getters and setters beside dotted methods** (`checkAccessorsBesideInherited`). Searched in `ProjectFortress/src` for the refusal's words and for other places that decide getter beside method (`grep -rn -i 'should not be overloaded\|getter.*same name' ProjectFortress/src`): only `partitionDecls` (`ExprDisambiguator.scala:961-997`), the same rule in one body, which shares the constant and is left the body's own pairs. `OverloadingChecker.scala:635-641` reads the kinds as separate sets on the premise that they never share a name; it decides nothing. Walk's `OverloadedFunction.java:2577-2598` decides a sibling rule, a functional and a dotted method of one name (R-1516's, the dispatch suite's C3 in run 3), not this one. No second site.
2. **What a type provides: an inherited member that an own one of its name at its parameter type keeps from being inherited** (`exprProvidedMembers`, and the same rule for the body under check). Two other places decide it: the checker's `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1926`), exactly, with the type analyzer, for the overloading check (`OverloadingChecker.scala:572`), the compiled path only; and walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java:755-775`) for its `override` check, walk only. The new site reads parameter types by their number, since name binding has no type analyzer and the AST's `equals` compares spans (`ProjectFortress/src/com/sun/fortress/nodes/TraitType.java:74-86`). A finding, not moved: one reading both paths call at name binding would edit `providedAndOverridden` and walk's `Constructor`, declarations outside this section; reported for the batch after (section 9).

## 9. Decisions not taken, and items for the curator

- **Fork: does an own member that redeclares an inherited member of the other kind at its parameter type break "Getter names may not overlap ordinary method names"?** An object's own `x()` beside an inherited `getter x()`, or its field `x` beside an inherited `x()`. (a) No: by "inherits" (`traits.tex:584-590`) the inherited member is not inherited, and the type provides one member of the name; the team's library does this 215 times, and the specification's `Any` declares `toString()` a method to override (`basic-lib/objects.tex:125-130`) where the library's `Object` declares `getter toString()`. (b) Yes: the rule speaks of names, the batch record's default (its section for rung G, R-1513's claim), and a subtype would turn its supertype's getter, called `o.x`, into a method called `o.x()`. The landed refusal reads (a); (b) refuses the 215 declarations of section 1, which would each be respelled `getter` (and `Generator2`'s and `Generator22D`'s `toString()` calls with them), and the team's `Compiled17ddd`, `Compiled17dddd` and `Compiled17ddddd`. Evidence: section 1. Default as landed: (a), the case open in R-1513 (CONTESTED), with its probe.
- **Settled fix, for the batch after: one reading of what a type provides at name binding.** Section 8, site 2, and NEW-G-1: the count of parameters stands in for their types.

## 10. Open rows that cite the files edited

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites ExprDisambiguator.scala` and `--cites STypesUtil.scala`, beside R-1494, which closes: R-92, R-147, R-167 (a local name or parameter beside a top-level or inherited name, `ExprDisambiguator.scala:745-762`, the shadowing checks), R-852 (two parameters of one name, `:766-783`, `:837-841`), R-50 (array comprehensions); R-307, R-1465, R-1539, R-853, R-1306, R-1307, R-1308, R-1492 and R-1479 (`STypesUtil.scala`: inference, specificity and the post-check, at lines this rung does not touch). Each stays: the rung edits no declaration that any of them names, and none is about a getter beside a method (P-180; fork X3).

## 11. Decisions

1. **The site: the disambiguator** (fork X15). Ways not taken: the overloading check, which walk does not run; walk's load check, which the compiled path does not run.
2. **The refusal reads the members that a type provides, by the traits chapter's "inherits".** Way not taken: every member of every supertrait, the first reading, which refused 215 declarations of the one library and thirteen tests (section 1).
3. **Parameter types compared by their number.** Ways not taken: equality of the types, which name binding cannot decide (no type analyzer; the AST's `equals` compares spans); no redeclaration across kinds at all, the first reading. Only a setter beside a one-parameter method can differ in type at one number: the count then keeps a member from being inherited where the types differ (NEW-G-1), so the reading refuses less, never more.
4. **A sibling, `exprProvidedMembers`, beside `exprInheritedMethods`.** Ways not taken: `exprInheritedMethods` widened to return the getters too, the first reading (its flattened walk cannot see that a trait between redeclares a member, so `PrefixSet`'s objects were refused); the scope's inherited methods changed, which would change name binding.
5. **The third test takes `x(n)`, which both readings refuse.** Ways not taken: the section's `x()` as an `XXX` test, which fork X18 rules out (a case that waits keeps its probe in its row) and which would pin one side of the fork; dropping the shape, which would leave the own-method branch of the check untested.
6. **Setters included**, as `partitionDecls` pools them and `traits.tex:573` says. Way not taken: getters only.
7. **Own accessors are every value parameter and field, hidden ones too**, as `partitionDecls` reads them (`:994`). Way not taken: the index's getters, which leave out hidden fields.
8. **A pair that the type inherits whole is reported at the declaration's name.** Way not taken: at the inherited declarations, which can be in another component.
9. **`TypecaseBinderMethodCall` respelled, every value kept**, as W1 respelled `MethodStaticArgDeclaredDomain` (W1.reserved.2). Ways not taken: deleting its last two cases; `flag(n)` alone, the first respelling, which lost the method overloaded across the conjuncts that F-386 cites the test for.
10. **One constant for the words.** Way not taken: two literals of one refusal in one file.
11. **The second pass changed nothing** (section 5).

## 12. Defects and their homes

- R-1494, an object inheriting a getter and a method of one name accepted by the checker, run by extends order: home 1, `tests/GetterInheritedBesideMethodPQ` and `QP`, which the gate's step 7 also judges compiled.
- R-1513's first half, the same under walk: home 1, the same tests.
- An own method `x(n)` beside an inherited getter `x`, accepted on both paths on the base (section 2): home 1, `tests/GetterInheritedBesideOwnMethod`.
- An own `x()` beside an inherited getter `x`, a redeclaration: no rule settles it, home 3 by fork X18, R-1513 rewritten CONTESTED with its probe, no gated test.
- A settable field beside an inherited one-parameter method of another type, accepted on both paths (section 3): settled by `traits.tex:555`, home 3 by fork X18, NEW-G-1 with no reproducer file, its program in its notes.

## 13. Commands worked out

- The reach of a refusal over the library: `bin/fortress disambiguate F` from `Library/`, for every `.fss` and `.fsi` of `Library/` and `ProjectFortress/LibraryBuiltin/`, with and without `FORTRESS_LIBRARY=one`, grepping the refusal's words with the line before it; about 4 s a file.
- A JFR profile of the count stage without editing it: `JDK_JAVA_OPTIONS=-XX:StartFlightRecording=filename=F,settings=profile`, which the `java` launcher reads and `javac` does not; a single-file `RecordingFile` reader counts `jdk.ExecutionSample` by top frame and by any frame that matches a name.
- A compiled test against a private library build: `FORTRESS_CACHES=<folder>` for the library order's five compiles and then `bin/fortress junit <tests>`, which leaves the tree's caches to the walk runs beside it.
- A rule for the skills: the demo driver of `tests-running.md`, "Outside the gate", passes `tennisRanking` the path `ProjectFortress/demos/tennis051707` as its output file, which the run writes and leaves untracked in the tree (`git status --short` after the run: `?? ProjectFortress/demos/tennis051707`); remove it before committing.
