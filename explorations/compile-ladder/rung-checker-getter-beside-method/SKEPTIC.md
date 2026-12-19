# Rung G, the skeptic's check

Rung G (`wip/rung-checker-getter-beside-method`), judged at the worker's head `8b140ad85f`. One launch of the skeptic worked the rung; no earlier `SKEPTIC.md` or skeptic's commit was on the branch.

**Verdict: contested.** The refusal is right at the sites the section names and its words, its three tests came first, and its record is honest, with one defect of the change that I fixed, test first, and mark contested: the check read what a type inherits level by level, so a member that a trait redeclares stayed inherited along a second line, and the rung refused, on both paths, objects such as `object Square extends { Named, Shape }` where `Shape` declares `asString()` as a method. Both paths ran every such program on the base, each running the redeclaring trait's declaration. Two corrections of the record go with it.

## 1. The report and the record on the branch

Both on the branch (`git cat-file -e HEAD:...`: "REPORT.md: on the branch", "record.md: on the branch").

## 2. The stages and the checker's time (check 1)

The worker's files, read: `tmp/rung-checker-getter-beside-method/checker-count-postedit.txt` holds `#total 0`, `#locations 0`, `#crash none`, every api 0, and equals the last landed gate's table and the worker's base table (`diff` prints nothing for each); its distance `compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt tmp/rung-checker-getter-beside-method/distance-postedit.txt` prints `DISTANCE SAME   0`, `dist-post/errors.tsv` its header only. Both stages were started at 08:46:21 and 08:49:43, after the worker's last change of code (the comment-only edit built at 08:22:36, committed as `6d0dbe15a6` at 08:24:08); the later commits `18e8bcedfb`, `f0e323f428` and `8b140ad85f` change a compiled test and the report only.

My own count stage, one session, the base build and the worker's head (`tmp/.../skeptic/count/both.sh`, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>` in a call set up for each tree). Machine: nproc 4, `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 167`, `cpu MHz: 2300.000`, booted 2026-12-19 06:20:08, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`.

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | `/home/user/fortress-base42b`, `2350a5d511` | 0.12 | 114.9 s | 182.6 s |
| change | the rung's worktree, `8b140ad85f` (code of `6d0dbe15a6`) | 1.42 | 89.3 s | 146.9 s |

The worker's, one session on the same machine and boot: base 83.9 s, change 85.6 s. Same order of size; no slowdown. My two tables are equal (`diff` prints nothing) and equal the worker's change table and base table; my two `run.txt` files, each tree's path and scratch path replaced by one word, are equal (`cmp` prints nothing), and my change `run.txt` is byte for byte the worker's (`cmp tmp/.../skeptic/count/change/run.txt tmp/rung-checker-getter-beside-method/cc-post/run.txt` prints nothing). The worker's second pass changed no code, so its change results stand for `pass`. I ran no stage after my fix (the brief): the report's tables are those of the worker's head; my fix only takes members out of the set the check reads (section 6), and the gate's tables on the merged tree are the record.

## 3. The goal and its test first (check 2)

A Fortress program observes the goal: a refusal at load. The worker's transcript, each point by time (UTC) and call id:

- 07:43:16, `c8u4ni`: the command echoes "Expected failure: the harness reports each of the three tests red, ' Missing expected refusal at load', and ends FAILURES!!! with Tests run: 3, Failures: 3, ..." and then runs `harness-one.sh ... GetterInheritedBesideMethodPQ.fss ... GetterInheritedBesideOwnMethod.test` on the seeded base build (`# harness-one ...; tree 2350a5d511`), before the first edit of code (07:45:44, `XMzMdj`) and its first build (`build1.txt`, ended 07:47:09). Output: "Missing expected refusal at load" for each, "Tests run: 3,  Failures: 3,  Errors: 0". The kind of failure is the one echoed; the printed values guessed in the echo (1, 2 for PQ) differ from the run's (1, 1), which REPORT.md section 2 says.
- 08:19:48, `9W5Wsu`: the third test's final shape, `x(n: ZZ32)`, its "Expected failure:" line echoed, run on the old code through `old-fortress.sh` under walk, the skill's way for a tree that already holds the fix: "1", "2", "exit=0".
- 08:22:44, `CQ3fbL`, after the last build (`build3.txt`, ended 08:22:36) of the last change of code: "OK Saw expected refusal at load" for PQ, QP and OwnMethod, "OK (3 tests)".

