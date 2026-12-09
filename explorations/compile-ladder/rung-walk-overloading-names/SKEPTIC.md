# Skeptic: rung V (`rung-walk-overloading-names`), climb batch 39c

Head judged `e79a06485e` (the worker's last commit); base `229ff3c188`. One launch of the skeptic's role worked this rung: no earlier `SKEPTIC.md`, no "Skeptic's" commit and no `tmp/rung-walk-overloading-names/skeptic/` before mine. My commits: `a912fabe8c` (correction), `3cc32ab702` (trim), `2aa3b86fe3` (correction), then this file. Scratch: the rung's `tmp/rung-walk-overloading-names/skeptic/`, not committed.

## 1. What I checked

1. **Stages.** The report says neither ran. `git diff --name-only 229ff3c188...e79a06485e` lists no path outside `explorations/`, `ProjectFortress/tests/`, `ProjectFortress/*_tests/`, `interpreter/evaluator/` and `interpreter/glue/` (the filter printed nothing). No checker or Scala change, so no count stage.
2. **Test first**, in the worker's transcript (`agent-ace0511889d69499c.jsonl`). Call `26rzrm` at 18:30:44, before the first edit of code (18:31:32, `AgdSED`) and on the seeded base build, echoes eleven "Expected failure:" lines and then runs the harness on the eleven programs: 'Tests run: 11,  Failures: 9,  Errors: 0', each failing as its line said (`StringIlkWalk` 'FAIL: J10/0:FlatString =/= J6/0:String', `SubscriptAssignTupleIndexWalk` '** bug! The number of parameters (2) does not match with the number of arguments (3).', `CoercedTieGenericInstanceWalk` 'Ambiguous coercion, args = (0: ZZ32,Box[\RR64\])', `GenericInsideTraitMethodRefusedWalk` ' Missing expected refusal at load', the two `XXX` green). The last passing run, `qdm9D8` at 19:10:23 on `d0991fccc6`, after the last edit of code (18:50:20): 'OK (19 tests)'. One test fell outside the rule: `GenericMethodWrittenBoundBrokenWalk` was written at 18:50:34, after `DottedMethodApplication.java` was edited, and seen failing (`KWkgM5`) only on the rung's own build of `e23ab09e5e`, which held the rung's other fixes; never on the base's code (finding F1).
3. **The diff**, line by line, against the section, the specification passages and P-45, P-151, P-156, P-157 and P-167. Each fix does what the report says. One defect of form: `declaredStrictlyBelow` was inserted between `methodDeclaredBelow`'s comment and that method (trim, F5).
4. **Precedent.** R-1359's `coercedMoreSpecific` is `moreSpecificDeclaration` (`OverloadedFunction.java:3258-3265`) with the coerced domains as the fallback; R-1314's `withinWhere` is `FGenericFunction.checkWhere` (`FGenericFunction.java:127-152`) at a symbolic instance; R-1358's `boundsHold` binds as `GenericMethod.Factory.make` does (`GenericMethod.java:67-78`); items 466 and 469 read the one table `LanguageTypes.OBJECTS` that the type text and inference already read; item 579 mirrors `NonPrimitive.fixupArgCount` (`NonPrimitive.java:318-337`). No device of the rung's own where walk has one.
5. **The tests.** Each has one comment line; each section cited exists (`advanced/subscripting.tex:42`, `advanced/overloading.tex:531`, `basic/components/source-code.tex:139`, `basic/expressions/aggregate.tex:117`, `basic/conversions-coercions.tex:524`). `fortress typecheck` under `FORTRESS_LIBRARY=one`, rung's build, on the refusal tests the worker did not typecheck: `GenericInsideTraitMethodRefusedWalk` exit 255, 'Overload violation: the declaration of top-level function PLUS … is more specific than the declaration of'; `GenericMethodWrittenBoundBrokenWalk` exit 255, 'No such method Q.n.'; `XXXGenericWrittenBoundsTopLevelWalk` exit 0 (its asserted answer is the checker's). Each refusal agrees with the specification and the checker (P-45).
6. **My programs**, section 3, and 211 programs of `compiler_tests/` under walk, old code against new.
7. **Homes.** Each defect the report names has its home (REPORT.md section 13). The one my programs found has one now (F2).
8. **Ledger.** `ledger.py find --open` on "more specific functional method", "written static", "horizontal", "rank-3", "ilk", "FlatString", "Missing type", "ArrayElements": no open row holds NEW-V-1 to NEW-V-4; R-470 is NEW-V-2's named sibling; the "Missing type E" my program met is R-762; the compiled "Can't compile ArrayElements" is R-1245. R-894 is CONTESTED, and record.md's close lacked the `--settled` text that `ledger.py close` takes for such a row (F3).
9. **The report.** Each provenance line opened with `sed -n`: `CLIMB-BATCH-39.md:1187` is section V's heading; `advanced/overloading.tex:531`, `basic/conversions-coercions.tex:524` the sections named; `aggregate.tex:146-148` the horizontal-dimension sentence; `changes.tex:5064`, `:5081` the natives' list naming `ilkName`; the precedent lines as item 4; `OverloadedFunction.java:981` is `traitMethodPairValid`; the five historical files are in `a874948ac` (`LanguageTypes.java` is not, and is not listed). The two Appendix I sentences (`changes.tex:3245-3247`, `:6906-6908`) are false after R-713's fix and the words given make them true; no other sentence names the rows or walk's ilk (`grep -n -i interpreter Specification/appendices/changes.tex` read for where clauses, duplicates, coercion, subscripts, static arguments, `Ratio` and functional methods). The whole suite: the worker's `ant testSystem` on `d0991fccc6`, 'BUILD SUCCESSFUL', shards 255+249+242+237. R-323's new line cited a section "R-323" of REPORT.md, which has none (F4).
10. **Names added.** `topLevelInsideMethod`, `boundsMeetNoValue`, `coercedMoreSpecific`, `declaredStrictlyBelow`, `withinWhere`, `sameDomain`, `boundsHold`, `takesOneIndex`, `TOP_LEVEL_INSIDE_METHOD`: each declared once under `ProjectFortress/src/com/sun/fortress/`; `pieceKind` is local to each of three test components; each new test's component name is unique in the tree.
11. **Failure mode.** No loud failure becomes a quiet value against the specification: 'Ambiguous coercion' (R-1359), the Meet Rule's and No Duplicates' refusals (R-713, R-1314) and the `InterpreterBug` of item 579 become the answers the specification gives; R-894 and R-1358 turn quiet runs into refusals. One soft spot, not a regression: `boundsHold` and `withinWhere` take a bound that raises an error when evaluated as met (`DottedMethodApplication.java`, `boundsHold`'s `catch`), where before no bound was read at all.

## 2. Findings and fixes

**F1. `GenericMethodWrittenBoundBrokenWalk` not seen failing on the base's code** (a defect of the test-first record; REPORT.md's "deviation" line names it). The test was already passing on the head (`qdm9D8`, 19:10:23, 'OK Saw expected refusal at load'), so the base is where it fails. Run on the old code, the base build `/home/user/fortress-base39c` at `2f1b01c2d1`, whose code is the base's, from a folder holding the program and its `.test`:

    Expected failure: GenericMethodWrittenBoundBrokenWalk on the old code (base 229ff3c188, walk): no refusal at load, the run prints q and exits 0; the harness, keyed load_exception_contains=No matches for instantiation of method, would report 'Missing expected refusal at load', red
    2026-12-09T20:35:39Z
    rc=0
    q