So `failureWasRecorded` holds. The three tests exercise the refusal: one refusal a program, each keyed on the disambiguator's words, one comment line each, the specification cited by file and section. The compiled checker refuses each under both libraries with the same words, at `:12:8` (PQ, QP) and `:10:3` (OwnMethod) (the worker's call `WTAopQ`, 08:49:56; my `fortress typecheck` of PQ on my fix's build, both libraries: "GetterInheritedBesideMethodPQ.fss:12:8: Getter/setter declarations should not be overloaded with method declarations.").

## 4. The diff, the site and the precedent (checks 3 and 4)

`ExprDisambiguator.checkAccessorsBesideInherited` is called beside `partitionDecls` and `inheritedMethods` at the three cases that call them (trait `:163`, object `:251`, object expression `:340`), the site of fork X15, and the words are one constant, `accessorBesideMethod` (`:999`), which `partitionDecls` uses too (`:995`). It reads the own accessors as `partitionDecls` reads them (value parameters, fields, hidden ones too, getters and setters, each getter at 0 parameters and setter at 1), the own dotted methods from `partitionDecls`'s `fns`, and refuses an own accessor beside an inherited method, an own method beside an inherited accessor, and an inherited pair at the declaration; it skips a pair that the body itself holds, which `partitionDecls` refuses, so no refusal is given twice. The own members hide each inherited member at their name and number of parameters, the specification's "inherits" (`Specification/basic/traits.tex:584-591`) read by count since name binding has no type analyzer: a reading that refuses less, never more, but at the miss of NEW-G-1. The precedent is followed: `partitionDecls` for the rule and its words, `uberInheritedMethods` (`STypesUtil.scala:2191-2237`) for the hierarchy walk and its reading of an alias, which `exprProvidedMembers` copies; `exprInheritedMethods` and the scope are unchanged, so name binding is unchanged. The section's fall-back, the overloading check, was not needed. Nothing to trim: the check is as small as its three refusals and their places need.

The defect (section 6) is in `STypesUtil.exprProvidedMembers` as the worker left it: it read what each supertrait provides level by level, own members hiding what that trait inherits, and took the union over the extends clause. A member that a trait on one line redeclares then stays in the union through another line that does not pass through that trait.

## 5. My programs, old code against new (check 6)

Under `tmp/rung-checker-getter-beside-method/skeptic/p/`; walk on the new code `bin/fortress P.fss` in the rung's worktree, the old code by the brief's `old-fortress.sh` lines (walk, and compile then run); "head" is the worker's head, "fix" my fix's build. Each program prints its calls' values; a refusal is "Getter/setter declarations should not be overloaded with method declarations." at the place given.

| program | old walk | old compiled | head walk | fix walk |
|---|---|---|---|---|
| `DiamondGetterRedeclared`: `T` getter `x`, `A extends T` declares `x()`, `B extends T`, `object O extends { A, B }` | 2 2 | 2 2 | refused `:11:8` | 2 2 |
| `DiaGetterTopBA`: the same, `extends { B, A }` | 2 2 7 | 2 2 7 | refused `:13:8` | 2 2 7 |
| `DiaMethodTopAB`, `DiaMethodTopBA`: `T` declares `x()`, `A` redeclares `getter x()`, either order | 2 2 7 | 2 2 7 | refused `:13:8` | 2 2 7 |
| `DiamondAsString`: `trait A` declares `asString()`, `trait B`, `object O extends { A, B }` | A 7 | A 7 | refused `:10:8` | A 7 |
| `ObjectAsStringTwoTraits`: `Shape` declares `asString()`, `object Square(s) extends { Shape, Named }`; `...NS`, `{ Named, Shape }` | shape 9 n | shape  9 n | refused `:11:8-12` | shape 9 n |
| `GenericDiamond`: `T[\X\]` getter `x`, `A[\X\] extends T[\X\]` declares `x()`, `B extends T[\ZZ32\]`, `object O extends { B, A[\ZZ32\] }` | 2 2 | 2 2 | | 2 2 |
| `DiamondMethodRedeclared`: the same diamond, both methods | 2 | 2 | 2 | 2 |
| `ThreeLevelHidden`: `T` getter `x`, `M extends T` declares `x()`, `L extends M`, `Q extends T`, `object O extends { Q, L }` with own `x(n)` | 2 5 | 2 5 | | 2 5 |
| `TraitInheritsBoth`: `trait R extends { P, Q }`, `P` getter `x`, `Q` method `x()`, `object O extends R` | 1 1 | | refused `:10:7`, `:11:8` | refused `:10:7`, `:11:8` |
| `AliasBesideMethod`: `type Palias = P`, `object O extends { Palias, Q }` | 1 1 | | | refused `:11:8`; `fortress typecheck` the same |

The worker's ten probes (`tmp/rung-checker-getter-beside-method/probes/`) give on my fix's build what REPORT.md section 3 gives on the head (5; 2; the object expression refused `:10:7-32`; 12; 2 2; 5; 3; refused `:6:10`; refused `:10:3`; 5 s). On the base, both paths run every diamond the same way, the redeclaring trait's declaration for `O.x` and `O.x()` in either order of the extends clause, as they run a method redeclared on one of two lines (`compiler_tests/TraitMethodDiamondRedeclaredCompiled.fss`). The diff has no mutable variable, field, atomic block or write into a library's state, so no run at one and four threads; it does not change walk's code.

## 6. Finding and fix: a redeclaration was read on one line only (contested)

**Finding.** `STypesUtil.exprProvidedMembers` at `8b140ad85f` (`STypesUtil.scala:2311-2342`) hid an inherited member only below the trait that redeclares it, on that line. Every type extends `Object` (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:107-122`), whose getters `asString` and `toString` the one library declares (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:32-39`). So a trait that declares `asString()` as a method, the landed reading's own case of a redeclaration that loads (REPORT.md, decision 2), makes any object that extends it and any other trait refused: the other trait brings `Object`'s getter `asString` along a line that does not pass through it. The table of section 5: `ObjectAsStringTwoTraits`, refused on the head at `:11:8-12`, ran `shape 9 n` on both paths on the base. The same holds for a program's own getter or method redeclared on one line of a diamond. The rung refused, on both paths, programs that the base ran the same way on both paths, and that the landed reading accepts where the object extends the redeclaring trait alone: a trait that names nothing of the member, added to the extends clause, made a valid object invalid. No gated test held such a program, so the suites stayed green.

**Test first.** `ProjectFortress/tests/GetterRedeclaredAlongTwoLines.fss`, a walk program that the gate's step 7 also tries compiled: a getter redeclared as a method, in either order of the extends clause; a method redeclared as a getter; `Object`'s getter `asString` redeclared as a method. Its family's home, `compiler_tests/TraitMethodDiamondRedeclaredCompiled.fss`, is a compiled test that rung M1 moves into `one_library_tests/` (`git diff --name-status 2350a5d511...wip/rung-tests-move-compiler`: "R100 ProjectFortress/compiler_tests/TraitMethodDiamondRedeclaredCompiled.fss ProjectFortress/one_library_tests/..."), a file no section of this run gives G, and the defect shows on both paths, so the case is one walk program (fork X18).

    echo "Expected failure: on the worker's head, walk refuses the program at load at the object First with 'Getter/setter declarations should not be overloaded with method declarations.', so the harness reports the test red and ends FAILURES!!! with Tests run: 1, Failures: 1."
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-checker-getter-beside-method/skeptic/h1 ProjectFortress/tests/GetterRedeclaredAlongTwoLines.fss    # on 8b140ad85f, 12:49:02 UTC

    tmp/rung-checker-getter-beside-method/skeptic/h1/tests/GetterRedeclaredAlongTwoLines.fss:15:8-11:
        Getter/setter declarations should not be overloaded with method declarations.
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The four objects were each refused (`:15:8`, `:16:8`, `:25:8`, `:33:8`). On the base the program passes on both paths: `old-fortress.sh ... GetterRedeclaredAlongTwoLines.fss` prints nothing, exit 0; compiled against the prelude, compile and run, exit 0.