(`old-fortress.sh /home/user/fortress-base39c <tree>/tmp/old-caches GenericMethodWrittenBoundBrokenWalk.fss`). Judged as the harness judges a refusal test: no refusal, red. It passes on the head and on my final code (section 4). No commit: the test and the fix stand.

**F2. A generic top-level function more specific than a functional method of a trait without static parameters loads under walk** (a defect the rung's R-894 fix does not reach, and its report does not record). `SkGenBesidePlainMethod.fss`: `hop[\T extends SubPlain\](x: T): ZZ32 = 2` beside `hop(self): ZZ32 = 1` of `trait Plain`, `trait SubPlain extends Plain`, `object Pl extends SubPlain`:

    $ bin/fortress SkGenBesidePlainMethod.fss            (rung's code)      $ old-fortress.sh … SkGenBesidePlainMethod.fss   (base)
    new rc=0                                                                old rc=0
    hop(Pl) = 2                                                             hop(Pl) = 2
    hop(Pm) = 1                                                             hop(Pm) = 1

and `FORTRESS_LIBRARY=one bin/fortress typecheck SkGenBesidePlainMethod.fss`: exit 255, 'Overload violation: the declaration of top-level function hop … is more specific than the declaration of the functional'. `basic/components/source-code.tex`, "Import Statements" (:264-265), and the triage's item 356 make it a static error. The parameter-by-parameter check orders the pair (`T`, below `SubPlain`, below `Plain`) and passes it, so `validOnDeclaredDomains` and the rung's `traitMethodPairValid` are never reached: the cause is NEW-V-1's, past the member the section names (fork X3), so it is recorded, not fixed. Home 2: `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss` + `.test` (`load_exception_contains=is more specific than the functional method`), and NEW-V-1's draft line widened to hold the generic form (`ledger.py check --rows`: only the number rule, as for every draft row). The first `XXX` test of mine, through the harness twice (`harness-one.sh <tree>/tmp/rung-walk-overloading-names/skeptic/h1 …`):

    Expected failure: XXXGenericInsidePlainTraitMethodRefusedWalk green, Saw expected failure: walk loads hop[\T extends SubPlain\](x: T) beside Plain's hop(self) and runs it, printing 2
    2
     Saw expected failure: loaded and ran, not refused at load
    OK (1 test)

and changed for one run to the generic self-typed trait shape that the rung's fix refuses, then restored (`cmp` equal):

    Expected failure: XXXGenericInsidePlainTraitMethodRefusedWalk, changed for one run to a generic self-typed trait that walk refuses at load: red, the harness reports the expected failure missing
    1) …/XXXGenericInsidePlainTraitMethodRefusedWalk(…)junit.framework.AssertionFailedError: Refused at load as its key
    Tests run: 1,  Failures: 1,  Errors: 0

Commit `a912fabe8c`. Settled by `basic/components/source-code.tex`, "Import Statements": "it is a static error if … Any top-level function declaration is more specific than any functional method declaration."

**F3. R-894's close.** R-894 is CONTESTED and its claim and class name the checker; record.md's close gave neither the `--settled` text that `ledger.py close` takes for a CONTESTED row (the skill's records.md, "To change a row") nor the walk claim of the defect the fix repairs. record.md now gives `--settled` (the triage's item 356), `--claim` (270 characters), `--class` "implementation gap (walk)" and `--spec`. Commits `a912fabe8c`, `2aa3b86fe3` (the first claim ran to 341 characters, past the template's 300).

**F4. R-323's citation.** Its whole new line ended "programs in `compile-ladder/rung-walk-overloading-names/REPORT.md`, "R-323""; REPORT.md has no such section, and the programs are scratch. Now "outputs in … REPORT.md, "7. The ladder programs, and other programs run"". Commit `a912fabe8c`.

**F5. Trim.** `declaredStrictlyBelow` and its comment stood between `methodDeclaredBelow`'s comment and `methodDeclaredBelow` (`OverloadedFunction.java:3057-3073` at `e79a06485e`), so two comments preceded the new method and none its own. Moved above that comment; no behaviour changes. Commit `3cc32ab702`, settled by this brief ("A trim").

No fix of mine is contested.

## 3. My programs, old code against new

Under walk with the rung's build (`d0991fccc6`'s, at `FORTRESS_THREADS=1`; the last 51 `compiler_tests` programs and the four-thread run of `SkPairAssign` on `3cc32ab702`'s, whose behaviour is the same) and by `old-fortress.sh` on the base build, each under `timeout -k 5 120`; compiled under `FORTRESS_LIBRARY=one` with the rung's build, whose compiled path is the base's (the diff touches no path outside `interpreter/`, the tests and `explorations/`). Commands: `tmp/…/skeptic/sk-run.sh P` (both walks), `compiled.sh P` (`fortress compile` then `run`).

| program | rung's walk | base's walk | compiled | reading |
|---|---|---|---|---|
| `SkGenInsideGenericMethodOther`: `area[\T extends Shape[\T\]\](x: Round[\T\], k: T)` beside `Shape`'s `area(self, k: T)` | refused, '… fails: the top-level function is more specific than the functional method' | loads, 'area(Ci, Ci) = 2' | — | R-894's fix beyond its test's shape |
| `SkGenBesidePlainMethod` | loads, 2 and 1 | loads, 2 and 1 | checker refuses | F2 |
| `SkMethodInsideGeneric`: `opr PLUS[\T\](x: T, y: T)` beside `AddG`'s `PLUS` | refused, 'fails the Return Type Rule' | the same | checker refuses, 'the return type of … should be a subtype' | the paths agree; not this rung's |
| `SkWhereTwoConstraints`: `where { T extends A, T extends B }` beside unbounded | 'f(Oab) = 1', 'f(Oa) = 3', 'f(5) = 3' | refused, '… fails because their parameter lists have the same types' | — | R-1314 |
| `SkWhereTwoWhere`: `where { T extends A }` beside `where { U extends B }`, `B extends A` | 'f(Oa) = 1', 'f(Ob) = 2' | refused, same types | checker refuses, R-871 (rung O's) | R-1314 |
| `SkWhereBesidePlainEqual`: `where { T extends A }` beside `f(x: A)` | refused, same types | the same | — | No Duplicates, right (P-151) |
| `SkWhereBesidePlainInside`: beside `f(x: Oa)` | 'f(Oa) = 2', 'f(Ob) = 1' | the same | — | |
| `SkIlk` | flat, cat, sub, empty `String`; `Box[\String\]`; `q QQ`; `Box[\QQ\]`; `h(q)` `QQ`; `g(q)` `qq`; `q+q 2/3`; `k(q, n)` `k` | `FlatString`, `CatString`, `SubString`, `FlatString`; `Ratio`; `Box[\Ratio\]`; `h(q)` `Ratio` | `FlatString`, `CatString`, `SubString`, `FlatString`, `Ratio`, `Box[\QQ\]`, `h(q)` `Ratio` | P-167; compiled is NEW-V-4 |
| `SkPairAssign`: flat and pair forms, a triple, `+=`, a generic object at `(ZZ32, ZZ32)`, `ZZ32[2,2]` | 'both 1005', 'tri 3215', 'cells 636', 'gen 7', 'arr 9 2', at 1 and at 4 threads | 'both 1005', then '** bug! The number of parameters (2) does not match with the number of arguments (4).', at 1 and 4 | 'Can't compile ArrayElements' (R-1245) | item 579; the flat form wins where declared |
| `SkCoercedTie`: `pick(i, b)`, `pick(0, b)`, `pick(1.5, b)`, three-way `puck` | 'plain', 'plain', 'plain', 'plain64', 'plainZZ64' | 'Ambiguous coercion, args = (0: ZZ32,Box[\RR64\])' | the same as the rung's walk | R-1359 |
| `SkTwoBounds`: R-713's pair and `object D extends Z` | 'f(A) R f(B) R f(C) Z f(D) Z' | refused, 'fails the Meet Rule' | 'f(A) R f(B) R f(C) Z f(D) Z' | R-713 |
| `SkTwoBoundsMeet`: `C` also an `R[\C\]` | refused, 'fails the Meet Rule' | the same | — | the meet is not empty: right |
| `SkWrittenBounds`: self-referential bound, `p[\S, T extends S\]`, `m` at `Number` and at `ZZ32` | 'h', 'p', 'Ot.m[ZZ32] zz32', 'Ot.m[RR64] num', inferred 'zz32' | the same but 'Ot.m[RR64] zz32' | as the rung's walk | R-1358 |
| `SkWrittenBoundsBreak2`: `Op.p[\String, ZZ32\](3)` | refused, 'No matches for instantiation of method p[\S,T extends S\]' | runs, 'p' | checker, 'No such method Op.p.' | R-1358 |
| `SkWrittenGenericTrait`: R-1358's pair in generic traits | 'o.n[String] b', 'o.n[ZZ32] a' | 'b', 'b' | 'b', 'a' | R-1358 |

Reserved points: the ladder program `W04Forward` with an empty private caches folder on the rung's code and on the old code: both exit 0, 'loss = 2.0245645145698967'; the team demo `BiCGSTAB` the same way: both exit 0, 34 lines, '32 residual = 8.447542795265908E-5'. Neither is refused at load.

`compiler_tests/`: the 211 programs whose names name the rung's mechanisms (overloading, coercion, where, static arguments, functional methods, meets, bounds, exclusion, subscripts), each under walk, rung's code against old (`ct-diff.sh`): 210 the same exit code and output, 62 of them failing on both (compiled-only programs, or ones walk does not run); one differs, `OverloadTwoBoundsClosedTraitExclusion new=0 old=1`, R-713's compiled twin, which now loads under walk as the checker accepts it.

## 4. My code state

`3cc32ab702` built once (`ant compileAll`, 'BUILD SUCCESSFUL'). The rung's twenty walk tests and mine, one harness call at 20:48:35 (`harness-one.sh <tree>/tmp/rung-walk-overloading-names/skeptic/h2 …`, tree `3cc32ab702`): 'OK (20 tests)'. The whole walk suite, `ant testSystem` on `3cc32ab702`: 'BUILD SUCCESSFUL', 'Total time: 4 minutes 32 seconds', shards 'Tests run: 257', '242', '237', '248', each 'Failures: 0, Errors: 0' (984, the worker's 983 and my `XXX` test). No stage after my fix: the report's tables (none) are those of the worker's head.

## 5. Where I differ from the worker's account

- Decision 11: the rule is the base's code; the old code runs walk on it, judged as the harness judges (the skill's worktrees.md, "Running the old code"). F1 records that run.
- Decision 1: past the named member, as the worker says, but NEW-V-1 must hold the generic top-level function beside a trait without static parameters too, which the pair check passes for the same reason (F2).
- Section 13 of REPORT.md: NEW-V-1's home now has two `XXX` tests.

## 6. Verdict

**approved.** The rung's eight row fixes are right with my corrections and trim, none contested.