**The fix,** `166d493167`: `exprProvidedMembers` collects the traits that the extends clause reaches, each with the traits strictly above it, and drops each member that a reached trait strictly below its own declares again at its name and number of parameters, along every line; the own declarations of the type under check hide as before (`checkAccessorsBesideInherited`). The set it gives is a subset of the worker's (every trait that hides a member on a line is a reached trait strictly below the member's), so the fix refuses only less, and only where a second line reaches a redeclared member. Ways listed: the line-wide drop (taken); the level-wise union, as the worker left it; a drop only where both members are the same kind, the code generator's `allMethodsNotReplaced` (`STypesUtil.scala:2021`, F-372), which keeps the refusal of `ObjectAsStringTwoTraits`; the reading (b) of the fork, which refuses the redeclaring trait itself and needs the library respelled. 23 lines added, 17 removed, one function.

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-checker-getter-beside-method/skeptic/h2 ProjectFortress/tests/GetterRedeclaredAlongTwoLines.fss <the three tests and their .test files>    # 12:50:45 UTC, after the build
    . interpret .../GetterInheritedBesideMethodPQ  OK Saw expected refusal at load
    . interpret .../GetterInheritedBesideMethodQP  OK Saw expected refusal at load
    . interpret .../GetterRedeclaredAlongTwoLines  OK (time = 1394ms)
    . interpret .../GetterInheritedBesideOwnMethod  OK Saw expected refusal at load
    OK (4 tests)

`fortress typecheck` on my fix's build accepts the new test under both libraries (rc 0, no output) and refuses PQ at `:12:8` under both.

**Contested,** by (b): nothing on record settles the line-wide reading for this rule, and I chose among ways. The worker's argument, from REPORT.md (sections 1 and 11, decisions 2 and 4): "The refusal reads the members that a type provides, by the traits chapter's 'inherits'"; "What a type inherits is what its supertraits provide ... less each member that an own declaration of its name and number of parameters keeps from being inherited, at each level of the hierarchy (`traits.tex:584-591`)"; the sibling was chosen because a flattened walk "cannot see that a trait between redeclares a member". By the letter, "A trait declaration inherits method declarations from the declarations of its immediate supertraits except those ... overridden or whose parameter type ... is equal to the parameter type of a method declaration that occurs in the trait declaration" (`traits.tex:584-590`), so `Square` inherits `Object`'s getter `asString` from `Named` and the method from `Shape`. My argument: the worker's own reading (a) holds that a redeclaration at the member's parameter type replaces it; the tree reads a member that an object reaches along two lines, one through a trait that redeclares it at the same parameter types, as that trait's declaration on both paths (`compiler_tests/TraitMethodDiamondRedeclaredCompiled.fss`; F-372), and the getter modifier "does not affect the behavior of a program; rather, it documents that the method is intended to serve as a getter" (`traits.tex`, "Method Declarations"); the base ran every such program the same way on both paths; under the worker's reading an object is valid with `extends Shape` and invalid with `extends { Shape, Named }`, `Named` declaring nothing of the name; and under the fork's other side, (b), these programs are refused at the redeclaring trait whatever this function reads. The record corrections of `8e3f4dcd8d` go with the fix: a revert of `166d493167` reverts them too.

## 7. Corrections

- `8e3f4dcd8d`, with the fix: record.md's finding, FACTS entry, fork and Revival change state the line-wide reading and name the new test, and cite `exprProvidedMembers` at its new lines, `STypesUtil.scala:2313-2346`; R-1513's line names a trait or an object and the second line, and puts its siblings first, as the row template asks (`ledger.py check --rows`: "1 rows, 0 fail the template"; 1,189 characters, claim 300, notes 666).
- `55e18e2a58`: NEW-G-1 named reproducer `none`, though a program shows its defect and fork X18 asks that a case that waits keep its probe in its row; the worker's probe is committed at `explorations/compile-ladder/rung-checker-getter-beside-method/probes/SettableFieldBesideInheritedMethodOtherType.fss` and named (`ledger.py check --rows`: fails only the number rule, as a draft row does). On my fix's build it prints `5` and `s`.

REPORT.md is left as the worker wrote it: it describes the code of `6d0dbe15a6`, which it names as its final code; this file holds what changed after it.

## 8. The three homes (check 7)

- R-1494, and R-1513's first half: home 1, `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`.
- An own `x(n)` beside an inherited getter `x`: home 1, `tests/GetterInheritedBesideOwnMethod`.
- An own `x()` redeclaring an inherited getter, and now a redeclaration reached along a second line: open by the fork, R-1513 `CONTESTED`, its probe the reproducer; the second line's case also asserted by `tests/GetterRedeclaredAlongTwoLines` as the landed reading runs it.
- The diamond refusal I measured: home 1, my test, fixed by `166d493167`.
- NEW-G-1, settled by `traits.tex:555` under either reading of the fork (the method `x(s: String)` is not redeclared by the setter `x(v: ZZ32)`, so the type provides the getter `x` and the method `x`): it waits for its fix, its probe in its row (fork X18).

## 9. The ledger and the sibling sites (check 8)

`ledger.py find --open` for "getter method name", "getter overlap", "setter method name", "getter redeclare", "accessor", "two lines", "redeclares getter", "diamond getter": R-126, R-1304, R-1305, R-1494, R-1513 and rows on other subjects; none holds the diamond case, so R-1513's widened line takes it, and none holds NEW-G-1's. R-1513's `CONTESTED` line names the reading on which its case turns ("inherits") and the rules that might settle it, among them the overloading rules of `components/source-code.tex`, "Import Statements", read against the case ("the pair is no overload"): it passes the brief's rule. The worker's list of open rows citing the edited files (REPORT.md section 10) stands; my fix edits no other declaration. Sibling sites: the rule's only other site is `partitionDecls`, which shares the constant; on the other path walk decides nothing of it (`grep -rn -i 'should not be overloaded\|overlap ordinary' ProjectFortress/src` prints only `ExprDisambiguator.scala`). Functional methods stay outside the rule, as in `partitionDecls`; R-1516 holds the dotted and functional pair.

## 10. The drift check

1. **Which members of one name a type may have, getters and setters beside dotted methods** (`checkAccessorsBesideInherited`, `ExprDisambiguator.scala:1011-1046`). Searched `ProjectFortress/src` for the refusal's words and their substance: only `partitionDecls` (`:961-997`), the same rule in one body, which uses the same constant. `OverloadingChecker.scala:635-641` reads the three kinds as separate sets on the premise that they never share a name; it refuses nothing of this rule. Walk holds no copy. No finding.
2. **What a type provides at name binding: a member that a lower trait declares again is not inherited** (`exprProvidedMembers`, `STypesUtil.scala:2313-2346`, widened by my fix to every line). Three other places decide it, each with types that name binding does not have: `STypesUtil.providedAndOverridden` (`:1926`), the overloading check's exact reading, per line by the letter; `STypesUtil.allMethodsNotReplaced` (`:2021`), the code generator's forwarders, a declaration replaced by one of the same kind declared strictly below it, the line-wide reading that my fix follows (F-372); walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java:755-775`) and its methods keyed by signature (R-735). A finding whose move would edit declarations outside the section: reported for the batch after (the worker's settled-fix item, which I widen with `allMethodsNotReplaced`).

No site of the five kinds of the coordinator's list (a representation, a mangled name, a dispatch arm or the declaration a call runs, a loader rewrite, a `builtinPrimitive`'s code) is added: the rung refuses programs and changes no code that runs.

## 11. The report (check 9)

The five provenance lines, each cited line opened with `sed -n`: R-1494 at `explorations/fortress-gap-ledger.md:791`, R-1513 at `:628`, the probe's `object O extends { P, Q }` at `CgGetterBesideMethod.fss:11`; `traits.tex:555` "Getter names may not overlap ordinary method names.", `:573` the setters', `:584-591` "inherits" and "provides"; `partitionDecls` at `ExprDisambiguator.scala:961-997`; `uberInheritedMethods` at `STypesUtil.scala:2191-2237`; the deviation's `:1011-1046` and `:1045`. Each says what the line claims. Its other citations checked: `OverloadingChecker.scala:635-641` and `:572`, `Constructor.java:755-775`, `nodes/TraitType.java:74-86` (an `equals` that compares the node's info), `FortressLibrary.fsi:2058` (`ActualReduction`'s abstract `empty()`), `Generator2.fsi:61`, `:70`, `:80`, `:90`, `PrefixSet.fsi:50`, `:84`, `PrefixMap.fsi:43`, `:82`, `FortressAst.fss:23`, `Compiled17ddd.fss:31`, `basic-lib/objects.tex:125-130`. No sentence of the specification is made false, by the rung or by my fix: no `\revision` box, note or Appendix I entry says what walk or the compiled path does with a getter beside a method (`grep -n -i 'getter\|setter' Specification/appendices/changes.tex` prints only the `asRR64` and exception entries). No sentence of FACTS or of the skill is made false: `interpreter.md`, "What walk checks", and `compiler.md`, "The checker's gaps", say nothing of the rule; F-553's "each kind a set of its own" stands. The whole suites on the head: the worker's verdict lines read in its logs (`testQuick-b.txt`, `testOneLibrary.txt`, `testSystem.txt`, each `BUILD SUCCESSFUL`, `EXIT=0`), on the code of `6d0dbe15a6`; mine on my fix below. `TypecaseBinderMethodCall`, the revival's test (`e501de7a15`), respelled with every value kept: its `SidedFlagged` stays refused after my fix (`Sided` and `Flagged` are unrelated), so the respelling stays needed.

## 12. Names, failure mode and the curator's criteria (checks 10, 11, 12)

- Names: `checkAccessorsBesideInherited`, `accessorBesideMethod`, `exprProvidedMembers` and the four test components are each declared once in `ProjectFortress/src`, the test corpora, `test_library` and `Library`.
- Failure mode: the rung turns a quiet run of one body by extends order into a loud refusal at load; it turns no loud failure into a quiet value. My fix turns the head's refusal of a diamond back into the base's run, the redeclaring trait's declaration on both paths.
- Speed: `exprProvidedMembers` walks the supertraits once per trait, object or object expression, with a map of the traits above each, and compares members by name and count in groups: linear in the members reached. The count stage: 89.3 s against 114.9 s on the base in my session, 85.6 s against 83.9 s in the worker's, no slowdown; the worker's profile puts the new check at 0.12 % and the provided members at 0.08 % of 5,114 samples.
- Smallest: one check beside the existing one, one sibling function, one constant; my fix keeps the function's size (23 lines added, 17 removed).
- Correct: with my fix, it refuses the section's two programs and an own `x(n)` beside an inherited getter, on both paths with one message, and no declaration of either library; it no longer refuses an object that reaches a redeclared member along a second line.

## 13. The suites after my fix

My fix changes the Scala of name binding, a phase that both paths run, so `ant testQuick`, then `ant testOneLibrary`, then `ant testSystem`, once, on the tree of `166d493167` (the later commits change the record only):

    ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 118.865 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 177.879 sec
        [junit] Tests run: 2146, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 746.09 sec
    BUILD SUCCESSFUL
    ant testOneLibrary
        [junit] Tests run: 250, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 447.82 sec
    BUILD SUCCESSFUL
    ant testSystem
        [junit] Tests run: 269, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 251.631 sec
        [junit] Tests run: 271, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 258.357 sec
        [junit] Tests run: 272, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 269.431 sec
        [junit] Tests run: 276, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 284.162 sec
    BUILD SUCCESSFUL

The four shards hold 1,088 tests, one more than the worker's 1,087, the new walk test.

## 14. Points reached

Each reversible; none holds the push.

- Each test failing on the base under walk with its expected failure echoed, and passing after: section 3; mine, section 6.
- The refusal as made: `ExprDisambiguator.checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1011-1046`), the constant `accessorBesideMethod` (`:999`), `STypesUtil.exprProvidedMembers` (`STypesUtil.scala:2313-2346` after my fix); 'Getter/setter declarations should not be overloaded with method declarations.'
- The suites of a change of name binding: the worker's on `6d0dbe15a6` and mine on `166d493167`, each green (section 13).
- Reserved, a declaration of either library that the refusal refuses: none on the final code (the worker's sweep of every source of `Library/` and `ProjectFortress/LibraryBuiltin/` under both libraries; my fix refuses a subset of what the head refused); the worker's first code state `0ee660e15b` refused 215 (`Library/FortressAst.fss:23` and on, `Generator2.fsi:61`, `Generator22D.fsi:51`, `PrefixSet.fsi:50`, `PrefixMap.fsi:43`, `Heap.fss:104`), and the worker narrowed the reading.
- Reserved, a program of the tracks that the refusal refuses: `ProjectFortress/compiler_tests/TypecaseBinderMethodCall.fss:33-56`, respelled, every value kept.
- The count's and the distance's tables: equal to the gate's, no new refusal in the one library (section 2).
- The checker's timing: section 2.
- The drift check's places: section 10.
- Open rows citing an edited file: REPORT.md section 10, unchanged by my fix.
- Sentences of the specification made false: none.
- A step that turned out not to be small, reported: the section's third shape, an own `x()` beside an inherited getter, not refused; open by the fork (R-1513).

## 15. For the curator

- **Fork** (the worker's, which I keep): does a member that redeclares an inherited member of the other kind at its parameter type break "Getter names may not overlap ordinary method names" (`traits.tex:555`)? (a) No, by "inherits" (`traits.tex:584-590`), the library redeclaring `Object`'s getters as methods 215 times (`Library/FortressAst.fss:23` and on) and the specification's `Any` declaring `toString()` a method (`Specification/basic-lib/objects.tex:125-130`); (b) yes, by the rule's words, the batch record's default for rung G. Landed (a). Under (a), my contested fix reads the redeclaration along every line that reaches the member, as the tree reads a method redeclared on one of two lines; under (b) the redeclaring trait is refused, and `tests/GetterRedeclaredAlongTwoLines` with it.
- **Settled fix, for the batch after:** one reading of what a type provides, shared by name binding, the overloading check and the code generator: `STypesUtil.exprProvidedMembers` (`STypesUtil.scala:2313-2346`) reads parameter types by their number beside `providedAndOverridden` (`:1926`), `allMethodsNotReplaced` (`:2021`) and walk's `Constructor.checkOverrides` (`Constructor.java:755-775`); its miss is NEW-G-1.

## 16. Verdict

**contested.** The rung is right with my fix `166d493167` and the corrections `8e3f4dcd8d` and `55e18e2a58`; the fix is contested, by (b), and goes to the judge with both arguments (section 6).
